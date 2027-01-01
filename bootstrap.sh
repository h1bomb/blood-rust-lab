#!/bin/zsh
set -eu
[[ "$(uname -sm)" == 'Darwin arm64' ]]
[[ ! -e src ]]
zsh fetch.sh
mkdir -p src/{blood,blood-tree,grace,ichor}
tar -xzf dl/blood.tgz -C src/blood
tar -xzf dl/blood-src.tgz --strip-components=1 -C src/blood-tree
for lang in grace ichor; do
  tar -xzf "dl/$lang-src.tgz" --strip-components=1 -C "src/$lang"
done
source local.sh
blood --version
(
cd src/ichor
mkdir -p build
gzip -dc bootstrap/ichor_stage0.ll.gz > build/stage0.ll
clang -O3 -Wno-override-module build/stage0.ll -o build/ichor_stage0 -lm
./build/ichor_stage0 build --no-lto bootstrap/bootstrap.ichor -o build/bootstrap
./build/bootstrap --verify
cmp build/stage1.ll build/stage2.ll
)
(
cd src/grace
# Stop after the upstream fixed-point section. Skip network and GUI suites.
head -n 125 bootstrap/build.sh > bootstrap/fixedpoint.sh
echo fi >> bootstrap/fixedpoint.sh
sh bootstrap/fixedpoint.sh --verify
cmp build/stage1.ll build/stage2.ll
)
