#!/usr/bin/env python3
"""Independent checker: entropy bounds for permanents (arXiv:2612.40351v1, Open Problems 1, 3, 5).

Rigorous interval arithmetic in binary fixed point (2^-P), written from scratch.
Imports: fractions, itertools, sys, math only. No arguments, no files, no network.

Notation follows the source paper: gamma(x) = log x + x log Gamma(1+1/x),
theta(x) = x gamma'(x), w(x) = -(1-x)log(1-x)/x, f(z) = (1-z)log(1-z),
rho(m) = m Gamma(1+1/m)^m (1-m)^{-(1-m)/m} = exp(gamma(m) + w(m)).
"""
import sys
if len(sys.argv) != 1:
    print("Usage: python3 -I -B check_independent_permentropy.py (takes no arguments)", file=sys.stderr)
    sys.exit(2)
import math
import itertools
from fractions import Fraction as Fr

P = 110
ONE = 1 << P

# ---- tunable constants (mutation targets) ----
M_TOP = Fr(221, 500)        # upper end of the box-certified range (Regime A)
NM = 64                     # m-slices on [1/3, M_TOP]
NR1 = 32                    # r-boxes on [1/4, m_hi]
STIRLING_C1 = 12            # 1/(12 M) term of Stirling's series
DT_C1 = Fr(19, 24)          # d_tight(v) = 1 - DT_C1 v + DT_C2 v^2
DT_C2 = Fr(1, 7)
WIT_048 = (Fr(611, 1250), Fr(14, 625))
C3_LO = Fr(269577, 100000)
PI_LO = Fr(3141592653589793238462643383279, 10 ** 30)
PI_HI = Fr(3141592653589793238462643383280, 10 ** 30)

FAILS = []
LINES = []


def rec(tag, ok, detail):
    LINES.append("%s %s | %s" % (tag, "PASS" if ok else "FAIL", detail))
    if not ok:
        FAILS.append(tag)


def fdiv(a, b):
    return a // b


def cdiv(a, b):
    return -((-a) // b)


def fx(q):
    """Fraction -> enclosing fixed-point interval."""
    return (fdiv(q.numerator * ONE, q.denominator), cdiv(q.numerator * ONE, q.denominator))


def add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def sub(a, b):
    return (a[0] - b[1], a[1] - b[0])


def neg(a):
    return (-a[1], -a[0])


def mul(a, b):
    c = (a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1])
    return (fdiv(min(c), ONE), cdiv(max(c), ONE))


def inv(a):
    if a[0] <= 0:
        raise ValueError("inv of non-positive interval")
    return (fdiv(ONE * ONE, a[1]), cdiv(ONE * ONE, a[0]))


def div(a, b):
    return mul(a, inv(b))


def scal(a, q):
    """interval times Fraction q (any sign)."""
    n, d = q.numerator, q.denominator
    lo, hi = a[0] * n, a[1] * n
    if n < 0:
        lo, hi = hi, lo
    return (fdiv(lo, d), cdiv(hi, d))


def atanh_fx(t):
    """2*atanh(t) for Fraction 0 <= t <= 1/3, as interval."""
    x = fx(t)
    t2 = (fdiv(x[0] * x[0], ONE), cdiv(x[1] * x[1], ONE))
    pl, ph = x
    sl = sh = 0
    k = 0
    while ph > 0:
        sl += fdiv(pl, 2 * k + 1)
        sh += cdiv(ph, 2 * k + 1)
        pl = fdiv(pl * t2[0], ONE)
        ph = cdiv(ph * t2[1], ONE)
        k += 1
        if ph <= 1:
            break
    sh += 2 * ph + 2
    return (2 * sl, 2 * sh)


LN2 = atanh_fx(Fr(1, 3))


def ln_q(q):
    """log of a positive Fraction."""
    if q <= 0:
        raise ValueError("log of non-positive")
    k = 0
    n, d = q.numerator, q.denominator
    while 3 * n > 4 * d:
        d *= 2
        k += 1
    while 3 * n < 2 * d:
        n *= 2
        k -= 1
    t = Fr(n - d, n + d)
    a = atanh_fx(abs(t))
    if t < 0:
        a = neg(a)
    if k >= 0:
        return (a[0] + k * LN2[0], a[1] + k * LN2[1])
    return (a[0] + k * LN2[1], a[1] + k * LN2[0])


