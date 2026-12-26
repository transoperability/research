"""Independent exact checker: hyperbolic budget clinching note (arXiv:2612.39433v1 follow-up).

Re-derives, in exact rational arithmetic, every claim of the audited note that can be
machine-checked, and records the ones that FAIL as stated.  Uses only fractions,
itertools, sys, math.  No command-line arguments.  Exit code 0 iff every check gives
the expected verdict; set MUT to 1..26 to run a mutation (each must exit 1).

Model (Ha, PDF pp. 2-4; Devanur-Ha-Hartline 2013): n agents, sorted values, common
budget B = 1, position weights w, EFO^W benchmark, clinching run at virtual budget alpha,
averaged mechanism H_mu with unit-mean mu.
"""
import sys
import math
import itertools
from fractions import Fraction as F

MUT = 0
SCALE = 10 ** 40
results = []


def rec(name, ok, expect=True):
    good = (ok == expect)
    results.append(good)
    tag = "OK " if good else "BAD"
    sys.stdout.write(tag + " " + name + " -> " + ("holds" if ok else "fails") + (
        "" if expect else " (expected: fails)") + "\n")


def rdown(x):
    return F(math.floor(x * SCALE), SCALE)


def rup(x):
    return F(math.ceil(x * SCALE), SCALE)


# ---------- rigorous constants ----------
def e_interval(N=40):
    s = F(0)
    fact = 1
    for k in range(N + 1):
        if k > 0:
            fact *= k
        s += F(1, fact)
    return s, s + F(2, fact * (N + 1))


def ln_iv(x, m=60):
    """rigorous (lo, hi) for ln(x), x rational > 0 (atanh series, outward rounding)"""
    if x == 1:
        return F(0), F(0)
    if x < 1:
        lo, hi = ln_iv(1 / x, m)
        return -hi, -lo
    y = (x - 1) / (x + 1)
    y2 = y * y
    slo = F(0)
    shi = F(0)
    plo = rdown(y)
    phi = rup(y)
    for k in range(m):
        slo += plo / (2 * k + 1)
        shi += phi / (2 * k + 1)
        plo = rdown(plo * y2)
        phi = rup(phi * y2)
    hi = 2 * shi + 2 * phi / ((2 * m + 1) * (1 - y2))
    return rdown(2 * slo), rup(hi)


def exp_neg_iv(x, N=40):
    """rigorous (lo, hi) for exp(-x), 0 <= x <= 1, alternating series"""
    s = F(0)
    term = F(1)
    for k in range(N + 1):
        s += term
        term = term * (-x) / (k + 1)
    a, b = s, s + term
    return (min(a, b), max(a, b))


E_LO, E_HI = e_interval()


# interval helpers
def iadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def isub(a, b):
    return (a[0] - b[1], a[1] - b[0])


def imul(a, b):
    c = [a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1]]
    return (rdown(min(c)), rup(max(c)))


def idiv(a, b):
    if not b[0] > 0:
        return (F(-10 ** 9), F(10 ** 9))
    return imul(a, (rdown(1 / b[1]), rup(1 / b[0])))


def iln(a):
    return (ln_iv(a[0])[0], ln_iv(a[1])[1])


def pt(x):
    return (F(x), F(x))


B_IV = (rdown(1 / (E_HI - 2)), rup(1 / (E_LO - 2)))
A_IV = iadd(pt(1), B_IV)


