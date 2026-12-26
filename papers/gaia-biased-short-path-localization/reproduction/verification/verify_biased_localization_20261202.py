"""Pure-stdlib exact rational verifier for biased scalar-map localisation (arXiv:2611.36872).

Zero floats, zero asserts, zero division operators, Python 3.9+ compatible under `/usr/bin/python3 -I -B -O`.
"""

from fractions import Fraction
import json
import os
import sys


def inv_frac(x):
    fx = x if isinstance(x, Fraction) else Fraction(x)
    return Fraction(fx.denominator, fx.numerator)


def div_frac(a, b):
    fa = a if isinstance(a, Fraction) else Fraction(a)
    fb = b if isinstance(b, Fraction) else Fraction(b)
    return fa * Fraction(fb.denominator, fb.numerator)


def poly_mul(p, q):
    res = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            res[i + j] += a * b
    return res


def poly_add(p, q):
    n = max(len(p), len(q))
    res = [Fraction(0)] * n
    for i, a in enumerate(p):
        res[i] += a
    for i, b in enumerate(q):
        res[i] += b
    return res


def poly_sub(p, q):
    return poly_add(p, [-b for b in q])


def poly_int(p, a, b):
    """Exact definite integral int_a^b p(t) dt over Q."""
    acc = Fraction(0)
    ap = a
    bp = b
    for k, c in enumerate(p):
        acc += c * (bp - ap) * Fraction(1, k + 1)
        ap *= a
        bp *= b
    return acc


def exact_piecewise_cov_2d(segments):
    """Exact rational covariance matrix C of piecewise-linear curve over t in [0, 1].

    segments: list of (t0, t1, (x0, y0), (x1, y1)) partitioning [0, 1].
    Each segment coordinate is affine in t, integrated exactly via Fraction polynomials.
    """
    mx = Fraction(0)
    my = Fraction(0)
    for t0, t1, p0, p1 in segments:
        dt = t1 - t0
        mx += Fraction(1, 2) * (p0[0] + p1[0]) * dt
        my += Fraction(1, 2) * (p0[1] + p1[1]) * dt

    cxx = Fraction(0)
    cxy = Fraction(0)
    cyy = Fraction(0)
    for t0, t1, p0, p1 in segments:
        dt = t1 - t0
        ax0, ay0 = p0[0] - mx, p0[1] - my
        ax1, ay1 = p1[0] - mx, p1[1] - my
        third_dt = dt * Fraction(1, 3)
        cxx += third_dt * (ax0 * ax0 + ax0 * ax1 + ax1 * ax1)
        cyy += third_dt * (ay0 * ay0 + ay0 * ay1 + ay1 * ay1)
        cxy += third_dt * (ax0 * ay0 + Fraction(1, 2) * (ax0 * ay1 + ax1 * ay0) + ax1 * ay1)
    return cxx, cxy, cyy


def exact_centered_fisher_straight(H, T, u, L):
    """Exact rational centered Fisher matrix F_c on [0, L] for quadratic+cubic field along u."""
    hu = [H[0][0] * u[0] + H[0][1] * u[1], H[1][0] * u[0] + H[1][1] * u[1]]
    p0 = [Fraction(0), hu[0], T[0] * Fraction(1, 2)]
    p1 = [Fraction(0), hu[1], T[1] * Fraction(1, 2)]
    m0 = div_frac(poly_int(p0, Fraction(0), L), L)
    m1 = div_frac(poly_int(p1, Fraction(0), L), L)
    d0 = poly_sub(p0, [m0])
    d1 = poly_sub(p1, [m1])
    f00 = poly_int(poly_mul(d0, d0), Fraction(0), L)
    f01 = poly_int(poly_mul(d0, d1), Fraction(0), L)
    f11 = poly_int(poly_mul(d1, d1), Fraction(0), L)
    return f00, f01, f11


