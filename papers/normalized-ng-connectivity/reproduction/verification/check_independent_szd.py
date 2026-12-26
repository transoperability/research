#!/usr/bin/env python3
"""Independent exact checker for the surviving claims of a note on
Nordhaus-Gaddum problems for the normalized algebraic connectivity
(Sun-Zhang-Das, arXiv:2612.39064; Faught-Kempton-Knudson Conjecture 1).

Written from the mathematics, not from the package code.  Exact integer /
Fraction arithmetic only.  Runs with no command-line arguments.
Exit code 0 iff every check passes.

A. BFS-layer bound (replacement for Lemma 3.4):
   A1 Phi*(s) by exhaustive dynamic programming over ALL layer profiles,
      compared with the closed endpoint formula, s <= SMAX.
   A2 symbolic polynomial identities: smoothing step, two-layer linearity,
      both endpoint sum-of-squares identities, shifted-cube envelope.
B. Conjecture 1 for n >= 238 (closed-form cubic inequality).
C. Conjecture 1 for 32 <= n <= 237 (box cover + water-filling quadratic test),
   with exact (un-rounded) layer bounds scaled to integers.
D. Lemma 4.1 replacement (diam <= 3, lambda_2 <= 1/100) and the explicit
   constants / Bernstein coefficients of both large-n regimes.
E. Exhaustive exact checks n = 4, 5, 6 over all labelled graphs, using a
   d-orthogonal basis and Fraction LDL^T (no Bareiss), plus extremal graphs.
"""
import sys
import math
import itertools
from fractions import Fraction as Fr

RESULTS = []


def record(name, ok, info=""):
    RESULTS.append((name, bool(ok)))
    sys.stdout.write("CHECK %-34s %s %s\n" % (name, "PASS" if ok else "FAIL", info))


# ---------------------------------------------------------------- polynomials
def padd(p, q, c=1):
    r = dict(p)
    for k, v in q.items():
        r[k] = r.get(k, 0) + c * v
    return {k: v for k, v in r.items() if v != 0}


def pmul(p, q):
    r = {}
    for k1, v1 in p.items():
        for k2, v2 in q.items():
            k = tuple(a + b for a, b in zip(k1, k2))
            r[k] = r.get(k, 0) + v1 * v2
    return {k: v for k, v in r.items() if v != 0}


def pconst(c, nv):
    return {tuple([0] * nv): c} if c != 0 else {}


def pvar(i, nv):
    e = [0] * nv
    e[i] = 1
    return {tuple(e): 1}


def lin(coefs, const, nv):
    p = pconst(const, nv)
    for i, c in enumerate(coefs):
        if c != 0:
            p = padd(p, pvar(i, nv), c)
    return p


def ppow(p, e, nv):
    r = pconst(1, nv)
    for _ in range(e):
        r = pmul(r, p)
    return r


# ------------------------------------------------------- A. BFS layer bound
SMAX = 44


def phi_profile(prof):
    v = 1
    for r, nr in enumerate(prof, start=1):
        v += r * nr * (nr - 1)
    for r in range(1, len(prof)):
        v += (2 * r + 1) * prof[r - 1] * prof[r]
    return v


def phi_star_all(smax):
    """best[s] = max over profiles (n_1 = 1, n_r >= 1, sum = s) of Phi."""
    best = [0] * (smax + 1)
    best[1] = 1
    cur = {(1, 1): 1}  # (size of last layer, used) -> best partial value
    r = 1
    while cur:
        r += 1
        nxt = {}
        for (last, used), val in cur.items():
            for nr in range(1, smax - used + 1):
                nv = val + r * nr * (nr - 1) + (2 * r - 1) * last * nr
                key = (nr, used + nr)
                if nv > nxt.get(key, -1):
                    nxt[key] = nv
        for (last, used), val in nxt.items():
            if val > best[used]:
                best[used] = val
        cur = nxt
    return best


def phi_endpoint(s):
    if s == 1:
        return 1
    b = 1 + 3 * (s - 1) + 2 * (s - 1) * (s - 2)  # D = 2 profile (1, s-1)
    for D in range(3, s + 1):
        m = s - D + 2
        for a in (1, m - 1):
            v = (D - 2) ** 2 + D * m * (m - 1) + a * (2 * D - 2 - m)
            if v > b:
                b = v
    return b


