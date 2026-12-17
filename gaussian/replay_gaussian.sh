#!/usr/bin/env bash
# Rebuild and rerun the programs of the Gaussian paper (version 1.1) on GNU/Linux and compare
# every output byte for byte with its saved results. These programs are not part of this
# repository; the argument is a checkout of
# https://github.com/tatashbar/typical-number-nash-equilibria-gaussian-games at tag v1.1.
# Usage: bash gaussian/replay_gaussian.sh <Gaussian checkout>
set -euo pipefail
if (( $# != 1 )); then
    printf 'Usage: bash gaussian/replay_gaussian.sh <checkout of the Gaussian v1.1 repository>\n' >&2
    exit 2
fi
here=$(cd "$(dirname "$0")" && pwd)
src=$(cd "$1" && pwd)
(cd "$src" && sha256sum -c "$here/gaussian_v11.sha256")
scratch=$(mktemp -d)
trap 'rm -rf -- "$scratch"' EXIT
cp -R "$src/code" "$src/results" "$src/run_all.sh" "$scratch/"
cd "$scratch"
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-6}
export PYTHON=${PYTHON:-python3}
export CXX=${CXX:-g++}
if [[ -z ${MPFR_LIBS:-} ]] && [[ "$("$CXX" -print-file-name=libmpfr.so)" == libmpfr.so ]]; then
    export MPFR_LIBS=-l:libmpfr.so.6
else
    export MPFR_LIBS=${MPFR_LIBS:--lmpfr}
fi
uname -sm
"$PYTHON" --version
"$CXX" -dumpfullversion
printf 'OMP_NUM_THREADS=%s MPFR_LIBS=%s\n' "$OMP_NUM_THREADS" "$MPFR_LIBS"
"$CXX" -O3 -std=c++17 -fno-fast-math -ffp-contract=off -fopenmp -DVERIFY "$here/fp_check.cpp" $MPFR_LIBS -o fp_check
./fp_check
rc=0
bash run_all.sh || rc=$?
for file in results/*.txt results/curve.tex; do
    filename=${file##*/}
    rerun=results_rerun/$filename
    if [[ $filename == curve.tex ]]; then rerun=results_rerun/build/curve.tex; fi
    if cmp -s "$file" "$rerun"; then echo "$filename byte match"
    elif [[ -f "$rerun" ]]; then
        diff -u "$file" "$rerun" || true
        rc=1
    else echo "$filename missing"; rc=1; fi
done
if [[ -n ${SAVE_REPLAY:-} ]]; then
    mkdir -p "$SAVE_REPLAY"
    cp results_rerun/*.txt results_rerun/build/curve.tex "$SAVE_REPLAY/"
fi
echo "Replay exit=$rc"
exit "$rc"
