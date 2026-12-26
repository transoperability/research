"""Independent checker for sharpened TC/DTC constants of the aggregate IGC mass
(Wainwright, arXiv:2608.28949, Corollary 2, eq. (24)).

Rebuilt from the paper's definitions only:
  channel (1a): V_{i,r}(x|z) = s 1[x=z] + (1-s) nu_i(x), s = sqrt(r);
  IGC kernel (20a)-(20b): Q(eta,xi) = sum_i d1 d2 C_i(xi,eta),
      C_i(xi,eta) = I(X_{r(xi),i}; X_{r(eta),-i});
  G(0,1) = int q(eta) d eta with q(eta) = Q(eta,eta)  (22b);
  TC, DTC from entropies.
In ordinary-reliability coordinates a = s_xi, b = s_eta one has
  d xi = 2 da / (a(1-a^2)),  so  Q d xi d eta = d_a d_b C_i(a,b) da db,
and G(0,1) = int_0^1 sum_i [d_a d_b C_i](s,s) * s(1-s^2)/2 ds.
Because H(X_i) depends on a only and H(X_-i) on b only,
  d_a d_b C_i = sum_x [ p_ab log p + p_a p_b / p ],
with p the (multilinear-in-s) pmf of the noised vector.

Usage: python3 -I -B check_independent_wainwright_igc.py [--mutate K]   K in 1..5
Exit 0 iff every check passes.  Only math, fractions, itertools, sys are used.
"""
import math
import sys
import itertools
from fractions import Fraction as Fr

MUT = 0
if len(sys.argv) == 3 and sys.argv[1] == "--mutate":
    MUT = int(sys.argv[2])
elif len(sys.argv) != 1:
    sys.stdout.write("usage: [--mutate K]\n")
    sys.exit(2)

RESULTS = []


def check(tag, ok, detail):
    RESULTS.append((tag, bool(ok)))
    sys.stdout.write("%s|%s|%s\n" % (tag, "PASS" if ok else "FAIL", detail))


# ---------------------------------------------------------------- quadrature
def gauss_legendre(n):
    xs, ws = [], []
    for k in range(1, n + 1):
        x = math.cos(math.pi * (k - 0.25) / (n + 0.5))
        for _ in range(100):
            p0, p1 = 1.0, x
            for m in range(2, n + 1):
                p0, p1 = p1, ((2 * m - 1) * x * p1 - (m - 1) * p0) / m
            dp = n * (x * p1 - p0) / (x * x - 1.0)
            dx = p1 / dp
            x -= dx
            if abs(dx) < 1e-16:
                break
        xs.append(x)
        ws.append(2.0 / ((1.0 - x * x) * dp * dp))
    return xs, ws


GX, GW = gauss_legendre(24)


def panels():
    """Panels on (0,1), graded geometrically toward both ends."""
    cuts = set()
    for k in range(0, 40):
        cuts.add(0.5 * 0.6 ** k)
        cuts.add(1.0 - 0.5 * 0.6 ** k)
    for j in range(1, 20):
        cuts.add(j / 20.0)
    c = sorted(cuts)
    return [0.0] + c + [1.0]


PANELS = panels()


def integrate01(f):
    tot = 0.0
    for lo, hi in zip(PANELS[:-1], PANELS[1:]):
        h = 0.5 * (hi - lo)
        m = 0.5 * (hi + lo)
        for x, w in zip(GX, GW):
            tot += w * h * f(m + h * x)
    return tot


# ------------------------------------------------- distributions & measures
def entropy(dist):
    return -sum(v * math.log(v) for v in dist.values() if v > 0)


def marginal(P, keep):
    out = {}
    for z, v in P.items():
        k = tuple(z[j] for j in keep)
        out[k] = out.get(k, 0.0) + v
    return out


def tc_dtc(P, d):
    H = entropy(P)
    tc = sum(entropy(marginal(P, [i])) for i in range(d)) - H
    # H(Z_i | Z_-i) = H(Z) - H(Z_-i)
    cond = sum(H - entropy(marginal(P, [j for j in range(d) if j != i])) for i in range(d))
    return tc, H - cond


