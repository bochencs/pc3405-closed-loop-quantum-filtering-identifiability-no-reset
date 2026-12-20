#!/usr/bin/env bash
set -euo pipefail
shasum -a 256 -c SHA256SUMS.txt
python3 -B check_orbits.py > check_orbits.replay.log
diff -u check_orbits.log check_orbits.replay.log
rm -f check_orbits.replay.log
echo "REPLAY PASS: PC-3405 exact rational orbit checks matched byte-for-byte."
