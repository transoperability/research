# Independent exact checker: non-adaptive Unif-robust k-junta lower bound
# Imports: math, fractions, itertools, sys only. No file writes, no network.
import math
import sys
from fractions import Fraction
from itertools import combinations, product

FAILS = []


def check(name, cond):
    print("%s: %s" % (name, "OK" if cond else "FAIL"))
    if not cond:
        FAILS.append(name)


# C1. Hybrid step: s samples from Unif(S), S a uniform m-subset of {0,1}^n,
# versus s i.i.d. uniform samples. Exact TV <= C(s,2)/m.
def hybrid_tv(n, m, s):
    pts = list(range(2 ** n))
    subsets = list(combinations(pts, m))
    law = {}
    w_s = Fraction(1, len(subsets))
    for S in subsets:
        w = w_s * Fraction(1, m ** s)
        for seq in product(S, repeat=s):
            law[seq] = law.get(seq, Fraction(0)) + w
    uni = Fraction(1, (2 ** n) ** s)
    tv = Fraction(0)
    for seq in product(pts, repeat=s):
        tv += abs(law.get(seq, Fraction(0)) - uni)
    return tv / 2


ok1 = True
for (n, m, s) in [(2, 2, 2), (2, 3, 2), (3, 2, 2), (3, 3, 2), (3, 4, 2), (3, 3, 3), (3, 5, 3)]:
    tv = hybrid_tv(n, m, s)
    bound = Fraction(math.comb(s, 2), m)
    print("  hybrid n=%d m=%d s=%d TV=%s bound=%s" % (n, m, s, tv, bound))
    if not (tv <= bound):
        ok1 = False
check("C1_HYBRID_SAMPLE_TV", ok1)


# C2. Coupling identity: with x_A = sg xor c^r, g(y) != f~(y) iff |Delta cap A| >= t.
def coupling_ok(r):
    t = (r + 1) // 2
    full = (1 << r) - 1
    for sg in range(1 << r):
        for c in (0, 1):
            xa = sg ^ (full if c else 0)
            for hu in (0, 1):
                ft = hu ^ c
                for ya in range(1 << r):
                    w = bin(ya ^ sg).count("1")
                    g = hu if 2 * w < r else 1 - hu
                    d = bin(ya ^ xa).count("1")
                    if (g != ft) != (d >= t):
                        return False
    return True


check("C2_COUPLING_IDENTITY", all(coupling_ok(r) for r in (1, 3, 5, 7, 9)))


# C3. Hypergeometric: E[C(T,t)] = C(r,t)C(d,t)/C(M,t), tail <= that, and
# <= (1/4)(3/4)^t whenever 16 d <= 3 M (r odd, t=(r+1)/2).
ok3 = True
cnt3 = 0
for M in range(6, 61):
    for r in range(1, min(M, 15) + 1, 2):
        t = (r + 1) // 2
        for d in range(0, M + 1):
            den = math.comb(M, r)
            ebin = Fraction(0)
            tail = Fraction(0)
            for j in range(0, r + 1):
                p = Fraction(math.comb(d, j) * math.comb(M - d, r - j), den)
                ebin += p * math.comb(j, t)
                if j >= t:
                    tail += p
            ident = Fraction(math.comb(r, t) * math.comb(d, t), math.comb(M, t))
            if ebin != ident or tail > ebin:
                ok3 = False
            if 16 * d <= 3 * M:
                cnt3 += 1
                if tail > Fraction(1, 4) * Fraction(3, 4) ** t:
                    ok3 = False
print("  hypergeometric cases with 16d<=3M: %d" % cnt3)
check("C3_HYPERGEOM_MARKOV", ok3)


# C4. Soundness failure eta(k) <= (m0+1)^k (4/5)^L < 2^-16 for all k >= 20,
# m0 = 8k^2, L = 2^floor(k/2). Exact at k = 20, 21 (L = 1024); for k >= 22
# use (m0+1)^k < 2^(k*bitlen(m0+1)) and (5/4)^L > 2^(L/4).
def eta_exact(k):
    m0 = 8 * k * k
    L = 2 ** (k // 2)
    return (m0 + 1) ** k * 2 ** 16 * 4 ** L < 5 ** L


ok4 = eta_exact(20) and eta_exact(21) and (5 ** 4 > 2 * 4 ** 4)
for k in range(22, 3001):
    m0 = 8 * k * k
    if not (k * (m0 + 1).bit_length() + 16 <= 2 ** (k // 2) // 4):
        ok4 = False
check("C4_SOUNDNESS_ETA_K_GE_20", ok4)
check("C4b_ETA_FAILS_AT_K19", not eta_exact(19))


# C5. TV budget with s = q = 2^(floor(k/12)-3), exact rationals, k = 48..300:
# C(s,2)(2^-k + 1/L) + q L/2^k + s q (1/2 (3/4)^ceil(k/2) + 2 (5/6)^k) < 1/4 - 1/16.
def tv_budget(k, s, q):
    L = 2 ** (k // 2)
    a = Fraction(math.comb(s, 2)) * (Fraction(1, 2 ** k) + Fraction(1, L))
    b = Fraction(q * L, 2 ** k)
    c = s * q * (Fraction(1, 2) * Fraction(3, 4) ** ((k + 1) // 2) + 2 * Fraction(5, 6) ** k)
    return a + b + c


ok5 = True
worst = Fraction(0)
for k in range(48, 301):
    M = 2 ** (k // 12 - 3)
    tv = tv_budget(k, M, M)
    if tv > worst:
        worst = tv
    if not (tv < Fraction(1, 4) - Fraction(1, 16)):
        ok5 = False
print("  worst TV budget k in [48,300]: %.6f" % (worst.numerator / worst.denominator))
check("C5_TV_BUDGET", ok5)


# C6. Hit probability: r k <= (m0 - k)/5 with r <= k+1, m0 = 8k^2, for k >= 2.
check("C6_PHIT", all(5 * (k + 1) * k <= 8 * k * k - k for k in range(2, 5001)))

# C7. Involution half-disagreement on a toy cell: flipping A flips g, keeps any
# function of coordinates outside A; so exactly half of each good cell disagrees.
ok7 = True
r = 3
for sg in range(1 << r):
    for hu in (0, 1):
        pts = [sg, sg ^ 7]
        gv = [hu if 2 * bin(p ^ sg).count("1") < r else 1 - hu for p in pts]
        for hp in (0, 1):
            dis = sum(1 for v in gv if v != hp)
            if dis != 1:
                ok7 = False
check("C7_INVOLUTION_HALF", ok7)

if FAILS:
    print("STATUS: FAIL %s" % ",".join(FAILS))
    sys.exit(1)
print("STATUS: ALL_OK")
sys.exit(0)
