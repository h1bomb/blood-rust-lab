set -eu
source local.sh
cd blood-subset
../blood-s1 --version
../blood-s1 test -k 'drive cli: --help names' compiler/drive/cli_tests.blood
