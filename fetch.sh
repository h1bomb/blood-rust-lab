#!/bin/zsh
# Downloads only. Run at the kit root on macOS ARM64.
set -eu
mkdir -p dl
fetch_tar() {
  local where="$1" digest="$2" url="$3" f="dl/$1.tgz"
  if [[ ! -f "$f" ]]; then
    curl -fsSL --retry 2 "$url" -o "$f.partial"
    mv "$f.partial" "$f"
  fi
  printf '%s  %s\n' "$digest" "$f" | shasum -a 256 -c -
}
fetch_tar blood d057a989731a975d68da322a5cee546b72dff5a0553ae9a7df0bf3cdbe2bf028 https://github.com/anomalyco/blood/releases/download/v0.0.26/blood-0.0.26-macos-arm64.tar.gz
fetch_tar blood-src fad3dbb2a9621de5049d0230510218ac93291f51894e35d8feb0c167c83a7afe https://codeload.github.com/anomalyco/blood/tar.gz/c62c3ca2f03f6e3f3863a8bc4bb906ecd0abfc32
fetch_tar grace-src 8db4c5d8ceab9594a4cef945d5bc8ee09864a26d80e75ef6b9378a0b4b927eb3 https://codeload.github.com/egoist/grace/tar.gz/refs/tags/v0.2.17
fetch_tar ichor-src 760c15fad7df1d842cba422d2b57edd5bbe0cb5414b58cd573666f7bb2000d6c https://codeload.github.com/yetone/ichor/tar.gz/2e211e14683db4ddba74dda275321135391c75d4
