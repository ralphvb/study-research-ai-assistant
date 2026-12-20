"""Download the selected Semgrep rules and preserve their license."""

from pathlib import Path
import tomllib
from urllib.request import urlopen


SECURITY = Path(__file__).resolve().parent

RULE_FILES = {
    "blocking": [
        "python/lang/security/audit/eval-detected.yaml",
        "python/lang/security/audit/exec-detected.yaml",
        "python/lang/security/audit/subprocess-shell-true.yaml",
        "python/lang/security/deserialization/avoid-pyyaml-load.yaml",
    ],
    "audit": [
        "python/lang/security/audit/formatted-sql-query.yaml",
        "python/lang/security/audit/dangerous-system-call-audit.yaml",
        "python/lang/security/deserialization/pickle.yaml",
    ],
}


def main() -> None:
    """Download all sources before checking and writing local files."""
    policy = tomllib.loads(
        (SECURITY / "tools.toml").read_text(encoding="utf-8")
    )
    revision = policy["sources"]["semgrep_rules"]
    base_url = (
        "https://raw.githubusercontent.com/"
        f"semgrep/semgrep-rules/{revision}"
    )

    downloads = {}

    for group, paths in RULE_FILES.items():
        for source_path in paths:
            with urlopen(f"{base_url}/{source_path}", timeout=60) as response:
                content = response.read()

            if source_path.endswith("/pickle.yaml"):
                marker = b"\n- id: avoid-cPickle"
                if marker not in content:
                    raise RuntimeError("Unexpected pickle rule structure.")
                content = content.split(marker, 1)[0].rstrip() + b"\n"

            target = SECURITY / "semgrep" / group / Path(source_path).name
            downloads[target] = content

    with urlopen(f"{base_url}/LICENSE", timeout=60) as response:
        downloads[SECURITY / "semgrep/LICENSE.txt"] = response.read()

    for target, content in downloads.items():
        if target.exists() and target.read_bytes() != content:
            raise RuntimeError(
                f"Refusing to replace different content: {target}"
            )

    for target, content in downloads.items():
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(content)
        print(target.relative_to(SECURITY))

    print(f"Semgrep rule source: {revision}")


if __name__ == "__main__":
    main()