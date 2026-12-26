#!/usr/bin/env python3
"""
Exact pure-integer / pure-Fraction verifier for:
  Complete Polygonal Trichotomy and Hardy-Linear M-Matrix Coercivity
  for Regular (1+n)-gon Elliptic Relative Equilibria (arXiv:2611.40162v1, Modes l=1 and l=3).

Zero floats, zero asserts, zero external solvers. Pure stdlib (-I -B -O safe).
"""

from fractions import Fraction as Q
from math import gcd, isqrt


def fail(msg):
    raise RuntimeError(msg)


def check(cond, msg):
    if not cond:
        fail(msg)


def frac_sqrt_bounds(r, prec_den=10**24):
    """Return exact (lo, hi) in Q with lo^2 <= r <= hi^2 and lo > 0 (for r > 0)."""
    check(r > 0, "frac_sqrt_bounds requires positive rational")
    num = r.numerator * prec_den * prec_den
    den = r.denominator
    # floor(sqrt(num / den)) = isqrt(num // den)
    q = num // den
    s = isqrt(q)
    lo = Q(s, prec_den)
    # ensure lo^2 <= r and hi^2 >= r
    hi = Q(s + 1, prec_den)
    check(lo * lo <= r <= hi * hi, "sqrt bracket failure")
    return lo, hi


