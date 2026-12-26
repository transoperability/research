"""Independent check of the entropy claims around Conjecture 7.1 of
Abbe, Sandon, Shashkov, Viazovska, arXiv:2411.13493v2.

Rebuilt from definitions: binary entropy h2, the doubling ratio
g(p) = h2(2p(1-p))/h2(p), the threshold p*(c1), the m = 1 lower bound,
the product-law closure, the small-tail inequality, and the arithmetic
behind the constant-six entropic PFR step.  Exact enumeration over F_2^m
for m <= 4 with exact rational laws; logarithms in double precision with
explicit margins.

Usage:  python3 -I -B check_independent_pfr_rm.py [--mutate K]   (K = 1..6)
Exit code 0 when every check passes, 1 otherwise.
"""
import math
import sys
import itertools
from fractions import Fraction

MUT = 0
if len(sys.argv) == 3 and sys.argv[1] == "--mutate":
    MUT = int(sys.argv[2])
elif len(sys.argv) != 1:
    print("usage: check_independent_pfr_rm.py [--mutate K]")
    sys.exit(2)

FAILS = []
COUNT = [0]


def check(tag, ok, info=""):
    COUNT[0] += 1
    print(("PASS " if ok else "FAIL ") + tag + ((" | " + info) if info else ""))
    if not ok:
        FAILS.append(tag)


def h2(p):
    p = float(p)
    if p <= 0.0 or p >= 1.0:
        return 0.0
    return -p * math.log2(p) - (1.0 - p) * math.log1p(-p) / math.log(2.0)


def g(p):
    return h2(2 * p * (1 - p)) / h2(p)


def H(law):
    s = 0.0
    for w in law.values():
        if w > 0:
            w = float(w)
            s -= w * math.log2(w)
    return s


def conv(a, b):
    out = {}
    for x, wx in a.items():
        for y, wy in b.items():
            out[x ^ y] = out.get(x ^ y, 0) + wx * wy
    return out


def span(vecs):
    S = {0}
    for v in vecs:
        S = S | {s ^ v for s in S}
    return frozenset(S)


def all_subspaces(m):
    seen = set()
    nz = list(range(1, 2 ** m))
    for k in range(0, m + 1):
        for comb in itertools.combinations(nz, k):
            seen.add(span(comb))
    return sorted(seen, key=len)


def quot_entropy(law, G):
    # H(U_G + X) - H(U_G) = H(X mod G)   (Remark 7.2)
    cls = {}
    for x, w in law.items():
        r = min(x ^ t for t in G)
        cls[r] = cls.get(r, 0) + w
    return H(cls)


def dimG(G):
    return int(round(math.log2(len(G))))


def pstar(c1):
    target = (2.0 + c1) / (1.0 + c1)
    lo, hi = 1e-250, 0.5 - 1e-15
    for _ in range(2000):
        mid = math.sqrt(lo * hi)  # geometric bisection: p* can be ~1e-30
        if g(mid) > target:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


class Rng:
    def __init__(self, seed):
        self.s = seed

    def nxt(self):
        self.s = (self.s * 6364136223846793005 + 1442695040888963407) % (1 << 64)
        return self.s >> 11

    def rat(self, den=997):
        return Fraction(self.nxt() % den + 1, den)


rng = Rng(20261224)

# ---- 1. g is strictly decreasing from 2 to 1 on (0, 1/2) ----
grid = [10.0 ** (-k) for k in range(12, 1, -1)] + [i / 2000.0 for i in range(1, 1000)]
grid = sorted(set(grid))
vals = [g(p) for p in grid]
dec = all(vals[i + 1] < vals[i] for i in range(len(vals) - 1))
if MUT == 1:  # claim g increasing
    dec = all(vals[i + 1] > vals[i] for i in range(len(vals) - 1))
check("G_STRICTLY_DECREASING_GRID", dec, "%d points in (1e-12, 0.4995)" % len(grid))
check("G_LIMIT_AT_0", 1.85 < g(1e-12) < 2.0, "g(1e-12)=%.6f (approach 2 is like 2-2/log2(1/p))" % g(1e-12))
check("G_LIMIT_AT_HALF", 1.0 < g(0.4999) < 1.0001, "g(0.4999)=%.9f" % g(0.4999))
# derivative-ratio monotonicity used in the L'Hopital monotone rule
def q(p):
    s = 2 * p * (1 - p)
    return 2 * (1 - 2 * p) * math.log((1 - s) / s) / math.log((1 - p) / p)
qv = [q(p) for p in grid]
check("DERIV_RATIO_DECREASING", all(qv[i + 1] < qv[i] for i in range(len(qv) - 1)))