def kernel_diag(P, nu, d, A, i, a, b):
    """d_a d_b I(X_{a,i}; X_{b,-i}) at reliabilities a (coord i) and b (others)."""
    states = list(itertools.product(range(A), repeat=d))
    tot = 0.0
    for x in states:
        p = pa = pb = pab = 0.0
        for z, Pz in P.items():
            if Pz == 0.0:
                continue
            f, df = [], []
            for j in range(d):
                s = a if j == i else b
                dl = 1.0 if x[j] == z[j] else 0.0
                f.append(s * dl + (1.0 - s) * nu[j][x[j]])
                df.append(dl - nu[j][x[j]])
            rest = 1.0
            for j in range(d):
                if j != i:
                    rest *= f[j]
            p += Pz * f[i] * rest
            pa += Pz * df[i] * rest
            sb = 0.0
            for k in range(d):
                if k == i:
                    continue
                prod = df[k]
                for j in range(d):
                    if j != i and j != k:
                        prod *= f[j]
                sb += prod
            pb += Pz * f[i] * sb
            pab += Pz * df[i] * sb
        if p > 1e-300:
            tot += pab * math.log(p) + pa * pb / p
    return tot


def G01(P, nu, d, A):
    w = 0.5 if MUT != 4 else 1.0          # mutation 4: drop the 1/2 in ds/dlambda
    def f(s):
        return sum(kernel_diag(P, nu, d, A, i, s, s) for i in range(d)) * s * (1 - s * s) * w
    return integrate01(f)


def uniform_nu(d, A):
    return [[1.0 / A] * A for _ in range(d)]


# ======================================================== 1. exact constants
def W_DTC(t):
    return Fr(2) / ((2 - t) * (1 + t))


def W_TC(s):
    return Fr(2) / (s * (1 + s))


grid = [Fr(k, 1000) for k in range(1, 1000)]
mn = min(grid, key=W_DTC)
claimed = Fr(8, 9) if MUT != 1 else Fr(1)  # mutation 1: claim W_DTC >= 1
check("C1_WDTC_MIN", mn == Fr(1, 2) and W_DTC(mn) == Fr(8, 9) and all(W_DTC(t) >= claimed for t in grid),
      "argmin=%s min=%s" % (mn, W_DTC(mn)))
# (2-t)(1+t) = 9/4 - (t-1/2)^2 as a polynomial identity (checked at 3 points -> degree 2)
check("C1_COMPLETE_SQ", all((2 - t) * (1 + t) == Fr(9, 4) - (t - Fr(1, 2)) ** 2 for t in [Fr(0), Fr(1, 3), Fr(7, 5)]), "ok")
check("C1_WTC_GT1", all(W_TC(s) > 1 for s in grid) and W_TC(Fr(999, 1000)) < Fr(1002, 1000), "inf W_TC = 1 as s->1")
# integral forms: int_s^1 2/(s(1-s^2)) dt = W_TC(s);  lower-half integral closed form = W_DTC(t)
ok = True
for t in [Fr(1, 7), Fr(1, 2), Fr(5, 6)]:
    s = t
    ok &= (Fr(2) * (1 - s) / (s * (1 - s * s)) == W_TC(s))
    anti = (1 / (1 - t) - t) - 1
    ok &= (anti == t * t / (1 - t))
    ok &= (Fr(2) * (1 - t * t) / (t * t * (2 - t) * (1 + t) ** 2) * anti == W_DTC(t))
check("C1_HALFPLANE_INTEGRALS", ok, "exact rationals")
# numeric version of the lower half-plane integral from the Lemma-4 endpoint R(0)
t0 = 0.37
num = integrate01(lambda u: (lambda s: (s * s * (1 - t0 * t0)) / (t0 * t0 * (1 - s * s))
                             * ((2 - s) * (1 + s) ** 2) / ((2 - t0) * (1 + t0) ** 2)
                             * 2.0 / (s * (1 - s * s)) * t0)(u * t0))
check("C1_LOWER_INTEGRAL_NUM", abs(num - 2.0 / ((2 - t0) * (1 + t0))) < 1e-10, "%.12f" % num)

# ================================================ 2. parity and repetition codes
def parity(d):
    P = {}
    for z in itertools.product(range(2), repeat=d):
        P[z] = (0.5 ** (d - 1)) if sum(z) % 2 == 0 else 0.0
    return P


def repetition(d):
    P = {z: 0.0 for z in itertools.product(range(2), repeat=d)}
    P[tuple([0] * d)] = 0.5
    P[tuple([1] * d)] = 0.5
    return P


