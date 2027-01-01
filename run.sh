#!/bin/zsh
set -eu
source local.sh
"$RUSTC" -vV
"$RG" --version
blood --version
grace --version
ichor --version
cd lab
/usr/bin/python3 make.py
/usr/bin/python3 scan.py build
/usr/bin/python3 edit.py
/usr/bin/python3 verdict.py
/usr/bin/python3 runtime.py
/usr/bin/python3 scan.py run
/usr/bin/python3 moves.py
/usr/bin/python3 condition.py
cd ../src/blood-tree
blood build --release bgrep.main -o ../../lab/bin/bgrep
cd ../../lab
/usr/bin/python3 grepbench.py
/usr/bin/python3 tree.py
