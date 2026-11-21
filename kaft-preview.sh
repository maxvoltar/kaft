#!/bin/bash
# Opens the Kaft preview at the Kobo Clara's screen size (1072 x 1448, 300 DPI).
# Run from Terminal:  cd ~/Code/kaft && ./kaft-preview.sh
set -e
cd "$(dirname "$0")"
. ./kaft-env.sh
./kodev run --no-build -s kobo-clara "$@"
