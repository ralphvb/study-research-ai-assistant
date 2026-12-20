"""Download selected Semgrep rules and preserve their upstream license."""

from pathlib import Path
import re
import tomllib
from urllib.request import urlopen


SEMGREP = Path(__file__).resolve().parent
SECURITY = SEMGREP.parent


def main() -> None:
    """Download all sources before checking and writing local files."""
    policy = tomllib.loads(
        (SECURITY / "tools.toml").read_text(encoding="utf-8")
    )
    manifest = tomllib.loads(
        (SEMGREP / "rules.toml").read_text(encoding="utf-8")
    )

    revision = policy["sources"]["semgrep_rules"]
    profiles = manifest["profiles"]

    if not isinstance(revision, str) or not re.fullmatch(
        r"[0-9a-f]{40}", revision
    ):
        raise ValueError("Semgrep rules require a full commit SHA.")

    if set(profiles) != {"blocking", "audit"}:
        raise ValueError(
            "The rule manifest must define blocking and audit profiles."
        )

    base_url = (
        "https://raw.githubusercontent.com/"
        f"semgrep/semgrep-rules/{revision}"
    )

    downloads: dict[Path, bytes] = {}

    for profile, sources in profiles.items():
        if not isinstance(sources, list) or not sources:
            raise ValueError(
                "A Semgrep profile must select rule sources."
            )

        for source_path in sources:
            with urlopen(
                f"{base_url}/{source_path}",
                timeout=60,
            ) as response:
                content = response.read()

            if source_path.endswith("/pickle.yaml"):
                marker = b"\n- id: avoid-cPickle"

                if marker not in content:
                    raise RuntimeError(
                        "Unexpected pickle rule structure."
                    )

                content = (
                    content.split(marker, 1)[0].rstrip() + b"\n"
                )

            target = (
                SEMGREP
                / "rules"
                / profile
                / Path(source_path).name
            )
            downloads[target] = content

    with urlopen(
        f"{base_url}/LICENSE",
        timeout=60,
    ) as response:
        downloads[SEMGREP / "rules" / "LICENSE.txt"] = response.read()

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