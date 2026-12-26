from itertools import combinations
from math import comb as C
import random

ALL = []
for s in combinations(range(23), 5):
    m = 0
    for v in s: m |= 1 << v
    ALL.append(m)

def H_family(S, b, X):
    # S: 3-set (frozenset), b in S, X: 5-set disjoint from S
    Sm = 0
    for v in S: Sm |= 1 << v
    bm = 1 << b
    Xm = 0
    for v in X: Xm |= 1 << v
    out = set()
    for m in ALL:
        if m == Xm:
            out.add(m); continue
        inter = m & Sm
        if inter == 0: continue
        if inter != bm or (m & Xm) != 0:
            out.add(m)
    return out

S0 = frozenset({0,1,2}); B0 = 2; E0 = frozenset({3,4,5,6,7})
H0 = H_family(S0, B0, E0)
assert len(H0) == 16781, len(H0)

def t_of(S, b, X):
    Hp = H_family(S, b, X)
    return len(Hp - H0), len(H0 - Hp)

# sanity: swap and same-center formula
print("swap (S,1,E):", t_of(S0, 1, E0))
for r in range(1, 6):
    X = frozenset(list(E0)[:5-r] + list(range(8, 8+r)))
    print("same-center r=%d X=%s:" % (r, sorted(X)), t_of(S0, B0, X))

# swap + X' perturbation: (S, b'=1, X') with |X' cap E| = j
print("--- swap b'=1 with X' perturbation ---")
for j in range(0, 5):
    X = frozenset(list(E0)[:j] + list(range(8, 8+5-j)))
    print("b'=1, |X' cap E|=%d X=%s:" % (j, sorted(X)), t_of(S0, 1, X))

# cover change, X'=E
print("--- cover change, X'=E ---")
for Sp, bp in [(frozenset({0,1,3}), 3), (frozenset({0,1,3}), 0), (frozenset({0,1,8}), 8),
               (frozenset({0,3,4}), 0), (frozenset({3,4,5}), 3), (frozenset({8,9,10}), 8),
               (frozenset({0,2,3}), 2), (frozenset({1,2,3}), 1)]:
    print("S'=%s b'=%d:" % (sorted(Sp), bp), t_of(Sp, bp, E0))
