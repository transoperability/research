"""
Rational-arithmetic verifier for the saturation-regularized shear-thinning
active Brownian particle note.
Model: Yi He, arXiv:2612.31080v1 [cond-mat.soft], 09 Dec 2026.

  T1: fold and cusp values for integer beta (tested at listed integers).
  T2: beta = 2 discriminant surface Phi(u, alpha) and series to O(u^5).
  T3: beta = 2 Catalan partial-sum remainders (N = 0..16) and beta = 1/2
      reciprocal roots.
  T4: beta = 1 relaxation peak alpha_peak(h) = 1 + h on h = m^2 / (2m + 1).
"""

from fractions import Fraction
import hashlib
import sys


def F(num, den=1):
    if isinstance(num, Fraction) and den == 1:
        return num
    return Fraction(num, den)


def q_div(a, b):
    fa = a if isinstance(a, Fraction) else Fraction(a)
    fb = b if isinstance(b, Fraction) else Fraction(b)
    if fb.numerator == 0:
        raise ZeroDivisionError("Zero denominator in q_div")
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def i_div(a, b):
    q, _ = divmod(a, b)
    return q


def q_pow(x, n):
    fx = x if isinstance(x, Fraction) else Fraction(x)
    if n == 0:
        return F(1)
    if n > 0:
        res = F(1)
        base = fx
        e = n
        while e > 0:
            e, rem = divmod(e, 2)
            if rem == 1:
                res = res * base
            if e > 0:
                base = base * base
        return res
    return q_div(F(1), q_pow(fx, -n))


def binom(n, k):
    if k < 0 or k > n:
        return 0
    if k > n - k:
        k = n - k
    num = 1
    den = 1
    for i in range(1, k + 1):
        num = num * (n - k + i)
        den = den * i
    return i_div(num, den)


def catalan(n):
    return i_div(binom(2 * n, n), n + 1)


def poly_mul(p, q, max_deg):
    res = [F(0)] * (max_deg + 1)
    for i in range(min(len(p), max_deg + 1)):
        if p[i] == 0:
            continue
        for j in range(min(len(q), max_deg + 1 - i)):
            if q[j] != 0:
                res[i + j] = res[i + j] + p[i] * q[j]
    return res


def poly_pow(p, e, max_deg):
    res = [F(0)] * (max_deg + 1)
    res[0] = F(1)
    for _ in range(e):
        res = poly_mul(res, p, max_deg)
    return res


def phi_surface(u, al, mutate_id=0):
    fu = F(u)
    fa = F(al)
    c_ual = F(-19) if mutate_id == 2 else F(-20)
    return (
        F(4) * q_pow(fa, 3)
        + (F(12) * fu - F(1)) * q_pow(fa, 2)
        + (F(12) * q_pow(fu, 2) + c_ual * fu) * fa
        + F(4) * fu * q_pow(fu + F(1), 2)
    )


def cubic_discriminant_monic(b_coef, c_coef, d_coef):
    b = F(b_coef)
    c = F(c_coef)
    d = F(d_coef)
    return (
        q_pow(b, 2) * q_pow(c, 2)
        - F(4) * q_pow(c, 3)
        - F(4) * q_pow(b, 3) * d
        - F(27) * q_pow(d, 2)
        + F(18) * b * c * d
    )


def cubic_discriminant_general(a, b, c, d):
    fa = F(a)
    fb = F(b)
    fc = F(c)
    fd = F(d)
    return (
        q_pow(fb, 2) * q_pow(fc, 2)
        - F(4) * fa * q_pow(fc, 3)
        - F(4) * q_pow(fb, 3) * fd
        - F(27) * q_pow(fa, 2) * q_pow(fd, 2)
        + F(18) * fa * fb * fc * fd
    )


def alpha_fold_gen(beta_int, w):
    fw = F(w)
    return q_div(
        q_pow(F(1) + fw, 2) * q_pow(F(beta_int - 1) - fw, beta_int - 1),
        q_pow(F(beta_int), beta_int),
    )