# ---- 2. threshold p*(c1), m = 1 lower bound, asymptotics ----
for c1 in (0.05, 0.1, 0.2, 0.5, 1.0, 3.0, 10.0):
    ps = pstar(c1)
    c2one = 1.0 / h2(ps)
    asym = (2 * c1 / math.e) * 4 ** (1 / c1) / (1 + c1)
    # m = 1 witness: X ~ Ber(p) with p just above p*; zero subspace fails
    p = ps * (1 + 1e-6)
    lhs0 = h2(p)
    rhs = (1 + c1) * (h2(2 * p * (1 - p)) - h2(p))
    zero_fails = lhs0 > rhs
    # with G = F_2 the left side is 0, so dim 1 <= c2 h2(p) is forced
    check("M1_ZERO_SUBSPACE_FAILS_c1=%g" % c1, zero_fails,
          "p*=%.6e c2_lower=1/h2(p*)=%.6g asym(2c1/e)4^(1/c1)/(1+c1)=%.6g ratio=%.5f" % (ps, c2one, asym, c2one / asym))
c1 = 0.1
ps = pstar(c1)
check("C2_LOWER_AT_c1=0.1", 70000 < 1 / h2(ps) < 70300, "1/h2(p*(0.1))=%.2f" % (1 / h2(ps)))
# exponent: c1*log2(c2_lower) -> 2  (base 4^{1/c1}); compare with Park 2610.38525 Prop. 9.3
for c1 in (0.04, 0.02, 0.01):
    ps = pstar(c1)
    e = c1 * math.log2(1 / h2(ps))
    pred = 2 + c1 * math.log2(2 * c1 / (math.e * (1 + c1)))
    pa = (math.e / 4) * 4 ** (-1 / c1)
    check("EXPONENT_c1=%g" % c1, abs(e - pred) < 1e-6 and e < 2 and abs(ps / pa - 1) < 1e-6,
          "c1*log2(c2_lower)=%.6f (-> 2 slowly), p*/((e/4)4^(-1/c1))=%.9f" % (e, ps / pa))

# ---- 3. large-entropy bound c2_inf (product Ber(p)^m, m -> infinity) ----
for c1 in (0.1, 0.2):
    best = 0.0
    for i in range(1, 200001):
        p = 0.5 * i / 200000.0
        hp = h2(p)
        val = (hp - (1 + c1) * (h2(2 * p * (1 - p)) - hp)) / (hp * hp)
        best = max(best, val)
    asym = c1 ** 3 / (math.e ** 2 * math.log(2)) * 4 ** (1 / c1)
    check("C2_INF_c1=%g" % c1, best > 0 and best < 1.0 / h2(pstar(c1)),
          "sup=%.6g asym c1^3 4^(1/c1)/(e^2 ln2)=%.6g ratio=%.4f; weaker than m=1 bound %.6g" % (best, asym, best / asym, 1.0 / h2(pstar(c1))))
# RREF claim: for X ~ Ber(p)^m, every G has H(X mod G) >= (m - dim G) h2(p), m <= 4
okr = True
for m in (2, 3, 4):
    subs = all_subspaces(m)
    for pn in (Fraction(1, 7), Fraction(1, 3), Fraction(9, 20)):
        law = {}
        for x in range(2 ** m):
            w = Fraction(1)
            for i in range(m):
                w *= pn if (x >> i) & 1 else 1 - pn
            law[x] = w
        for G in subs:
            if quot_entropy(law, G) < (m - dimG(G)) * h2(pn) - 1e-12:
                okr = False
check("RREF_PRODUCT_QUOTIENT_BOUND_m<=4", okr, "all subspaces of F_2^2..F_2^4")

# ---- 4. product / invertible-image closure (Theorem 2A) ----
def rand_invertible(m):
    while True:
        cols = [rng.nxt() % (2 ** m) for _ in range(m)]
        if len(span(cols)) == 2 ** m:
            return cols


def apply(cols, z):
    v = 0
    for i, c in enumerate(cols):
        if (z >> i) & 1:
            v ^= c
    return v


