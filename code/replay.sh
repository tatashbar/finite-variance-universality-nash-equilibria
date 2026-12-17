#!/usr/bin/env bash
# Rebuild the added certificates in a scratch directory.
set -euo pipefail
out=${1:-$(mktemp -d)}
mkdir -p "$out"
out=$(cd "$out" && pwd)
cd "$(dirname "$0")"
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-6}
export MPFR_LIBS=${MPFR_LIBS:--l:libmpfr.so.6}
printf "Replaying the new checks in %s\n" "$out"
for f in gl.hpp field.hpp; do
    want=$(awk -v n="code/$f" '$2==n {print $1}' ../gaussian/gaussian_v11.sha256)
    [ "$(sha256sum "$f" | cut -d' ' -f1)" = "$want" ] || { printf '%s differs from the Gaussian v1.1 file\n' "$f"; exit 1; }
done
python3 -I -B check_tail_constants.py | tee "$out/tails.txt"
cmp "$out/tails.txt" ../checks/check_tail_constants.txt
"${CXX:-g++}" -std=c++17 -O3 -fopenmp -ffp-contract=off -fno-fast-math -DVERIFY local_shared.cpp $MPFR_LIBS -o "$out/local_shared"
"$out/local_shared" | tee "$out/local_shared.txt"
cmp "$out/local_shared.txt" ../checks/local_shared.txt
bash replay_cover.sh "$out"
for mode in global inner; do
    grep '^vertices ' "$out/$mode.log" > "$out/$mode.counts"
    grep '^vertices ' "../checks/$mode.log" | cmp - "$out/$mode.counts"
done
printf 'All added numerical certificates agree with the recorded summaries.\n'