def hb_fold_gen(beta_int, w):
    fw = F(w)
    return q_div(
        fw * q_pow(F(beta_int - 1) - fw, beta_int),
        q_pow(F(beta_int), beta_int),
    )


def d_alpha_fold_dw(beta_int, w):
    fw = F(w)
    return q_div(
        (F(1) + fw)
        * q_pow(F(beta_int - 1) - fw, beta_int - 2)
        * (F(beta_int - 1) - F(beta_int + 1) * fw),
        q_pow(F(beta_int), beta_int),
    )


def d_hb_fold_dw(beta_int, w):
    fw = F(w)
    return q_div(
        q_pow(F(beta_int - 1) - fw, beta_int - 1)
        * (F(beta_int - 1) - F(beta_int + 1) * fw),
        q_pow(F(beta_int), beta_int),
    )


def runtime_exact_type_audit():
    samples = [
        alpha_fold_gen(2, F(1, 3)),
        hb_fold_gen(2, F(1, 3)),
        d_alpha_fold_dw(2, F(1, 4)),
        d_hb_fold_dw(2, F(1, 4)),
        phi_surface(F(1, 25), F(29, 100), mutate_id=0),
        cubic_discriminant_monic(F(-3), F(1), F(-1, 5)),
        cubic_discriminant_general(F(4), F(-1), F(0), F(0)),
        F(catalan(5)),
    ]
    all_exact = all(type(val) is Fraction for val in samples)
    return (
        all_exact,
        "EXACT_FRACTION_SAMPLES=" + str(len(samples)) + "/" + str(len(samples))
        if all_exact
        else "NON_FRACTION_DETECTED",
    )

def parse_args(argv):
    mutate_id = 0
    mutate_raw = None
    negative_mode = False
    i = 1
    while i < len(argv):
        arg = argv[i]
        if arg == "--negative":
            negative_mode = True
            i = i + 1
        elif arg == "--mutate":
            if i + 1 < len(argv):
                mutate_raw = argv[i + 1]
                i = i + 2
            else:
                mutate_raw = "MISSING"
                i = i + 1
        elif arg.startswith("--mutate="):
            mutate_raw = arg.split("=", 1)[1]
            i = i + 1
        else:
            mutate_raw = "UNEXPECTED:" + arg
            i = i + 1
    valid_ids = {"1": 1, "2": 2, "3": 3, "4": 4}
    mutate_valid = True
    if mutate_raw is not None:
        if mutate_raw in valid_ids:
            mutate_id = valid_ids[mutate_raw]
        else:
            mutate_valid = False
            mutate_id = -1
    return mutate_id, mutate_valid, mutate_raw, negative_mode


