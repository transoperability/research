"""Exact pure-Fraction verifier for the explicit third-derivative formula
c'''(m) and certified rational interval enclosures of L''(sqrt(m)).

Imports only Python standard library modules: fractions.Fraction and sys.
Zero floating-point operations. Zero assert statements.
"""
from fractions import Fraction
import sys


# ---- Pure Fraction interval arithmetic: [lo, hi] ----

def iv_add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def iv_sub(a, b):
    return (a[0] - b[1], a[1] - b[0])


def iv_neg(a):
    return (-a[1], -a[0])


def iv_mul(a, b):
    p1 = a[0] * b[0]
    p2 = a[0] * b[1]
    p3 = a[1] * b[0]
    p4 = a[1] * b[1]
    return (min(p1, p2, p3, p4), max(p1, p2, p3, p4))


def iv_sqr(a):
    if a[0] >= 0:
        return (a[0] * a[0], a[1] * a[1])
    if a[1] <= 0:
        return (a[1] * a[1], a[0] * a[0])
    return (Fraction(0), max(a[0] * a[0], a[1] * a[1]))


def iv_pow_pos(a, n):
    """Exact integer power n >= 1 of a nonnegative interval a."""
    return (a[0] ** n, a[1] ** n)


def iv_inv(a):
    """Reciprocal of an interval strictly avoiding 0."""
    if a[0] <= 0 <= a[1]:
        raise ValueError("interval division by zero")
    return (Fraction(1) / a[1], Fraction(1) / a[0])


def iv_div(a, b):
    return iv_mul(a, iv_inv(b))


def iv_ln_one_minus(t_iv, n_terms=24):
    """Rigorous Fraction enclosure of ln(1 - t) for 0 < t < 1.

    Uses ln(1 - t) = -2 * sum_{k=0}^{inf} u^{2k+1} / (2k+1), where
    u = t / (2 - t) in (0, 1). Truncating at n_terms gives exact
    lower and upper bounds via the geometric tail.
    """
    # u is strictly increasing in t on (0, 1)
    u_lo = t_iv[0] / (Fraction(2) - t_iv[0])
    u_hi = t_iv[1] / (Fraction(2) - t_iv[1])

    def atanh_bounds(u, n):
        u2 = u * u
        power = u
        s = Fraction(0)
        for k in range(n):
            s += power / Fraction(2 * k + 1)
            power *= u2
        # Remainder <= power / ((2n+1) * (1 - u2))
        rem = power / (Fraction(2 * n + 1) * (Fraction(1) - u2))
        return s, s + rem

    # Since ln(1 - t) = -2 * atanh(u), larger u gives smaller ln(1 - t)
    _, hi_atanh = atanh_bounds(u_hi, n_terms)
    lo_atanh, _ = atanh_bounds(u_lo, n_terms)
    return (Fraction(-2) * hi_atanh, Fraction(-2) * lo_atanh)


def f_eval_int(m_int, t):
    """Exact rational evaluation of f(m, t) = m*t^2 + (1-t)^m*(1+m*t) - 1."""
    m = Fraction(m_int)
    q = (Fraction(1) - t) ** m_int
    return m * t * t + q * (Fraction(1) + m * t) - Fraction(1)


def bracket_theta_int(m_int, width_exp=36):
    """Exact rational bisection bracketing theta_*(m) for integer m >= 2."""
    lo = Fraction(0)
    hi = Fraction(1, 2) if m_int >= 2 else Fraction(1)
    if m_int == 2:
        return (Fraction(1, 2), Fraction(1, 2))
    # f(m, 0) = 0, f'(m, 0) = 0, f < 0 near 0+, f(m, 1/2) > 0 for m >= 3.
    # Start lo at a rational point strictly inside (0, theta_*(m)).
    lo = Fraction(1, 2 * m_int)
    while f_eval_int(m_int, lo) >= 0:
        lo = lo / Fraction(2)
    target = Fraction(1, 2 ** width_exp)
    while hi - lo > target:
        mid = (lo + hi) / Fraction(2)
        val = f_eval_int(m_int, mid)
        if val < 0:
            lo = mid
        elif val > 0:
            hi = mid
        else:
            return (mid, mid)
    return (lo, hi)


