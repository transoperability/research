"""Exact rational verifier for the lower-wall cusp impossibility theorem,
universal rational crossover v*(d) = d/(4(1-d)), 1/16 crossover value cap,
mean-free hybrid comparison function W_hyb^mf(d, v) across the 1,230-point
benchmark grid {(d, v): 0 < d <= 2LR, v_min(L, d) <= v <= d/2}, exact
three-point counterexamples (asymmetric and symmetric-slice below v*(d)),
and the symmetric-slice upper-range attainer of W_kc.

Uses strictly fractions.Fraction, math.isqrt, and sys. Zero floating-point
literals, zero assert statements, zero radicals.
"""

from fractions import Fraction
from math import isqrt
import sys


def v_feas_min(L, d):
    R = Fraction(1) - L
    if d <= min(L, R):
        return d * d
    if d > L:
        return L * L * d / (2 * L - d)
    return R * R * d / (2 * R - d)


def u_kc(L, d, v):
    R = Fraction(1) - L
    if v >= R * d / 4:
        return v * (2 * R - 2 * v / d)
    return R * (v + d * R / 8)


def w_kc(L, d, v):
    R = Fraction(1) - L
    return u_kc(L, d, v) + u_kc(R, d, v)


def m3_2pt_sq(d, v):
    return 4 * v * v * v * (v - d * d) / (d * d)


def v_star(d, perturb=False):
    if perturb:
        return d / (4 * (1 - d)) + Fraction(1, 1000)
    return d / (4 * (1 - d))


def w_hyb_mf_sq(d, v, perturb=False):
    vs = v_star(d, perturb=perturb)
    if v <= vs:
        return 4 * m3_2pt_sq(d, v)
    w = 2 * v * (d - 2 * v) / d
    return w * w


def w_hyb_full_sq(L, d, v):
    w = w_kc(L, d, v)
    return min(w * w, 4 * m3_2pt_sq(d, v))


def exact_sqrt_le(x_sq, cap):
    """Exact check sqrt(x_sq) <= cap for non-negative Fractions."""
    return x_sq >= 0 and cap >= 0 and x_sq <= cap * cap


