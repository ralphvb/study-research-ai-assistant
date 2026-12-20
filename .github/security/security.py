"""Run shared security profiles against regular files in the Git index."""

import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
import tomllib


SECURITY = Path(__file__).resolve().parent
ROOT = Path(__file__).resolve().parents[2]

MATCH_FIELDS = (
    "profile",
    "id",
    "path",
    "line",
    "package",
    "version",
    "severity",
)


def run(command: list[str], cwd: Path = ROOT) -> bytes:
    """Capture standard output and reject unsuccessful execution."""
    result = subprocess.run(
        command,
        cwd=cwd,
        stdout=subprocess.PIPE,
        check=False,
        timeout=600,
        shell=False,
    )

    if result.returncode:
        raise RuntimeError(
            f"{command[0]} failed with exit code {result.returncode}."
        )

    return result.stdout


def indexed_files() -> dict[str, str]:
    """Return regular indexed paths and their blob identifiers."""
    entries = {}
    output = run(["git", "ls-files", "--stage", "-z"])

    for record in output.split(b"\0"):
        if not record:
            continue

        header, raw_path = record.split(b"\t", 1)
        mode, object_id, stage = header.decode("ascii").split()

        if stage != "0":
            raise RuntimeError(
                "Resolve Git index conflicts before scanning."
            )

        if mode in {"100644", "100755"}:
            entries[os.fsdecode(raw_path)] = object_id

    return entries


def load_exceptions() -> list[dict]:
    """Validate exact-match exceptions and their UTC expiration dates."""
    document = json.loads(
        (SECURITY / "exceptions.json").read_text(encoding="utf-8")
    )
    entries = document["exceptions"]

    if not isinstance(entries, list):
        raise ValueError("exceptions must be a list.")

    today = datetime.now(timezone.utc).date()

    for entry in entries:
        for field in MATCH_FIELDS:
            if field == "line":
                if type(entry[field]) is not int or entry[field] < 0:
                    raise ValueError(
                        "Exception line must be a nonnegative integer."
                    )
            elif not isinstance(entry[field], str):
                raise ValueError(
                    f"Exception {field} must be a string."
                )

        for field in ("reason", "reviewer"):
            if (
                not isinstance(entry[field], str)
                or not entry[field].strip()
            ):
                raise ValueError(
                    f"Exception {field} must not be blank."
                )

        expiration = datetime.strptime(
            entry["expires"],
            "%Y-%m-%d",
        ).date()

        if expiration < today:
            raise ValueError(
                f"Expired exception: {entry['id']} in {entry['path']}"
            )

    return entries


def write_snapshot(
    directory: Path,
    names: list[str],
    entries: dict[str, str],
) -> None:
    """Copy indexed blobs without following working-tree symlinks."""
    for name in names:
        path = PurePosixPath(name)

        if path.is_absolute() or ".." in path.parts:
            raise ValueError(
                f"Unsupported indexed path: {name}"
            )

        target = directory.joinpath(*path.parts)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(
            run(["git", "cat-file", "blob", entries[name]])
        )


def relative_path(value: str, directory: Path) -> str:
    """Normalize a scanner path relative to the temporary snapshot."""
    path = Path(value)

    if not path.is_absolute():
        path = directory / path

    return path.resolve().relative_to(
        directory.resolve()
    ).as_posix()


def finding(
    profile: str,
    identifier: str,
    path: str,
    line: int,
    severity: str,
    package: str = "",
    version: str = "",
) -> dict:
    """Build a finding without source text or matched secret values."""
    return {
        "profile": profile,
        "id": identifier,
        "path": path,
        "line": line,
        "package": package,
        "version": version,
        "severity": severity,
    }


def scan_trivy(
    profile: str,
    directory: Path,
    policy: dict,
) -> list[dict]:
    """Run Trivy and normalize secret or dependency findings."""
    version_output = run(
        ["trivy", "--version"]
    ).decode("utf-8")
    match = re.search(
        r"(?m)^Version:\s+(\S+)",
        version_output,
    )
    expected = policy["tools"]["trivy"]

    if (
        not match
        or match.group(1).removeprefix("v") != expected
    ):
        raise RuntimeError(
            f"Trivy {expected} is required."
        )

    print(f"Trivy {expected}", flush=True)

    command = [
        "trivy",
        "fs",
        "--config",
        str(SECURITY / "trivy" / "trivy.yaml"),
        "--scanners",
        "secret" if profile == "secrets" else "vuln",
    ]

    if profile == "secrets":
        command += [
            "--secret-config",
            str(
                SECURITY
                / "trivy"
                / "trivy-secret.yaml"
            ),
        ]
    else:
        command += [
            "--include-dev-deps",
            "--list-all-pkgs",
        ]

    report = json.loads(
        run(command + ["."], cwd=directory)
    )
    results = report.get("Results") or []

    if profile == "dependencies":
        covered = any(
            item.get("Type") == "uv"
            and Path(item["Target"]).name == "uv.lock"
            and item.get("Packages")
            for item in results
        )

        if not covered:
            raise RuntimeError(
                "Trivy did not report uv.lock package coverage."
            )

        print(
            run(["trivy", "--version"]).decode("utf-8"),
            flush=True,
        )

    findings = []

    for item in results:
        path = relative_path(
            item["Target"],
            directory,
        )

        for secret in item.get("Secrets") or []:
            findings.append(
                finding(
                    profile,
                    secret["RuleID"],
                    path,
                    secret["StartLine"],
                    secret["Severity"],
                )
            )

        for vulnerability in (
            item.get("Vulnerabilities") or []
        ):
            findings.append(
                finding(
                    profile,
                    vulnerability["VulnerabilityID"],
                    path,
                    0,
                    vulnerability["Severity"],
                    vulnerability["PkgName"],
                    vulnerability["InstalledVersion"],
                )
            )

    return findings


