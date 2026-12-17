"""Exact finite examples for column completion. Run with python3 -I -B columns.py.

Both matrices are operators (A, B transpose), with own actions on rows.
This tests the deterministic argument only, not the distributional estimates.
"""
from fractions import Fraction as Q
from itertools import combinations

N = 3
ALL = tuple(range(N))


def require(ok):
    if not ok:
        raise ArithmeticError("column check failed")


def solve(rows, rhs):
    """Gauss-Jordan elimination over rationals, failing on a singular system."""
    aug = [list(map(Q, row)) + [Q(b)] for row, b in zip(rows, rhs)]
    for j in range(len(rows)):
        i = next((i for i in range(j, len(rows)) if aug[i][j]), None)
        require(i is not None)
        aug[i], aug[j] = aug[j], aug[i]
        aug[j] = [x / aug[j][j] for x in aug[j]]
        for i in range(len(rows)):
            if i != j:
                aug[i] = [x - aug[i][j] * y for x, y in zip(aug[i], aug[j])]
    return tuple(row[-1] for row in aug)


def ties(M, I, J):
    return [[M[i][j] - M[I[0]][j] for j in J] for i in I[1:]]


def certify(M):
    # No mixture on k actions can make k+1 rows tie.
    for k in range(1, N):
        for I in combinations(ALL, k + 1):
            for J in combinations(ALL, k):
                solve(ties(M, I, J), [0] * k)


def mixture(M, I, J):
    k = len(J)
    x = solve(ties(M, I, J) + [[1] * k], [0] * (k - 1) + [1])
    return tuple(dict(zip(J, x)).get(j, Q(0)) for j in ALL)


def scores(M, x):
    return tuple(sum(a * b for a, b in zip(row, x)) for row in M)


def equilibria(A, C, rows=ALL, cols=ALL):
    # certify() forces equal support sizes. Only the explicit subgame
    # control omits unused actions from the best-response checks.
    out = {}
    for k in range(1, min(len(rows), len(cols)) + 1):
        for I in combinations(rows, k):
            for J in combinations(cols, k):
                y, x = mixture(A, I, J), mixture(C, J, I)
                if min(y[j] for j in J) <= 0 or min(x[i] for i in I) <= 0:
                    continue
                a, c = scores(A, y), scores(C, x)
                if (all(a[i] <= a[I[0]] for i in rows) and
                        all(c[j] <= c[J[0]] for j in cols)):
                    out[I, J] = x, y
    return out


def retained(M):
    return tuple(j for j in ALL if all(row[j] ** 2 <= N for row in M))


def restricted(eq, R, S):
    return {(I, J): xy for (I, J), xy in eq.items()
            if set(I) <= set(R) and set(J) <= set(S)}


def affine(x):
    return (x - Q(2, 7)) / Q(5, 4)


def complete(M, keep, fill):
    return tuple(tuple(affine(x) if j in keep else Q(fill[i], 11)
                       for j, x in enumerate(row)) for i, row in enumerate(M))


def check(A, C, case):
    certify(A)
    certify(C)
    R, S = retained(C), retained(A)
    require(len(R) == len(S) == 2)
    original = equilibria(A, C)
    exact = restricted(original, R, S)
    sub = equilibria(A, C, R, S)
    require(len(exact) == 2 and len(sub) == 3)
    require(sorted(len(I) for I, J in exact) == [1, 2])
    require(exact.items() <= sub.items())
    (I, J), = sub.keys() - exact.keys()
    x, y = sub[I, J]
    a, c = scores(A, y), scores(C, x)
    gain = max(max(a) - a[I[0]], max(c) - c[J[0]])
    require(gain > 0)
    print(f"case {case} allowed indices (zero based) {R} x {S}")
    print(f"original {len(original)}, restricted {len(exact)}, subgame {len(sub)}")
    print(f"rejected subgame support {I} x {J}, profitable deviation gain {gain}")
    for f, g in [((17, -14, 5), (-12, 16, 8)), ((2, 4, 15), (0, 8, 11))]:
        D, E = complete(A, S, f), complete(C, R, g)
        certify(D)
        certify(E)
        result = equilibria(D, E)
        require(restricted(result, R, S) == exact)
        for x, y in sub.values():
            require(scores(D, y) == tuple(map(affine, scores(A, y))))
            require(scores(E, x) == tuple(map(affine, scores(C, x))))
        print(f"completed {len(result)}, restricted {len(exact)}, all score identities exact")


def matrix(rows):
    return tuple(tuple(Q(v, 10) for v in row) for row in rows)


def permute(M, I, J):
    return tuple(tuple(M[i][j] for j in J) for i in I)


if __name__ == "__main__":
    A = matrix(((14, -3, 80), (0, 12, -90), (16, -15, 50)))
    C = matrix(((16, -2, -42), (-4, 13, 96), (-14, 4, 67)))
    check(A, C, 1)
    P, Qidx = (2, 0, 1), (1, 2, 0)
    check(permute(C, P, Qidx), permute(A, Qidx, P), 2)
    print("PASS 2 rational games, 4 completions, pure and mixed strategies, all deviations")