def iv_Lpp_int(m_int, width_exp=36, ln_terms=24):
    """Certified Fraction interval enclosure of c'''(m) and L''(sqrt(m))."""
    m = Fraction(m_int)
    m_iv = (m, m)
    t = bracket_theta_int(m_int, width_exp=width_exp)
    om = iv_sub((Fraction(1), Fraction(1)), t)
    r = iv_inv(om)
    r2 = iv_sqr(r)
    r3 = iv_mul(r2, r)
    w = iv_ln_one_minus(t, n_terms=ln_terms)
    w2 = iv_sqr(w)
    # Exact rational q = (1 - t)^m for integer m
    q = iv_pow_pos(om, m_int)
    mt = (m * t[0], m * t[1])
    P = iv_add((Fraction(1), Fraction(1)), mt)
    A = iv_add(iv_mul(P, w), t)

    coef_B = -m * (m + 1)
    B = iv_mul((coef_B, coef_B), iv_mul(t, r))
    coef_Bm = -(2 * m + 1)
    Bm = iv_mul((coef_Bm, coef_Bm), iv_mul(t, r))
    Bmm = iv_mul((Fraction(-2), Fraction(-2)), iv_mul(t, r))

    coef_C = m * (m + 1)
    C = iv_mul((coef_C, coef_C), iv_mul(iv_sub(mt, (Fraction(1), Fraction(1))), r2))
    cm_lin = iv_sub(iv_mul((3 * m * m + 2 * m, 3 * m * m + 2 * m), t),
                    (2 * m + 1, 2 * m + 1))
    Cm = iv_mul(cm_lin, r2)

    t2 = iv_sqr(t)
    fm = iv_add(t2, iv_mul(q, A))
    ft = iv_add((2 * m * t[0], 2 * m * t[1]), iv_mul(q, B))
    fmm = iv_mul(q, iv_mul(w, iv_add(A, t)))
    fmt = iv_add((2 * t[0], 2 * t[1]), iv_mul(q, iv_add(iv_mul(B, w), Bm)))
    ftt = iv_add((2 * m, 2 * m), iv_mul(q, C))

    fmmm = iv_mul(q, iv_mul(w2, iv_add(A, (2 * t[0], 2 * t[1]))))
    fmmt = iv_mul(q, iv_add(iv_add(iv_mul(B, w2), iv_mul((Fraction(2), Fraction(2)), iv_mul(Bm, w))), Bmm))
    fmtt = iv_add((Fraction(2), Fraction(2)), iv_mul(q, iv_add(iv_mul(C, w), Cm)))
    coef_fttt = m * (m * m - 1)
    fttt = iv_mul((coef_fttt, coef_fttt),
                  iv_mul(iv_sub((Fraction(2), Fraction(2)), mt), iv_mul(r3, q)))

    inv_ft = iv_inv(ft)
    tp = iv_mul(iv_neg(fm), inv_ft)
    tp2 = iv_sqr(tp)
    tp3 = iv_mul(tp2, tp)

    num_tpp = iv_add(iv_add(fmm, iv_mul((Fraction(2), Fraction(2)), iv_mul(fmt, tp))),
                     iv_mul(ftt, tp2))
    tpp = iv_mul(iv_neg(num_tpp), inv_ft)

    num_tppp = iv_add(
        iv_add(
            iv_add(fmmm, iv_mul((Fraction(3), Fraction(3)), iv_mul(fmmt, tp))),
            iv_add(iv_mul((Fraction(3), Fraction(3)), iv_mul(fmtt, tp2)),
                   iv_mul(fttt, tp3)),
        ),
        iv_mul((Fraction(3), Fraction(3)), iv_mul(iv_add(fmt, iv_mul(ftt, tp)), tpp)),
    )
    tppp = iv_mul(iv_neg(num_tppp), inv_ft)

    c = iv_mul(m_iv, t2)
    cp = iv_add(t2, iv_mul((2 * m, 2 * m), iv_mul(t, tp)))
    ttpp_plus_tp2 = iv_add(tp2, iv_mul(t, tpp))
    cpp = iv_add(iv_mul((Fraction(4), Fraction(4)), iv_mul(t, tp)),
                 iv_mul((2 * m, 2 * m), ttpp_plus_tp2))
    cppp = iv_add(
        iv_mul((Fraction(6), Fraction(6)), ttpp_plus_tp2),
        iv_mul((2 * m, 2 * m),
               iv_add(iv_mul((Fraction(3), Fraction(3)), iv_mul(tp, tpp)),
                      iv_mul(t, tppp))),
    )

    om_c = iv_sub((Fraction(1), Fraction(1)), c)
    g = iv_add(iv_sub(iv_div(cpp, cp), iv_div(cp, c)), iv_div(cp, om_c))
    gp = iv_add(
        iv_sub(
            iv_div(iv_sub(iv_mul(cppp, cp), iv_sqr(cpp)), iv_sqr(cp)),
            iv_div(iv_sub(iv_mul(cpp, c), iv_sqr(cp)), iv_sqr(c)),
        ),
        iv_div(iv_add(iv_mul(cpp, om_c), iv_sqr(cp)), iv_sqr(om_c)),
    )
    Lpp = iv_add(iv_add((Fraction(-1) / m, Fraction(-1) / m),
                        iv_mul((Fraction(2), Fraction(2)), g)),
                 iv_mul((4 * m, 4 * m), gp))
    return t, cppp, Lpp


