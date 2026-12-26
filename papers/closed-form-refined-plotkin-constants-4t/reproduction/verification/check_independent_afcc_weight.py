#!/usr/bin/env python3
"""Independent exact check: asymmetric function-correcting codes for the Hamming weight.

Setting (Hareesh K. and B. Sundar Rajan, arXiv:2612.37558v1): t = t1 + t0, T = t + 1.
For the chain of messages of weights 0..M-1 the refined Plotkin quantity is
    S(M, t) = min over integer w of  sum_{i<j} c_ij(w_i - w_j),
    c_ij(d) = max(|d|, min(2T - d, 2*max(T-(j-i), 0) + d))      (paper, p.23)
and Theorem 5 gives  r >= ceil(4S/M^2) (M even), ceil(4S/(M^2-1)) (M odd).

Checked here, by direct enumeration and exact integer arithmetic:
 1. S(M,t) by branch-and-bound over integer weight vectors (two windows) against
    S = (3M^2 - 4M + (M mod 2))/4 * T - M(M^2-1)/6   for 2 <= M <= t+2;
 2. the refined-bound column of Table V (p.24) for k = 2, 4, 5 and t = 1..4;
 3. the large-M ceiling of the refined bound: max_M of the bound versus 3T - 2*sqrt(8T/3);
 4. the weight-bucketed lower bound never exceeds the exact values of Table II (p.11);
 5. Construction 3 (p.20) with truncated Sylvester-Hadamard parity vectors: condition (14)
    for t = 1, 2, 4, 8, 16, and an end-to-end asymmetric-distance test of the code for all
    messages of length k <= 8 (t = 1, 2).
Standard library only. Exit 0 iff all pass. --mutate k breaks one ingredient.
"""

import sys
from math import isqrt

MUT = 0


def cpair(T, d, delta):
    return max(abs(delta), min(2 * T - delta, 2 * max(T - d, 0) + delta))


def S_brute(M, t, lo, hi):
    T = t + 1
    best = [None]
    w = [0] * M

    def rec(i, partial):
        if best[0] is not None and partial >= best[0]:
            return
        if i == M:
            best[0] = partial
            return
        for x in range(lo, hi + 1):
            w[i] = x
            add = 0
            for a in range(i):
                add += cpair(T, i - a, w[a] - x)
            rec(i + 1, partial + add)

    # translation invariance: c depends only on differences, fix w_0 = 0
    rec(1, 0)
    return best[0]


def S_formula(M, t):
    T = t + 1
    num = (3 * M * M - 4 * M + (M % 2))
    if num % 4 != 0:
        raise ValueError(f"Expected num divisible by 4, got {num}")
    c = num // 4
    if MUT == 1:
        c += 1 if M == 5 else 0
    return c * T - M * (M * M - 1) // 6