# ---------- Claim A: Theorem 1 prefix-average identity and chain ----------
def claim_A():
    ok_id = True
    ok_chain = True
    seq = 7
    for n in range(2, 13):
        for trial in range(25):
            seq = (seq * 1103515245 + 12345) % (2 ** 31)
            xs = sorted([F((seq >> (3 * i)) % 97 + 1, 97) for i in range(n)], reverse=True)
            seq = (seq * 1103515245 + 12345) % (2 ** 31)
            vs = sorted([F((seq >> (2 * i)) % 53, 7) for i in range(n)], reverse=True)
            v = [None] + vs
            x = [None] + xs
            xb = [None] + [sum(xs[:k], F(0)) / k for k in range(1, n + 1)]
            pmin = sum(v[j + 1] * (x[j] - x[j + 1]) for j in range(1, n))
            t1 = sum(v[k + 1] * (xb[k] - xb[k + 1]) for k in range(1, n))
            last = x[n] if MUT != 1 else x[n - 1]
            t2 = v[n] * (xb[n] - last)
            fac = (lambda k: k - 1) if MUT != 2 else (lambda k: k)
            t3 = sum(fac(k) * (v[k] - v[k + 1]) * (xb[k - 1] - xb[k]) for k in range(2, n))
            if pmin != t1 + t2 + t3 or t2 < 0 or t3 < 0:
                ok_id = False
            gam = (1 - F(1, n)) if MUT != 3 else (1 - F(2, n))
            if t1 > gam * pmin:
                ok_chain = False
        # sharp instance x*=(1,0..0), v2..vn=1
        xs = [F(1)] + [F(0)] * (n - 1)
        xb = [None] + [F(1, k) for k in range(1, n + 1)]
        t1 = sum(xb[k] - xb[k + 1] for k in range(1, n))
        gam = (1 - F(1, n)) if MUT != 3 else (1 - F(2, n))
        if t1 > gam * 1:
            ok_chain = False
    ok_tel = all(j * sum((F(1, k * (k + 1)) for k in range(j, n)), F(0)) == 1 - F(j, n) - (F(1, n) if MUT == 4 else 0)
                 for n in range(2, 40) for j in range(1, n))
    rec("A1 three-term prefix-average identity (n=2..12, 275 exact instances)", ok_id)
    rec("A2 sum v_{k+1}(xbar_k-xbar_{k+1}) <= (1-1/n) p1min, sharp at x*=(1,0,..)", ok_chain)
    rec("A3 j*sum_{k=j}^{n-1} 1/(k(k+1)) = 1-j/n (n<40)", ok_tel)


# ---------- Claim B: finite-n constants ----------
def claim_B():
    # table: n, unmodified-bound (ratio upper), optimal finite-n bound (ratio upper)
    table = [(2, F(130849, 100000), F(127075, 100000)), (3, F(138851, 100000), F(137011, 100000)),
             (4, F(143230, 100000), F(142145, 100000)), (10, F(151850, 100000), F(151661, 100000))]
    if MUT == 5:
        table[0] = (2, F(130849, 100000), F(127074, 100000))
    if MUT == 6:
        table[1] = (3, F(138849, 100000), F(137011, 100000))
    ok = True
    einv = (1 / E_HI, 1 / E_LO)
    for n, unm, opt in table:
        g = 1 - F(1, n)
        lo, hi = exp_neg_iv(g)
        fac_opt_lo = (1 - hi) / g
        fac_unm_lo = 1 - einv[1] + (1 - 2 * einv[1]) / n
        if not (1 / fac_opt_lo <= opt and 1 / fac_unm_lo <= unm):
            ok = False
        # parameter identity: E=e^g, b=g/(E-1-g), A=g(1+b): (A+b)/b=E, A/(g(A+b))=(1-1/E)/g
        for E in (F(17, 10), F(19, 8), F(13, 4)):
            b = g / (E - 1 - g)
            A = g * (1 + b) if MUT != 7 else g * (1 + 2 * b)
            if (A + b) / b != E or A / (g * (A + b)) != (1 - 1 / E) / g:
                ok = False
    rec("B1 finite-n factors: n=2,3,4,10 bounds 1.30849/1.27075, 1.38851/1.37011, 1.43230/1.42145, 1.51850/1.51661", ok)
    # n = 20 table entries in the note: 1.54944 (unmodified) and 1.54896 (optimal): check true values
    g = F(19, 20)
    lo, hi = exp_neg_iv(g)
    opt20_lo, opt20_hi = 1 / ((1 - lo) / g), 1 / ((1 - hi) / g)
    unm20_lo = 1 / (1 - 1 / E_HI + (1 - 2 / E_HI) / 20)
    unm20_hi = 1 / (1 - 1 / E_LO + (1 - 2 / E_LO) / 20)
    claim_opt = F(154896, 100000) if MUT != 8 else F(154911, 100000)
    claim_unm20 = F(154944, 100000) if MUT != 8 else F(154959, 100000)
    unm10_hi = 1 / (1 - 1 / E_LO + (1 - 2 / E_LO) / 10)
    unm4_hi = 1 / (1 - 1 / E_LO + (1 - 2 / E_LO) / 4)
    note_ok = opt20_hi <= claim_opt and unm20_hi <= claim_unm20 and unm10_hi <= (F(151845, 100000) if MUT != 8 else F(151850, 100000)) and unm4_hi <= (F(143222, 100000) if MUT != 8 else F(143230, 100000))
    rec("B2 note's table entries n=20 (<=1.54896, <=1.54944) n=10 (<=1.51845), n=4 (<=1.43222) unmodified are valid upper bounds", note_ok, expect=False)
    sys.stdout.write("   n=20 true optimal-factor ratio in [%s, %s]; unmodified in [%s, %s]\n" % (
        str(float(opt20_lo))[:9], str(float(opt20_hi))[:9], str(float(unm20_lo))[:9], str(float(unm20_hi))[:9]))


