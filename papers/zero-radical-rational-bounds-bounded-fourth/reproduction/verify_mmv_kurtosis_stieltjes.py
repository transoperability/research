"""Exact rational verifier for the bounded fourth central moment (kurtosis)
envelope [L_4(L, d, v), U_4^sym(M, d, v)] with fixed mean 0, MAD d, and
variance v on [-L, R] (L + R = 1, M = max(L, R)).

Uses strictly fractions.Fraction and sys. Zero floating-point literals,
zero assert statements, zero radicals.
"""

from fractions import Fraction
import sys


def v_feas_min(L, d):
    R = Fraction(1) - L
    if d <= min(L, R):
        return d * d
    if d > L:
        return L * L * d / (2 * L - d)
    return R * R * d / (2 * R - d)


def l4_exact_and_witness(L, d, v, perturb=False):
    R = Fraction(1) - L
    w = v / 2
    branch = "sym"
    if w < v - R * d / 2:
        w = v - R * d / 2
        branch = "R_pin"
    elif w > L * d / 2:
        w = L * d / 2
        branch = "L_pin"
    s = v - w
    q = d * d / (4 * w)
    p = d * d / (4 * s)
    p0 = Fraction(1) - p - q
    y = 2 * w / d
    x = 2 * s / d
    m4 = 4 * (s ** 3 + w ** 3) / (d * d)
    if perturb:
        m4 = m4 + Fraction(1, 1000)
    ok_supp = (0 < y <= L) and (0 < x <= R)
    ok_wt = (q > 0) and (p > 0) and (p0 >= 0) and (q + p + p0 == 1)
    ok_m1 = (-q * y + p * x == 0)
    ok_mad = (q * y + p * x == d)
    ok_m2 = (q * y * y + p * x * x == v)
    ok_m4 = (q * y ** 4 + p * x ** 4 == m4)
    return (ok_supp and ok_wt and ok_m1 and ok_mad and ok_m2 and ok_m4), m4, branch, (q, p0, p, y, x)


def poly_coeffs_m4(M, x):
    c0 = M * x * x * (M + 2 * x)
    c1 = -2 * x * (M + x) ** 2
    c2 = M * M + 2 * M * x + 3 * x * x
    return c0, c1, c2


def u4_sym(M, d, v, perturb=False):
    if v == M * d:
        val = M * M * v
    elif v == d * d:
        val = d ** 4
    else:
        num = (M ** 4) * (v - d * d) + ((M * d - v) ** 4) / ((M - d) ** 2)
        den = M * M - 2 * M * d + v
        val = num / den
    if perturb:
        val = val - Fraction(1, 1000)
    return val