def parity_closed(d):
    # (d-1)/d * int_0^1 u^{2/d} artanh(u) du ; series sum 1/((2k+1)(2k+2+2/d))
    return (d - 1) / d * sum(1.0 / ((2 * k + 1) * (2 * k + 2 + 2.0 / d)) for k in range(2000000))


g2 = G01(parity(2), uniform_nu(2, 2), 2, 2)
target = 0.25 if MUT != 2 else 1.0 / 3     # mutation 2: wrong d=2 value
check("C2_PARITY_D2", abs(g2 - target) < 1e-9, "G=%.12f" % g2)
prev = g2
mono = True
for d in [3, 4, 5]:
    g = G01(parity(d), uniform_nu(d, 2), d, 2)
    tc, dtc = tc_dtc(parity(d), d)
    pc = parity_closed(d)
    check("C2_PARITY_D%d" % d, abs(g - pc) < 2e-6 and g < (1.0 if MUT != 3 else 0.5) * tc and abs(tc - math.log(2)) < 1e-12,
          "G=%.9f closed=%.9f TC=%.9f DTC=%.6f" % (g, pc, tc, dtc))
    mono &= g > prev
    prev = g
check("C2_PARITY_MONO", mono, "G increasing in d=2..5")
check("C2_PARITY_LIMIT", abs(sum(1.0 / ((2 * k + 1) * (2 * k + 2)) for k in range(2000000)) - math.log(2)) < 1e-6,
      "sum 1/((2k+1)(2k+2)) = ln 2")
for d in [2, 3, 4, 5]:
    g = G01(repetition(d), uniform_nu(d, 2), d, 2)
    tc, dtc = tc_dtc(repetition(d), d)
    check("C2_REP_D%d" % d, g <= dtc + 1e-12 and abs(dtc - math.log(2)) < 1e-12,
          "G=%.9f DTC=%.9f G/DTC=%.6f" % (g, dtc, g / dtc))


def rep_M(d, a, b):
    """sum_i d_a d_b C_i for the d-bit repetition code under uniform reference (exchangeable form)."""
    n = d - 1
    tot = 0.0
    for xi in (0, 1):
        for k in range(n + 1):
            p = pa = pb = pab = 0.0
            for u in (0, 1):
                fa = (1 + a) / 2 if xi == u else (1 - a) / 2
                dfa = 0.5 if xi == u else -0.5
                agree = n - k if u == 0 else k
                dis = n - agree
                L = ((1 + b) / 2) ** agree * ((1 - b) / 2) ** dis
                dL = L * (agree / (1 + b) - dis / (1 - b)) if b < 1 else 0.0
                p += 0.5 * fa * L
                pa += 0.5 * dfa * L
                pb += 0.5 * fa * dL
                pab += 0.5 * dfa * dL
            if p > 1e-300:
                tot += math.comb(n, k) * (pab * math.log(p) + pa * pb / p)
    return d * tot


r5 = integrate01(lambda s: rep_M(5, s, s) * s * (1 - s * s) * 0.5)
r50 = integrate01(lambda s: rep_M(50, s, s) * s * (1 - s * s) * 0.5)
r200 = integrate01(lambda s: rep_M(200, s, s) * s * (1 - s * s) * 0.5)
L2 = math.log(2)
check("C2_REP_EXCHANGEABLE", abs(r5 - G01(repetition(5), uniform_nu(5, 2), 5, 2)) < 1e-9
      and r50 / L2 < r200 / L2 < 1 and r200 / L2 > 0.98,
      "G/DTC: d=50 %.4f, d=200 %.4f (numerical evidence only)" % (r50 / L2, r200 / L2))


# ============================ 3. kernel sanity: TC/DTC representations (22c)
def offdiag_total(P, nu, d, A, upper):
    """sum_i int int_{a>b} (upper) or a<b of d_a d_b C_i da db."""
    def outer(b):
        if upper:
            return (1 - b) * integrate_small(lambda u: sum(kernel_diag(P, nu, d, A, i, b + (1 - b) * u, b)
                                                           for i in range(d)))
        return b * integrate_small(lambda u: sum(kernel_diag(P, nu, d, A, i, b * u, b) for i in range(d)))
    return integrate_coarse(outer)


GX8, GW8 = gauss_legendre(16)