# ---------- Claim C: generalized Prop 3.2 (c-family) ----------
def I_c(c):
    c = F(c)
    a1 = c / (1 - c)
    a2 = 1 / (1 - c)
    b = B_IV
    t1 = imul(pt(c), iln(idiv(iadd(pt(a1), b), b)))
    t2 = imul(pt(1 - c), isub(pt(a2 - a1), imul(b, iln(idiv(iadd(pt(a2), b), iadd(pt(a1), b))))))
    t3 = iln(idiv(iadd(A_IV, b), iadd(pt(a2), b)))
    if not (a2 <= A_IV[0]):
        return None
    return iadd(iadd(t1, t2), t3)


def claim_C():
    half = I_c(F(1, 2))
    best = I_c(F(4705, 10000) if MUT != 9 else F(1, 2))
    ok_ha = ((F(636949, 10 ** 6) if MUT != 23 else F(636950, 10 ** 6)) < half[0] and half[1] < F(636950, 10 ** 6) and
             F(156998, 100000) < 1 / half[1] and 1 / half[0] < F(156999, 100000))
    rec("C1 Ha Prop 3.2 limit fraction 0.636949.. and ratio 1.56998.. (PDF p.8)", ok_ha)
    thr = F(1570963, 10 ** 6) if MUT != 10 else F(1570964, 10 ** 6)
    ok_c = best[1] < half[0] and 1 / best[1] > thr and 1 / best[0] < F(1570964, 10 ** 6)
    rec("C2 c=4705/10000 gives ratio in (1.570963, 1.570964) > 1.569983 (c=1/2)", ok_c)
    # interior: neighbours do worse (larger fraction) than 4705/10000
    nb = [F(46, 100), F(48, 100)] if MUT != 11 else [F(4708, 10000)]
    ok_int = all(I_c(c)[0] > best[1] for c in nb)
    rec("C3 c=0.46 and c=0.48 both give smaller ratio than c=0.4705", ok_int)


# ---------- Claim D: K2 family, Theorem 2(ii) ----------
INST = [(F(1, 4), F(0), 1357), (F(7, 25), F(0), 2031), (F(2, 5), F(0), 50), (F(57, 100), F(0), 1220),
        (F(29, 50), F(0), 4063), (F(2, 3), F(1, 3), 509), (F(19, 25), F(19, 50), 707),
        (F(43, 50), F(129, 200), 63)]
MU0 = F(8761989, 22010000)
LAM = F(503, 2000)


def U(r, be, a, cap):
    a1 = (1 - be) * r / (1 - r)
    a2 = (1 - be) / (1 - r)
    if a <= be:
        return r if be == 0 else r * a / be
    if a <= a1:
        return r
    if a <= a2 or not cap:
        return (1 - r) * a / (1 - be)
    return F(1)


def bps_of(inst):
    s = set([F(0)])
    for r, be, _ in inst:
        s |= set([be, (1 - be) * r / (1 - r), (1 - be) / (1 - r)])
    return sorted(s)