PHI = phi_star_all(SMAX)


def check_A():
    ok = True
    for s in range(1, SMAX + 1):
        if PHI[s] != phi_endpoint(s):
            ok = False
        if not (27 * PHI[s] <= 4 * s ** 3 + 21 * s ** 2 + 27 * s):
            ok = False
        if not (16 * (4 * s ** 3 + 21 * s ** 2 + 27 * s) < (4 * s + 7) ** 3):
            ok = False
        if s >= 2 and not (PHI[s - 1] <= PHI[s]):
            ok = False
    # brute force over every composition for small s (independent of the DP)
    for s in range(1, 13):
        b = 1 if s == 1 else 0
        for j in range(0, max(s - 1, 0)):
            for cut in itertools.combinations(range(1, s - 1), j):
                pts = (0,) + cut + (s - 1,)
                prof = [1] + [pts[i + 1] - pts[i] for i in range(len(pts) - 1)]
                b = max(b, phi_profile(prof))
        if b != PHI[s]:
            ok = False
    record("A1_phi_star_dp_vs_endpoint", ok and PHI[1:11] == [1, 4, 11, 22, 37, 60, 89, 124, 171, 226],
           "Phi*(1..10)=%s" % PHI[1:11])

    # A2 symbolic identities
    nv = 4  # k, a=n_k, b=n_{k+1}, c=n_{k+2}
    k, a, b, c = (pvar(i, nv) for i in range(nv))
    one = pconst(1, nv)

    def term(coef_poly, x, y):
        return pmul(coef_poly, pmul(x, y))

    def phi_part(nk, nk1):
        # terms touching layers k, k+1 with n_{k-1} = 1, n_{k+2} = c
        t = term(padd(pmul(pconst(2, nv), k), one, -1), one, nk)          # (2k-1)*1*n_k
        t = padd(t, pmul(k, pmul(nk, padd(nk, one, -1))))                   # k n_k(n_k-1)
        t = padd(t, term(padd(pmul(pconst(2, nv), k), one), nk, nk1))       # (2k+1) n_k n_{k+1}
        t = padd(t, pmul(padd(k, one), pmul(nk1, padd(nk1, one, -1))))     # (k+1) n_{k+1}(n_{k+1}-1)
        t = padd(t, term(padd(pmul(pconst(2, nv), k), pconst(3, nv)), nk1, c))  # (2k+3) n_{k+1} n_{k+2}
        return t
    delta = padd(phi_part(padd(a, one, -1), padd(b, one)), phi_part(a, b), -1)
    target = padd(padd(a, b), padd(pmul(padd(pmul(pconst(2, nv), k), pconst(3, nv)), c), pmul(pconst(2, nv), k), -1))
    ok_smooth = (delta == target)

    # two-layer linearity in (D, m, a)
    nv3 = 3
    Dv, mv, av = (pvar(i, nv3) for i in range(nv3))
    o3 = pconst(1, nv3)
    bv = padd(mv, av, -1)
    lhs = ppow(padd(Dv, o3, -2), 2, nv3)
    lhs = padd(lhs, pmul(padd(pmul(pconst(2, nv3), Dv), o3, -3), av))
    lhs = padd(lhs, pmul(padd(Dv, o3, -1), pmul(av, padd(av, o3, -1))))
    lhs = padd(lhs, pmul(padd(pmul(pconst(2, nv3), Dv), o3, -1), pmul(av, bv)))
    lhs = padd(lhs, pmul(Dv, pmul(bv, padd(bv, o3, -1))))
    rhs = padd(padd(ppow(padd(Dv, o3, -2), 2, nv3), pmul(Dv, pmul(mv, padd(mv, o3, -1)))),
               pmul(av, padd(padd(pmul(pconst(2, nv3), Dv), o3, -2), mv, -1)))
    ok_lin = (lhs == rhs)
    # numeric cross-check of linearity against phi_profile
    for D in range(3, 9):
        for m in range(2, 9):
            for aa in range(1, m):
                prof = [1] * (D - 2) + [aa, m - aa]
                if phi_profile(prof) != (D - 2) ** 2 + D * m * (m - 1) + aa * (2 * D - 2 - m):
                    ok_lin = False

    # endpoint identities in (s, x); D = s - x + 1, m = x + 1
    nv2 = 2
    s, x = pvar(0, nv2), pvar(1, nv2)
    o2 = pconst(1, nv2)
    Dp = padd(padd(s, x, -1), o2)
    mp = padd(x, o2)

    def phi_end(apoly):
        return padd(padd(ppow(padd(Dp, o2, -2), 2, nv2), pmul(Dp, pmul(mp, padd(mp, o2, -1)))),
                    pmul(apoly, padd(padd(pmul(pconst(2, nv2), Dp), o2, -2), mp, -1)))
    C1 = padd(padd(padd(pmul(pconst(-1, nv2), ppow(x, 3, nv2)), pmul(padd(s, o2), ppow(x, 2, nv2))),
                   pmul(s, x), -1), ppow(s, 2, nv2))
    C2 = padd(padd(padd(pmul(pconst(-1, nv2), ppow(x, 3, nv2)), pmul(padd(s, o2, -2), ppow(x, 2, nv2))),
                   pmul(padd(s, o2, 2), x)), padd(padd(ppow(s, 2, nv2), s, -2), o2))
    ok_end = (phi_end(o2) == C1) and (phi_end(padd(mp, o2, -1)) == C2)
    T = padd(padd(padd(pmul(pconst(4, nv2), ppow(s, 3, nv2)), pmul(pconst(21, nv2), ppow(s, 2, nv2))),
                  pmul(pconst(27, nv2), s)), pconst(0, nv2))
    A1 = lin([1, 3], -3, nv2)
    B1 = lin([-2, 3], 0, nv2)
    left1 = pmul(pmul(pconst(4, nv2), A1), padd(T, pmul(pconst(27, nv2), C1), -1))
    sq1 = ppow(padd(pmul(pconst(2, nv2), pmul(A1, B1)), pmul(pconst(3, nv2), s), -1), 2, nv2)
    rest1 = pmul(pmul(pconst(9, nv2), s), lin([11, 36], -36, nv2))
    ok_sos1 = (left1 == padd(sq1, rest1))
    A2 = lin([1, 3], 2, nv2)
    U2 = lin([-2, 3], 2, nv2)
    left2 = pmul(pmul(pconst(4, nv2), A2), padd(T, pmul(pconst(27, nv2), C2), -1))
    sq2 = ppow(padd(pmul(pconst(2, nv2), pmul(A2, U2)), lin([3, 0], -30, nv2)), 2, nv2)
    rest2 = {(2, 0): 99, (1, 1): 324, (1, 0): 496, (0, 1): 300, (0, 0): -700}
    ok_sos2 = (left2 == padd(sq2, rest2))
    # rest terms positive on the stated ranges: 11s+36x-36 >= 11 for s,x>=1; 99s^2+496s-700 > 0 for s>=3
    ok_rng = (11 + 36 - 36 > 0) and (99 * 9 + 496 * 3 - 700 > 0) and (3 * 1 + 1 - 3 >= 1) and (3 + 3 + 2 >= 8)
    env = (pmul(pconst(16, 1), {(3,): 4, (2,): 21, (1,): 27}), ppow({(1,): 4, (0,): 7}, 3, 1))
    gap = padd(env[1], env[0], -1)  # (4s+7)^3 - 16(4s^3+21s^2+27s) = 156s + 343 > 0
    ok_env = (gap == {(1,): 156, (0,): 343})
    record("A2_symbolic_identities", ok_smooth and ok_lin and ok_end and ok_sos1 and ok_sos2 and ok_rng and ok_env,
           "smooth=%s lin=%s end=%s sos1=%s sos2=%s env=%s" % (ok_smooth, ok_lin, ok_end, ok_sos1, ok_sos2, ok_env))


