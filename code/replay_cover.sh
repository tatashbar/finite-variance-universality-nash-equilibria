#!/usr/bin/env bash
# Run from any directory. Usage: ./replay_cover.sh [path-for-new-outputs]
set -euo pipefail
out=${1:-cover-rerun}
mkdir -p "$out"
out=$(cd "$out" && pwd)
cd "$(dirname "$0")"
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-6}
for mode in global inner; do
    extra=()
    if [ "$mode" = inner ]; then extra=(-DINNER); fi
    "${CXX:-g++}" -std=c++17 -O3 -fopenmp -ffp-contract=off -fno-fast-math -DVERIFY "${extra[@]}" cover.cpp ${MPFR_LIBS:--l:libmpfr.so.6} -o "$out/$mode"
    "$out/$mode" | tee "$out/$mode.log"
    grep -q '^PASS' "$out/$mode.log"
done