def claim_D():
    bps = bps_of(INST)
    # D1: the note's certificate, with every curve capped at 1 (as the note does), holds
    ok_cap = all(sum(F(q, 10000) * U(r, be, a, True) for r, be, q in INST) <= MU0 + LAM * a for a in bps)
    ok_cap = ok_cap and MU0 + LAM == F(893594, 1375625) and sum(q for _, _, q in INST) == 10000
    rec("D1 note's 8-curve dual inequality with all curves capped at 1 (its arithmetic)", ok_cap)
    # D2: true normalised curve for beta>0 instances is NOT capped (x1* = a -> 0, x1^alpha -> 1):
    capflag = (lambda be: be == 0) if MUT != 12 else (lambda be: True)
    ok_unc = all(sum(F(q, 10000) * U(r, be, a, capflag(be)) for r, be, q in INST) <= MU0 + LAM * a for a in bps)
    a_bad = F(100, 43)
    gap = MU0 + LAM * a_bad - sum(F(q, 10000) * U(r, be, a_bad, capflag(be)) for r, be, q in INST)
    rec("D2 same certificate with correct (uncapped) beta>0 tails, all 19 breakpoints", ok_unc, expect=False)
    sys.stdout.write("   slack at alpha=100/43: %s (negative = violated)\n" % (str(float(gap))[:10]))
    # D3: explicit unit-mean mu beating 893594/1375625 on all 8 corrected curves
    pts = [F(1, 200), F(8, 25), F(19, 50), F(129, 200), F(267, 200), F(279, 200), F(83, 50), F(471, 200), F(119, 50)]
    w = [16566, 4443, 16424, 14429, 6931, 14718, 13299, 12238, 952]
    w[0] += 100000 - sum(w)
    if MUT == 13:
        pts[-1] = F(5, 1)
    mu = [F(x, 100000) for x in w]
    mean = sum(m * a for m, a in zip(mu, pts))
    vals = [sum(m * U(r, be, a, be == 0) for m, a in zip(mu, pts)) for r, be, _ in INST]
    ok_mu = (sum(mu) == 1 and min(mu) >= 0 and mean <= 1 and min(vals) > F(893594, 1375625))
    rec("D3 explicit 9-point mu, mean<=1, min over 8 corrected curves > 893594/1375625", ok_mu)
    sys.stdout.write("   min_m E_mu[U_m] = %s -> family bound <= %s\n" % (
        str(float(min(vals)))[:10], str(float(1 / min(vals)))[:8]))
    # D4: corrected certificate on the same 8 curves
    q2 = [8651, 23433, 3154, 4602, 46949, 3244, 8153, 1814]
    lam2 = F(6303, 25000)
    mu02 = F(1195253, 3000000)
    if MUT == 14:
        mu02 = F(1195252, 3000000)
    inst2 = [(r, be, q) for (r, be, _), q in zip(INST, q2)]
    phi = lambda a: sum(F(q, 100000) * U(r, be, a, be == 0) for r, be, q in inst2)
    ok_bp = all(phi(a) <= mu02 + lam2 * a for a in bps) and sum(q2) == 100000
    last = bps[-1]
    ok_tail = phi(last + 1) - phi(last) <= lam2 and all(phi(last + k + 1) - phi(last + k) == phi(last + 1) - phi(last) for k in range(1, 5))
    bound = 1 / (mu02 + lam2)
    thr = F(15371, 10000) if MUT != 15 else F(15373, 10000)
    rec("D4 corrected certificate: Phi<=mu0+lam*alpha at all breakpoints + tail slope<=lam; ratio %s > %s" % (
        str(float(bound))[:8], str(float(thr))), ok_bp and ok_tail and bound > thr)


# ---------- Claim E: three-point measure and tiny tail ----------
def claim_E():
    ok = True
    pts3 = (0, 1, 2) if MUT != 16 else (0, 1, 3)
    for k in range(0, 601):
        c = 1 - F(k, 600)
        s3 = sum(min(F(1), max(c, (1 - c) * a)) for a in pts3) / 3
        if s3 < F(2, 3) or (c <= (F(2, 3) if MUT != 24 else F(3, 4)) and s3 != F(2, 3)):
            ok = False
    rec("E1 mu3=(d0+d1+d2)/3 gives exactly 2/3 on 1-tier curves for c<=2/3, >=2/3 for all c", ok)
    # tiny-tail instance v=(H,2,2,eps..), single item, B=1. B_1=v2=2, B_2=v3/2=1, B_3=eps/3.
    # (F3): alpha <= v_kappa * x1.  alpha=1 -> kappa=3 -> x1>=1/2 ; alpha=2 -> kappa=2 -> x1>=1.
    v = [None, F(10 ** 6), F(2), F(2)] + [F(1, 200)] * 197
    n = len(v) - 1
    Bt = [None] + [v[j + 1] / j for j in range(1, n)] + [F(0)]
    Bt[1] = v[2]

    def kappa(al):
        for j in range(1, n + 1):
            if Bt[j] < al:
                return j
        return n
    x1_lb = {}
    for al in (F(1), F(2)):
        kp = kappa(al)
        x1_lb[al] = min(F(1), al / v[kp])
    xbar_lb = (F(0) + x1_lb[F(1)] + x1_lb[F(2)]) / 3
    # any EF-feasible x*: 2(x1-x3) <= p1min <= 1 and x1+2x3 <= 1  => x1* <= 2/3
    x1star_ub = F(2, 3) if MUT != 26 else F(1)
    frac_lb = xbar_lb / x1star_ub
    claim = F(7, 12) if MUT != 17 else F(4, 5)
    rec("E2 note's tiny-tail collapse: welfare fraction of mu3 <= 7/12 (ratio 12/7)", frac_lb <= claim, expect=False)
    sys.stdout.write("   (F3) lower bounds: x1(1)>=%s, x1(2)>=%s; fraction >= %s (ratio <= %s)\n" % (
        x1_lb[F(1)], x1_lb[F(2)], frac_lb, 1 / frac_lb))
    rec("E3 corrected: fraction >= 3/4 (ratio <= 4/3 < e/(e-1))", frac_lb >= (F(3, 4) if MUT != 25 else F(4, 5)) and 1 / frac_lb < F(1582, 1000))