# ------------------------------------------------- B. closed form n >= 238
N_CLOSED = 238


def check_B():
    ok = True
    # algebra: 27/56 c - 35/36 > 2(n-2)/(n-3)  <=>  243 (n-3) c > 14(107 n - 249)
    nvv = 1
    n = pvar(0, nvv)
    o = pconst(1, nvv)
    ok = ok and (padd(pmul(pconst(490, nvv), padd(n, o, -3)), pmul(pconst(1008, nvv), padd(n, o, -2)))
                 == {(1,): 14 * 107, (0,): -14 * 249})
    ok = ok and Fr(27, 14) / 2 == Fr(27, 28) and Fr(7, 4) * Fr(10, 9) == Fr(35, 18)
    ok = ok and 2 * 9 ** 7 < 10 ** 7                  # 2^(1/7) < 10/9
    ok = ok and Fr(27, 28) ** 3 * 9 > Fr(35, 18) ** 3  # bracket positive from n = 10
    ok = ok and Fr(27, 28) / 2 == Fr(27, 56) and Fr(35, 18) / 2 == Fr(35, 36)
    # cubed test: (14(107n-249))^3 < (243(n-3))^3 (n-1)
    def holds(nn):
        return (14 * (107 * nn - 249)) ** 3 < (243 * (nn - 3)) ** 3 * (nn - 1)
    ok = ok and (not holds(N_CLOSED - 1)) and holds(N_CLOSED)
    # all n >= 238: (n-1)^(1/3) > 6188/1000 and linear dominance with positive slope
    ok = ok and 6188 ** 3 < 237 * 10 ** 9
    ok = ok and 6188 * 243 - 1000 * 14 * 107 > 0
    ok = ok and 6188 * 243 * (N_CLOSED - 3) - 1000 * 14 * (107 * N_CLOSED - 249) > 0
    for nn in range(N_CLOSED, 2000):
        if not holds(nn):
            ok = False
    # original SZD threshold: (n-3)^4/(n-2)^3 > 351232/729 first at n = 488
    ok = ok and 729 * 485 ** 4 > 351232 * 486 ** 3 and not (729 * 484 ** 4 > 351232 * 485 ** 3)
    record("B_closed_form_n_ge_238", ok, "cubed test fails at 237, holds 238..1999; SZD 488 reproduced")