def machin_pi_bounds(terms=18):
    """Exact alternating Machin series bounds pi_lo < pi < pi_hi."""
    def atan_inv(inv_x, nt):
        lo, hi = Q(0), Q(0)
        x2 = inv_x * inv_x
        p = Q(1, inv_x)
        for k in range(nt):
            term = p / (2 * k + 1)
            if k % 2 == 0:
                lo += term
                hi += term
            else:
                lo -= term
                hi -= term
            p /= x2
        rem = p / (2 * nt + 1)
        if nt % 2 == 0:
            hi += rem
        else:
            lo -= rem
        return lo, hi

    a5_lo, a5_hi = atan_inv(5, terms)
    a239_lo, a239_hi = atan_inv(239, max(6, terms // 2))
    pi_lo = 4 * (4 * a5_lo - a239_hi)
    pi_hi = 4 * (4 * a5_hi - a239_lo)
    check(Q(223, 71) < pi_lo and pi_hi < Q(22, 7), "Machin pi bounds sanity")
    return pi_lo, pi_hi


def taylor_sin_0_pi2(x, nt=7):
    lo, hi = Q(0), Q(0)
    p = x
    x2 = x * x
    fac = 1
    for k in range(nt):
        term = p / fac
        if k % 2 == 0:
            lo += term
            hi += term
        else:
            lo -= term
            hi -= term
        p *= x2
        fac *= (2 * k + 2) * (2 * k + 3)
    rem = p / fac
    if nt % 2 == 0:
        hi += rem
    else:
        lo -= rem
    return lo, hi


def taylor_cos_0_pi2(x, nt=7):
    lo, hi = Q(0), Q(0)
    p = Q(1)
    x2 = x * x
    fac = 1
    for k in range(nt):
        term = p / fac
        if k % 2 == 0:
            lo += term
            hi += term
        else:
            lo -= term
            hi -= term
        p *= x2
        fac *= (2 * k + 1) * (2 * k + 2)
    rem = p / fac
    if nt % 2 == 0:
        hi += rem
    else:
        lo -= rem
    return lo, hi


PI_LO, PI_HI = machin_pi_bounds(8)


def iv_outer_round(iv, scale=10**7):
    """Conservative outer rational rounding: [floor(lo*S)/S, ceil(hi*S)/S]."""
    lo_num = (iv[0].numerator * scale) // iv[0].denominator
    hi_num = -((-iv[1].numerator * scale) // iv[1].denominator)
    out = (Q(lo_num, scale), Q(hi_num, scale))
    check(out[0] <= iv[0] and iv[1] <= out[1], "outer round failed")
    return out


def sin_kpi_n(k, n):
    """Exact interval (lo, hi) for sin(k * pi / n)."""
    k = k % (2 * n)
    sgn = 1
    if k > n:
        k = 2 * n - k
        sgn = -1
    if 2 * k > n:
        k = n - k
    if k == 0:
        return Q(0), Q(0)
    if 2 * k == n:
        return Q(sgn), Q(sgn)
    xl = Q(k, n) * PI_LO
    xh = Q(k, n) * PI_HI
    l, _ = taylor_sin_0_pi2(xl)
    _, h = taylor_sin_0_pi2(xh)
    if sgn < 0:
        return -h, -l
    return l, h


def cos_kpi_n(k, n):
    """Exact interval (lo, hi) for cos(k * pi / n)."""
    k = k % (2 * n)
    if k > n:
        k = 2 * n - k
    sgn = 1
    if 2 * k > n:
        k = n - k
        sgn = -1
    if k == 0:
        return Q(sgn), Q(sgn)
    if 2 * k == n:
        return Q(0), Q(0)
    xl = Q(k, n) * PI_LO
    xh = Q(k, n) * PI_HI
    l, _ = taylor_cos_0_pi2(xh)
    _, h = taylor_cos_0_pi2(xl)
    if sgn < 0:
        return -h, -l
    return l, h


def iv_add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def iv_sub(a, b):
    return (a[0] - b[1], a[1] - b[0])


def iv_mul(a, b):
    ps = (a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1])
    return (min(ps), max(ps))


def iv_div(a, b):
    check(b[0] > 0 or b[1] < 0, "interval division crosses zero")
    inv = (Q(1) / b[1], Q(1) / b[0])
    return iv_mul(a, inv)


def iv_pow_pos(a, p):
    check(a[0] > 0, "iv_pow_pos requires positive interval")
    return (a[0] ** p, a[1] ** p)


def polygon_sums(n):
    """Exact rational intervals for gamma_n, p_n, Q_l (l=2,3,4), S_3."""
    gamma = (Q(0), Q(0))
    q2 = (Q(0), Q(0))
    q3 = (Q(0), Q(0))
    q4 = (Q(0), Q(0))
    s3 = (Q(0), Q(0))
    p1 = (Q(0), Q(0))
    for j in range(1, n):
        sj = iv_outer_round(sin_kpi_n(j, n), 10**11)
        c2 = iv_outer_round(cos_kpi_n(2 * j, n), 10**11)
        c4 = iv_outer_round(cos_kpi_n(4 * j, n), 10**11)
        c6 = iv_outer_round(cos_kpi_n(6 * j, n), 10**11)
        c8 = iv_outer_round(cos_kpi_n(8 * j, n), 10**11)
        s2 = iv_outer_round(sin_kpi_n(2 * j, n), 10**11)
        s6 = iv_outer_round(sin_kpi_n(6 * j, n), 10**11)
        sj3 = iv_pow_pos(sj, 3)
        den1 = (4 * sj[0], 4 * sj[1])
        den3 = (16 * sj3[0], 16 * sj3[1])
        gamma = iv_add(gamma, iv_div((Q(1), Q(1)), den1))
        q2 = iv_add(q2, iv_div(iv_sub(c2, c4), den3))
        q3 = iv_add(q3, iv_div(iv_sub(c2, c6), den3))
        q4 = iv_add(q4, iv_div(iv_sub(c2, c8), den3))
        s3 = iv_add(s3, iv_div(iv_mul(s6, s2), den3))
        p1 = iv_add(p1, iv_div(iv_sub((Q(1), Q(1)), iv_mul(c2, c2)), den3))
    pn = (4 * p1[0], 4 * p1[1])
    return gamma, pn, q2, q3, q4, s3


def iv_sqrt_bounds(a):
    lo, _ = frac_sqrt_bounds(a[0])
    _, hi = frac_sqrt_bounds(a[1])
    return (lo, hi)


def ell1_exceptional_data(n):
    """Exact interval stiffness (m_*, a, b, cSq, d) at T(H)=0 in mode l=1."""
    gamma, pn, _, _, _, _ = polygon_sums(n)
    # T(H)=0 quadratic for mu = m + gamma (note c^2 = 9*m*(m+n)/(4*mu^2)):
    # 3*((n - pn)/2)^2 + 6*mu*(2*mu + m + (n+pn)/2) - 9*m*(m+n) - 9*mu^2 = 0
    # Substitute m = mu - gamma:
    # Coeff of mu^2: 12 - 9 - 9 = -6 -> wait let's check:
    # 6*mu*(3*mu - gamma + (n+pn)/2) - 9*(mu - gamma)*(mu - gamma + n) - 9*mu^2
    # = (18 - 9 - 9)*mu^2 + [6*(-gamma + (n+pn)/2) - 9*(n - 2*gamma)]*mu + 3*((n-pn)/2)^2 - 9*gamma*(gamma - n)
    # = [3*(n+pn) + 12*gamma - 9*n]*mu + 3*((n-pn)/2)^2 + 9*gamma*(n - gamma)
    # = (12*gamma + 3*pn - 6*n)*mu + [ 3/4*(n - pn)^2 + 9*gamma*(n - gamma) ]  == 0? Wait!
    # Wait sign check: at n=4, m_* = (839+395*sqrt2)/496 ~ 2.8178, gamma=(1+2sqrt2)/4 ~ 0.957, pn=sqrt2 ~ 1.414!
    # Check 12*gamma + 3*pn - 6*n = 3 + 6sqrt2 + 3sqrt2 - 24 = -21 + 9sqrt2 = -8.272 < 0!
    # And constant term: 3/4*(4 - sqrt2)^2 + 9*0.957*(4 - 0.957) = 3/4*(18 - 8sqrt2) + 26.21 = 5.015 + 26.21 = +31.225!
    # mu_* = 31.225 / 8.272 = 3.7748 -> m_* = 3.7748 - 0.9571 = 2.8177 !! EXACT LINEAR EQUATION FOR mu_*!
    n_iv = (Q(n), Q(n))
    den = iv_sub(iv_add((12 * gamma[0], 12 * gamma[1]), (3 * pn[0], 3 * pn[1])), (Q(6 * n), Q(6 * n)))
    check(den[1] < 0, f"ell=1 linear denom sign fail at n={n}")
    neg_den = (-den[1], -den[0])
    diff_np = iv_sub(n_iv, pn)
    term1 = iv_mul((Q(3, 4), Q(3, 4)), iv_mul(diff_np, diff_np))
    term2 = iv_mul((9 * gamma[0], 9 * gamma[1]), iv_sub(n_iv, gamma))
    num = iv_add(term1, term2)
    mu = iv_div(num, neg_den)
    m_star = iv_sub(mu, gamma)
    a = iv_add((Q(1), Q(1)), iv_div(iv_add(m_star, n_iv), (2 * mu[0], 2 * mu[1])))
    b = iv_add((Q(1), Q(1)), iv_div(iv_add(m_star, pn), (2 * mu[0], 2 * mu[1])))
    cSq = iv_div(iv_mul((Q(9), Q(9)), iv_mul(m_star, iv_add(m_star, n_iv))), iv_mul((Q(4), Q(4)), iv_mul(mu, mu)))
    d = iv_sqrt_bounds(cSq)
    return m_star, a, b, cSq, d


def ell3_exceptional_data(n):
    """Exact interval stiffness (m_T, a, b, cSq, d) at T(H)=0 in mode l=3."""
    gamma, _, q2, q3, q4, s3 = polygon_sums(n)
    u = iv_mul((Q(1, 2), Q(1, 2)), iv_add(q2, q4))
    v = iv_add(gamma, (2 * q3[0], 2 * q3[1]))
    num = iv_sub(iv_mul((Q(9), Q(9)), iv_mul(v, v)), iv_mul((Q(12), Q(12)), iv_mul(s3, s3)))
    den = iv_add((12 * u[0], 12 * u[1]), (18 * v[0], 18 * v[1]))
    muT = iv_div(num, den)
    mT = iv_sub(muT, gamma)
    a = iv_add((Q(3, 2), Q(3, 2)), iv_div(iv_sub(u, s3), muT))
    b = iv_add((Q(3, 2), Q(3, 2)), iv_div(iv_add(u, s3), muT))
    # c = 3/2 * (1 - v/muT) (here c < 0 since v > 2*muT by Lemma 8.3)
    c_abs = iv_mul((Q(3, 2), Q(3, 2)), iv_sub(iv_div(v, muT), (Q(1), Q(1))))
    cSq = iv_mul(c_abs, c_abs)
    return mT, a, b, cSq, c_abs


# ---- Exact Q[x] polynomial arithmetic + Sturm nonnegativity on (0, +inf) ----

def p_trim(p):
    r = list(p)
    while len(r) > 1 and r[-1] == 0:
        r.pop()
    return r


def p_add(a, b):
    n = max(len(a), len(b))
    return p_trim([(a[i] if i < len(a) else Q(0)) + (b[i] if i < len(b) else Q(0)) for i in range(n)])


def p_sub(a, b):
    return p_add(a, [-x for x in b])


def p_mul(a, b):
    r = [Q(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return p_trim(r)


def p_divmod(a, b):
    a = p_trim(a)
    b = p_trim(b)
    if len(a) < len(b):
        return [Q(0)], a
    q = [Q(0)] * (len(a) - len(b) + 1)
    for i in range(len(a) - len(b), -1, -1):
        if len(a) - 1 < i + len(b) - 1:
            continue
        c = a[i + len(b) - 1] / b[-1]
        q[i] = c
        for j, bv in enumerate(b):
            a[i + j] -= c * bv
        a = p_trim(a)
    return p_trim(q), a


def p_shift(p, s):
    """Expand p(x + s) in powers of x."""
    res = [Q(0)]
    base = [Q(s), Q(1)]
    pw = [Q(1)]
    for c in p:
        res = p_add(res, [c * x for x in pw])
        pw = p_mul(pw, base)
    return res


def p_primitive(p):
    """Scale rational polynomial by positive LCM/GCD to minimal primitive integer polynomial."""
    p = p_trim(p)
    lcm = 1
    for c in p:
        d = c.denominator
        lcm = lcm * d // gcd(lcm, d)
    ints = [c.numerator * (lcm // c.denominator) for c in p]
    g = 0
    for v in ints:
        g = gcd(g, abs(v))
    if g > 1:
        ints = [v // g for v in ints]
    return [Q(v) for v in ints]


def sturm_strictly_pos_open(p):
    """True iff p(t) > 0 for all t in (0, +inf) (primitive int Sturm)."""
    p = p_primitive(p)
    if p[-1] <= 0:
        return False
    dp = p_primitive([i * p[i] for i in range(1, len(p))])
    if len(dp) == 1 and dp[0] == 0:
        return p[0] > 0
    seq = [p, dp]
    while len(seq[-1]) > 1:
        _, rem = p_divmod(seq[-2], seq[-1])
        if all(x == 0 for x in rem):
            g = seq[-1]
            q, _ = p_divmod(p, g)
            return sturm_strictly_pos_open(q) and sturm_strictly_pos_open(g)
        seq.append(p_primitive([-x for x in rem]))

    def var(vals):
        s = [1 if v > 0 else -1 for v in vals if v != 0]
        return sum(1 for i in range(len(s) - 1) if s[i] * s[i + 1] < 0)

    s0 = [next((x for x in f if x != 0), Q(0)) for f in seq]
    sinf = [f[-1] for f in seq]
    return var(s0) == var(sinf) and s0[0] > 0


# Rational sqrt(4/5) lower bound: (8944/10000)^2 = 79995136/100000000 < 4/5
G_LO_C = Q(8944, 10000)
check(G_LO_C * G_LO_C <= Q(4, 5), "G_LO_C bound")
# Exact brackets for sqrt(2/3), sqrt(2/5) at k=1:
SQ_2_3_LO, SQ_2_3_HI = frac_sqrt_bounds(Q(2, 3), 10**6)
SQ_2_5_LO, SQ_2_5_HI = frac_sqrt_bounds(Q(2, 5), 10**6)


def certify_m_matrix_positive_sector(a_iv, b_iv, d_iv, C, B1, B2, A1, A2, E, eps):
    """
    Certify rigorously in pure Q arithmetic over the full interval (a_iv, b_iv, d_iv)
    that (T - eps I) Phi >= 0 for ALL k >= 1 and ALL 0 < eta <= 1:
      - k = 1: exact rational polynomial in w = eta^(-1/2) - 1 >= 0 on [0, +inf)
      - k >= 2: both endpoints g in [G_LO_C/u, 1/u] in u = sqrt(y) > 0 via Sturm (U1)+(U2).
    """
    a_lo, _ = iv_outer_round(a_iv, 10**6)
    b_lo, _ = iv_outer_round(b_iv, 10**6)
    _, d_hi = iv_outer_round(d_iv, 10**6)
    check(a_lo - Q(1) - eps > 0 and C > 0 and B1 > 0 and B2 > 0, "basic M-matrix params")

    # ---- Step A: k = 1, v = 1 + w >= 1 (eta = 1/v^2, 1 - eta = (v^2 - 1)/v^2) ----
    # Note h1(1) = g1 + A1 + B1/v^2, h1(2) = g2 + A1 + 2*B1/v^2,
    #      h2(1) = C*g1/(1 + E/v^2) + A2 + B2/v^2, h2(2) = C*g2/(1 + 2*E/v^2) + A2 + 2*B2/v^2,
    # where g1 = s23 * v, g2 = s25 * v!
    # Clear positive denominator v^2 * (v^2 + E) * (v^2 + 2E):
    # Comp 1 (worst case: smallest a_lo, largest d_hi, largest s25_hi, worst s23 endpoint):
    V = [Q(0), Q(1)]
    V2 = [Q(0), Q(0), Q(1)]
    V2m1 = [Q(-1), Q(0), Q(1)]  # v^2 - 1 >= 0
    den1 = p_add(V2, [E])       # v^2 + E
    # LHS1_cleared(v; s23):
    # ( (v^2*(1+a_lo-eps) - 2)*v^2*s23 - (v^2-1)*v^2*s25_hi ) * (v^2 + E)
    #   + ( (1+a_lo-eps)*A1*v^2 - 2*A1 - (v^2-1)*A1 + (1+a_lo-eps)*B1 - 2*B1/v^2 - 2*(v^2-1)*B1/v^2 ) * v^2*(v^2+E)
    #   - d_hi * ( C*v^3*s23 + A2*(v^2+E)*v^2 + B2*(v^2+E) )
    # Notice B1 part in h1(1) - (1-eta)*h1(2) + (-2*eta + a_lo - eps)*h1(1):
    #   B1*eta - (1-eta)*(2*B1*eta) + (-2*eta + a_lo - eps)*B1*eta
    #   = B1/v^4 * [ v^2*(1 + a_lo - eps) - 2 - 2*(v^2 - 1) ]  -> wait! -2*eta - 2*(1-eta)*eta = -2*(2*eta - eta^2) = -4/v^2 + 2/v^4!
    # Cleanly multiply everything by v^4 * (v^2 + E) and check worst s23 in {SQ_2_3_LO, SQ_2_3_HI}!
    V4 = p_mul(V2, V2)
    den1_v4 = p_mul(V4, den1)
    # A1 term = [(a_lo - eps)*v^2 - 2 - (v^2-1) + v^2] ... wait exact:
    # h1(1) coeff is (1 - 2*eta + a_lo - eps) = (1 + a_lo - eps)*v^2 - 2 (over v^2).
    # h1(2) coeff is -(1 - eta) = -(v^2 - 1) (over v^2).
    c_h1_1 = [Q(-2), Q(0), Q(1) + a_lo - eps]  # / v^2
    c_h1_2 = V2m1                              # / v^2 (subtracted)
    # Constant A1 part * v^4 = v^2 * (c_h1_1 - c_h1_2) * A1 = v^2 * [(a_lo - eps)*v^2 - 1] * A1
    part_A1 = p_mul([A1], p_mul(V2, p_sub(c_h1_1, c_h1_2)))
    # Linear B1 part * v^4 = (c_h1_1 - 2*c_h1_2) * B1 = [ (a_lo - eps - 1)*v^2 ] * B1!
    part_B1 = p_mul([B1], p_sub(c_h1_1, [2 * x for x in c_h1_2]))
    # Coupling d_hi * h2(1) * v^4 * (v^2 + E) = d_hi * ( C*s23*v^7 + A2*v^4*(v^2+E) + B2*v^2*(v^2+E) )
    part_coup2 = p_add(p_mul([A2], den1_v4), p_mul([B2], p_mul(V2, den1)))

    for s23 in (SQ_2_3_LO, SQ_2_3_HI):
        g_part1 = p_sub(p_mul([s23], p_mul(V, p_mul(V2, c_h1_1))), p_mul([SQ_2_5_HI], p_mul(V, p_mul(V2, c_h1_2))))
        p_k1_c1 = p_sub(
            p_mul(p_add(g_part1, p_add(part_A1, part_B1)), den1),
            p_mul([d_hi], p_add(p_mul([C * s23], p_mul(V, p_mul(V2, V4))), part_coup2))
        )
        p_k1_c1_w = p_shift(p_k1_c1, 1)
        check(p_k1_c1_w[0] > 0 and sturm_strictly_pos_open(p_k1_c1_w), "k=1 comp1 positivity failed")

    # Comp 2 at k=1 (multiply by v^4 * (v^2 + E) * (v^2 + 2E)):
    # h2(1) coeff is (1 + 2*eta + b_lo - eps) = (1 + b_lo - eps)*v^2 + 2 (over v^2).
    # h2(2) coeff is -(1 - eta) = -(v^2 - 1) (over v^2).
    den2 = p_add(V2, [2 * E])  # v^2 + 2E
    den12 = p_mul(den1, den2)
    c_h2_1 = [Q(2), Q(0), Q(1) + b_lo - eps]
    c_h2_2 = V2m1
    part_A2 = p_mul([A2], p_mul(V2, p_sub(c_h2_1, c_h2_2)))
    part_B2 = p_mul([B2], p_sub(c_h2_1, [2 * x for x in c_h2_2]))
    part_coup1_poly = p_add(p_mul([A1], V4), p_mul([B1], V2))
    for s23 in (SQ_2_3_LO, SQ_2_3_HI):
        g_part2 = p_mul([C], p_sub(
            p_mul([s23], p_mul(p_mul(V, V4), p_mul(c_h2_1, den2))),
            p_mul([SQ_2_5_HI], p_mul(p_mul(V, V4), p_mul(c_h2_2, den1)))
        ))
        p_k1_c2 = p_sub(
            p_add(g_part2, p_mul(p_add(part_A2, part_B2), den12)),
            p_mul([d_hi], p_mul(den12, p_add(p_mul([s23], p_mul(V, V4)), part_coup1_poly)))
        )
        p_k1_c2_w = p_shift(p_k1_c2, 1)
        check(p_k1_c2_w[0] > 0 and sturm_strictly_pos_open(p_k1_c2_w), "k=1 comp2 positivity failed")

    # ---- Step B: k >= 2, ALL u = sqrt(y) > 0 via Lean-certified (U1) + (U2) ----
    U = [Q(0), Q(1)]
    U2 = [Q(0), Q(0), Q(1)]
    denE = [Q(1), Q(0), E]
    denE2 = p_mul(denE, denE)
    denE3 = p_mul(denE2, denE)
    rhs2_num = p_add(p_mul([Q(1, 8), Q(0), Q(3, 2)], denE2), [Q(0), Q(0), Q(1), Q(0), E - E * E])
    c2g_num = p_sub(p_mul([C], p_add(rhs2_num, p_mul([b_lo - eps], denE2))), p_mul([d_hi], denE3))
    c2y_poly = [-d_hi * B1 + (b_lo - Q(1) - eps) * B2, Q(0), 4 * B2]
    c2c_poly = [(b_lo - eps) * A2 - d_hi * A1, Q(0), 3 * A2]
    c1_g_poly = p_sub(p_mul([Q(1, 8) + a_lo - eps, Q(0), -Q(3, 2)], denE), [d_hi * C])
    p1_rhs = p_mul(U, p_mul(denE, [(a_lo - eps) * A1 - d_hi * A2, Q(0), (a_lo - Q(1) - eps) * B1 - d_hi * B2 - A1]))
    p2_rhs = p_mul(U, p_mul(denE3, p_add(c2c_poly, p_mul(U2, c2y_poly))))

    for g_c in (G_LO_C, Q(1)):
        p1 = p_add(p_mul([g_c], c1_g_poly), p1_rhs)
        p2 = p_add(p_mul([g_c], c2g_num), p2_rhs)
        check(sturm_strictly_pos_open(p1), f"k>=2 comp1 Sturm failed for g_c={g_c}")
        check(sturm_strictly_pos_open(p2), f"k>=2 comp2 Sturm failed for g_c={g_c}")


def main():
    checks = 0
    # 1. Positive control: Hu-Wu Appendix C Lemma C.1 (exact rational Machin verification)
    g7, p7, _, _, _, _ = polygon_sums(7)
    g11, p11, _, _, _, _ = polygon_sums(11)
    g12, p12, _, _, _, _ = polygon_sums(12)
    check(4 * g7[0] + p7[0] > 14 and p11[1] < 11 and p12[0] > 12, "Lemma C.1 positive control failed")
    checks += 3

    # 2. First complex mode (l=1) remaining finite polygons n in {3, 4, 5, 6}
    # Verify exact closed form for n=3,4,6 too:
    # n=6: sqrt(3) in [17320508/10^7, 17320509/10^7]
    s3_lo, s3_hi = frac_sqrt_bounds(Q(3), 10**12)
    s2_lo, s2_hi = frac_sqrt_bounds(Q(2), 10**12)
    # n=3 exact check: gamma_3 = p_3 = 1/sqrt(3)
    _, a3, b3, _, d3 = ell1_exceptional_data(3)
    check(abs(b3[0] - Q(3, 2)) < Q(1, 10**10) and abs(b3[1] - Q(3, 2)) < Q(1, 10**10), "n=3 b=3/2 exact")
    checks += 1

    # n=6 falls in Lemma B.1: a,b > 1, ab > c^2, b < 3(a-1), a < 3(b-1)
    m6, a6, b6, cSq6, d6 = ell1_exceptional_data(6)
    check(m6[0] > 0 and a6[0] > 1 and b6[0] > 1 and a6[0] * b6[0] - cSq6[1] > 0, "l=1 n=6 detH>0")
    check(3 * a6[0] - b6[1] - 3 > 0 and 3 * b6[0] - a6[1] - 3 > 0, "l=1 n=6 Lemma B.1")
    checks += 2

    # n=4 (Theorem D(2) positive control) and n=3, 5 (Remark 8.9 resolved via Hardy-Linear M-Matrix)
    m4, a4, b4, cSq4, d4 = ell1_exceptional_data(4)
    check(m4[0] > 0 and a4[0] * (b4[0] + Q(1, 8)) - cSq4[1] > 0 and (a4[0] - 1) * (b4[0] + Q(17, 8)) - cSq4[1] > 0, "l=1 n=4 B.2")
    checks += 1

    # Certify n=3 via M-matrix (E=1/2, A1=A2=0, B1=2, B2=8625/10000, C=11757/10000)
    m3, a3, b3, cSq3, d3 = ell1_exceptional_data(3)
    check(m3[0] > 0 and (a3[0] + Q(1, 8)) * (b3[0] + Q(1, 8)) - cSq3[1] > 0, "l=1 n=3 det(H+I/8)>0")
    certify_m_matrix_positive_sector(a3, b3, d3, Q(117568, 100000), Q(2), Q(86249, 100000), Q(0), Q(0), Q(1, 2), Q(1, 5000))
    checks += 2

    # Certify n=5 via M-matrix (E=1/10, A1=11/10, A2=9/10, B1=4, B2=3/5, C=1049/1000)
    m5, a5, b5, cSq5, d5 = ell1_exceptional_data(5)
    check(m5[0] > 0 and (a5[0] + Q(1, 8)) * (b5[0] + Q(1, 8)) - cSq5[1] > 0, "l=1 n=5 det(H+I/8)>0")
    certify_m_matrix_positive_sector(a5, b5, d5, Q(1049, 1000), Q(4), Q(3, 5), Q(11, 10), Q(9, 10), Q(1, 10), Q(1, 5000))
    checks += 2

    # 3. Boundary barrier tests: confirm Hu-Wu Lemma B.1 / B.2 barriers are real!
    # Boundary-1: l=1 n=5 fails Lemma B.2 (det C1 < 0)
    check((a5[1] - 1) * (b5[1] + Q(17, 8)) - cSq5[0] < 0, "Boundary-1: l=1 n=5 detC1<0")
    # Boundary-2: l=1 n=3 fails Lemma B.2 (det C0 < 0)
    check(a3[1] * (b3[1] + Q(1, 8)) - cSq3[0] < 0, "Boundary-2: l=1 n=3 detC0<0")
    checks += 2

    # 4. Third complex mode (l=3) FULL classification across all 7 <= n <= 100
    reg1_cnt = 0  # 7..13: Lemma B.1
    reg2_cnt = 0  # 14..30: Lemma B.2 on reflected Pi H Pi
    reg3_cnt = 0  # 31..66: Hardy-Linear M-matrix on reflected Pi H Pi
    reg4_cnt = 0  # 67..99: det(H + I/8) < 0 -> infinite collision roots e_j -> 1

    for n in range(7, 101):
        mT, a, b, cSq, d = ell3_exceptional_data(n)
        check(mT[0] > 0, f"l=3 n={n} mT>0 fail")
        # Reflected matrix Pi H Pi swaps (a, b) -> (b, a)
        aa, bb = b, a
        if n <= 13:
            check(a[0] > 1 and b[0] > 1 and a[0] * b[0] - cSq[1] > 0, f"l=3 n={n} detH>0")
            check(3 * a[0] - b[1] - 3 > 0 and 3 * b[0] - a[1] - 3 > 0, f"l=3 n={n} Lemma B.1")
            reg1_cnt += 1
        elif n <= 30:
            check(a[1] * b[1] - cSq[0] < 0, f"l=3 n={n} detH<0")
            check(aa[0] * (bb[0] + Q(1, 8)) - cSq[1] > 0, f"l=3 n={n} PiHPi C0>0")
            check((aa[0] - 1) * (bb[0] + Q(17, 8)) - cSq[1] > 0, f"l=3 n={n} PiHPi C1>0")
            reg2_cnt += 1
        elif n <= 66:
            check(a[1] * b[1] - cSq[0] < 0, f"l=3 n={n} detH<0")
            check((a[0] + Q(1, 8)) * (b[0] + Q(1, 8)) - cSq[1] > 0, f"l=3 n={n} det(H+1/8)>0")
            # Choose midpoint C in rational 10^-4 around ((aa+1/8)/d + d/(bb+1/8))/2
            C_mid = (Q(1, 2) * ((aa[0] + Q(1, 8)) / d[0] + d[0] / (bb[0] + Q(1, 8))))
            C_rat = Q((C_mid.numerator * 1000000) // C_mid.denominator, 1000000)
            B1 = Q(1, 2)
            B2_mid = Q(55, 100) * ((aa[0] - 1) / d[1]) * B1
            B2 = Q((B2_mid.numerator * 10000) // B2_mid.denominator, 10000)
            certify_m_matrix_positive_sector(aa, bb, d, C_rat, B1, B2, Q(0), Q(0), Q(1, 2), Q(1, 20000))
            reg3_cnt += 1
        else:
            check((a[1] + Q(1, 8)) * (b[1] + Q(1, 8)) - cSq[0] < 0, f"l=3 n={n} det(H+1/8)<0")
            check(a[1] * b[1] - cSq[0] < 0, f"l=3 n={n} detH!=0")
            if n <= 99:
                reg4_cnt += 1
        checks += 1

    # Explicit rational intervals and sign-preserving error margins at n=66 and n=67
    _, a66, b66, cSq66, _ = ell3_exceptional_data(66)
    det66_iv = ((a66[0] + Q(1, 8)) * (b66[0] + Q(1, 8)) - cSq66[1],
                (a66[1] + Q(1, 8)) * (b66[1] + Q(1, 8)) - cSq66[0])
    det66_r = iv_outer_round(det66_iv, 10**6)
    check(det66_r == (Q(29, 50000), Q(581, 1000000)), "n=66 rational enclosure mismatch")
    check(det66_iv[1] - det66_iv[0] < Q(1, 10**6), "n=66 unrounded width bound")
    checks += 1

    _, a67_sc, b67_sc, cSq67_sc, _ = ell3_exceptional_data(67)
    det67_iv = ((a67_sc[0] + Q(1, 8)) * (b67_sc[0] + Q(1, 8)) - cSq67_sc[1],
                (a67_sc[1] + Q(1, 8)) * (b67_sc[1] + Q(1, 8)) - cSq67_sc[0])
    det67_r = iv_outer_round(det67_iv, 10**6)
    check(det67_r == (Q(-3637, 1000000), Q(-909, 250000)), "n=67 rational enclosure mismatch")
    check(det67_iv[1] - det67_iv[0] < Q(1, 10**6), "n=67 unrounded width bound")
    check(min(det66_r[0], -det67_r[1]) == Q(29, 50000), "common sign-preserving margin")
    checks += 1

    # Boundary-3, Boundary-4, Boundary-5 for l=3 boundary transitions
    _, a14, b14, cSq14, _ = ell3_exceptional_data(14)
    check(a14[1] * b14[1] - cSq14[0] < 0 and 3 * a14[1] - b14[0] - 3 < 0, "Boundary-3: n=14 exits Lemma B.1")
    _, a31, b31, cSq31, _ = ell3_exceptional_data(31)
    check(b31[1] * (a31[1] + Q(1, 8)) - cSq31[0] < 0, "Boundary-4: n=31 PiHPi exits Lemma B.2")
    _, a67, b67, cSq67, _ = ell3_exceptional_data(67)
    check((a67[1] + Q(1, 8)) * (b67[1] + Q(1, 8)) - cSq67[0] < 0, "Boundary-5: n=67 crosses supercritical threshold")
    checks += 3

    check(reg1_cnt == 7 and reg2_cnt == 17 and reg3_cnt == 36 and reg4_cnt == 33, "counts match")
    print(
        f"VERIFIED_POLYGONAL_ERE checks={checks} fails=0 "
        f"ell1_small=4 ell3_r1={reg1_cnt} ell3_r2={reg2_cnt} ell3_r3={reg3_cnt} ell3_r4={reg4_cnt} "
        f"positive_examples=2 boundary_tests=5"
    )


if __name__ == "__main__":
    main()