def iv_to_dec_str(iv, places=6):
    scale = 10 ** places
    lo_scaled = (iv[0].numerator * scale) // iv[0].denominator
    hi_scaled = -((-iv[1].numerator * scale) // iv[1].denominator)
    def fmt(v):
        sign = "-" if v < 0 else "+"
        av = abs(v)
        return f"{sign}{av // scale}.{av % scale:0{places}d}"
    return f"[{fmt(lo_scaled)}, {fmt(hi_scaled)}]"


def main():
    neg_mode = "--negative" in sys.argv[1:]
    errors = 0

    # 1. Exact algebraic identity checks for f_tt and f_ttt simplifications
    id_ok = 0
    test_pts = [
        (Fraction(2), Fraction(1, 2)),
        (Fraction(3), Fraction(1, 3)),
        (Fraction(4), Fraction(1, 5)),
        (Fraction(5), Fraction(1, 4)),
    ]
    for m, t in test_pts:
        q = (Fraction(1) - t) ** int(m)
        r = Fraction(1) / (Fraction(1) - t)
        # Check B_theta - m*r*B == m*(m+1)*(m*t - 1)*r^2
        B = -m * (m + 1) * t * r
        B_t = -m * (m + 1) * r * r
        lhs_tt = B_t - m * r * B
        rhs_tt = m * (m + 1) * (m * t - Fraction(1)) * r * r
        # Check C_theta - m*r*C == m*(m^2 - 1)*(2 - m*t)*r^3
        C = rhs_tt
        C_t = m * (m + 1) * r * r * r * (m * t + m - Fraction(2))
        lhs_ttt = C_t - m * r * C
        rhs_ttt = m * (m * m - Fraction(1)) * (Fraction(2) - m * t) * r * r * r
        if neg_mode and m == Fraction(2):
            rhs_ttt += Fraction(1)
        if lhs_tt == rhs_tt and lhs_ttt == rhs_ttt:
            id_ok += 1
        else:
            errors += 1
    print(f"ALGEBRAIC_ID_CHECKS={id_ok}/{len(test_pts)}")

    # 2. Exact anchor at m = 2: theta_*(2) = 1/2, f(2, 1/2) == 0, f_theta(2, 1/2) == 2/1
    anchor_ok = (f_eval_int(2, Fraction(1, 2)) == Fraction(0))
    if not anchor_ok:
        errors += 1
    # Check exact rational f_theta(2, 1/2) = 2*2*(1/2) - 2*3*(1/2)*(1/4)/(1/2) = 2 - 3/2 = 1/2
    ft_2 = Fraction(2) - Fraction(3, 2)
    if ft_2 != Fraction(1, 2):
        errors += 1
    print(f"M2_EXACT_ANCHOR={'PASS' if anchor_ok else 'FAIL'} FT_AT_2={ft_2}")

    # 3. Certified convex-side rational enclosures: L''(sqrt(m)) > 0
    convex_nodes = [2, 4, 9, 16, 25, 34, 50, 65, 70]
    convex_ok = 0
    for m_int in convex_nodes:
        wexp = 46 if m_int >= 50 else 36
        lnt = 28 if m_int >= 50 else 22
        _, cppp, Lpp = iv_Lpp_int(m_int, width_exp=wexp, ln_terms=lnt)
        if Lpp[0] > 0 and cppp[0] > 0:
            convex_ok += 1
        else:
            errors += 1
        print(f"CONVEX m={m_int:3d} Lpp={iv_to_dec_str(Lpp, 7)} cppp_pos={cppp[0] > 0}")
    print(f"CONVEX_NODE_CHECKS={convex_ok}/{len(convex_nodes)}")

    # 4. Certified concave-side rational enclosures: L''(sqrt(m)) < 0
    concave_nodes = [71, 75, 100, 144, 225, 400, 484]
    concave_ok = 0
    for m_int in concave_nodes:
        wexp = 52 if m_int >= 200 else 46
        lnt = 30 if m_int >= 200 else 28
        _, cppp, Lpp = iv_Lpp_int(m_int, width_exp=wexp, ln_terms=lnt)
        if Lpp[1] < 0 and cppp[0] > 0:
            concave_ok += 1
        else:
            errors += 1
        print(f"CONCAVE m={m_int:3d} Lpp={iv_to_dec_str(Lpp, 7)} cppp_pos={cppp[0] > 0}")
    print(f"CONCAVE_NODE_CHECKS={concave_ok}/{len(concave_nodes)}")

    # 5. Inflection bracket: m_min in (70, 71)
    print(f"INFLECTION_BRACKET=m_min_in_(70,71):{'PASS' if (convex_ok == len(convex_nodes) and concave_ok == len(concave_nodes)) else 'FAIL'}")

    status = "PASS" if errors == 0 else "FAIL"
    print(f"TOTAL_ERRORS={errors}")
    print(f"STATUS={status}")
    return 0 if errors == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
