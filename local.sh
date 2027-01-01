# Source from kit root, in zsh with Xcode, rustup and rg installed.
export W="$PWD"
export RG="${RG:-$(command -v rg)}"
export RUSTC="$(rustup which rustc)" CARGO="$(rustup which cargo)"
export CARGO_HOME="${CARGO_HOME:-$HOME/.cargo}"
export RUSTUP_HOME="${RUSTUP_HOME:-$HOME/.rustup}"
export HOME="$W/home" TMPDIR="$W/tmp/" BLOOD_CACHE_DIR="$W/cache" CLANG_MODULE_CACHE_PATH="$W/tmp/clang"
export PATH="$W/src/blood:$W/src/ichor/build:$W/src/grace/build:/usr/bin:/bin:/usr/sbin:/sbin:/opt/homebrew/bin"
mkdir -p home tmp cache lab/bin