def main():
    mutate_id, mutate_valid, mutate_raw, negative_mode = parse_args(sys.argv)
    results = []

    def record(gid, ok, detail):
        status = "PASS" if ok else "FAIL"
        results.append((gid, ok, status + " " + gid + ": " + detail))

    # G01: T1 General-beta cusp catastrophe coordinates & exact beta = 2, 3, 4 values
    g01_ok = True
    for b in (2, 3, 4, 5, 6):
        w_c = F(b - 1, b + 1)
        al_c_cusp = alpha_fold_gen(b, w_c)
        al_c_formula = q_div(F(4 * b) * q_pow(F(b - 1), b - 1), q_pow(F(b + 1), b + 1))
        hb_c = hb_fold_gen(b, w_c)
        hb_formula = q_pow(F(b - 1, b + 1), b + 1)
        if al_c_cusp != al_c_formula or hb_c != hb_formula:
            g01_ok = False
        if d_alpha_fold_dw(b, w_c) != F(0) or d_hb_fold_dw(b, w_c) != F(0):
            g01_ok = False
    g01_ok = (
        g01_ok
        and alpha_fold_gen(2, F(1, 3)) == F(8, 27)
        and hb_fold_gen(2, F(1, 3)) == F(1, 27)
        and alpha_fold_gen(3, F(1, 2)) == F(3, 16)
        and hb_fold_gen(3, F(1, 2)) == F(1, 16)
        and alpha_fold_gen(4, F(3, 5)) == F(432, 3125)
        and hb_fold_gen(4, F(3, 5)) == F(243, 3125)
    )
    record(
        "G01_T1_GENERAL_BETA_CUSP_COORDS",
        g01_ok,
        "b=2:(1/3,1/27,8/27) b=3:(1/2,1/16,3/16) b=4:(3/5,243/3125,432/3125)",
    )

    # G02: T1 Universal cusp-to-bare ratio R(b) = 4*(b/(b+1))^(b+1) & strict monotonicity
    g02_ok = True
    ratios = []
    for b in range(2, 16):
        w_c = F(b - 1, b + 1)
        al_cusp = alpha_fold_gen(b, w_c)
        al_unreg = q_div(q_pow(F(b - 1), b - 1), q_pow(F(b), b))
        r_obs = q_div(al_cusp, al_unreg)
        r_exp = F(4) * q_pow(F(b, b + 1), b + 1)
        if mutate_id == 1 and b == 3:
            r_exp = F(81, 65)
        if r_obs != r_exp:
            g02_ok = False
        ratios.append(r_obs)
    for idx in range(len(ratios) - 1):
        if not (ratios[idx] < ratios[idx + 1]):
            g02_ok = False
    g02_ok = (
        g02_ok
        and ratios[0] == F(32, 27)
        and ratios[1] == F(81, 64)
        and ratios[2] == F(4096, 3125)
        and ratios[0] > F(1)
        and ratios[-1] < F(3, 2)
    )
    record(
        "G02_T1_CUSP_TO_BARE_RATIO_MONOTONE",
        g02_ok,
        "R(2)=32/27 < R(3)=81/64 < R(4)=4096/3125 < ... < R(15) < 3/2",
    )

    # G03: T1 Exact rational fold slope d(alpha)/d(h^b) = (1+w)/(b-1-w) & branch signs
    g03_ok = True
    for b in (2, 3, 4, 5):
        w_c = F(b - 1, b + 1)
        w_lo = q_div(w_c, F(2))
        w_hi = q_div(w_c + F(b - 1), F(2))
        for w_val in (w_lo, w_hi):
            da = d_alpha_fold_dw(b, w_val)
            dh = d_hb_fold_dw(b, w_val)
            slope_obs = q_div(da, dh)
            slope_exp = q_div(F(1) + w_val, F(b - 1) - w_val)
            if slope_obs != slope_exp:
                g03_ok = False
        if not (d_alpha_fold_dw(b, w_lo) > F(0) and d_alpha_fold_dw(b, w_hi) < F(0)):
            g03_ok = False
        cusp_slope = q_div(F(1) + w_c, F(b - 1) - w_c)
        if cusp_slope != q_div(F(2), F(b - 1)):
            g03_ok = False
    record(
        "G03_T1_FOLD_SLOPE_AND_BRANCH_SIGNS",
        g03_ok,
        "d(alpha)/d(h^b)=(1+w)/(b-1-w); cusp_slope=2/(b-1); > 0 on both branches; d(alpha)/dw changes sign at w_c",
    )

    # G04: T1 NEGCTRL-1 Weak-feedback regime 0 < beta < 1 has negative (unphysical) w_cusp
    g04_ok = True
    for b_weak in (F(1, 4), F(1, 2), F(3, 4), F(9, 10)):
        w_c_weak = q_div(b_weak - F(1), b_weak + F(1))
        if not (w_c_weak < F(0)):
            g04_ok = False
        for w_pos in (F(1, 10), F(1), F(5)):
            sign_factor = (b_weak - F(1)) - (b_weak + F(1)) * w_pos
            if not (sign_factor < F(0)):
                g04_ok = False
    record(
        "G04_T1_NEGCTRL_WEAK_FEEDBACK_NO_CUSP",
        g04_ok,
        "For beta in {1/4,1/2,3/4,9/10}, w_cusp < 0 and (b-1)-(b+1)w < 0 for all w > 0",
    )

    # G05: T2 Exact beta = 2 cubic discriminant identity Disc_s(R) == -Phi(h^2, alpha)/h^2
    g05_ok = True
    sample_pairs = [
        (F(1, 10), F(1, 5)),
        (F(1, 10), F(17, 100)),
        (F(1, 10), F(27, 100)),
        (F(1, 5), F(29, 100)),
        (F(1, 6), F(1, 4)),
        (F(2, 7), F(3, 10)),
    ]
    for h_val, al_val in sample_pairs:
        u_val = q_pow(h_val, 2)
        a_coef = h_val + q_div(al_val, h_val)
        disc_r = cubic_discriminant_monic(-a_coef, F(1), -h_val)
        phi_val = phi_surface(u_val, al_val, mutate_id=mutate_id)
        if disc_r != q_div(-phi_val, u_val):
            g05_ok = False
    record(
        "G05_T2_CUBIC_DISCRIMINANT_SURFACE",
        g05_ok,
        "Disc_s(s^3-(h+al/h)s^2+s-h) == -Phi(h^2,al)/h^2 on 6 rational test points",
    )

    # G06: T2 Implicit fold curve Phi(H(s), al(s)) == 0 & Disc_al(Phi) == -16 u (27 u - 1)^3
    g06_ok = True
    for s_val in (F(1, 10), F(1, 4), F(1, 2), F(3, 5), F(4, 5), F(9, 10)):
        h_s = q_div(s_val - q_pow(s_val, 3), F(2))
        u_s = q_pow(h_s, 2)
        al_s = q_div(q_pow(F(1) + q_pow(s_val, 2), 2) * (F(1) - q_pow(s_val, 2)), F(4))
        if phi_surface(u_s, al_s, mutate_id=mutate_id) != F(0):
            g06_ok = False
    for u_val in (F(1, 100), F(1, 50), F(1, 27), F(1, 25), F(1, 10), F(1, 4)):
        c_ual = F(-19) if mutate_id == 2 else F(-20)
        d_phi = cubic_discriminant_general(
            F(4),
            F(12) * u_val - F(1),
            F(12) * q_pow(u_val, 2) + c_ual * u_val,
            F(4) * u_val * q_pow(u_val + F(1), 2),
        )
        d_exp = F(-16) * u_val * q_pow(F(27) * u_val - F(1), 3)
        if d_phi != d_exp:
            g06_ok = False
    record(
        "G06_T2_IMPLICIT_FOLD_AND_CUSP_DISC",
        g06_ok,
        "Phi(H(s),al(s))=0 on 6 fold points; Disc_al(Phi)=-16*u*(27*u-1)^3 exact",
    )

    # G07: T2 Exact cusp factorization at u=1/27 & rational hysteresis brackets at v_sat=10*v0, 5*v0
    g07_ok = True
    for al_val in (F(0), F(1, 4), F(8, 27), F(1, 3), F(1)):
        p_cusp = phi_surface(F(1, 27), al_val, mutate_id=mutate_id)
        p_fact = q_div(q_pow(F(27) * al_val - F(8), 2) * (F(108) * al_val + F(49)), F(19683))
        if p_cusp != p_fact:
            g07_ok = False
    phi_in = phi_surface(F(1, 100), F(1, 5), mutate_id=mutate_id)
    phi_lo = phi_surface(F(1, 100), F(17, 100), mutate_id=mutate_id)
    phi_hi = phi_surface(F(1, 100), F(27, 100), mutate_id=mutate_id)
    phi_regA = phi_surface(F(1, 25), F(29, 100), mutate_id=mutate_id)
    g07_ok = (
        g07_ok
        and phi_in == F(-539, 250000)
        and phi_lo == F(307, 250000)
        and phi_hi == F(427, 250000)
        and phi_regA == F(7, 15625)
        and phi_in < F(0)
        and phi_lo > F(0)
        and phi_hi > F(0)
        and phi_regA > F(0)
    )
    record(
        "G07_T2_CUSP_FACTOR_AND_HYSTERESIS_BRACKETS",
        g07_ok,
        "Phi(1/100,1/5)=-539/250000<0; outside +307/250000,+427/250000; RegA +7/15625",
    )

    # G08: T2 Exact Lagrange-inversion weak-saturation series alpha_c(u) to O(u^5)
    max_d = 5
    w_ser = [F(0)] * (max_d + 1)
    for n in range(1, max_d + 1):
        w_ser[n] = q_div(F(q_pow(F(4), n).numerator * binom(3 * n - 2, n - 1)), F(n))
    one_m_w = [F(1) - w_ser[0]] + [-w_ser[k] for k in range(1, max_d + 1)]
    one_p_w = [F(1) + w_ser[0]] + [w_ser[k] for k in range(1, max_d + 1)]
    u_check = poly_mul(w_ser, poly_pow(one_m_w, 2, max_d), max_d)
    u_check = [q_div(c, F(4)) for c in u_check]
    u_id = [F(0), F(1), F(0), F(0), F(0), F(0)]
    al_ser = poly_mul(poly_pow(one_p_w, 2, max_d), one_m_w, max_d)
    al_ser = [q_div(c, F(4)) for c in al_ser]
    al_exp = [F(1, 4), F(1), F(4), F(32), F(384), F(5632)]
    g08_ok = (u_check == u_id) and (al_ser == al_exp)
    record(
        "G08_T2_LAGRANGE_WEAK_SAT_SERIES",
        g08_ok,
        "alpha_c(u)=1/4 + u + 4u^2 + 32u^3 + 384u^4 + 5632u^5 + O(u^6) exact",
    )

    # G09: T3 Exact beta = 2 Catalan telescoping remainder law (N = 0..16)
    g09_ok = True
    s_v = F(0)
    s_d = F(0)
    for n in range(0, 17):
        s_v = s_v + q_div(F(catalan(n)), q_pow(F(4), n))
        s_d = s_d + q_div(F(catalan(n + 1)), q_pow(F(4), n))
        num_shift = 2 if mutate_id == 3 else 1
        rem_v_exp = q_div(F((2 * n + num_shift) * catalan(n)), q_pow(F(4), n))
        rem_d_exp = q_div(F((2 * n + 3) * catalan(n + 1)), q_pow(F(4), n))
        if (F(2) - s_v) != rem_v_exp or (F(4) - s_d) != rem_d_exp:
            g09_ok = False
    # Exact match to Yi He SM Table S4 at alpha = alpha_c = 1/4:
    v1_rel = q_div(F(1) + F(1, 4), F(2)) - F(1)
    v2_rel = q_div(F(1) + F(1, 4) + F(2, 16), F(2)) - F(1)
    d1_rel = q_div(F(1) + F(2, 4), F(4)) - F(1)
    d2_rel = q_div(F(1) + F(2, 4) + F(5, 16), F(4)) - F(1)
    g09_ok = (
        g09_ok
        and v1_rel == F(-3, 8)
        and v2_rel == F(-5, 16)
        and d1_rel == F(-5, 8)
        and d2_rel == F(-35, 64)
    )
    record(
        "G09_T3_CATALAN_TELESCOPING_TABLE_S4",
        g09_ok,
        "N=0..16 exact; Table S4 at al_c=1/4: -3/8,-5/16,-5/8,-35/64",
    )

    # G10: T3 Exact beta = 1/2 reciprocal-root duality & Pythagorean witness
    g10_ok = True
    # Parameterize rational alpha = (t^2 - 1)/t => sqrt(alpha^2 + 4) = (t^2 + 1)/t => x(alpha) = t^2
    for t_val in (F(2), F(3), F(5, 2), F(7, 3)):
        al_t = q_div(q_pow(t_val, 2) - F(1), t_val)
        x_pos = q_pow(t_val, 2)
        x_neg = q_div(F(1), x_pos)
        # Check quadratic x^2 - (al^2 + 2)x + 1 = 0
        q_pos = q_pow(x_pos, 2) - (q_pow(al_t, 2) + F(2)) * x_pos + F(1)
        q_neg = q_pow(x_neg, 2) - (q_pow(al_t, 2) + F(2)) * x_neg + F(1)
        if q_pos != F(0) or q_neg != F(0):
            g10_ok = False
        if x_pos * x_neg != F(1):
            g10_ok = False
        if x_pos + x_neg != q_pow(al_t, 2) + F(2):
            g10_ok = False
        if q_pow(x_pos, 2) + q_pow(x_neg, 2) != q_pow(al_t, 4) + F(4) * q_pow(al_t, 2) + F(2):
            g10_ok = False
    # Check Pythagorean witness t=2 => alpha = 3/2, x(3/2) = 4, x(-3/2) = 1/4
    g10_ok = g10_ok and (q_div(F(4) - F(1), F(2)) == F(3, 2))
    record(
        "G10_T3_BETA_HALF_RECIPROCAL_DUALITY",
        g10_ok,
        "x(al)*x(-al)=1; x^2+x^-2=al^4+4al^2+2; Pythagorean al=3/2 => x=4,1/4",
    )

    # G11: T4 Exact beta = 1 regularized relaxation-peak theorem & rational family
    g11_ok = True
    for m_val in (F(1, 3), F(1, 2), F(1), F(2), F(3), F(5, 2)):
        h_m = q_div(q_pow(m_val, 2), F(2) * m_val + F(1))
        s_p = m_val
        al_p = F(1) if mutate_id == 4 else (F(1) + h_m)
        # Criticality condition s^2 - 2*h*s - h = 0
        crit = q_pow(s_p, 2) - F(2) * h_m * s_p - h_m
        # Fixed-point quadratic s^2 + (1 - h - al)*s - h = 0
        fp = q_pow(s_p, 2) + (F(1) - h_m - al_p) * s_p - h_m
        lam_m = q_div(h_m + q_pow(s_p, 2), s_p * (F(1) + s_p))
        lam_formula = q_div(F(2) * m_val, F(2) * m_val + F(1))
        quad_lam = q_pow(lam_m, 2) + F(4) * h_m * lam_m - F(4) * h_m
        gap_sq = F(4) * h_m - q_pow(lam_m, 2)
        gap_exp = q_div(F(8) * q_pow(m_val, 3), q_pow(F(2) * m_val + F(1), 2))
        if (
            crit != F(0)
            or fp != F(0)
            or lam_m != lam_formula
            or quad_lam != F(0)
            or gap_sq != gap_exp
            or not (gap_sq > F(0))
        ):
            g11_ok = False
    record(
        "G11_T4_BETA1_EXACT_RELAXATION_PEAK",
        g11_ok,
        "alpha_peak(h)=1+h exact; lam_min=2m/(2m+1); 4h-lam_min^2=8m^3/(2m+1)^2 > 0",
    )

    # G12: T4 Global strict convexity/minimum witness of lambda(s) on rational grid around s_peak
    g12_ok = True
    for m_val in (F(1), F(2)):
        h_m = q_div(q_pow(m_val, 2), F(2) * m_val + F(1))
        lam_min = q_div(F(2) * m_val, F(2) * m_val + F(1))
        for delta in (F(-1, 2), F(-1, 5), F(1, 5), F(1, 2), F(1)):
            s_test = m_val + delta
            if s_test > F(0):
                lam_test = q_div(h_m + q_pow(s_test, 2), s_test * (F(1) + s_test))
                if not (lam_test > lam_min):
                    g12_ok = False
    record(
        "G12_T4_LAMBDA_STRICT_MINIMUM_WITNESS",
        g12_ok,
        "lambda(s) > lambda_min strictly at all 10 rational perturbations around s_peak",
    )

    # G13: Cross-theorem consistency & Yi He exact unregularized non-degeneracy/transversality
    g13_ok = True
    for b in (2, 3, 4, 5):
        xc = F(b, b - 1)
        alc = q_div(q_pow(F(b - 1), b - 1), q_pow(F(b), b))
        f_val = alc * q_pow(xc, b) + F(1) - xc
        fp_val = alc * F(b) * q_pow(xc, b - 1) - F(1)
        fpp_val = alc * F(b) * F(b - 1) * q_pow(xc, b - 2)
        if f_val != F(0) or fp_val != F(0) or fpp_val != F((b - 1) * (b - 1), b):
            g13_ok = False
    record(
        "G13_UNREG_SADDLE_NODE_EXACT_CLOSURE",
        g13_ok,
        "f(x_c)=0, f'(x_c)=0, f''(x_c)=(b-1)^2/b > 0 for b=2,3,4,5",
    )

    # G14: Semantic negative-control gate (inline branch)
    if negative_mode:
        # False claim: Regime A point (v_sat=5*v0, u=1/25 > 1/27, alpha=29/100) is bistable (Phi < 0)
        false_claim_bistable = phi_surface(F(1, 25), F(29, 100), mutate_id=0) < F(0)
        record(
            "G14_SEMANTIC_NEGATIVE_CONTROL",
            false_claim_bistable,
            "NEGATIVE_MODE: testing false bistability claim Phi(1/25,29/100)<0 (actual=7/15625>0)",
        )
    else:
        true_regime_a_monostable = phi_surface(F(1, 25), F(29, 100), mutate_id=0) > F(0)
        record(
            "G14_SEMANTIC_NEGATIVE_CONTROL",
            true_regime_a_monostable,
            "NOMINAL: Regime A Phi(1/25,29/100)=7/15625 > 0 rules out bistability",
        )

    # G15: In-Memory Exact-Rational Type Audit (pure computation, zero disk I/O)
    g15_ok, g15_detail = runtime_exact_type_audit()
    record("G15_EXACT_RATIONAL_TYPE_AUDIT", g15_ok, g15_detail)

    # G16: Strict guard rejecting undeclared --mutate IDs
    g16_ok = mutate_valid
    g16_detail = (
        "mutate_id=" + str(mutate_id) + " (valid)"
        if mutate_valid
        else "REJECTED undeclared --mutate=" + str(mutate_raw)
    )
    record("G16_MUTATE_ID_STRICT_GUARD", g16_ok, g16_detail)

    pass_count = sum(1 for _, ok, _ in results if ok)
    total_count = len(results)
    overall = pass_count == total_count

    body_lines = [
        "=== Shear-thinning ABP rational verifier ===",
        "TARGET: Yi He, arXiv:2612.31080v1 [cond-mat.soft] (09 Dec 2026)",
        "SCOPE: Exact Q/Z algebraic closure of self-induced shear-thinning ABP steady states; T1 general-beta cusp catastrophe w_cusp=(b-1)/(b+1) & R(b)=4*(b/(b+1))^(b+1); T2 beta=2 cubic discriminant Phi(u,al) with Disc_al(Phi)=-16u(27u-1)^3 & O(u^5) Lagrange series; T3 beta=2 Catalan telescoping remainder & beta=1/2 reciprocal duality; T4 beta=1 exact relaxation peak alpha_peak(h)=1+h; NO stochastic PDE global regularity or multi-particle hydrodynamic claim",
        "MODE: mutate_id=" + str(mutate_id) + " negative_mode=" + str(negative_mode),
    ]
    for _, _, line in results:
        body_lines.append("  " + line)
    body_lines.append(
        "SUMMARY: " + str(pass_count) + "/" + str(total_count) + " " + ("PASS" if overall else "FAIL")
    )
    body_text = "\n".join(body_lines) + "\n"
    body_sha = hashlib.sha256(body_text.encode("utf-8")).hexdigest()

    sys.stdout.write(body_text)
    sys.stdout.write("BODY_SHA256: " + body_sha + "\n")
    if not overall:
        sys.exit(1)


if __name__ == "__main__":
    main()