def ln_iv(a):
    return (ln_q(Fr(a[0], ONE))[0], ln_q(Fr(a[1], ONE))[1])


def exp_pt(xint):
    """enclosure of exp(xint / ONE) (xint exact integer)."""
    k = (2 * xint + LN2[0]) // (2 * LN2[0])
    if k >= 0:
        r = (xint - k * LN2[1], xint - k * LN2[0])
    else:
        r = (xint - k * LN2[0], xint - k * LN2[1])

    def taylor_pos(v, upper):
        s = ONE
        term = ONE
        i = 1
        while True:
            term = (cdiv(term * v, i * ONE) if upper else fdiv(term * v, i * ONE))
            s += term
            i += 1
            if term <= 1 and i > 4:
                break
        if upper:
            s += 2 * term + 2
        return s

    def e_of(v, upper):
        if v >= 0:
            return taylor_pos(v, upper)
        # exp(v) = 1/exp(-v)
        den = taylor_pos(-v, not upper)
        return cdiv(ONE * ONE, den) if upper else fdiv(ONE * ONE, den)

    lo = e_of(r[0], False)
    hi = e_of(r[1], True)
    if k >= 0:
        return (lo << k, hi << k)
    return (lo >> (-k), cdiv(hi, 1 << (-k)))


def exp_iv(a):
    return (exp_pt(a[0])[0], exp_pt(a[1])[1])


HALF_LN2PI = (fdiv(ln_q(2 * PI_LO)[0], 2), cdiv(ln_q(2 * PI_HI)[1], 2))
KSHIFT = 20


def lgamma1p(N):
    """log Gamma(1+N) for Fraction N >= 0."""
    M = N + KSHIFT + 1
    prod = Fr(1)
    for j in range(1, KSHIFT + 1):
        prod *= (N + j)
    lnM = ln_q(M)
    main = sub(scal(lnM, M - Fr(1, 2)), fx(M))
    main = add(main, HALF_LN2PI)
    corr_hi = Fr(1, STIRLING_C1) / M - Fr(1, 360) / M ** 3 + Fr(1, 1260) / M ** 5
    corr_lo = corr_hi - Fr(1, 1680) / M ** 7
    res = (main[0] + fx(corr_lo)[0], main[1] + fx(corr_hi)[1])
    return sub(res, ln_q(prod))


def digamma1p(N):
    M = N + KSHIFT + 1
    harm = Fr(0)
    for j in range(1, KSHIFT + 1):
        harm += Fr(1) / (N + j)
    base = Fr(-1, 2) / M - Fr(1, 12) / M ** 2 + Fr(1, 120) / M ** 4
    lo = base - Fr(1, 252) / M ** 6
    lnM = ln_q(M)
    return (lnM[0] + fx(lo - harm)[0], lnM[1] + fx(base - harm)[1])


CACHE_G = {}


def gam(x):
    """gamma(x), x Fraction > 0."""
    if x in CACHE_G:
        return CACHE_G[x]
    v = add(ln_q(x), scal(lgamma1p(1 / x), x))
    CACHE_G[x] = v
    return v


def theta(x):
    N = 1 / x
    return sub(add((ONE, ONE), scal(lgamma1p(N), x)), digamma1p(N))


def ffun(z):
    if z == 0 or z == 1:
        return (0, 0)
    return scal(ln_q(1 - z), 1 - z)


def wfun(x):
    if x == 0:
        return (ONE, ONE)
    return scal(neg(ln_q(1 - x)), (1 - x) / x)


def negwp(x):
    return scal(sub(neg(ln_q(1 - x)), fx(x)), 1 / (x * x))


def logrho(m):
    return add(gam(m), wfun(m))


def lphi(q):
    return neg(scal(lgamma1p(1 / q), q))