# ------------------------------------------------- C. box cover 32..237
BLOCKS = [(32, 32, 60, 120), (33, 33, 40, 80), (34, 34, 30, 60), (35, 37, 25, 50),
          (38, 49, 16, 32), (50, 79, 10, 20), (80, 129, 7, 14), (130, 237, 5, 10)]
N_LOW = 32


def lower_list(n, NX, NA, ix, ia, E):
    """Integer lower bounds (scaled by E = 2 NX NA (n-1)) on the sorted |x|."""
    out = []
    # side 1: top = ix/(2NX) * E, coefficient c = alpha_U = (ia+1)/NA
    # side 2: top = (1 - (ix+1)/(2NX)) * E, c = beta_U = 1 - ia/NA
    tops = (ix * NA * (n - 1), (2 * NX - ix - 1) * NA * (n - 1))
    # 2 c Phi(k) / (n-1) * E = 2 c Phi(k) * 2 NX NA
    cs = (2 * 2 * NX * (ia + 1), 2 * 2 * NX * (NA - ia))
    for top, cc in zip(tops, cs):
        if top <= 0:
            continue
        out.append(top)
        for kk in range(1, n):
            if kk > SMAX:
                return None
            v = top - cc * PHI[kk]
            if v <= 0:
                break
            out.append(v)
    out.sort(reverse=True)
    return out


def quad_pos(a2, a1, a0, lo, hi):
    """f(t) = a2 t^2 + a1 t + a0 > 0 for all t in [lo, hi] (hi None = +inf)."""
    def f(t):
        return a2 * t * t + a1 * t + a0
    if a2 > 0:
        # vertex t* = -a1 / (2 a2)
        if -a1 <= 2 * a2 * lo:
            return f(lo) > 0
        if hi is not None and -a1 >= 2 * a2 * hi:
            return f(hi) > 0
        return 4 * a2 * a0 - a1 * a1 > 0
    if hi is None:
        return a2 == 0 and a1 >= 0 and f(lo) > 0
    return f(lo) > 0 and f(hi) > 0


