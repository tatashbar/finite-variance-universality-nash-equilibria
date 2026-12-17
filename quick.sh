#!/usr/bin/env bash
# Verify the stored files and rerun the finite checks without compiling programs.
# Optional argument: a checkout of version 1.1 of the Gaussian repository
# (https://github.com/tatashbar/typical-number-nash-equilibria-gaussian-games, tag v1.1);
# then its code and results are also checked against the recorded SHA-256 values.
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c MANIFEST.sha256
printf 'PASS  SHA-256 manifest\n'
copy_of() { # local file, name of the file in the Gaussian v1.1 repository
    local want got
    want=$(awk -v n="$2" '$2==n {print $1}' gaussian/gaussian_v11.sha256)
    got=$(sha256sum "$1" | cut -d' ' -f1)
    if [ -z "$want" ] || [ "$want" != "$got" ]; then
        printf 'FAIL  %s is not %s of the Gaussian v1.1 repository\n' "$1" "$2"; exit 1
    fi
}
copy_of code/gl.hpp code/gl.hpp
copy_of code/field.hpp code/field.hpp
copy_of gaussian/rs_root.txt results/rs_root.txt
printf 'PASS  gl.hpp, field.hpp and rs_root.txt are the files of the Gaussian v1.1 repository\n'
if (( $# == 1 )); then
    (cd "$1" && sha256sum --quiet -c "$OLDPWD/gaussian/gaussian_v11.sha256")
    printf 'PASS  the given Gaussian checkout matches the 21 recorded SHA-256 values\n'
fi
# Byte comparisons ignore CR line ends, which Windows Python writes.
same() { cmp -s <(tr -d '\r' < "$1") <(tr -d '\r' < "$2"); }
for check in check_summaries check_tail_constants two_actions row_checks columns tail_checks
do
    out=$(mktemp)
    python3 -I -B "code/$check.py" > "$out"
    if same "$out" "checks/$check.txt"; then
        printf 'PASS  %s\n' "$check"
    elif [ "$check" = two_actions ] && cmp -s <(tr -d '\r' < "$out" | cut -c1-56) <(tr -d '\r' < checks/two_actions.txt | cut -c1-56); then
        printf 'PASS  two_actions (first five columns; the last column, a floating-point difference of order 1e-14, depends on the C library)\n'
    else
        rm -f "$out"; printf 'FAIL  %s\n' "$check"; exit 1
    fi
    rm -f "$out"
done