def show(a):
    return "[%.9f, %.9f]" % (a[0] / ONE, a[1] / ONE)


# ---------------------------------------------------------------- basics
rec("C01", LN2[0] / ONE < 0.69314718056 < LN2[1] / ONE + 1e-12 and LN2[1] - LN2[0] < 2 ** -90 * ONE,
    "ln2 " + show(LN2))
lg3 = lgamma1p(Fr(3))
l6 = ln_q(Fr(6))
rec("C02", lg3[0] <= l6[1] and l6[0] <= lg3[1] and lg3[1] - lg3[0] < 2 ** -40 * ONE,
    "logGamma(4) vs ln 6 " + show(lg3))
gE = neg(digamma1p(Fr(0)))
psi4 = digamma1p(Fr(3))
rhs = sub(fx(Fr(11, 6)), gE)
rec("C03", psi4[0] <= rhs[1] and rhs[0] <= psi4[1] and 0.5772156649 > gE[0] / ONE - 1e-10,
    "gammaE " + show(gE))
lr2 = logrho(Fr(1, 2))
h2 = (LN2[0] // 2, cdiv(LN2[1], 2))
rec("C04", lr2[0] <= h2[1] and h2[0] <= lr2[1], "log rho(1/2) = (1/2)ln2: " + show(lr2))
lr3 = logrho(Fr(1, 3))
lr3x = add(scal(ln_q(Fr(6)), Fr(1, 3)), ln_q(Fr(3, 4)))
rec("C05", lr3[0] <= lr3x[1] and lr3x[0] <= lr3[1], "log rho(1/3) = log rho_3: " + show(lr3))
th3 = theta(Fr(1, 3))
rec("C06", th3[0] / ONE < 0.34114 and th3[1] / ONE > 0.34113, "theta(1/3) " + show(th3))

# ---------------------------------------------------------------- Regime A boxes
# G_m(r) = (1-theta(m))(1-exp(-mu)) - (w(x)-w(m)), mu = gamma(m)-gamma(r), x = r exp(mu).
# Part A1: r in [1/4, m]: bracket of G_m'(r) < 0 (and G_m(m) = 0).
# Part A2: r in [0, 1/4]: G_m(r) > 0 directly.
m0 = Fr(1, 3)
mgrid = [m0 + (M_TOP - m0) * i / NM for i in range(NM + 1)]
a1_worst = None
a1_count = 0
for i in range(NM):
    mlo, mhi = mgrid[i], mgrid[i + 1]
    g_mhi = gam(mhi)
    one_m_th = ONE - theta(mhi)[1]
    rgrid = [Fr(1, 4) + (mhi - Fr(1, 4)) * j / NR1 for j in range(NR1 + 1)]
    th_r = [theta(r) for r in rgrid]
    g_r = [gam(r) for r in rgrid]
    for j in range(NR1):
        rlo, rhi = rgrid[j], rgrid[j + 1]
        neg_gp = -fdiv(th_r[j + 1][0] * rhi.denominator, rhi.numerator)
        mu_x = g_mhi[1] - g_r[j + 1][0]
        if mu_x < 0:
            mu_x = 0
        xhi = cdiv(rhi.numerator * exp_pt(mu_x)[1], rhi.denominator)
        mcap = fx(mhi)[1]
        if xhi > mcap:
            xhi = mcap
        nw = negwp(Fr(xhi, ONE))[1]
        ratio = cdiv((ONE - th_r[j][0]) * ONE, one_m_th)
        mu2 = 2 * (g_mhi[1] - g_r[j][0])
        if mu2 < 0:
            mu2 = 0
        e2 = exp_pt(mu2)[1]
        ub = neg_gp + cdiv(cdiv(nw * ratio, ONE) * e2, ONE)
        a1_count += 1
        if a1_worst is None or ub > a1_worst:
            a1_worst = ub
rec("A1", a1_worst < 0, "boxes=%d max upper bound of G'-bracket = %.6f" % (a1_count, a1_worst / ONE))

r2 = [Fr(0)] + [Fr(1, 4) * Fr(k * k, 48 * 48) for k in range(1, 49)]
g_r2 = [None] + [gam(r) for r in r2[1:]]
a2_worst = None
a2_count = 0
for i in range(NM):
    mlo, mhi = mgrid[i], mgrid[i + 1]
    g_mlo = gam(mlo)
    one_m_th = ONE - theta(mhi)[1]
    w_mhi = wfun(mhi)[0]
    for j in range(len(r2) - 1):
        rlo, rhi = r2[j], r2[j + 1]
        mu_lo = g_mlo[0] - g_r2[j + 1][1]
        t1 = fdiv(one_m_th * (ONE - exp_pt(-mu_lo)[1]), ONE)
        if rlo == 0:
            wx = ONE
        else:
            ex = exp_pt(g_mlo[0] - g_r2[j][1])[0]
            xlo = fdiv(rlo.numerator * ex, rlo.denominator)
            wx = wfun(Fr(xlo, ONE))[1]
        lb = t1 - (wx - w_mhi)
        a2_count += 1
        if a2_worst is None or lb < a2_worst:
            a2_worst = lb
rec("A2", a2_worst > 0, "boxes=%d min lower bound of G = %.6f" % (a2_count, a2_worst / ONE))


# ---------------------------------------------------------------- Regime B (exact algebra)
def pmul(a, b):
    out = [Fr(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def padd(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]


def pscal(a, c):
    return [c * x for x in a]


def pder(a):
    return [i * a[i] for i in range(1, len(a))]


def peval(a, x):
    return sum(c * x ** i for i, c in enumerate(a))


def bernstein(poly, lo, hi):
    """Bernstein coefficients of poly on [lo, hi]."""
    n = len(poly) - 1
    # substitute m = lo + (hi-lo) t
    sub_ = [Fr(0)]
    base = [lo, hi - lo]
    pw = [Fr(1)]
    for c in poly:
        sub_ = padd(sub_, pscal(pw, c))
        pw = pmul(pw, base)
    sub_ = sub_ + [Fr(0)] * (n + 1 - len(sub_))
    out = []
    for k in range(n + 1):
        out.append(sum(Fr(math.comb(k, i), math.comb(n, i)) * sub_[i] for i in range(k + 1)))
    return out


# B1: Phi'' < 2 * DT_C2 on [0,1/2] (cubed), Phi'(0) = -19/24, so Phi <= d_tight there.
c = Fr(4, 9) * Fr(19, 32) ** 2
rhs_b1 = 2 * DT_C2 - Fr(1, 12)
rec("B1", rhs_b1 > 0 and c ** 3 * Fr(128, 91) ** 2 < rhs_b1 ** 3 and DT_C1 >= Fr(19, 24),
    "Phi''<%s on [0,1/2]: lhs^3=%.6f rhs^3=%.6f" % (2 * DT_C2, float(c ** 3 * Fr(128, 91) ** 2), float(rhs_b1 ** 3)))
# B2: chord endpoints Phi(1) <= 133/400, Phi(1/2) <= 16/25, d_tight(1/2) <= 16/25.
dt_half = 1 - DT_C1 / 2 + DT_C2 / 4
rec("B2", Fr(7, 16) ** 4 <= Fr(133, 400) ** 3 and Fr(91, 128) ** 4 <= Fr(16, 25) ** 3 and dt_half <= Fr(16, 25),
    "chord 133/400 + 123/200 s; d_tight(1/2)=%s" % dt_half)
# B3: (1-u)^2 + (16/25)u^2 <= (123/200)(1-u/2) at u=1/2, 14/25 (convex in u).
okb3 = all((1 - u) ** 2 + Fr(16, 25) * u * u <= Fr(123, 200) * (1 - u / 2) for u in (Fr(1, 2), Fr(14, 25)))
rec("B3", okb3, "s<=1/2 monotonicity condition at both ends of u-range")
# B4: G''' <= 0 condition DT_C1^2 * lambda(u) < 3 DT_C2; lambda increasing, worst u = 14/25.
u = Fr(14, 25)
lam = u * u / ((1 - u) ** 2 + u * u)
rec("B4", DT_C1 ** 2 * lam < 3 * DT_C2, "DT_C1^2 lambda(14/25) = %.6f < %.6f" % (float(DT_C1 ** 2 * lam), float(3 * DT_C2)))


# B5: chi(u) < 19/24 at u=1/2 and u=14/25 (chi convex) so G'(0) > 0.
def chi(u):
    return scal(neg(ln_q(1 - u)), ((1 - u) ** 2 + u * u) / u)


ch = [chi(Fr(1, 2)), chi(Fr(14, 25))]
rec("B5", all(x[1] < fx(DT_C1)[0] for x in ch), "chi(1/2)=%s chi(14/25)=%s" % (show(ch[0]), show(ch[1])))
# B6: P_Q identity: 84 (1-m)^2 [m^2 + (1-m)^2 d_tight(v_min)] with v_min = 2m(1-2m)/(1-m)^2.
mpoly = [Fr(0), Fr(1)]
om = [Fr(1), Fr(-1)]
om2 = pmul(om, om)
a_ = [Fr(0), Fr(2), Fr(-4)]          # 2m(1-2m)
lhs = padd(pscal(pmul(pmul(mpoly, mpoly), om2), 84), pscal(pmul(om2, om2), 84))
lhs = padd(lhs, pscal(pmul(a_, om2), -84 * DT_C1))
lhs = padd(lhs, pscal(pmul(a_, a_), 84 * DT_C2))
PQ = [Fr(84), Fr(-469), Fr(1168), Fr(-1361), Fr(626)]
rec("B6", lhs == PQ, "P_Q(m) = 84 - 469m + 1168m^2 - 1361m^3 + 626m^4 (exact)")
# B7: N9 = (PQ''PQ - PQ'^2) m (1-m)^2 - (4-6m) PQ^2 > 0 on [11/25,1/2] via Bernstein.
d1, d2 = pder(PQ), pder(pder(PQ))
N9 = padd(pmul(pmul(padd(pmul(d2, PQ), pscal(pmul(d1, d1), -1)), mpoly), om2),
          pscal(pmul([Fr(4), Fr(-6)], pmul(PQ, PQ)), -1))
b9 = bernstein(N9, Fr(11, 25), Fr(1, 2))
rec("B7", len(b9) == 10 and all(x > 0 for x in b9), "deg-9 Bernstein min=%.4e" % float(min(b9)))


# B8: H_B(11/25) > 0, H_B(1/2) = 0 (enclosure contains 0).
def HB(m):
    q = peval(PQ, m) / (84 * (1 - m) ** 2)
    return add(sub(add(scal(ffun(m), Fr(4)), scal(ffun(1 - 2 * m), Fr(2))), ln_q(q)), scal(logrho(m), Fr(2)))


hb44, hb50 = HB(Fr(11, 25)), HB(Fr(1, 2))
rec("B8", hb44[0] > 0 and hb50[0] <= 0 <= hb50[1], "H_B(11/25)=%s H_B(1/2)=%s" % (show(hb44), show(hb50)))


# B9: half-endpoint function with d = d_tight(1/2) (case s >= 1/2) AND d = 16/25 (case s <= 1/2).
def HBh(m, d):
    rr = m * m + d * (1 - m) ** 2
    return add(sub(add(scal(ffun(m), Fr(2)), scal(ffun((1 - m) / 2), Fr(4))), ln_q(rr)), scal(logrho(m), Fr(2)))


okb9 = True
det = []
for d in (dt_half, Fr(16, 25)):
    R_ = [d, -2 * d, 1 + d]
    R1, R2 = pder(R_), pder(pder(R_))
    N4 = padd(pmul(padd(pmul(R2, R_), pscal(pmul(R1, R1), -1)), [Fr(1), Fr(0), Fr(-1)]), pscal(pmul(R_, R_), -4))
    b4 = bernstein(N4, Fr(11, 25), Fr(1, 2))
    v1, v2 = HBh(Fr(11, 25), d), HBh(Fr(1, 2), d)
    okb9 = okb9 and all(x > 0 for x in b4) and v1[0] > 0 and v2[0] > 0
    det.append("d=%s: bern_min=%.3e H(11/25)>%.5f H(1/2)>%.5f" % (d, float(min(b4)), v1[0] / ONE, v2[0] / ONE))
rec("B9", okb9, "; ".join(det))

# ---------------------------------------------------------------- Orlicz obstruction (Theorem 2 of package)
def orlicz_fail(a1, a3, q1, q3):
    # a = (a1,a1,a3), R = rho(a1) F(a); ||a||_Gamma > R if phi(q_j) < a_j/R with 2q1+q3 = 1.
    if 2 * a1 + a3 != 1 or 2 * q1 + q3 != 1:
        return False, 0
    logR = add(logrho(a1), add(scal(ffun(a1), Fr(2)), ffun(a3)))
    m1 = sub(sub(ln_q(a1), logR), lphi(q1))
    m3 = sub(sub(ln_q(a3), logR), lphi(q3))
    return m1[0] > 0 and m3[0] > 0, min(m1[0], m3[0])


okc = True
det = []
for (a1, a3, q) in ((Fr(12, 25), Fr(1, 25), WIT_048), (Fr(47, 100), Fr(6, 100), (Fr(2411, 5000), Fr(89, 2500))),
                    (Fr(49, 100), Fr(2, 100), (Fr(2473, 5000), Fr(27, 2500)))):
    ok, mg = orlicz_fail(a1, a3, q[0], q[1])
    okc = okc and ok
    det.append("m=%s margin>%.2e" % (a1, mg / ONE))
rec("T2a", okc, "Orlicz bound ||a||_Gamma <= rho(m)F(a) FAILS at " + ", ".join(det))
sq2 = exp_iv((LN2[0] // 2, cdiv(LN2[1], 2)))
e1 = exp_pt(ONE)
brk = sub(sub(fx(Fr(3, 2)), gE), (LN2[0] // 2, cdiv(LN2[1], 2)))
slope = add(div(scal(mul(sq2, brk), Fr(2)), e1), sub(sub(scal(gE, Fr(2)), LN2), (ONE, ONE)))
rec("T2b", slope[0] > fx(Fr(608, 10000))[1], "slope S_GS - S_rho = %s" % show(slope))

# ---------------------------------------------------------------- 3-support asymptotic: rigorous LOWER bounds
def lam3(q):
    p1 = (1 - q) / 2
    t = add(scal(ln_q(1 / q), q), scal(ln_q((1 + q) / (2 * q)), q))
    t = add(t, scal(LN2, p1))
    t = add(t, scal(ln_q(2 / (1 - q)), 2 * p1))
    t = add(t, scal(ln_q((1 + q) / (1 - q)), p1))
    return scal(t, Fr(1, 3))


def lam_enum(p):
    """Lambda(p) by enumeration of the n! orders (exact rationals inside logs)."""
    tot = (0, 0)
    n = len(p)
    for perm in itertools.permutations(range(n)):
        for idx, j in enumerate(perm):
            if p[j] > 0:
                tot = add(tot, scal(ln_q(sum(p[i] for i in perm[idx:]) / p[j]), p[j]))
    return scal(tot, Fr(1, math.factorial(n)))


qq = Fr(37, 1000)
l_a, l_b = lam3(qq), lam_enum([(1 - qq) / 2, (1 - qq) / 2, qq])
rec("T3a", abs(l_a[0] - l_b[0]) < 2 ** -60 * ONE, "closed form of Lambda((1-q)/2,(1-q)/2,q) matches enumeration")
inv_sq2 = inv(sq2)
det = []
ok3 = True
for eps, q, thr in ((Fr(1, 10), Fr(37, 1000), Fr(5622, 10000)), (Fr(1, 100), Fr(1189, 10 ** 6), Fr(5606, 10000)),
                    (Fr(1, 1000), Fr(37606, 10 ** 9), Fr(5605, 10000))):
    obj = add(lam3(q), add(scal(neg(LN2), 1 - q), scal(ln_q(eps), q)))
    Rlb = exp_iv(obj)[0]
    e15 = math.isqrt(eps.numerator ** 3 * 10 ** 40 // eps.denominator ** 3)  # floor(eps^1.5 * 1e20)
    coef_lb = Fr(Rlb - inv_sq2[1], ONE) / Fr(e15 + 1, 10 ** 20)
    ok3 = ok3 and coef_lb > thr
    det.append("eps=%s coef>%.5f" % (eps, float(coef_lb)))
rec("T3b", ok3, "(R(1/2,1/2,eps)-2^-1/2)/eps^1.5 lower bounds: " + "; ".join(det) + " (target 2^(3/4)/3=0.56060)")
# 2-support: per of 2x2 circulant and R(a1,a2)^2 = a1^2+a2^2 at Gibbs optimum p1 = a1^2/(a1^2+a2^2)
ok2 = True
for a1, a2 in ((Fr(3, 4), Fr(1, 4)), (Fr(7, 10), Fr(3, 10)), (Fr(5, 9), Fr(4, 9))):
    s2 = a1 * a1 + a2 * a2
    p1 = a1 * a1 / s2
    val = add(scal(add(scal(neg(ln_q(p1)), p1), scal(neg(ln_q(1 - p1)), 1 - p1)), Fr(1, 2)),
              add(scal(ln_q(a1), p1), scal(ln_q(a2), 1 - p1)))
    tgt = scal(ln_q(s2), Fr(1, 2))
    lam2 = lam_enum([p1, 1 - p1])
    hh = scal(add(scal(neg(ln_q(p1)), p1), scal(neg(ln_q(1 - p1)), 1 - p1)), Fr(1, 2))
    ok2 = ok2 and abs(val[0] - tgt[0]) < 2 ** -60 * ONE and abs(lam2[0] - hh[0]) < 2 ** -60 * ONE \
        and a1 * a1 + a2 * a2 == s2
rec("T3c", ok2, "2-support: Lambda = H/2 and log R(a1,a2) = (1/2)log(a1^2+a2^2)")

# ---------------------------------------------------------------- C_3 (Open Problem 3)
def per3(A):
    return sum(A[0][s[0]] * A[1][s[1]] * A[2][s[2]] for s in itertools.permutations(range(3)))


x, y = Fr(67, 100), Fr(33, 200)
Astar = [[x, y, y], [y, x, y], [y, y, x]]
pA = per3(Astar)
lF = add(scal(ffun(x), Fr(3)), scal(ffun(y), Fr(6)))
rat = exp_iv(sub(ln_q(pA), lF))
rec("C3a", pA == Fr(728939, 2000000) and rat[0] > fx(C3_LO)[1] and rat[1] < fx(Fr(269578, 100000))[0],
    "per(A*)=%s ratio per/F=%s" % (pA, show(rat)))
rows = [(Fr(1, 2), Fr(1, 2), Fr(0)), (Fr(1, 2), Fr(0), Fr(1, 2)), (Fr(0), Fr(1, 2), Fr(1, 2))]
mx = max(per3(list(t)) for t in itertools.product(rows, repeat=3))
d0 = Fr(3, 100)
per_ub = Fr(1, 4) + 3 * d0 * (1 + d0) ** 2 / 2
F_lb = Fr(1, 8) * (1 - 3 * d0)
e_inv = inv(e1)
rec("C3b", mx == Fr(1, 4) and (per_ub / F_lb) ** 2 < 8 and per_ub / F_lb < Fr(262, 100)
    and fx((1 + d0) / 2)[1] < ONE - e_inv[1],
    "27 extreme matrices max per=%s; ball bound per/F <= %.5f < 2^1.5" % (mx, float(per_ub / F_lb)))
gap = Fr(2, 10 ** 6) * d0 ** 4
rec("C3c", gap == Fr(81, 5 * 10 ** 13), "Prop 8.1 outside-ball exponent 2e-6*d0^4 = %s (exact; corrects earlier 81/(5*10^11) to 81/(5*10^13))" % gap)

print("\n".join(LINES))
print("SUMMARY fails=%d %s" % (len(FAILS), " ".join(FAILS)))
sys.exit(1 if FAILS else 0)