def certify(n, NX, NA):
    E = 2 * NX * NA * (n - 1)
    E2 = E * E
    feas = []
    for ix in range(NX):
        for ia in range(NA):
            u = lower_list(n, NX, NA, ix, ia, E)
            if u is None:
                return False
            if len(u) > n:
                continue
            feas.append(u)
    if not feas:
        return False
    theta = min(sum(v * v for v in u) for u in feas)
    for u in feas:
        K = len(u)
        Sp = 0
        Qp = 0
        for p in range(0, K + 1):
            if p > 0:
                Sp += u[p - 1]
                Qp += u[p - 1] * u[p - 1]
            r = n - p
            a2 = r * (2 * theta * (n - 3) - 2 * E2 * r + 4 * E2)
            a1 = -4 * E2 * Sp * r
            a0 = (n - 3) * (2 * theta * Qp - theta * theta) - 2 * E2 * Sp * Sp + 4 * E2 * Qp
            lo = u[p] if p < K else 0
            hi = u[p - 1] if p > 0 else None
            if not quad_pos(a2, a1, a0, lo, hi):
                return False
    return True


def check_C():
    ok = True
    done = []
    for (a, b, NX, NA) in BLOCKS:
        for n in range(max(a, N_LOW), b + 1):
            if not certify(n, NX, NA):
                ok = False
                done.append(-n)
            else:
                done.append(n)
    good = [v for v in done if v > 0]
    covered = (sorted(good) == list(range(N_LOW, 238)))
    record("C_box_cover_32_to_237", ok and covered, "certified %d orders (%d..%d)" % (len(good), min(good) if good else 0,
                                                                                         max(good) if good else 0))
    # the same method does not close n = 31 at the stated resolution
    record("C_n31_not_closed_at_60x120", not certify(31, 60, 120), "")


# ------------------------------------------------- D. large-n constants
def bern(c_num, c_den, g_num, g_den, b_num, b_den, M):
    """Coefficients (in v^(5-k) u^k order) of
    10^4 (w + c u)^4 (10 w - 10 g u) - (10 w + 10 b u)^3 (100 w + u) w,  w = M(u+v)."""
    nv = 2  # (v, u)
    w = lin([M, M], 0, nv)
    den = c_den * g_den * b_den
    cu = pmul(pconst(Fr(c_num, c_den), nv), pvar(1, nv))
    A = padd(w, cu)
    G = padd(pmul(pconst(10, nv), w), pmul(pconst(Fr(10 * g_num, g_den), nv), pvar(1, nv)), -1)
    B = padd(pmul(pconst(10, nv), w), pmul(pconst(Fr(10 * b_num, b_den), nv), pvar(1, nv)))
    W = padd(pmul(pconst(100, nv), w), pvar(1, nv))
    P = padd(pmul(pconst(10000, nv), pmul(ppow(A, 4, nv), G)), pmul(pmul(ppow(B, 3, nv), W), w), -1)
    return [P.get((5 - kk, kk), 0) for kk in range(6)], den


