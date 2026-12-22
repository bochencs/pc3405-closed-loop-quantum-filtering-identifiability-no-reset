#!/bin/sh
set -eu
python3 -B check_orbits.py | tee check_orbits.log
python3 -B check_waveform.py | tee check_waveform.log
shasum -a 256 -c SHA256SUMS.txt