def ceil_div(a, b):
    return -((-a) // b)


def refined(M, S):
    den = M * M if M % 2 == 0 else M * M - 1
    return ceil_div(4 * S, den)


def sylvester(n):
    H = [[1]]
    while len(H) < n:
        H = [r + r for r in H] + [r + [-x for x in r] for r in H]
    return H


def hadamard_parities(t):
    n = 4 * t
    H = sylvester(n)
    rows = []
    for r in H[1:t + 2]:
        rows.append(tuple(1 if x == -1 else 0 for x in r[1:]))
    if MUT == 2 and t == 4:
        r = list(rows[2]); r[0] ^= 1; rows[2] = tuple(r)
    return rows


def d10(x, y):
    return sum(1 for a, b in zip(x, y) if a == 1 and b == 0)


def d01(x, y):
    return sum(1 for a, b in zip(x, y) if a == 0 and b == 1)


def cond14(P, T):
    for i in range(T):
        for j in range(T):
            if i != j:
                dij = (j - i) % T
                if max(d10(P[i], P[j]), dij + d01(P[i], P[j])) < T:
                    return False
    return True


def end_to_end(P, T, k):
    msgs = []
    for u in range(1 << k):
        bits = tuple((u >> s) & 1 for s in range(k))
        wt = sum(bits)
        msgs.append((wt, bits + P[wt % T]))
    for x in range(len(msgs)):
        for y in range(x + 1, len(msgs)):
            wa, ca = msgs[x]
            wb, cb = msgs[y]
            if wa != wb and max(d10(ca, cb), d01(ca, cb)) < T:
                return False
    return True


def bucket_bound(t, M, B, m):
    # smallest r satisfying the weight-bucketed Plotkin inequality
    T = t + 1
    r = 0
    while True:
        lhs = 2 * m * (m - 1) * T
        rhs = 4 * (m * m // 4) * (M - 1) + m * (m - 1) * (r // B) + 2 * (m * m // 4) * r
        if lhs <= rhs:
            return r
        r += 1


def main():
    global MUT
    if len(sys.argv) == 1:
        pass
    elif len(sys.argv) == 3 and sys.argv[1] == "--mutate":
        try:
            MUT = int(sys.argv[2])
        except ValueError:
            print("Usage: check_independent_afcc_weight.py [--mutate 1|2|3|4]", file=sys.stderr)
            sys.exit(2)
        if MUT not in (1, 2, 3, 4):
            print("Usage: check_independent_afcc_weight.py [--mutate 1|2|3|4]", file=sys.stderr)
            sys.exit(2)
    else:
        print("Usage: check_independent_afcc_weight.py [--mutate 1|2|3|4]", file=sys.stderr)
        sys.exit(2)
    res = []

    # 1. closed form versus brute force
    cases = [(M, t) for t in range(1, 7) for M in range(2, min(5, t + 2) + 1)]
    cases += [(6, 4), (6, 5)]
    ok = True
    n = 0
    for M, t in cases:
        T = t + 1
        b1 = S_brute(M, t, -M - 1, T + 1)
        b2 = S_brute(M, t, -2 * T - M, 2 * T + M) if M <= 4 else b1
        n += 1
        if not (b1 == b2 == S_formula(M, t)):
            ok = False
            print("  mismatch M=%d t=%d brute=%s/%s formula=%d" % (M, t, b1, b2, S_formula(M, t)))
    res.append((ok, "closed form of S(M,t) equals exhaustive minimum on %d cases (2<=M<=t+2)" % n))
    beyond = [(M, t, S_brute(M, t, -M - 1, t + 2), S_formula(M, t)) for M, t in [(4, 1), (5, 2), (5, 1)]]
    print("  outside 2<=M<=t+2 (brute, formula):", [(M, t, b, f) for M, t, b, f in beyond])

    # 2. Table V refined column, paper p.24
    tableV = {2: [2, 4, 6, 8], 4: [2, 4, 6, 9], 5: [2, 4, 6, 9]}
    ok = True
    for k, col in tableV.items():
        for t in range(1, 5):
            v = max(refined(M, S_brute(M, t, -M - 1, t + 2)) for M in range(2, k + 2))
            if v != col[t - 1]:
                ok = False
                print("  Table V mismatch k=%d t=%d got %d paper %d" % (k, t, v, col[t - 1]))
    res.append((ok, "refined-bound column of Table V (k=2,4,5; t=1..4) reproduced"))
    v55 = max(refined(M, S_formula(M, 5)) for M in range(2, 7))
    print("  k=5, t=5 refined value (not tabulated in the paper): %d" % v55)

    # 3. large-M ceiling
    ok = True
    for t in (100, 1000, 5000, 20000):
        T = t + 1
        best = max(refined(M, S_formula(M, t)) for M in range(2, t + 3))
        # 3T - 2 sqrt(8T/3) computed with integers; allow O(1) slack
        two_root = isqrt(4 * 8 * T // 3)
        one_root = isqrt(8 * T // 3)
        near2 = abs(best - (3 * T - two_root)) <= 3
        near1 = abs(best - (3 * T - one_root)) <= 3
        if MUT == 3:
            near2, near1 = near1, near2
        print("  t=%d max refined=%d, 3T-2sqrt(8T/3)~%d, 3T-sqrt(8T/3)~%d" % (t, best, 3 * T - two_root, 3 * T - one_root))
        ok = ok and near2 and not near1 and best < 3 * T
    res.append((ok, "refined bound peaks at 3T - 2*sqrt(8T/3) + O(1) (not 3T - sqrt(8T/3)), always < 3T"))

    # 4. bucketed lower bound is below the exact values of Table II (k = 5, M <= 6)
    tableII = [2, 4, 7, 9]
    ok = True
    for t in range(1, 5):
        best = 0
        for M in range(2, 7):
            for B in range(1, M + 1):
                m = ceil_div(M, B)
                if m >= 2:
                    best = max(best, bucket_bound(t, M, B, m))
        if MUT == 4:
            best += 10
        if best > tableII[t - 1]:
            ok = False
        print("  t=%d best bucketed bound at k=5: %d (exact %d)" % (t, best, tableII[t - 1]))
    res.append((ok, "weight-bucketed bound consistent with exact values of Table II"))
    t, M, B, m = 5000, 365, 26, 15
    print("  t=5000, M=365, B=26, m=15: bucketed bound r >= %d" % bucket_bound(t, M, B, m))

    # 5. Hadamard construction
    ok = True
    for t in (1, 2, 4, 8, 16):
        P = hadamard_parities(t)
        wts = {sum(p) for p in P}
        if len(P[0]) != 4 * t - 1 or wts != {2 * t} or not cond14(P, t + 1):
            ok = False
    res.append((ok, "truncated Sylvester-Hadamard parities satisfy condition (14), r = 4t-1, t = 1,2,4,8,16"))
    ok = True
    for t, k in ((1, 8), (2, 8)):
        if not end_to_end(hadamard_parities(t), t + 1, k):
            ok = False
    res.append((ok, "end-to-end: every pair of messages with different weights has asymmetric distance >= t+1 (k=8, t=1,2)"))

    fails = [m for ok, m in res if not ok]
    for ok, m in res:
        print(("PASS " if ok else "FAIL ") + m)
    print("RESULT %d/%d PASS" % (len(res) - len(fails), len(res)))
    sys.exit(0 if not fails else 1)


if __name__ == "__main__":
    main()