def integrate_small(f):
    return sum(0.5 * w * f(0.5 + 0.5 * x) for x, w in zip(GX8, GW8))


def integrate_coarse(f):
    tot = 0.0
    cuts = [j / 8.0 for j in range(9)]
    for lo, hi in zip(cuts[:-1], cuts[1:]):
        h = 0.5 * (hi - lo)
        m = 0.5 * (hi + lo)
        tot += sum(w * h * f(m + h * x) for x, w in zip(GX8, GW8))
    return tot


Pfs = {(0, 0, 0): 0.30, (0, 0, 1): 0.05, (0, 1, 0): 0.07, (0, 1, 1): 0.08,
       (1, 0, 0): 0.10, (1, 0, 1): 0.12, (1, 1, 0): 0.03, (1, 1, 1): 0.25}
nufs = [[0.6, 0.4], [0.5, 0.5], [0.2, 0.8]]
tcv, dtcv = tc_dtc(Pfs, 3)
tc_rep = offdiag_total(Pfs, nufs, 3, 2, True)
dtc_rep = offdiag_total(Pfs, nufs, 3, 2, False)
check("C3_REPR_TC", abs(tc_rep - tcv) < 1e-6, "int=%.9f TC=%.9f" % (tc_rep, tcv))
check("C3_REPR_DTC", abs(dtc_rep - dtcv) < 1e-6, "int=%.9f DTC=%.9f" % (dtc_rep, dtcv))


# ======================== 4. random search for counterexamples (d = 2, 3)
class LCG:
    def __init__(self, seed):
        self.x = seed

    def u(self):
        self.x = (6364136223846793005 * self.x + 1442695040888963407) % (1 << 64)
        return ((self.x >> 11) + 0.5) / float(1 << 53)


rng = LCG(20261224)
cTC = 1.0 if MUT != 3 else 0.5            # mutation 3: claim G <= TC/2 (parity d>=4 refutes it)
worst_tc = worst_dtc = 0.0
viol_tc = viol_dtc = viol_cor2 = 0
ntr = 0
for d, trials in [(2, 40), (3, 25)]:
    for _ in range(trials):
        w = [rng.u() ** 3 for _ in range(2 ** d)]          # skewed, near-sparse laws
        sw = sum(w)
        P = {z: w[k] / sw for k, z in enumerate(itertools.product(range(2), repeat=d))}
        nu = []
        for _j in range(d):
            q = rng.u()
            q = 0.0 if q < 0.1 else (1.0 if q > 0.9 else q)   # include absorbing endpoints
            nu.append([1 - q, q])
        g = G01(P, nu, d, 2)
        tc, dtc = tc_dtc(P, d)
        ntr += 1
        worst_tc = max(worst_tc, g / tc)
        worst_dtc = max(worst_dtc, g / dtc)
        viol_tc += g > cTC * tc + 1e-10
        viol_dtc += g > 9.0 / 8 * dtc + 1e-10
        viol_cor2 += g > 2 * min(tc, dtc) + 1e-10
check("C4_RANDOM_TC", viol_tc == 0, "trials=%d max G/TC=%.6f" % (ntr, worst_tc))
check("C4_RANDOM_DTC98", viol_dtc == 0, "trials=%d max G/DTC=%.6f" % (ntr, worst_dtc))
check("C4_RANDOM_COR2", viol_cor2 == 0, "paper's Corollary 2 holds on all trials")


# ======== 5. bivariate marginal-matched identity G = (I - int_0^1 F)/2 (Thm 2A)
def kl(p, q):
    return sum(pv * math.log(pv / q[k]) for k, pv in p.items() if pv > 0)


for trial in range(4):
    A = 2 + trial % 2
    w = [rng.u() ** 2 for _ in range(A * A)]
    sw = sum(w)
    P = {z: w[k] / sw for k, z in enumerate(itertools.product(range(A), repeat=2))}
    P1 = marginal(P, [0])
    P2 = marginal(P, [1])
    nu = [[P1[(x,)] for x in range(A)], [P2[(x,)] for x in range(A)]]
    prod = {z: P1[(z[0],)] * P2[(z[1],)] for z in P}
    F = lambda u: kl({z: u * P[z] + (1 - u) * prod[z] for z in P}, prod)
    I = F(1.0)
    rhs = 0.5 * (I - integrate01(F))
    g = G01(P, nu, 2, A)
    check("C5_MATCHED_ID_%d" % trial, abs(g - rhs) < 1e-8 and 0.25 * I - 1e-12 <= g <= 0.5 * I + 1e-12,
          "A=%d G=%.10f rhs=%.10f I=%.6f" % (A, g, rhs, I))


