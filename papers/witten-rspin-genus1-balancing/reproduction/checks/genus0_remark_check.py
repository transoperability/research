#!/usr/bin/env python3
"""Independent genus-zero check of the c = 2 equality remark.
Descendant numbers from the PPZ primary formula plus genus-zero TRR
psi_1 = sum of boundary divisors D(1 X1 | 2 3 X2), metric eta^{ef} = delta_{e+f, r-2}."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from functools import lru_cache
from itertools import combinations
from fractions import Fraction as F
from independent_check import primary

def corr(r, ins):  # ins: list of (d, a)
    return _corr(r, tuple(sorted(ins, reverse=True)))

@lru_cache(maxsize=None)
def _corr(r, ins):
    n = len(ins)
    if n < 3: return F(0)
    if sum(d for d, _ in ins) * r + sum(a for _, a in ins) - (r - 2) != r * (n - 3): return F(0)
    if all(d == 0 for d, _ in ins): return primary(r, [a for _, a in ins])
    (k1, a1) = ins[0]; rest = list(ins[1:]); m2, m3 = rest[0], rest[1]; X = rest[2:]
    tot = F(0); idx = range(len(X))
    for s in range(1, len(X) + 1):
        for X1 in combinations(idx, s):
            L = [(k1 - 1, a1)] + [X[i] for i in X1]
            R = [m2, m3] + [X[i] for i in idx if i not in X1]
            for e in range(r - 1):
                f = r - 2 - e
                left = corr(r, L + [(0, e)])
                if left: tot += left * corr(r, R + [(0, f)])
    return tot

# sanity: string equation and r=3 example of the paper (Section 1)
print("r=3 <t01 t10 t01^3> =", corr(3, [(0, 1), (1, 0), (0, 1), (0, 1), (0, 1)]),
      " <t11 t00 t01^3> =", corr(3, [(1, 1), (0, 0), (0, 1), (0, 1), (0, 1)]), "(paper: 2/3, 1/3)")
for r in range(6, 12):
    P = [(0, 2)] * 3 + [(0, r - 4), (0, r - 2)]
    A = [corr(r, [(k, r - 2), (2 - k, 0)] + P) for k in range(3)]
    print(f"m=2 r={r}: A_k*r^2 =", [x * r * r for x in A], " claim (12,12,3)")
for r in range(10, 13):
    P = [(0, 2)] * 5 + [(0, r - 8), (0, r - 2)]
    A = [corr(r, [(k, r - 2), (4 - k, 0)] + P) for k in range(5)]
    print(f"m=4 r={r}: A_k*r^2 =", [x * r * r for x in A], " claim A_1=A_2=60")