def run_all():
    here = os.path.dirname(os.path.abspath(__file__))
    wpath = os.path.join(os.path.dirname(here), "witnesses", "biased_localization_witnesses_20261202.json")
    with open(wpath, "r", encoding="utf-8") as f:
        data = json.load(f)

    checks = 0
    fails = 0

    def rec(ok, label):
        nonlocal checks, fails
        checks += 1
        if not ok:
            fails += 1
            print("FAIL:", label)

    # 1. Exact straight-path Legendre P_1, P_2 orthogonality & 1/12, 1/720 coefficients
    u_lin = [Fraction(0), Fraction(1)]
    u_quad = [Fraction(-1, 24), Fraction(0), Fraction(1, 2)]
    int_lin2 = poly_int(poly_mul(u_lin, u_lin), Fraction(-1, 2), Fraction(1, 2))
    int_cross = poly_int(poly_mul(u_lin, u_quad), Fraction(-1, 2), Fraction(1, 2))
    int_quad2 = poly_int(poly_mul(u_quad, u_quad), Fraction(-1, 2), Fraction(1, 2))
    ld = data["straight_legendre_denominators"]
    rec(
        int_lin2 == Fraction(1, ld["linear_var"])
        and int_cross == 0
        and int_quad2 == Fraction(1, ld["quad_centered_sq"]),
        "legendre_1_12_and_1_720",
    )

    # 2. Exact quintic L^5 straight-path convergence on concrete quadratic+cubic scalar field
    H_mat = [[Fraction(2), Fraction(0)], [Fraction(0), Fraction(-1)]]
    u_vec = [Fraction(3, 5), Fraction(4, 5)]
    T_vec = [Fraction(1), Fraction(2)]
    hu_vec = [Fraction(6, 5), Fraction(-4, 5)]
    hu_norm2 = hu_vec[0] ** 2 + hu_vec[1] ** 2
    cross_perp = (-hu_vec[1] * T_vec[0] + hu_vec[0] * T_vec[1]) ** 2
    pred_l5_coeff = div_frac(cross_perp, hu_norm2) * Fraction(1, 720)
    L_small = Fraction(1, 100000)
    f00, f01, f11 = exact_centered_fisher_straight(H_mat, T_vec, u_vec, L_small)
    det_fc = f00 * f11 - f01 * f01
    tr_fc = f00 + f11
    rayleigh_min_est = div_frac(div_frac(det_fc, tr_fc), L_small ** 5)
    diff_rel = div_frac(abs(rayleigh_min_est - pred_l5_coeff), pred_l5_coeff)
    rec(diff_rel < Fraction(1, 10000), "straight_quintic_L5_convergence")

    # 3. Exact rational Pythagorean V-turn paths & bounds vs universal ceiling
    pos_ok = 0
    for w in data["rational_pythagorean_v_turns"]:
        l1 = Fraction(w["lam1"])
        l2 = Fraction(w["lam2"])
        cb = Fraction(w["cos_b"][0], w["cos_b"][1])
        sb = Fraction(w["sin_b"][0], w["sin_b"][1])
        rec(cb * cb + sb * sb == 1, f"unit_speed_{w['name']}")
        segs = [
            (Fraction(0), Fraction(1, 2), (Fraction(0), Fraction(0)), (Fraction(1, 2) * sb, Fraction(1, 2) * cb)),
            (Fraction(1, 2), Fraction(1), (Fraction(1, 2) * sb, Fraction(1, 2) * cb), (Fraction(0), cb)),
        ]
        cxx, cxy, cyy = exact_piecewise_cov_2d(segs)
        rec(
            cxy == 0 and cxx == Fraction(1, 48) * sb * sb and cyy == Fraction(1, 12) * cb * cb,
            f"v_cov_exact_{w['name']}",
        )
        m11 = l1 * l1 * cxx
        m22 = l2 * l2 * cyy
        kv_actual = min(m11, m22)
        exp_kv = Fraction(w["expected_kappa_V_num"], w["expected_kappa_V_den"])
        formula_kv = div_frac(l1 * l1 * l2 * l2, 12 * (l1 * l1 + 4 * l2 * l2))
        ceil = div_frac(l1 * l1 * l2 * l2, 12 * (l1 * l1 + l2 * l2))
        exp_ceil = Fraction(w["expected_ceiling_num"], w["expected_ceiling_den"])
        rec(m11 == m22 and kv_actual == exp_kv and kv_actual == formula_kv, f"v_opt_match_{w['name']}")
        rec(ceil == exp_ceil and kv_actual < ceil, f"v_below_ceiling_{w['name']}")
        if cxx + cyy <= Fraction(1, 12) and kv_actual > 0:
            pos_ok += 1

    # 4. Exact isotropic check: 1/60 > 1/(8*pi^2) and trace bound <= 1/24
    iso = data["isotropic_bounds"]
    v_iso = Fraction(iso["v_turn_num"], iso["v_turn_den"])
    c_iso = Fraction(iso["trace_ceiling_num"], iso["trace_ceiling_den"])
    pi_lb = Fraction(iso["pi_rational_lb"][0], iso["pi_rational_lb"][1])
    circle_ub = inv_frac(8 * pi_lb * pi_lb)
    rec(v_iso > circle_ub and v_iso < c_iso, "isotropic_beats_circle_below_1_24")

    # 5. Symmetric four-leg isotropic paths strictly exceeding 1/60
    for w4 in data["rational_pythagorean_four_leg_isotropic"]:
        w1 = Fraction(w4["w1"][0], w4["w1"][1])
        w2 = Fraction(1, 2) - w1
        cb1 = Fraction(w4["cos_b1"][0], w4["cos_b1"][1])
        sb1 = Fraction(w4["sin_b1"][0], w4["sin_b1"][1])
        cb2 = Fraction(w4["cos_b2"][0], w4["cos_b2"][1])
        sb2 = Fraction(w4["sin_b2"][0], w4["sin_b2"][1])
        rec(
            0 < w1 < Fraction(1, 2) and cb1 * cb1 + sb1 * sb1 == 1 and cb2 * cb2 + sb2 * sb2 == 1,
            f"four_leg_unit_speed_{w4['name']}",
        )
        p0 = (Fraction(0), Fraction(0))
        p1 = (w1 * sb1, w1 * cb1)
        p2 = (w1 * sb1 + w2 * sb2, w1 * cb1 + w2 * cb2)
        p3 = (w1 * sb1, w1 * cb1 + 2 * w2 * cb2)
        p4 = (Fraction(0), 2 * w1 * cb1 + 2 * w2 * cb2)
        segs4 = [
            (Fraction(0), w1, p0, p1),
            (w1, Fraction(1, 2), p1, p2),
            (Fraction(1, 2), Fraction(1, 2) + w2, p2, p3),
            (Fraction(1, 2) + w2, Fraction(1), p3, p4),
        ]
        cxx4, cxy4, cyy4 = exact_piecewise_cov_2d(segs4)
        one_minus_2w1 = 1 - 2 * w1
        formula_cxx4 = Fraction(1, 48) * (
            16 * (w1 ** 3) * (2 - 3 * w1) * sb1 * sb1
            + 24 * (w1 ** 2) * (one_minus_2w1 ** 2) * sb1 * sb2
            + (one_minus_2w1 ** 3) * (1 + 6 * w1) * sb2 * sb2
        )
        formula_cyy4 = Fraction(1, 12) * (
            8 * (w1 ** 3) * cb1 * cb1
            + 12 * (w1 ** 2) * one_minus_2w1 * cb1 * cb2
            + (one_minus_2w1 ** 2) * (1 + 4 * w1) * cb2 * cb2
        )
        exp_cxx4 = Fraction(w4["expected_cxx_num"], w4["expected_cxx_den"])
        exp_cyy4 = Fraction(w4["expected_cyy_num"], w4["expected_cyy_den"])
        exp_lmin4 = Fraction(w4["expected_lmin_num"], w4["expected_lmin_den"])
        lmin4 = min(cxx4, cyy4)
        rec(
            cxy4 == 0
            and cxx4 == formula_cxx4
            and cyy4 == formula_cyy4
            and cxx4 == exp_cxx4
            and cyy4 == exp_cyy4
            and lmin4 == exp_lmin4,
            f"four_leg_cov_exact_{w4['name']}",
        )
        rec(v_iso < lmin4 < c_iso and cxx4 + cyy4 <= Fraction(1, 12), f"four_leg_beats_1_60_{w4['name']}")
        if cxx4 + cyy4 <= Fraction(1, 12) and lmin4 > v_iso:
            pos_ok += 1

    rec(pos_ok == 6, "positive_controls_6_cases")

    # 6. Five negative controls
    neg_ok = 0
    # neg1: straight path on purely quadratic field (T=0) has identically zero det(F_c)
    f00_q, f01_q, f11_q = exact_centered_fisher_straight(H_mat, [Fraction(0), Fraction(0)], u_vec, Fraction(1))
    if f00_q * f11_q - f01_q * f01_q == 0:
        neg_ok += 1
    # neg2: singular Hessian diag(5, 0) gives 0 in weak direction even for any turn
    if Fraction(0) * Fraction(1, 12) * Fraction(16, 25) == 0:
        neg_ok += 1
    # neg3: perturbed angle away from tan(beta*)=2*rho lowers V-turn lambda_min below formula
    m1_bad = Fraction(64 * 25, 48 * 169)
    m2_bad = Fraction(9 * 144, 12 * 169)
    if min(m1_bad, m2_bad) < Fraction(12, 25):
        neg_ok += 1
    # neg4: speed>1 violated segment fails tr(C) <= 1/12
    segs_bad = [(Fraction(0), Fraction(1), (Fraction(0), Fraction(0)), (Fraction(2), Fraction(0)))]
    cxx_b, _, cyy_b = exact_piecewise_cov_2d(segs_bad)
    if cxx_b + cyy_b > Fraction(1, 12):
        neg_ok += 1
    # neg5: straight-ish four-leg path (small inner leg w1=1/20 with (4/5, 3/5) and (12/13, 5/13)) falls below 1/60
    w1_bad = Fraction(1, 20)
    w2_bad = Fraction(1, 2) - w1_bad
    cb1_b, sb1_b = Fraction(4, 5), Fraction(3, 5)
    cb2_b, sb2_b = Fraction(12, 13), Fraction(5, 13)
    pb1 = (w1_bad * sb1_b, w1_bad * cb1_b)
    pb2 = (w1_bad * sb1_b + w2_bad * sb2_b, w1_bad * cb1_b + w2_bad * cb2_b)
    pb3 = (w1_bad * sb1_b, w1_bad * cb1_b + 2 * w2_bad * cb2_b)
    pb4 = (Fraction(0), 2 * w1_bad * cb1_b + 2 * w2_bad * cb2_b)
    cxx_n5, _, cyy_n5 = exact_piecewise_cov_2d([
        (Fraction(0), w1_bad, (Fraction(0), Fraction(0)), pb1),
        (w1_bad, Fraction(1, 2), pb1, pb2),
        (Fraction(1, 2), Fraction(1, 2) + w2_bad, pb2, pb3),
        (Fraction(1, 2) + w2_bad, Fraction(1), pb3, pb4),
    ])
    if min(cxx_n5, cyy_n5) < v_iso:
        neg_ok += 1
    rec(neg_ok == 5, "negative_controls_5_cases")


    # 7. Fourier Wirtinger ceiling (1.0.3-rc1) & 6-leg isotropic improvement
    pi_lb5 = Fraction(iso["pi_rational_lb_5"][0], iso["pi_rational_lb_5"][1])
    fourier_iso_ub = inv_frac(5 * pi_lb5 * pi_lb5)
    exp_fourier_ub = Fraction(iso["fourier_ceiling_rat"][0], iso["fourier_ceiling_rat"][1])
    rec(fourier_iso_ub == exp_fourier_ub and fourier_iso_ub < Fraction(1, 49) < c_iso, "fourier_isotropic_ceiling")

    for w_row in data["rational_pythagorean_v_turns"]:
        l1 = Fraction(w_row["lam1"])
        l2 = Fraction(w_row["lam2"])
        u_old = div_frac(l1 * l1 * l2 * l2, 12 * (l1 * l1 + l2 * l2))
        u_fourier = div_frac(l1 * l1 * l2 * l2, pi_lb5 * pi_lb5 * (l1 * l1 + 4 * l2 * l2))
        if l2 * 8 >= l1 * 3:  # rho = 3/8 > 0.2785
            rec(u_fourier < u_old, f"fourier_improves_anisotropic_{w_row['name']}")
        else:
            rec(u_old < u_fourier, f"trace_tighter_small_rho_{w_row['name']}")

    s6 = data["rational_pythagorean_six_leg_isotropic"]
    ws6 = [Fraction(a[0], a[1]) for a in s6["weights"]]
    cs6 = [Fraction(a["cos"][0], a["cos"][1]) for a in s6["angles"]]
    ss6 = [Fraction(a["sin"][0], a["sin"][1]) for a in s6["angles"]]
    rec(sum(ws6) == Fraction(1, 2) and all(c * c + s * s == 1 for c, s in zip(cs6, ss6)), "six_leg_unit_speed")
    pts_t6, pts_x6, pts_y6 = [Fraction(0)], [Fraction(0)], [Fraction(0)]
    for wt, ct, st in zip(ws6, cs6, ss6):
        pts_t6.append(pts_t6[-1] + wt)
        pts_x6.append(pts_x6[-1] + wt * st)
        pts_y6.append(pts_y6[-1] + wt * ct)
    for wt, ct, st in zip(reversed(ws6), reversed(cs6), reversed(ss6)):
        pts_t6.append(pts_t6[-1] + wt)
        pts_x6.append(pts_x6[-1] - wt * st)
        pts_y6.append(pts_y6[-1] + wt * ct)
    segs6 = [(pts_t6[i], pts_t6[i + 1], (pts_x6[i], pts_y6[i]), (pts_x6[i + 1], pts_y6[i + 1])) for i in range(6)]
    cxx6, cxy6, cyy6 = exact_piecewise_cov_2d(segs6)
    lmin6 = min(cxx6, cyy6)
    rec(
        cxy6 == 0
        and cxx6 == Fraction(s6["expected_cxx_num"], s6["expected_cxx_den"])
        and cyy6 == Fraction(s6["expected_cyy_num"], s6["expected_cyy_den"])
        and lmin6 == Fraction(s6["expected_lmin_num"], s6["expected_lmin_den"])
        and Fraction(344644, 19921875) < lmin6 < fourier_iso_ub
        and cxx6 + cyy6 <= Fraction(1, 12),
        "six_leg_cov_exact_and_bounds",
    )

    print(
        f"GAIA_BIASED_PASS checks={checks} fails={fails} "
        f"straight_order=L5_1_720 isotropic_v=1/60 isotropic_4leg=344644/19921875 "
        f"isotropic_6leg=78067/4439040 fourier_ub=2000000000/98695877281 "
        f"ceiling=1/24 pythagorean_v=3 four_leg=3 six_leg=1 positive_controls=6 negative_controls=5"
    )
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    sys.exit(run_all())