# ================= 6. forbidden-pair ensembles, Section 3.2.3 of the paper
def Peps(eps):
    return {(0, 0): eps, (0, 1): 0.0, (1, 0): (1 - eps) / 2, (1, 1): (1 - eps) / 2}


def pairG(eps, q1, q2):
    return G01(Peps(eps), [[1 - q1, q1], [1 - q2, q2]], 2, 2)


# Ensemble B (1 - eps = 1/d): uniform -> 1/4, nu* = (0, 1/2) -> 1/6, absorbing ~ (1/16) ln d
rows = []
for dd in [10 ** 3, 10 ** 4, 10 ** 5]:
    dl = 1.0 / dd
    rows.append((dd, dd / 2 * pairG(1 - dl, 0.5, 0.5), dd / 2 * pairG(1 - dl, 0.0, 0.5),
                 dd / 2 * pairG(1 - dl, 0.0, 0.0)))
u5, s5, a5 = rows[-1][1], rows[-1][2], rows[-1][3]
slope = (rows[2][3] - rows[1][3]) / math.log(10)
check("C6_ENSB_UNIFORM_QUARTER", abs(u5 - 0.25) < 0.01, "d=1e5 G=%.6f" % u5)
check("C6_ENSB_NUSTAR_SIXTH", abs(s5 - 1.0 / 6) < 0.002, "d=1e5 G=%.6f" % s5)
check("C6_ENSB_ABS_SLOPE", abs(slope - 1.0 / 16) < 0.01, "dG/dlnd=%.5f (claim 1/16=0.0625)" % slope)
# Ensemble A (eps = d^{-1/2}): ln d slopes; claimed absorbing 1/2, nu* 1/2, uniform 1, (1/4,3/4) 2/3.
# Convergence is slow, so slopes are taken between d = 1e10 and d = 1e12.
rowsA = []
for dd in [10.0 ** 10, 10.0 ** 12]:
    e = dd ** -0.5
    rowsA.append((dd / 2 * pairG(e, 0.0, 0.0), dd / 2 * pairG(e, 0.0, 0.5), dd / 2 * pairG(e, 0.5, 0.5),
                  dd / 2 * pairG(e, 0.25, 0.75), dd / 2 * pairG(e, 1 - e, (1 - e) / 2)))
sl = [(rowsA[1][k] - rowsA[0][k]) / math.log(100) for k in range(4)]
check("C6_ENSA_SLOPES", abs(sl[0] - 0.5) < 0.005 and abs(sl[1] - 0.5) < 0.005 and abs(sl[2] - 1.0) < 0.01
      and abs(sl[3] - 2.0 / 3) < 0.005, "abs=%.4f nu*=%.4f unif=%.4f q=(1/4,3/4):%.4f" % tuple(sl))
mat = rowsA[1][4] / math.sqrt(10.0 ** 12)
check("C6_ENSA_MATCHED_SQRT", abs(mat - 0.125) < 1e-3, "G_mat/sqrt(d)=%.6f (claim 1/8)" % mat)
# nu* = (0,1/2) versus absorbing (0,0) on Ensemble A: same ln d coefficient, nu* is WORSE by an O(1) constant
gapA = [rowsA[k][1] - rowsA[k][0] for k in range(2)]
if MUT != 5:
    ok = gapA[0] > 0.5 and gapA[1] > 0.5 and abs(gapA[1] - gapA[0]) < 0.01
else:                                       # mutation 5: claim nu* strictly beats absorbing on Ensemble A
    ok = gapA[1] < 0
check("C6_ENSA_NUSTAR_NOT_BETTER_THAN_ABS", ok,
      "G(nu*)-G(abs) at d=1e10,1e12: %.4f, %.4f" % tuple(gapA))

npass = sum(1 for _, ok in RESULTS if ok)
nfail = len(RESULTS) - npass
sys.stdout.write("INDEPENDENT_CHECK: PASSED=%d FAILED=%d TOTAL=%d MUTATION=%d\n" % (npass, nfail, len(RESULTS), MUT))
sys.exit(0 if nfail == 0 else 1)