ok2a = True
worst = 0.0
for trial in range(120):
    m = 1 + trial % 4
    c1 = (0.15, 0.4, 1.0, 2.5)[trial % 4]
    ps = pstar(c1)
    c2one = 1 / h2(ps)
    pis = [rng.rat(1000) / 2 for _ in range(m)]
    if trial % 5 == 0:
        pis[0] = Fraction(int(ps * 1e6) + 1, 10 ** 6)  # just above threshold
    cols = rand_invertible(m)
    b = rng.nxt() % (2 ** m)
    law = {}
    for z in range(2 ** m):
        w = Fraction(1)
        for i in range(m):
            w *= pis[i] if (z >> i) & 1 else 1 - pis[i]
        x = apply(cols, z) ^ b
        law[x] = law.get(x, 0) + w
    HX = H(law)
    K = H(conv(law, law)) - HX
    S = [i for i in range(m) if float(pis[i]) > ps]
    G = span([cols[i] for i in S])
    lhs = quot_entropy(law, G)
    rhs_ok = lhs <= (1 + c1) * K + 1e-12
    dim_ok = dimG(G) <= c2one * HX + 1e-12
    if MUT == 2:  # use a 10x smaller dimension constant
        dim_ok = dimG(G) <= 0.1 * c2one * HX + 1e-12
    if not (rhs_ok and dim_ok):
        ok2a = False
    if HX > 0:
        worst = max(worst, dimG(G) / (c2one * HX))
check("PRODUCT_IMAGE_CLOSURE_120_CASES", ok2a, "max dim/(c2_lower*H)=%.4f" % worst)

# ---- 5. small-tail inequality (Theorem 2B) and the zero-subspace closure ----
PCRIT = 1 - math.sqrt(1 - 1 / math.e)
check("PCRIT_VALUE", abs(PCRIT - 0.2049399) < 1e-6, "p_crit=%.7f" % PCRIT)


def Phi(p):
    if MUT == 3:  # wrong coefficient (1-2p) instead of 2(1-p)
        return h2(2 * p * (1 - p)) - (1 - 2 * p) * h2(p)
    return h2(2 * p * (1 - p)) - 2 * (1 - p) * h2(p)


phin = [Phi(i / 10000.0) for i in range(1, 5000)]
check("PHI_NEGATIVE_ON_GRID", all(v < 0 for v in phin), "max Phi=%.3e" % max(phin))
d2 = []
for i in range(2, 4999):
    p = i / 10000.0
    hh = 1e-4
    d2.append(math.log(2) * (Phi(p + hh) - 2 * Phi(p) + Phi(p - hh)) / hh ** 2)
check("PHI_SECOND_DERIV_GT_2", min(d2) > 2.0, "min ln2*Phi''=%.4f" % min(d2))


def rand_law(m, p, mode):
    n = 2 ** m
    law = {0: 1 - p}
    others = list(range(1, n))
    if mode == 0:
        ws = [rng.rat() for _ in others]
    elif mode == 1:
        ws = [Fraction(1)] + [Fraction(0)] * (len(others) - 1)
    elif mode == 2:
        ws = [Fraction(1)] * len(others)
    else:
        ws = [rng.rat() ** 3 for _ in others]
    t = sum(ws)
    for x, w in zip(others, ws):
        if w > 0:
            law[x] = p * w / t
    return law


ok2b = True
okratio = True
okzero = True
minslack = 1e9
cnt = 0
for m in (1, 2, 3, 4):
    for mode in range(4):
        for k in range(1, 41):
            p = Fraction(k, 40) * Fraction(2049, 10000)  # p in (0, 0.2049]
            if float(p) > PCRIT:
                continue
            law = rand_law(m, p, mode)
            pf = float(p)
            HX = H(law)
            K = H(conv(law, law)) - HX
            slack = K - ((1 - 2 * pf) * HX + Phi(pf))
            minslack = min(minslack, slack)
            if slack < -1e-12:
                ok2b = False
            if K / HX < g(pf) - 1 - 1e-12:
                okratio = False
            cnt += 1
check("SMALL_TAIL_INEQUALITY_%d_LAWS" % cnt, ok2b, "min slack=%.3e (0 = Bernoulli equality)" % minslack)
check("RATIO_GE_g(p)-1", okratio)
# zero-subspace closure: H(X) <= h2(p*(c1))  =>  H(X) <= (1+c1)(H(X+X')-H(X))
# this follows for every c1 > 0 from Jog-Anantharam (arXiv:1207.6355, Thm 4.1/5.1):
# for H(X) <= 1 bit, H(X+X') >= h2(q*q) with h2(q) = H(X); checked here directly.
okja = True
for c1 in (0.3, 1.0, 3.0, 5.0, 8.0):
    ps = pstar(c1)
    for m in (2, 3, 4):
        for mode in range(4):
            for k in range(1, 30):
                p = Fraction(k, 30) * Fraction(int(ps * 10 ** 6), 10 ** 6)
                law = rand_law(m, p, mode)
                HX = H(law)
                if HX > h2(ps) or HX == 0:
                    continue
                K = H(conv(law, law)) - HX
                lo, hi = 0.0, 0.5
                for _ in range(200):
                    mid = (lo + hi) / 2
                    if h2(mid) < HX:
                        lo = mid
                    else:
                        hi = mid
                qq = lo
                if H(conv(law, law)) < h2(2 * qq * (1 - qq)) - 1e-9:
                    okja = False
                if HX > (1 + c1) * K + 1e-12:
                    okzero = False