def check_D():
    ok = True
    # Part 1, case 1A and 1B
    ok = ok and Fr(1, 3) * Fr(4, 25) * Fr(256, 625) * Fr(3969, 10000) > Fr(3, 500)
    ok = ok and Fr(16, 25) - Fr(1, 100) == Fr(63, 100)
    ok = ok and Fr(4, 5) - Fr(1, 100) / Fr(1, 5) == Fr(3, 4)
    k1b = Fr(1, 5) * Fr(16, 25) * Fr(9, 16)            # = 9/125 ; (3/(5 sqrt5))^2
    ok = ok and k1b == Fr(9, 125)
    ok = ok and k1b * Fr(1, 4) / 3 == Fr(3, 500)          # (.. * 1/2)^2 / 3
    ok = ok and Fr(3 * 12288, 500) == Fr(73728, 1000)
    record("D1_diam3_bound_3_over_500", ok, "ratio to 1/12288 = 73.728 (hypothesis lambda_2 <= 1/100)")
    ok = True
    ok = ok and Fr(501, 1000) ** 2 * Fr(500, 3) * Fr(48, 10) ** 3 < 69 ** 2
    ok = ok and Fr(1, 2) / (1 - Fr(1, 1000)) < Fr(501, 1000)
    ok = ok and Fr(48, 10) ** 4 > 54 and Fr(48, 10) ** 4 > 2 ** 9
    for (M, A, eta, cfin, g, bta) in ((16, Fr(28, 10), Fr(50, 49), 15, Fr(113, 10), Fr(92, 10)),
                                      (100, Fr(44, 10), Fr(10001, 10000), 8, Fr(177, 10), Fr(37, 10))):
        z0 = Fr(1, M)
        r0 = 70 * z0 ** 3
        ok = ok and 1 / (1 - r0) < eta
        ok = ok and Fr(48, 10) * z0 ** 18 < Fr(1, 1000)
        ok = ok and eta * Fr(501, 1000) * Fr(48, 10) < Fr(5, 2)
        ok = ok and (Fr(1, 100) - Fr(48, 10) * z0 ** 17) > 0 and (Fr(1, 100) - Fr(48, 10) * z0 ** 17) ** 2 > Fr(5, 2) * z0 ** 4
        lead = 70 * eta / A ** 2
        # |S| < C(1 + lead z + 3 eta^2 A^-4 z^14) and C < (n lam/2)(1 + 5 z^18): combined <= 1 + bta z at z0 (monotone)
        lhs = (1 + 5 * z0 ** 18) * (1 + lead * z0 + 3 * eta ** 2 / A ** 4 * z0 ** 14)
        ok = ok and lhs < 1 + bta * z0
        # (1/2 - 2Az) - (1 - g z)(1/2 + z/100) = (g/2 - 2A - 1/100) z + g z^2/100 with positive coefficients
        ok = ok and g / 2 - 2 * A - Fr(1, 100) > 0
        ok = ok and 1 - g * z0 > Fr(1, 4)
        ok = ok and Fr(1, 2) - 2 * A * z0 > 0
        # |S| + 7/4 > (27/(4 * 4 * 4.8))^(1/3) z^-6 > 0.7 z^-6 >= 10^7
        ok = ok and Fr(27, 4) * Fr(1, 4) / Fr(48, 10) > Fr(7, 10) ** 3
        smin = Fr(7, 10) * Fr(M) ** 6 - Fr(7, 4)
        ok = ok and Fr(7, 10) * Fr(M) ** 6 >= 10 ** 7
        ok = ok and ((smin + Fr(7, 4)) / smin) ** 3 < 1 + z0 / 100
        coefs, _ = bern(cfin, 1, g.numerator, g.denominator, bta.numerator, bta.denominator, M)
        ok = ok and coefs[0] == 0 and all(cc > 0 for cc in coefs[1:])
    record("D2_regime_constants_and_bernstein", ok, "regime A (z<=1/16, c=15) and B (z<=1/100, c=8)")
    # mutation sentinel: c = 14 must fail in regime A
    coefs, _ = bern(14, 1, 113, 10, 92, 10, 16)
    record("D3_regime_A_c14_fails", not all(cc >= 0 for cc in coefs[1:]), "")


# ------------------------------------------------- E. small n exhaustive
def graphs(n):
    E = list(itertools.combinations(range(n), 2))
    for mask in range(1 << len(E)):
        adj = [set() for _ in range(n)]
        for i, (a, b) in enumerate(E):
            if (mask >> i) & 1:
                adj[a].add(b)
                adj[b].add(a)
        yield mask, adj


def connected(n, adj):
    seen = {0}
    st = [0]
    while st:
        u = st.pop()
        for v in adj[u]:
            if v not in seen:
                seen.add(v)
                st.append(v)
    return len(seen) == n


def complement(n, adj):
    return [set(range(n)) - adj[i] - {i} for i in range(n)]


