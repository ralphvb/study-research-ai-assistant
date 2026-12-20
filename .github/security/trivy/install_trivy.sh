#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "${BASH_SOURCE[0]}")/../../.."

if [[ "$(uname -s):$(uname -m)" != "Linux:x86_64" ]]; then
  echo "This installer supports Linux/WSL x86-64." >&2
  exit 1
fi

trivy_version="$(
  uv run --no-project --python 3.12 \
    python .github/security/security.py trivy-version
)"
trivy_asset="trivy_${trivy_version}_Linux-64bit.tar.gz"
trivy_release_url="https://github.com/aquasecurity/trivy/releases/download/v${trivy_version}"
trivy_temporary="$(mktemp -d)"

trap 'rm -rf -- "$trivy_temporary"' EXIT

curl --fail --location --retry 3 \
  "${trivy_release_url}/${trivy_asset}" \
  --output "${trivy_temporary}/${trivy_asset}"

curl --fail --location --retry 3 \
  "${trivy_release_url}/trivy_${trivy_version}_checksums.txt" \
  --output "${trivy_temporary}/checksums.txt"

(
  cd "$trivy_temporary"
  sha256sum --check --ignore-missing checksums.txt
)

tar --extract --gzip \
  --file "${trivy_temporary}/${trivy_asset}" \
  --directory "$trivy_temporary" \
  trivy

mkdir -p "$HOME/.local/bin"

install -m 0755 \
  "${trivy_temporary}/trivy" \
  "$HOME/.local/bin/trivy"

"$HOME/.local/bin/trivy" --version