def scan_semgrep(
    profile: str,
    directory: Path,
    names: list[str],
    policy: dict,
) -> list[dict]:
    """Run selected rules and reject errors or missing expected coverage."""
    semgrep = SECURITY / "semgrep"
    manifest = tomllib.loads(
        (semgrep / "rules.toml").read_text(
            encoding="utf-8"
        )
    )
    sources = manifest["profiles"][profile]

    if not isinstance(sources, list) or not sources:
        raise ValueError(
            "A Semgrep profile must select rule sources."
        )

    rule_directory = semgrep / "rules" / profile

    for source_path in sources:
        target = (
            rule_directory
            / Path(source_path).name
        )

        if not target.is_file():
            raise RuntimeError(
                "Download and commit the selected Semgrep rules."
            )

    # Override default exclusions of test paths in the snapshot.
    (directory / ".semgrepignore").write_text(
        "",
        encoding="utf-8",
    )

    version = policy["tools"]["semgrep"]
    print(
        f"Semgrep {version}: {profile}",
        flush=True,
    )

    command = [
        "uv",
        "tool",
        "run",
        "--python",
        "3.12",
        "--from",
        f"semgrep=={version}",
        "semgrep",
        "scan",
        "--oss-only",
        "--metrics=off",
        "--disable-version-check",
        "--disable-nosem",
        "--no-git-ignore",
        "--no-rewrite-rule-ids",
        "--strict",
        "--json",
        "--config",
        str(rule_directory),
        ".",
    ]
    report = json.loads(
        run(command, cwd=directory)
    )

    if report.get("errors"):
        kinds = [
            str(item.get("type", "unknown"))
            for item in report["errors"]
        ]
        raise RuntimeError(
            f"Semgrep reported scan errors: {kinds}"
        )

    scanned = {
        relative_path(path, directory)
        for path in report.get(
            "paths", {}
        ).get("scanned", [])
    }
    expected = {
        name
        for name in names
        if (directory / name).read_bytes().strip()
    }
    missing = expected - scanned

    if missing:
        raise RuntimeError(
            f"Python files were not scanned: {sorted(missing)}"
        )

    return [
        finding(
            profile,
            item["check_id"],
            relative_path(
                item["path"],
                directory,
            ),
            item["start"]["line"],
            item["extra"]["severity"],
        )
        for item in report.get("results", [])
    ]


def main() -> int:
    """Select indexed inputs, execute one profile, and apply its policy."""
    parser = argparse.ArgumentParser(
        description=__doc__
    )
    parser.add_argument(
        "profile",
        choices=[
            "secrets",
            "dependencies",
            "blocking",
            "audit",
            "trivy-version",
            "precommit-version",
        ],
    )
    parser.add_argument(
        "--all",
        action="store_true",
    )
    parser.add_argument(
        "files",
        nargs="*",
    )
    args = parser.parse_args()

    policy = tomllib.loads(
        (SECURITY / "tools.toml").read_text(
            encoding="utf-8"
        )
    )

    if args.profile.endswith("-version"):
        key = (
            "trivy"
            if args.profile == "trivy-version"
            else "pre_commit"
        )
        print(policy["tools"][key])
        return 0

    exceptions = load_exceptions()
    entries = indexed_files()

    if args.all:
        names = sorted(entries)
    else:
        if not args.files:
            raise ValueError(
                "Supply filenames or use --all."
            )

        names = sorted(
            set(args.files) & entries.keys()
        )

    if args.profile == "dependencies":
        required = {
            "pyproject.toml",
            "uv.lock",
        }

        if not required <= entries.keys():
            raise RuntimeError(
                "Indexed pyproject.toml and uv.lock are required."
            )

        names = sorted(required)

    if args.profile in {"blocking", "audit"}:
        policy_changed = any(
            name.startswith(".github/security/")
            for name in names
        )
        candidates = (
            entries
            if policy_changed
            else names
        )
        names = sorted(
            name
            for name in candidates
            if name.endswith(".py")
        )

    if not names:
        print(
            "No regular indexed files apply to this check."
        )
        return 0

    print(
        f"{args.profile}: {len(names)} indexed files.",
        flush=True,
    )

    with TemporaryDirectory(
        prefix="sr-security-"
    ) as temporary:
        directory = Path(temporary)
        write_snapshot(
            directory,
            names,
            entries,
        )

        if args.profile in {
            "secrets",
            "dependencies",
        }:
            findings = scan_trivy(
                args.profile,
                directory,
                policy,
            )
        else:
            findings = scan_semgrep(
                args.profile,
                directory,
                names,
                policy,
            )

    blocked = False

    for item in findings:
        exempt = any(
            all(
                entry[field] == item[field]
                for field in MATCH_FIELDS
            )
            for entry in exceptions
        )

        print(
            ("EXEMPT " if exempt else "FINDING ")
            + json.dumps(
                item,
                ensure_ascii=True,
            )
        )

        if exempt or args.profile == "audit":
            continue

        if args.profile != "dependencies":
            blocked = True
        elif (
            item["severity"]
            in policy["dependencies"][
                "blocking_severities"
            ]
        ):
            blocked = True

    print(
        f"{len(findings)} findings; blocked={blocked}."
    )
    return 1 if blocked else 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (
        OSError,
        ValueError,
        KeyError,
        TypeError,
        RuntimeError,
        subprocess.TimeoutExpired,
    ) as error:
        print(
            f"Security check could not complete: {error}",
            file=sys.stderr,
        )
        raise SystemExit(2)