def lam2_gt(n, adj, mu):
    """lambda_2(G) > mu for connected G: B = P^T (L - mu D) P positive definite,
    columns of P: d_n e_i - d_i e_n (a basis of d-orthogonal complement)."""
    d = [len(adj[i]) for i in range(n)]
    M = [[Fr(0)] * n for _ in range(n)]
    for i in range(n):
        M[i][i] = Fr(d[i]) - mu * d[i]
        for j in adj[i]:
            M[i][j] = Fr(-1)
    m = n - 1
    P = [[0] * m for _ in range(n)]
    for i in range(m):
        P[i][i] = d[n - 1]
        P[n - 1][i] = -d[i]
    MP = [[sum(M[r][k] * P[k][c] for k in range(n)) for c in range(m)] for r in range(n)]
    B = [[sum(P[k][r] * MP[k][c] for k in range(n)) for c in range(m)] for r in range(m)]
    for k in range(m):
        piv = B[k][k]
        if piv <= 0:
            return False
        for i in range(k + 1, m):
            f = B[i][k] / piv
            if f != 0:
                for j in range(k, m):
                    B[i][j] -= f * B[k][j]
    return True


def check_E():
    # n = 4: only P4/P4 both connected, lambda_2(P4) = 1/2 < 2/3 (exact eigenvector)
    cnt4 = 0
    bad4 = 0
    for mask, adj in graphs(4):
        c = complement(4, adj)
        if connected(4, adj) and connected(4, c):
            cnt4 += 1
            if not (lam2_gt(4, adj, Fr(2, 3)) or lam2_gt(4, c, Fr(2, 3))):
                bad4 += 1
    p4 = [{1}, {0, 2}, {1, 3}, {2}]
    xv = [2, 1, -1, -2]
    d = [1, 2, 2, 1]
    Lx = [d[i] * xv[i] - sum(xv[j] for j in p4[i]) for i in range(4)]
    eig = all(2 * Lx[i] == d[i] * xv[i] for i in range(4)) and sum(d[i] * xv[i] for i in range(4)) == 0
    record("E1_n4_P4_fails_2_over_3", cnt4 == 12 and bad4 == 12 and eig and lam2_gt(4, p4, Fr(1, 2) - Fr(1, 10 ** 6))
           and not lam2_gt(4, p4, Fr(1, 2)), "both-connected labelled=%d" % cnt4)
    for n, lo, hi in ((5, Fr(565, 1000), Fr(566, 1000)), (6, Fr(479, 1000), Fr(480, 1000))):
        tot = 0
        good = 0
        wit = 0
        for mask, adj in graphs(n):
            c = complement(n, adj)
            if not (connected(n, adj) and connected(n, c)):
                continue
            tot += 1
            if lam2_gt(n, adj, lo) or lam2_gt(n, c, lo):
                good += 1
            if wit == 0 and not lam2_gt(n, adj, hi) and not lam2_gt(n, c, hi):
                wit = mask + 1
        record("E2_n%d_all_pairs_max_gt_%s" % (n, lo), tot == good and wit > 0 and lo > Fr(2, n - 1),
               "both-connected labelled=%d pass=%d upper witness mask=%d" % (tot, good, wit - 1))
    # extremal graphs K1 v 2K_s: lambda_2 = 2/(n-1) (exact eigenvector, nothing smaller than mu - 1/10^6)
    ok = True
    for s in range(1, 6):
        n = 2 * s + 1
        adj = [set() for _ in range(n)]
        for v in range(1, n):
            adj[0].add(v)
            adj[v].add(0)
        for grp in (range(1, s + 1), range(s + 1, n)):
            for a, b in itertools.combinations(grp, 2):
                adj[a].add(b)
                adj[b].add(a)
        xv = [0] + [1] * s + [-1] * s
        d = [len(adj[i]) for i in range(n)]
        Lx = [d[i] * xv[i] - sum(xv[j] for j in adj[i]) for i in range(n)]
        mu = Fr(2, n - 1)
        ok = ok and all(Lx[i] == mu * d[i] * xv[i] for i in range(n))
        ok = ok and lam2_gt(n, adj, mu - Fr(1, 10 ** 6)) and not lam2_gt(n, adj, mu)
        ok = ok and not connected(n, complement(n, adj))
    record("E3_extremal_K1_join_2Ks", ok, "s=1..5")


def main():
    check_A()
    check_B()
    check_C()
    check_D()
    check_E()
    bad = [nm for nm, ok in RESULTS if not ok]
    sys.stdout.write("SUMMARY %d/%d PASS\n" % (len(RESULTS) - len(bad), len(RESULTS)))
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main())