# ---------- Claim F: Farkas certificates, n=2 single item ----------
def efo(va, vb):
    if vb <= 1:
        return va
    return vb / 2 + va / 2 + va / (2 * vb) - F(1, 2)


def farkas(vs, feas, mono, br, welf):
    K = len(vs)
    C = [[F(0)] * K for _ in range(K)]
    rhs = F(0)
    for a, b, w in feas:          # x_ab + x_ba <= 1
        C[a][b] += w
        C[b][a] += w
        rhs += w
    for a, b, w in mono:          # x_ab - x_{a+1,b} <= 0
        C[a][b] += w
        C[a + 1][b] -= w
    for col, w in br:             # sum_{i>=1} v_{i-1}(x_{i,col}-x_{i-1,col}) <= 1
        for i in range(1, K):
            C[i][col] += w * vs[i - 1]
            C[i - 1][col] -= w * vs[i - 1]
        rhs += w
    lhs = F(0)
    for a, b, w in welf:          # v_a x_ab + v_b x_ba >= c*EFO(v_a, v_b), a >= b
        C[a][b] -= w * vs[a]
        C[b][a] -= w * vs[b]
        lhs += w * efo(vs[a], vs[b])
    nonneg = all(C[i][j] >= 0 for i in range(K) for j in range(K))
    ordered = all(a >= b for a, b, _ in welf) and all(vs[i] < vs[i + 1] for i in range(K - 1)) and vs[0] == 0
    return nonneg and ordered, lhs / rhs


K6_VS = [F(x) for x in (0, 1, 2, 4, 8, 1000)]
K6_FEAS = [(1, 3, 61453), (1, 4, 105348), (2, 3, 92180), (2, 4, 122906),
           (3, 3, 46090), (3, 4, 184360), (3, 5, 1481), (4, 4, 184358), (4, 5, 5947)]
K6_BR = [(3, 46090), (4, 92179)]
K6_WELF = [(3, 1, 15363), (3, 2, 23045), (4, 1, 13168), (4, 2, 15363), (5, 3, 370), (5, 4, 743)]


def claim_F(k39):
    feas = list(K6_FEAS)
    if MUT == 18:
        feas[0] = (1, 3, 61452)
    ok6, r6 = farkas(K6_VS, feas, [], K6_BR, K6_WELF)
    thr6 = F(10607, 10000) if MUT != 19 else F(10608, 10000)
    rec("F1 K=6 grid {0,1,2,4,8,1000}: all 36 reduced costs >= 0, ratio %s > %s" % (str(float(r6))[:8], str(float(thr6))),
        ok6 and r6 > thr6)
    vs, feas39, mono39, br39, welf39 = k39
    vs = [F(x, 20) for x in vs]
    br39 = [list(t) for t in br39]
    if MUT == 20:
        br39 = br39[1:]
    mono39 = [tuple(t) for t in mono39]
    if MUT == 21:
        mono39 = mono39[1:]
    ok39, r39 = farkas(vs, [tuple(t) for t in feas39], mono39, [tuple(t) for t in br39], [tuple(t) for t in welf39])
    thr39 = F(110185, 100000) if MUT != 22 else F(110186, 100000)
    rec("F2 K=39 grid: all 1521 reduced costs >= 0, ratio %s > %s" % (str(float(r39))[:9], str(float(thr39))),
        ok39 and r39 > thr39)