def dual_identity_ok(M, x, t_list, perturb=False):
    c0, c1, c2 = poly_coeffs_m4(M, x)
    if perturb:
        c0 = c0 - Fraction(1, 1000)
    for t in t_list:
        lhs = (M - t) * (t - x) ** 2 * (t + M + 2 * x)
        rhs = c0 + c1 * t + c2 * t * t - t ** 4
        if lhs != rhs or lhs < 0:
            return False
    return True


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

    # 1. Exact degree-4 dual polynomial identity check on 5 nodes across 3 (M, x) pairs
    dual_ok = 0
    for (M, x) in [(Fraction(1, 2), Fraction(3, 20)), (Fraction(4, 5), Fraction(1, 4)), (Fraction(3, 5), Fraction(1, 5))]:
        nodes = [Fraction(0), x / 2, x, (x + M) / 2, M]
        if dual_identity_ok(M, x, nodes, perturb=negative_mode):
            dual_ok += 1
    check("quartic_dual_identity_3", dual_ok == 3, f"got {dual_ok}/3")

    # 2. Check symmetric benchmark witness (1/2, 3/10, 3/25)
    L0, d0, v0 = Fraction(1, 2), Fraction(3, 10), Fraction(3, 25)
    M0 = Fraction(1, 2)
    x0 = (M0 * d0 - v0) / (M0 - d0)
    b0 = (v0 - d0 * d0) / (M0 * M0 - 2 * M0 * d0 + v0)
    a0 = Fraction(1) - b0
    u0 = u4_sym(M0, d0, v0, perturb=negative_mode)
    ok_l0, l0, br0, _ = l4_exact_and_witness(L0, d0, v0, perturb=negative_mode)
    c0, c1, c2 = poly_coeffs_m4(M0, x0)
    check(
        "sym_witness_exact",
        x0 == Fraction(3, 20)
        and a0 == Fraction(4, 7)
        and b0 == Fraction(3, 7)
        and u0 == Fraction(1083, 40000)
        and (c0 + c1 * d0 + c2 * v0 == u0)
        and (a0 * x0 ** 4 + b0 * M0 ** 4 == u0)
        and ok_l0
        and l0 == Fraction(12, 625)
        and (u0 - l0 == Fraction(315, 40000)),
        f"u0={u0} l0={l0}",
    )

    # 3. Check exact lower-wall collapse (1/2, 1/3, 1/9) and max-drop / max-kurtosis witnesses
    ok_lw, l_lw, _, _ = l4_exact_and_witness(Fraction(1, 2), Fraction(1, 3), Fraction(1, 9), perturb=negative_mode)
    u_lw = u4_sym(Fraction(1, 2), Fraction(1, 3), Fraction(1, 9), perturb=negative_mode)
    check("lower_wall_exact_zero_width", ok_lw and l_lw == Fraction(1, 81) and u_lw == Fraction(1, 81) and (u_lw - l_lw == 0))

    # 4. Full 1,230-point sweep
    total = 0
    l4_ok_cnt = 0
    branches = {"sym": 0, "L_pin": 0, "R_pin": 0}
    u4_lt_crude = 0
    u4_le_crude = 0
    sym_exact = 0
    sym_total = 0
    width_id_ok = 0
    l4_ge_v2 = 0
    l4_gt_v3d2_pin = 0
    max_u_drop = Fraction(-1)
    max_u_pt = None
    max_kappa_lo = Fraction(-1)
    max_kappa_pt = None
    max_gain_sym = Fraction(-1)
    max_gain_sym_pt = None

    for L in means:
        R = Fraction(1) - L
        M = max(L, R)
        for r in ratios:
            d = r * 2 * L * R
            v2ptR = R * R * d / (2 * R - d)
            vmin = v_feas_min(L, d)
            for j in range(41):
                v = vmin + Fraction(j, 40) * (v2ptR - vmin)
                total += 1
                ok_l, l4, br, _ = l4_exact_and_witness(L, d, v, perturb=negative_mode)
                if ok_l:
                    l4_ok_cnt += 1
                branches[br] = branches.get(br, 0) + 1
                u4 = u4_sym(M, d, v, perturb=negative_mode)
                crude = M * M * v
                w4 = u4 - l4
                if (u4 - l4 == w4) and (w4 >= 0):
                    width_id_ok += 1
                if u4 <= crude:
                    u4_le_crude += 1
                if u4 < crude:
                    u4_lt_crude += 1
                    dr = (crude - u4) / crude
                    if dr > max_u_drop:
                        max_u_drop = dr
                        max_u_pt = (L, d, v, u4, crude)
                if l4 >= v * v:
                    l4_ge_v2 += 1
                if br != "sym" and l4 > (v ** 3) / (d * d):
                    l4_gt_v3d2_pin += 1
                kappa_lo = l4 / (v * v)
                if kappa_lo > max_kappa_lo:
                    max_kappa_lo = kappa_lo
                    max_kappa_pt = (L, d, v, l4, kappa_lo)
                if L == R:
                    sym_total += 1
                    if v == d * d:
                        if u4 == d ** 4 and l4 == d ** 4:
                            sym_exact += 1
                    else:
                        x = (M * d - v) / (M - d)
                        b = (v - d * d) / (M * M - 2 * M * d + v)
                        a = Fraction(1) - b
                        c0_s, c1_s, c2_s = poly_coeffs_m4(M, x)
                        if (
                            0 <= x < M
                            and a >= 0
                            and b >= 0
                            and a * x ** 4 + b * M ** 4 == u4
                            and c0_s + c1_s * d + c2_s * v == u4
                        ):
                            sym_exact += 1
                    drop_s = (crude - u4) / crude
                    if drop_s > max_gain_sym:
                        max_gain_sym = drop_s
                        max_gain_sym_pt = (L, d, v, u4, crude)

    check("grid_total_1230", total == 1230, f"got {total}")
    check("l4_exact_3pt_1230", l4_ok_cnt == 1230, f"got {l4_ok_cnt}/1230")
    check("width_identity_1230", width_id_ok == 1230, f"got {width_id_ok}/1230")
    check("u4_lt_crude_1230", u4_lt_crude == 1230, f"got {u4_lt_crude}/1230")
    check("l4_ge_pearson_1230", l4_ge_v2 == 1230, f"got {l4_ge_v2}/1230")
    check("l4_pin_beats_v3d2_all", l4_gt_v3d2_pin == (branches["L_pin"] + branches["R_pin"]), f"got {l4_gt_v3d2_pin}")
    check("sym_exact_4pt_246", sym_exact == 246, f"got {sym_exact}/{sym_total}")

    print(f"DUAL_POLY_ID={dual_ok}/3")
    print(f"TOTAL={total} L4_EXACT={l4_ok_cnt}/{total} WIDTH_ID={width_id_ok}/{total}")
    print(f"L4_BRANCHES={branches} PIN_BEATS_V3D2={l4_gt_v3d2_pin}/{branches['L_pin']+branches['R_pin']}")
    print(f"U4_LT_CRUDE={u4_lt_crude}/{total} U4_LE_CRUDE={u4_le_crude}/{total}")
    print(f"SYM_EXACT_4PT={sym_exact}/{sym_total}")
    print(f"L4_GE_V2={l4_ge_v2}/{total}")
    print(f"MAX_U_DROP_PT=({max_u_pt[0]},{max_u_pt[1]},{max_u_pt[2]}) U4={max_u_pt[3]} CRUDE={max_u_pt[4]} DROP_FRAC={max_u_drop}")
    print(f"MAX_KAPPA_LO_PT=({max_kappa_pt[0]},{max_kappa_pt[1]},{max_kappa_pt[2]}) L4={max_kappa_pt[3]} KAPPA_LO={max_kappa_pt[4]}")
    print(f"MAX_SYM_DROP_PT=({max_gain_sym_pt[0]},{max_gain_sym_pt[1]},{max_gain_sym_pt[2]}) DROP_FRAC={max_gain_sym}")
    print(f"PASSED={passed} FAILED={failed}")
    if failed > 0:
        sys.exit(2)


if __name__ == "__main__":
    neg = ("--negative" in sys.argv)
    run_checks(negative_mode=neg)
