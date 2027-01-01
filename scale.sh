#!/bin/zsh
set -eu
source local.sh
/usr/bin/python3 blood_loop.py
/usr/bin/python3 replay.py