# K = 39 dual data copied from the audited package (data only; checked here from scratch)
K39_VS20 = [0, 6, 8, 10, 12, 14, 16, 18, 20, 24, 29, 35, 41, 50, 60, 72, 86, 103, 124, 149, 178, 214, 257, 308, 370, 444, 532, 639, 767, 920, 1104, 1325, 1590, 1908, 2290, 2747, 3297, 3956, 40000]
K39_FEAS = [[1, 9, 205419], [1, 10, 242819], [1, 11, 278910], [1, 12, 270713], [1, 13, 393915], [1, 14, 427957], [1, 15, 504210], [1, 16, 579667], [1, 17, 695276], [1, 18, 849965], [1, 19, 1003307], [2, 9, 77032], [2, 10, 88649], [2, 11, 99857], [2, 12, 95707], [2, 13, 137558], [2, 14, 148140], [2, 15, 173323], [2, 16, 198179], [2, 17, 236638], [2, 18, 288207], [2, 19, 339178], [3, 9, 88037], [3, 10, 97980], [3, 11, 107846], [3, 12, 101882], [3, 13, 144436], [3, 14, 154065], [3, 15, 178914], [3, 16, 203392], [3, 17, 241727], [3, 18, 293263], [3, 19, 344059], [4, 9, 102710], [4, 10, 109507], [4, 11, 117223], [4, 12, 108909], [4, 13, 152038], [4, 14, 160485], [4, 15, 184878], [4, 16, 208890], [4, 17, 247041], [4, 18, 298500], [4, 19, 349085], [5, 9, 123251], [5, 10, 124108], [5, 11, 128387], [5, 12, 116976], [5, 13, 160484], [5, 14, 167461], [5, 15, 191254], [5, 16, 214692], [5, 17, 252593], [5, 18, 303927], [5, 19, 354255], [6, 9, 154065], [6, 10, 143201], [6, 11, 141901], [6, 12, 126334], [6, 13, 169925], [6, 14, 175074], [6, 15, 198083], [6, 16, 220827], [6, 17, 258397], [6, 18, 309555], [6, 19, 359582], [7, 9, 205419], [7, 10, 169237], [7, 11, 158596], [7, 12, 137318], [7, 13, 180545], [7, 14, 183411], [7, 15, 205420], [7, 16, 227321], [7, 17, 264479], [7, 18, 315396], [7, 19, 365073], [8, 10, 206846], [8, 11, 179742], [8, 12, 150397], [8, 13, 192581], [8, 14, 192580], [8, 15, 213320], [8, 16, 234209], [8, 17, 270850], [8, 18, 321464], [8, 19, 370730], [9, 9, 77033], [9, 10, 128387], [9, 11, 154065], [9, 12, 154065], [9, 13, 231097], [9, 14, 256774], [9, 15, 308129], [9, 16, 359484], [9, 17, 436516], [9, 18, 539225], [9, 19, 641935], [9, 38, 2297], [10, 10, 80242], [10, 11, 192581], [10, 12, 192581], [10, 13, 288871], [10, 14, 320968], [10, 15, 385161], [10, 16, 449354], [10, 17, 545644], [10, 18, 674031], [10, 19, 802418], [10, 21, 1], [10, 38, 3641], [11, 11, 115549], [11, 12, 231097], [11, 13, 346645], [11, 14, 385161], [11, 15, 462193], [11, 16, 539225], [11, 17, 654773], [11, 18, 808838], [11, 19, 962902], [11, 22, 1], [11, 24, 1], [11, 38, 5131], [12, 12, 115549], [12, 13, 346645], [12, 14, 385161], [12, 15, 462193], [12, 16, 539225], [12, 17, 654773], [12, 18, 808838], [12, 19, 962902], [12, 22, 1], [12, 24, 1], [12, 38, 5888], [13, 13, 259984], [13, 14, 577742], [13, 15, 693290], [13, 16, 808838], [13, 17, 982160], [13, 18, 1213257], [13, 19, 1444353], [13, 20, 1], [13, 21, 1], [13, 22, 1], [13, 23, 2], [13, 24, 2], [13, 25, 1], [13, 26, 2], [13, 27, 2], [13, 28, 2], [13, 29, 4], [13, 30, 3], [13, 31, 5], [13, 32, 5], [13, 33, 5], [13, 34, 8], [13, 35, 7], [13, 36, 10], [13, 37, 11], [13, 38, 11596], [14, 14, 320968], [14, 15, 770322], [14, 16, 898709], [14, 17, 1091289], [14, 18, 1348063], [14, 19, 1604837], [14, 20, 2], [14, 21, 1], [14, 22, 2], [14, 23, 1], [14, 24, 2], [14, 25, 2], [14, 26, 3], [14, 27, 3], [14, 28, 4], [14, 29, 4], [14, 30, 4], [14, 31, 6], [14, 32, 7], [14, 33, 9], [14, 34, 9], [14, 35, 11], [14, 36, 14], [14, 37, 16], [14, 38, 15085], [15, 15, 462193], [15, 16, 1078450], [15, 17, 1309546], [15, 18, 1617675], [15, 19, 1925803], [15, 38, 20697], [16, 16, 629096], [16, 17, 1527804], [16, 18, 1887287], [16, 19, 2246770], [16, 20, 1], [16, 22, 1], [16, 24, 1], [16, 25, 1], [16, 26, 1], [16, 27, 1], [16, 28, 1], [16, 29, 1], [16, 30, 1], [16, 31, 2], [16, 33, 2], [16, 34, 2], [16, 35, 2], [16, 36, 2], [16, 37, 3], [16, 38, 29238], [17, 17, 927595], [17, 18, 2291706], [17, 19, 2728221], [17, 38, 41978], [18, 18, 1415466], [18, 19, 3370155], [18, 21, 1], [18, 22, 1], [18, 23, 1], [18, 24, 1], [18, 25, 1], [18, 26, 1], [18, 27, 1], [18, 28, 1], [18, 29, 1], [18, 30, 1], [18, 31, 2], [18, 32, 2], [18, 33, 2], [18, 34, 3], [18, 35, 3], [18, 36, 3], [18, 37, 4], [18, 38, 62461], [19, 19, 2006045], [19, 38, 90009]]
K39_MONO = [[8, 9, 51355], [20, 9, 744644], [21, 9, 1669029], [22, 9, 2773156], [23, 9, 4082702], [24, 9, 5674699], [25, 9, 7574824], [26, 9, 9834433], [27, 9, 12581911], [28, 9, 15868615], [29, 9, 19797253], [30, 9, 24521889], [31, 9, 30196588], [32, 9, 37001091], [33, 9, 45166495], [34, 9, 54975250], [35, 9, 66709808], [36, 9, 80832362], [37, 9, 97753749], [20, 10, 930805], [21, 10, 2086286], [22, 10, 3466445], [23, 10, 5103377], [24, 10, 7093374], [25, 10, 9468530], [26, 10, 12293041], [27, 10, 15727389], [28, 10, 19835769], [29, 10, 24746566], [30, 10, 30652361], [31, 10, 37745734], [32, 10, 46251363], [33, 10, 56458118], [34, 10, 68719062], [35, 10, 83387260], [36, 10, 101040452], [37, 10, 122192186], [20, 11, 1116966], [21, 11, 2503544], [22, 11, 4159734], [23, 11, 6124053], [24, 11, 8512048], [25, 11, 11362236], [26, 11, 14751649], [27, 11, 18872867], [28, 11, 23802922], [29, 11, 29695879], [30, 11, 36782833], [31, 11, 45294881], [32, 11, 55501636], [33, 11, 67749742], [34, 11, 82462875], [35, 11, 100064712], [36, 11, 121248543], [37, 11, 146630624], [20, 12, 1116966], [21, 12, 2503544], [22, 12, 4159734], [23, 12, 6124053], [24, 12, 8512048], [25, 12, 11362236], [26, 12, 14751649], [27, 12, 18872867], [28, 12, 23802922], [29, 12, 29695879], [30, 12, 36782833], [31, 12, 45294881], [32, 12, 55501636], [33, 12, 67749742], [34, 12, 82462875], [35, 12, 100064712], [36, 12, 121248543], [37, 12, 146630624], [20, 13, 1675448], [21, 13, 3755315], [22, 13, 6239601], [23, 13, 9186079], [24, 13, 12768072], [25, 13, 17043355], [26, 13, 22127474], [27, 13, 28309301], [28, 13, 35704384], [29, 13, 44543818], [30, 13, 55174250], [31, 13, 67942322], [32, 13, 83252454], [33, 13, 101624613], [34, 13, 123694312], [35, 13, 150097069], [36, 13, 181872814], [37, 13, 219945935], [20, 14, 1861609], [21, 14, 4172573], [22, 14, 6932890], [23, 14, 10206755], [24, 14, 14186747], [25, 14, 18937061], [26, 14, 24586082], [27, 14, 31454779], [28, 14, 39671537], [29, 14, 49493131], [30, 14, 61304722], [31, 14, 75491469], [32, 14, 92502727], [33, 14, 112916236], [34, 14, 137438125], [35, 14, 166774521], [36, 14, 202080905], [37, 14, 244384373], [20, 15, 2233931], [21, 15, 5007087], [22, 15, 8319468], [23, 15, 12248106], [24, 15, 17024097], [25, 15, 22724473], [26, 15, 29503299], [27, 15, 37745734], [28, 15, 47605845], [29, 15, 59391758], [30, 15, 73565666], [31, 15, 90589763], [32, 15, 111003272], [33, 15, 135499484], [34, 15, 164925750], [35, 15, 200129425], [36, 15, 242497086], [37, 15, 293261247], [20, 16, 2606253], [21, 16, 5841602], [22, 16, 9706046], [23, 16, 14289457], [24, 16, 19861446], [25, 16, 26511885], [26, 16, 34420515], [27, 16, 44036690], [28, 16, 55540152], [29, 16, 69290384], [30, 16, 85826611], [31, 16, 105688056], [32, 16, 129503818], [33, 16, 158082731], [34, 16, 192413375], [35, 16, 233484329], [36, 16, 282913267], [37, 16, 342138122], [20, 17, 3164736], [21, 17, 7093374], [22, 17, 11785913], [23, 17, 17351483], [24, 17, 24117470], [25, 17, 32193003], [26, 17, 41796340], [27, 17, 53473124], [28, 17, 67441613], [29, 17, 84138323], [30, 17, 104218027], [31, 17, 128335497], [32, 17, 157254636], [33, 17, 191957602], [34, 17, 233644812], [35, 17, 283516685], [36, 17, 343537538], [37, 17, 415453433], [20, 18, 3909380], [21, 18, 8762403], [22, 18, 14559069], [23, 18, 21434185], [24, 18, 29792169], [25, 18, 39767827], [26, 18, 51630772], [27, 18, 66055035], [28, 18, 83310228], [29, 18, 103935576], [30, 18, 128739916], [31, 18, 158532085], [32, 18, 194255726], [33, 18, 237124096], [34, 18, 288620062], [35, 18, 350226493], [36, 18, 424369900], [37, 18, 513207182], [20, 19, 4654023], [21, 19, 10431432], [22, 19, 17332225], [23, 19, 25516887], [24, 19, 35466868], [25, 19, 47342652], [26, 19, 61465205], [27, 19, 78636947], [28, 19, 99178843], [29, 19, 123732829], [30, 19, 153261804], [31, 19, 188728672], [32, 19, 231256817], [33, 19, 282290591], [34, 19, 343595312], [35, 19, 416936302], [36, 19, 505202262], [37, 19, 610960932]]
K39_BR = [[9, 513547], [10, 641934], [11, 770321], [12, 770321], [13, 1155482], [14, 1283869], [15, 1540642], [16, 1797416], [17, 2182576], [18, 2696124], [19, 3209671]]
K39_WELF = [[9, 1, 171182], [9, 2, 64193], [9, 3, 73364], [9, 4, 85591], [9, 5, 102709], [9, 6, 128387], [9, 7, 171182], [10, 1, 167461], [10, 2, 61137], [10, 3, 67572], [10, 4, 75522], [10, 5, 85591], [10, 6, 98759], [10, 7, 116715], [10, 8, 142652], [11, 1, 159377], [11, 2, 57061], [11, 3, 61626], [11, 4, 66984], [11, 5, 73364], [11, 6, 81086], [11, 7, 90626], [11, 8, 102709], [12, 1, 132055], [12, 2, 46686], [12, 3, 49698], [12, 4, 53126], [12, 5, 57061], [12, 6, 61626], [12, 7, 66984], [12, 8, 73364], [13, 1, 157566], [13, 2, 55023], [13, 3, 57774], [13, 4, 60815], [13, 5, 64193], [13, 6, 67970], [13, 7, 72218], [13, 8, 77032], [14, 1, 142652], [14, 2, 49380], [14, 3, 51355], [14, 4, 53495], [14, 5, 55820], [14, 6, 58358], [14, 7, 61137], [14, 8, 64193], [15, 1, 140058], [15, 2, 48145], [15, 3, 49698], [15, 4, 51355], [15, 5, 53126], [15, 6, 55023], [15, 7, 57061], [15, 8, 59255], [16, 1, 134806], [16, 2, 46088], [16, 3, 47300], [16, 4, 48579], [16, 5, 49928], [16, 6, 51355], [16, 7, 52865], [16, 8, 54467], [17, 1, 135005], [17, 2, 45949], [17, 3, 46937], [17, 4, 47969], [17, 5, 49047], [17, 6, 50174], [17, 7, 51355], [17, 8, 52592], [18, 1, 137091], [18, 2, 46485], [18, 3, 47300], [18, 4, 48145], [18, 5, 49020], [18, 6, 49928], [18, 7, 50870], [18, 8, 51849], [19, 1, 134672], [19, 2, 45527], [19, 3, 46182], [19, 4, 46857], [19, 5, 47551], [19, 6, 48266], [19, 7, 49003], [19, 8, 49762], [38, 9, 1914], [38, 10, 2393], [38, 11, 2872], [38, 12, 2872], [38, 13, 4310], [38, 14, 4790], [38, 15, 5749], [38, 16, 6710], [38, 17, 8151], [38, 18, 10074], [38, 19, 12001]]

def main():
    claim_A()
    claim_B()
    claim_C()
    claim_D()
    claim_E()
    claim_F((K39_VS20, K39_FEAS, K39_MONO, K39_BR, K39_WELF))
    nbad = sum(1 for g in results if not g)
    sys.stdout.write("SUMMARY checks=%d unexpected=%d MUT=%d\n" % (len(results), nbad, MUT))
    return 0 if nbad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