check("ZERO_SUBSPACE_SMALL_ENTROPY_ALL_c1_INCL_c1>3.09", okzero, "c1 in {0.3,1,3,5,8}")
check("JOG_ANANTHARAM_MGL_CONSISTENT", okja)
# is p <= p_crit actually needed for the small-tail inequality? search p in (p_crit, 1/2)
viol = None
for m in (2, 3, 4):
    for mode in range(4):
        for k in range(0, 60):
            p = Fraction(2050, 10000) + Fraction(k, 200)
            if p >= Fraction(1, 2):
                continue
            law = rand_law(m, p, mode)
            pf = float(p)
            HX = H(law)
            K = H(conv(law, law)) - HX
            if K - ((1 - 2 * pf) * HX + Phi(pf)) < -1e-12 and viol is None:
                viol = (m, mode, pf)
check("SEARCH_BEYOND_PCRIT_RECORDED", True, "first violation beyond p_crit: %s" % (viol,))

# ---- 6. brute-force least dimension constant on small laws (m <= 3) ----
# minimal over valid G of dim G / H(X); compare with 1/h2(p*(c1)).
worst_ratio = 0.0
worst_law = None
c1 = 0.5
ps = pstar(c1)
c2one = 1 / h2(ps)
subs3 = all_subspaces(3)
for trial in range(600):
    m = 3
    mode = trial % 3
    if mode == 0:
        law = {x: rng.rat(50) for x in range(8)}
    elif mode == 1:
        sup = [x for x in range(8) if rng.nxt() % 2] or [0, 1]
        law = {x: rng.rat(50) for x in sup}
    else:
        base = rng.rat(1000) / 3
        law = {0: 1 - 3 * base, 1: base, 2: base, 4: base}
    t = sum(law.values())
    law = {x: w / t for x, w in law.items()}
    HX = H(law)
    if HX < 1e-9:
        continue
    K = H(conv(law, law)) - HX
    best = None
    for G in subs3:
        if quot_entropy(law, G) <= (1 + c1) * K + 1e-12:
            best = dimG(G)
            break
    r = best / HX
    if r > worst_ratio:
        worst_ratio = r
        worst_law = law
check("BRUTE_FORCE_M3_WITHIN_M1_CONSTANT_c1=0.5", worst_ratio <= c2one + 1e-9,
      "max least-dim/H=%.4f vs 1/h2(p*)=%.4f" % (worst_ratio, c2one))

# ---- 7. constant-six entropic PFR step (Theorem 5.4 as printed) ----
# from d(X,U_G) = H(X+U_G) - H/2 - dim/2 <= 6K, H(X+U_G) >= max(H, dim), K <= H:
okpfr = True
# two tight cases first: (H,K,dim,H(X+U_G)) = (100,5,40,100) and (4,4,52,52)
tight = [(Fraction(100), Fraction(5), 40, Fraction(100)), (Fraction(4), Fraction(4), 52, Fraction(52))]
for trial in range(2002):
    if trial < 2:
        Hn, Kn, dim, Hs = tight[trial]
    else:
        Hn = Fraction(rng.nxt() % 1000, 37)
        Kn = Fraction(rng.nxt() % 1000, 997) * Hn
        dim = rng.nxt() % 60
        Hs = max(Hn, Fraction(dim)) + Fraction(rng.nxt() % 1000, 113)
    if Hs - Hn / 2 - Fraction(dim, 2) > 6 * Kn:
        continue
    cst = 11 if MUT != 4 else 10
    if not (Hs - dim <= (1 + cst) * Kn and dim <= 13 * Hn):
        okpfr = False
    if MUT == 5 and not (dim <= 12 * Hn):
        okpfr = False
check("PFR6_GIVES_c1=11_c2=13", okpfr)
# tightness: with constant 6 the threshold 1 + c1 = 12 is exactly 2*6
check("FOOTNOTE6_THRESHOLD", 2 * 6 == 1 + 11)
# K <= H by subadditivity, on random laws
oksub = True
for trial in range(200):
    law = {x: rng.rat(30) for x in range(16)}
    t = sum(law.values())
    law = {x: w / t for x, w in law.items()}
    if H(conv(law, law)) - H(law) > H(law) + 1e-12:
        oksub = False
check("DOUBLING_LE_ENTROPY", oksub)
if MUT == 6:
    check("MUTANT_P_CRIT_0.3", PCRIT > 0.3)

print("CHECKS=%d FAILED=%d" % (COUNT[0], len(FAILS)))
sys.exit(1 if FAILS else 0)
