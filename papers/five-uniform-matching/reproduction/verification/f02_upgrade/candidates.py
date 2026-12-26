from math import comb as C
from itertools import combinations

# 0-based ground set [23] = {0..22}
# H_base: cover S={0,1,2}, distinguished point b=2, E={3,4,5,6,7}
# H = {E} u {A : A meets S, and (A cap S != {2} or A cap E != empty)}
# A(23) = {A : |A cap [7]| >= 2}, [7] = {0..6}
N = 23
ALL = list(combinations(range(N), 5))
S = {0,1,2}; B = 2; E = frozenset({3,4,5,6,7})
SEVEN = set(range(7))

def in_H(A):
    a = set(A)
    if a == set(E):
        return True
    inter = a & S
    if not inter:
        return False
    if inter != {B} or (a & set(E)):
        return True
    return False

H = set(A for A in ALL if in_H(A))
A23 = set(A for A in ALL if len(set(A) & SEVEN) >= 2)
print("|H_base| =", len(H), "(expect 16781)")
print("|A(23)| =", len(A23), "(expect 16541)")
print("A(23): t = |A\\H| =", len(A23 - H), " d = |H\\A| =", len(H - A23))

# swap family H_swap: cover {0,1,2} same set, distinguished point b'=1 (U'={0,2}, b'=1), X=E
def in_Hswap(A):
    a = set(A)
    if a == set(E):
        return True
    inter = a & S
    if not inter:
        return False
    if inter != {1} or (a & set(E)):
        return True
    return False
HS = set(A for A in ALL if in_Hswap(A))
print("swap: |H\\HS| =", len(H - HS), " |HS\\H| =", len(HS - H), "(expect 1365, 1365)")

# other-cover Hilton-Milner families: cover S' (3-set), distinguished point b', special edge E'
# E' disjoint from S', |E'|=5
def make_H(Sp, bp, Ep):
    Ep = frozenset(Ep)
    def f(A):
        a = set(A)
        if a == set(Ep):
            return True
        inter = a & set(Sp)
        if not inter:
            return False
        if inter != {bp} or (a & set(Ep)):
            return True
        return False
    return set(A for A in ALL if f(A))

# Exact structural certificates for nu <= 3 (avoids exponential DFS over 16k edges):
# - For H(S, b, X): partition into 3 pairwise-intersecting subfamilies
#   (contains u1; contains u2 but not u1; contains b and meets X, plus X itself).
# - For A(23) = {A : |A cap [7]| >= 2}: 4 disjoint sets need >= 8 points in [7], impossible.
def nu_le_3_H(F, S, b, X):
    u1, u2 = sorted(set(S) - {b})
    Xs = set(X)
    p1 = [A for A in F if u1 in A]
    p2 = [A for A in F if (u1 not in A) and (u2 in A)]
    p3 = [A for A in F if (u1 not in A) and (u2 not in A)]
    assert len(p1) + len(p2) + len(p3) == len(F)
    ok3 = all((A == tuple(sorted(Xs))) or ((b in A) and bool(set(A) & Xs)) for A in p3)
    return ok3

def nu_le_3_A23(F, seven):
    return all(len(set(A) & seven) >= 2 for A in F)

def tau_ge_4(F):
    Fs = set(F)
    for T in combinations(range(N), 3):
        Ts = set(T)
        if all(set(e) & Ts for e in Fs):
            return False
    return True

print("H_base nu<=3 (3-part cert):", nu_le_3_H(H, S, B, E), "tau>=4:", tau_ge_4(H))
print("A(23) nu<=3 (pigeonhole):", nu_le_3_A23(A23, SEVEN), "tau>=4:", tau_ge_4(A23))
print("H_swap nu<=3 (3-part cert):", nu_le_3_H(HS, S, 1, E), "tau>=4:", tau_ge_4(HS))