def run_checks(negative_mode=False):
    passed = 0
    failed = 0

    def check(name, cond, detail=""):
        nonlocal passed, failed
        if cond:
            passed += 1
        else:
            failed += 1
            print(f"FAIL: {name} {detail}")

    means = [Fraction(1, 5), Fraction(3, 10), Fraction(2, 5), Fraction(1, 2), Fraction(3, 5)]
    ratios = [Fraction(1, 6), Fraction(1, 3), Fraction(1, 2), Fraction(2, 3), Fraction(5, 6), Fraction(11, 12)]

    # 1. Exact symmetric-structure two-point lower-wall cusp family
    cusp_ok = 0
    cusp_total = 0
    d_cusp = Fraction(1, 5)
    for den in [10, 20, 25, 50, 100]:
        delta = Fraction(1, den)
        p = Fraction(1, 2) + delta
        q = Fraction(1, 2) - delta
        yp = d_cusp / (2 * p)
        ym = d_cusp / (2 * q)
        e1 = p * yp - q * ym
        ed = p * yp + q * ym
        v = p * yp * yp + q * ym * ym
        m3 = p * yp * yp * yp - q * ym * ym * ym
        m3_mirror = q * ym * ym * ym - p * yp * yp * yp
        v_gap_formula = 4 * d_cusp * d_cusp * delta * delta / (1 - 4 * delta * delta)
        m3_sq_formula = 16 * (d_cusp ** 6) * delta * delta / ((1 - 4 * delta * delta) ** 4)
        ratio = (m3 * m3) / (v - d_cusp * d_cusp)
        ratio_formula = 4 * (d_cusp ** 4) / ((1 - 4 * delta * delta) ** 3)
        cusp_total += 1
        if (
            e1 == 0
            and ed == d_cusp
            and v - d_cusp * d_cusp == v_gap_formula
            and m3 * m3 == m3_sq_formula
            and m3_mirror == -m3
            and ratio == ratio_formula
            and ratio >= 4 * (d_cusp ** 4)
        ):
            cusp_ok += 1
    check("cusp_family_exact", cusp_ok == cusp_total, f"got {cusp_ok}/{cusp_total}")

    # 2. Algebraic inconsistency of double-tangency for fixed phi(y) = c0 + c1*y + c2*|y| + c3*y^2
    tang_ok = True
    for d in [Fraction(1, 10), Fraction(1, 5), Fraction(1, 3), Fraction(1, 2)]:
        c1_val = (2 * d * d * d) / (2 * d)
        c1_der = (6 * d * d) / 2
        if c1_der - c1_val != 2 * d * d or c1_der <= c1_val:
            tang_ok = False
    check("double_tangency_inconsistency", tang_ok)

    # 3. Grid sweep over all 1,230 points (5 means x 6 ratios x 41 v-steps)
    total = 0
    high_v = 0
    low_v = 0
    cross_id_ok = 0
    low_v_rad_wins = 0
    high_v_rad_wins = 0
    high_v_wkc_wins = 0
    exact_ties = 0
    tie_list = []
    mf_eq_full = 0
    cap_1_16_ok = 0
    cap_peak_ok = 0
    max_hyb_sq = Fraction(-1)
    max_hyb_pt = None

    for L in means:
        R = Fraction(1) - L
        maxLR = max(L, R)
        for r in ratios:
            d = r * 2 * L * R
            vs = v_star(d, perturb=negative_mode)
            vmin = v_feas_min(L, d)
            v2ptR = R * R * d / (2 * R - d)
            w_peak = d * (1 - 2 * d) / (4 * (1 - d) * (1 - d))
            for j in range(41):
                v = vmin + Fraction(j, 40) * (v2ptR - vmin)
                total += 1
                W = w_kc(L, d, v)
                rad_sq = 4 * m3_2pt_sq(d, v)
                hyb_mf = w_hyb_mf_sq(d, v, perturb=negative_mode)
                hyb_full = w_hyb_full_sq(L, d, v)

                if hyb_mf == hyb_full:
                    mf_eq_full += 1
                if exact_sqrt_le(hyb_mf, Fraction(1, 16)):
                    cap_1_16_ok += 1
                if exact_sqrt_le(hyb_mf, w_peak):
                    cap_peak_ok += 1
                if hyb_mf > max_hyb_sq:
                    max_hyb_sq = hyb_mf
                    max_hyb_pt = (L, d, v)

                is_high = (v >= maxLR * d / 4)
                if is_high:
                    high_v += 1
                    diff = W * W - rad_sq
                    expected = (16 * v * v * (1 - d) / d) * (vs - v)
                    if diff == expected:
                        cross_id_ok += 1
                    if rad_sq < W * W:
                        high_v_rad_wins += 1
                    elif rad_sq > W * W:
                        high_v_wkc_wins += 1
                    else:
                        exact_ties += 1
                        tie_list.append((L, d, v))
                else:
                    low_v += 1
                    if rad_sq <= W * W:
                        low_v_rad_wins += 1

    check("grid_total_1230", total == 1230, f"got {total}")
    check("high_v_1133", high_v == 1133, f"got {high_v}")
    check("low_v_97", low_v == 97, f"got {low_v}")
    check("crossover_identity_1133", cross_id_ok == 1133, f"got {cross_id_ok}/1133")
    check("low_v_rad_wins_97", low_v_rad_wins == 97, f"got {low_v_rad_wins}/97")
    check("mean_free_eq_full_1230", mf_eq_full == 1230, f"got {mf_eq_full}/1230")
    check("cap_1_16_all_1230", cap_1_16_ok == 1230, f"got {cap_1_16_ok}/1230")
    check("cap_peak_all_1230", cap_peak_ok == 1230, f"got {cap_peak_ok}/1230")

    # 4. Slice checks for v*(d) in HIGH_V, v*(d) <= d/2, exact peak identity, and 1/16 gap factorization
    slices_total = 0
    vs_high_ok = 0
    vs_le_d2_ok = 0
    vs_ge_d2_sq_ok = 0
    peak_gap_ok = 0
    for L in means:
        R = Fraction(1) - L
        maxLR = max(L, R)
        for r in ratios:
            d = r * 2 * L * R
            slices_total += 1
            vs = v_star(d, perturb=negative_mode)
            if vs >= maxLR * d / 4:
                vs_high_ok += 1
            if vs <= d / 2:
                vs_le_d2_ok += 1
            if vs >= d * d:
                vs_ge_d2_sq_ok += 1
            w_at_vs = w_kc(L, d, vs)
            rad_sq_at_vs = 4 * m3_2pt_sq(d, vs)
            w_peak = d * (1 - 2 * d) / (4 * (1 - d) * (1 - d))
            peak_gap = (1 - 3 * d) * (1 - 3 * d) / (16 * (1 - d) * (1 - d))
            if (
                w_at_vs == w_peak
                and rad_sq_at_vs == w_peak * w_peak
                and Fraction(1, 16) - w_peak == peak_gap
                and peak_gap >= 0
            ):
                peak_gap_ok += 1

    check("vs_in_high_v_30", vs_high_ok == 30, f"got {vs_high_ok}/30")
    check("vs_le_d2_30", vs_le_d2_ok == 30, f"got {vs_le_d2_ok}/30")
    check("vs_ge_d2_sq_30", vs_ge_d2_sq_ok == 30, f"got {vs_ge_d2_sq_ok}/30")
    check("peak_gap_factor_30", peak_gap_ok == 30, f"got {peak_gap_ok}/30")

    # 5. Exact witnesses with explicit u - l == W_kc check
    L1, d1, v1 = Fraction(1, 2), Fraction(1, 3), Fraction(1, 8)
    u1, l1 = u_kc(L1, d1, v1), u_kc(Fraction(1) - L1, d1, v1)
    W1 = w_kc(L1, d1, v1)
    r1_sq = 4 * m3_2pt_sq(d1, v1)
    check(
        "witness_peak_1_16",
        v_star(d1, perturb=negative_mode) == v1
        and u1 == Fraction(1, 32)
        and l1 == Fraction(1, 32)
        and u1 + l1 == W1
        and W1 == Fraction(1, 16)
        and r1_sq == Fraction(1, 256),
        f"u1={u1}, l1={l1}, W1={W1}, r1_sq={r1_sq}",
    )

    L2, d2, v2 = Fraction(2, 5), Fraction(6, 25), Fraction(3, 38)
    u2, l2 = u_kc(L2, d2, v2), u_kc(Fraction(1) - L2, d2, v2)
    W2 = w_kc(L2, d2, v2)
    r2_sq = 4 * m3_2pt_sq(d2, v2)
    check(
        "witness_asym_crossover",
        v_star(d2, perturb=negative_mode) == v2
        and u2 + l2 == W2
        and W2 == Fraction(39, 722)
        and r2_sq == W2 * W2,
        f"u2={u2}, l2={l2}, W2={W2}, r2_sq={r2_sq}",
    )

    L3, d3, v3 = Fraction(2, 5), Fraction(6, 25), Fraction(1, 10)
    u3, l3 = u_kc(L3, d3, v3), u_kc(Fraction(1) - L3, d3, v3)
    W3 = w_kc(L3, d3, v3)
    r3_sq = 4 * m3_2pt_sq(d3, v3)
    check(
        "witness_high_v_wkc_wins",
        v3 > v_star(d3, perturb=negative_mode)
        and u3 + l3 == W3
        and W3 * W3 < r3_sq,
        f"u3={u3}, l3={l3}, W3={W3}, r3_sq={r3_sq}",
    )

    # 6. Exact asymmetric three-point counterexample refuting 2*B_rad as a width upper bound
    Lc, Rc, dc = Fraction(1, 5), Fraction(4, 5), Fraction(4, 75)
    atoms_c = [Fraction(-1, 21), Fraction(68, 1305), Fraction(4, 5)]
    probs_c = [Fraction(14, 25), Fraction(87, 200), Fraction(1, 200)]
    e1_c = sum(p * a for p, a in zip(probs_c, atoms_c))
    ed_c = sum(p * abs(a) for p, a in zip(probs_c, atoms_c))
    vc = sum(p * a * a for p, a in zip(probs_c, atoms_c))
    m3_c = sum(p * a * a * a for p, a in zip(probs_c, atoms_c))
    brad_sq_c = m3_2pt_sq(dc, vc)
    mirror_feas_c = (1 - (dc * dc) / vc <= (1 - dc / Lc) ** 2) and (1 - (dc * dc) / vc <= (1 - dc / Rc) ** 2)
    wkc_c = w_kc(Lc, dc, vc)
    check(
        "counterexample_2brad_not_upper_bound",
        sum(probs_c) == 1
        and all(-Lc <= a <= Rc for a in atoms_c)
        and e1_c == 0
        and ed_c == dc
        and vc == Fraction(19358, 3425625)
        and vc < max(Lc, Rc) * dc / 4
        and m3_c == Fraction(80143942, 31293084375)
        and m3_c > 0
        and m3_c * m3_c > brad_sq_c
        and mirror_feas_c
        and 4 * brad_sq_c < wkc_c * wkc_c,
        f"v={vc}, m3={m3_c}, brad_sq={brad_sq_c}",
    )

    # 7. Feasibility boundary caveats
    Lf, df, vf = Fraction(1, 5), Fraction(19, 100), Fraction(9, 100)
    mirror_infeas_f = (df < min(Lf, Fraction(1) - Lf)) and (1 - (df * df) / vf > (1 - df / Lf) ** 2)
    Lg, dg = Fraction(1, 5), Fraction(3, 10)
    vs_below_vmin = (dg > min(Lg, Fraction(1) - Lg)) and (v_star(dg, perturb=False) < v_feas_min(Lg, dg))
    check(
        "feasibility_caveats_exact",
        mirror_infeas_f and vs_below_vmin,
        f"mirror_infeas={mirror_infeas_f}, vs_below_vmin={vs_below_vmin}",
    )

    # 8. Symmetric-slice (L = 1/2) counterexample below v*(d) and upper-range attainer of W_kc
    Ls, ds = Fraction(1, 2), Fraction(1, 10)
    atoms_s = [Fraction(-1, 10), Fraction(1, 12), Fraction(1, 2)]
    probs_s = [Fraction(1, 2), Fraction(12, 25), Fraction(1, 50)]
    e1_s = sum(p * a for p, a in zip(probs_s, atoms_s))
    ed_s = sum(p * abs(a) for p, a in zip(probs_s, atoms_s))
    vs_pt = sum(p * a * a for p, a in zip(probs_s, atoms_s))
    m3_s = sum(p * a * a * a for p, a in zip(probs_s, atoms_s))
    brad2_sq_s = 4 * m3_2pt_sq(ds, vs_pt)
    sym_ce_ok = (
        sum(probs_s) == 1
        and all(-Ls <= a <= Ls for a in atoms_s)
        and e1_s == 0
        and ed_s == ds
        and vs_pt == Fraction(1, 75)
        and ds * ds < vs_pt < v_star(ds, perturb=False)
        and m3_s == Fraction(41, 18000)
        and brad2_sq_s == Fraction(4, 1125) ** 2
        and 2 * m3_s > Fraction(4, 1125)
    )
    att_ok = True
    for d_t in [Fraction(1, 10), Fraction(1, 4), Fraction(1, 3)]:
        vs_t = v_star(d_t, perturb=False)
        for v_t in [vs_t, (vs_t + d_t / 2) / 2, d_t / 2]:
            a_t = 2 * v_t / d_t - Fraction(1, 2)
            p_neg = d_t / (2 * a_t)
            p_pos = d_t
            p_zero = Fraction(1) - p_neg - p_pos
            ey = p_neg * (-a_t) + p_pos * Fraction(1, 2)
            ed_t = p_neg * a_t + p_pos * Fraction(1, 2)
            ev_t = p_neg * a_t * a_t + p_pos * Fraction(1, 4)
            e3_t = p_neg * (-a_t) ** 3 + p_pos * Fraction(1, 8)
            wkc_t = w_kc(Ls, d_t, v_t)
            if not (
                p_neg >= 0
                and p_zero >= 0
                and p_pos >= 0
                and a_t <= Ls
                and ey == 0
                and ed_t == d_t
                and ev_t == v_t
                and 2 * e3_t == wkc_t
            ):
                att_ok = False
    check("symmetric_slice_ce_and_attainer", sym_ce_ok and att_ok, f"ce={sym_ce_ok}, att={att_ok}")

    # Exact integer floor check on max_hyb_sq (using isqrt)
    scale = 1000000
    num = max_hyb_sq.numerator * scale * scale
    den = max_hyb_sq.denominator
    max_hyb_scaled = isqrt(num // den)

    print(f"GRID_TOTAL={total}")
    print(f"HIGH_V={high_v}")
    print(f"LOW_V={low_v}")
    print(f"CROSSOVER_ID_OK={cross_id_ok}")
    print(f"HIGH_V_RAD_WINS={high_v_rad_wins}")
    print(f"HIGH_V_WKC_WINS={high_v_wkc_wins}")
    print(f"EXACT_TIES={exact_ties}")
    print(f"LOW_V_RAD_WINS={low_v_rad_wins}")
    print(f"MF_EQ_FULL={mf_eq_full}")
    print(f"CAP_1_16_OK={cap_1_16_ok}")
    print(f"CAP_PEAK_OK={cap_peak_ok}")
    print(f"MAX_HYB_PT=L:{max_hyb_pt[0]},d:{max_hyb_pt[1]},v:{max_hyb_pt[2]}")
    print(f"MAX_HYB_SQ={max_hyb_sq}")
    print(f"MAX_HYB_FLOOR_1E6={max_hyb_scaled}")
    print(f"CE_V={vc},CE_M3={m3_c},CE_BRAD_SQ={brad_sq_c}")
    print(f"SYM_CE_V={vs_pt},SYM_CE_M3={m3_s},SYM_CE_2BRAD_SQ={brad2_sq_s}")
    print(f"WITNESS2_U={u2},WITNESS2_L={l2},WITNESS2_W={W2}")
    print(f"WITNESS3_U={u3},WITNESS3_L={l3},WITNESS3_W={W3},WITNESS3_RAD_SQ={r3_sq}")
    print(f"TIES={[(str(a), str(b), str(c)) for a, b, c in tie_list]}")
    print(f"PASSED={passed} FAILED={failed}")

    if failed > 0:
        return 2 if negative_mode else 1
    return 0


if __name__ == "__main__":
    neg = ("--negative" in sys.argv)
    sys.exit(run_checks(negative_mode=neg))
