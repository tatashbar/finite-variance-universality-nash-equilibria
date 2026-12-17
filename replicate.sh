#!/usr/bin/env bash
# Recompute all numerical results of this paper on a copy without modifying any distributed file.
# Usage: bash replicate.sh [new output directory] [checkout of the Gaussian v1.1 repository]
# With the second argument the programs of the Gaussian paper are also rebuilt and compared.
set -euo pipefail
cd "$(dirname "$0")"
if (( $# > 2 )); then
    printf 'Usage: bash replicate.sh [new output directory] [Gaussian v1.1 checkout]\n' >&2
    exit 2
fi
if (( $# == 0 )); then
    out=$(mktemp -d)
else
    mkdir -- "$1"
    out=$(cd "$1" && pwd)
fi
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-6}
export MPFR_LIBS=${MPFR_LIBS:--l:libmpfr.so.6}
printf 'Replication directory %s\n' "$out"
if (( $# == 2 )); then
    gauss=$(cd "$2" && pwd)
    bash quick.sh "$gauss"
    SAVE_REPLAY="$out/gaussian" bash gaussian/replay_gaussian.sh "$gauss" | tee "$out/gaussian_replay.log"
else
    bash quick.sh
fi
bash code/replay.sh "$out/universality" | tee "$out/universality_replay.log"
printf 'All numerical checks completed. The replay logs and outputs are in %s\n' "$out"
