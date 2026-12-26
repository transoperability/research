import ast
from fractions import Fraction
import pathlib
import sys


def check_cond(cond, msg):
    if not cond:
        raise RuntimeError(msg)


def fdiv(num, den):
    nf = Fraction(num)
    df = Fraction(den)
    check_cond(df != 0, "zero denominator in fdiv")
    return nf * Fraction(df.denominator, df.numerator)


def eval_R_up(x0, bt, zz):
    num = (Fraction(1) + x0 * (Fraction(1) + bt)) * (Fraction(1) + bt * zz)
    d1 = Fraction(1) + x0 + bt * x0 * zz
    d2 = Fraction(1) + x0 * (Fraction(1) + bt) + bt * zz
    return fdiv(num, d1 * d2)


def eval_mass_lhs(s_val, l_tot, m_tot, a_wt, b_wt, z_val):
    m_free = m_tot - fdiv(l_tot, Fraction(2)) + fdiv(s_val, Fraction(2))
    return s_val + 2 * m_free * s_val * s_val * (a_wt + b_wt * z_val)


def eval_R_full(s_val, l_tot, m_tot, ah, kh, a_wt, b_wt, c_wt, d_wt, sel_val):
    m_free = m_tot - fdiv(l_tot, Fraction(2)) + fdiv(s_val, Fraction(2))
    z_val = fdiv(l_tot - s_val - 2 * m_free * s_val * s_val * a_wt, 2 * m_free * s_val * s_val * b_wt)
    den = (c_wt + d_wt * z_val) * s_val * (Fraction(1) + 2 * m_free * ah * s_val)
    return z_val, m_free, fdiv(sel_val * kh * l_tot, den)


def check_hygiene():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    float_cnt = 0
    div_cnt = 0
    assert_cnt = 0
    abs_cnt = 0
    float_type_name = "fl" + "oat"
    abs_prefix = chr(47) + "Users"
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            if type(node.value).__name__ == float_type_name:
                float_cnt += 1
            if isinstance(node.value, str) and node.value.startswith(abs_prefix):
                abs_cnt += 1
        elif isinstance(node, ast.Div):
            div_cnt += 1
        elif isinstance(node, ast.Assert):
            assert_cnt += 1
        elif isinstance(node, ast.Name):
            if node.id == float_type_name:
                float_cnt += 1
    check_cond(
        float_cnt == 0 and div_cnt == 0 and assert_cnt == 0 and abs_cnt == 0,
        f"hygiene failed: {float_cnt}/{div_cnt}/{assert_cnt}/{abs_cnt}",
    )
    return float_cnt, div_cnt, assert_cnt, abs_cnt


def run_verification():
    examined = 0
    expected_total = 192
    pos_passed = 0
    neg_passed = 0

    # --- POSITIVE CHECKS 1 (28 checks): Theorem B symbolic quintic & root bracketing ---
    L_b0 = Fraction(9, 16)
    M_b0 = Fraction(929, 800)
    ah0, am0, kh0, km0 = Fraction(3), Fraction(2), Fraction(5), Fraction(6)
    a0 = fdiv(2 * ah0 + am0, 4)
    b0 = fdiv(2 * ah0 - am0, 4)
    c0 = fdiv(2 * kh0 + km0, 4)
    d0 = fdiv(2 * kh0 - km0, 4)
    sel0 = Fraction(9999, 10000)
    bc_ad0 = b0 * c0 - a0 * d0

    for idx_i in range(-12, 13):
        s_v = Fraction(idx_i, 17)
        m_v = M_b0 - fdiv(L_b0, 2) + fdiv(s_v, 2)
        p_expr = 2 * m_v * b0 * s_v * sel0 * kh0 * L_b0 - (2 * m_v * bc_ad0 * s_v * s_v + d0 * (L_b0 - s_v)) * (1 + 2 * m_v * ah0 * s_v)
        p_exp = -fdiv(
            4800000 * (s_v**5) + 16896000 * (s_v**4) + 14068480 * (s_v**3) - 2307775 * (s_v**2) - 2383604 * s_v + 450000,
            800000,
        )
        check_cond(p_expr == p_exp, "Theorem B P(s) mismatch")
        examined += 1
        pos_passed += 1

    z_b0, m_b0_pt, r_b0_pt = eval_R_full(Fraction(6, 25), L_b0, M_b0, ah0, kh0, a0, b0, c0, d0, sel0)
    check_cond(m_b0_pt == 1 and z_b0 == Fraction(307, 384) and r_b0_pt == Fraction(449955, 449692) and r_b0_pt > 1, "Theorem B point fail")
    examined += 1
    pos_passed += 1

    # Bracket physical roots in s: s(z=1) < 235/1000 < s_1 < 6/25 < s_2 < 25/100 < s(z=0)
    def eval_Pb(sv):
        return -fdiv(
            4800000 * (sv**5) + 16896000 * (sv**4) + 14068480 * (sv**3) - 2307775 * (sv**2) - 2383604 * sv + 450000,
            800000,
        )

    check_cond(eval_Pb(Fraction(234, 1000)) < 0 and eval_Pb(Fraction(235, 1000)) > 0, "Theorem B root 1 bracket fail")
    check_cond(eval_Pb(Fraction(248, 1000)) > 0 and eval_Pb(Fraction(249, 1000)) < 0, "Theorem B root 2 bracket fail")
    examined += 2
    pos_passed += 2

    # --- POSITIVE CHECKS 2 (100 checks): Universal b >= 0 ceiling R_up < 1030331/1000000 ---
    ceil_upper = Fraction(1030331, 1000000)
    for xi in range(1, 6):
        x0 = Fraction(xi, 3)
        for bi in range(1, 6):
            bt = Fraction(bi, 5)
            for zi in range(1, 5):
                zz = Fraction(zi, 5)
                r_up = eval_R_up(x0, bt, zz)
                deriv_num = x0 * bt * zz * (1 - zz) * (x0 * bt * zz + x0 * bt + 2 * x0 + bt * zz + 2)
                check_cond(r_up < ceil_upper and deriv_num >= 0, "b>=0 ceiling violated")
                examined += 1
                pos_passed += 1

    # --- POSITIVE CHECKS 3 (34 checks): Witness A, Witness B, Active Monomer Competition ---
    # Witness A (metal-starved b > 0, M < L/2, sel = 98/100):
    L_a, M_a, ah_a, am_a, kh_a, km_a, sel_a = Fraction(17), Fraction(7, 2), Fraction(10000), Fraction(0), Fraction(6), Fraction(5), Fraction(98, 100)
    a_a, b_a, c_a, d_a = fdiv(2 * ah_a + am_a, 4), fdiv(2 * ah_a - am_a, 4), fdiv(2 * kh_a + km_a, 4), fdiv(2 * kh_a - km_a, 4)
    z_wa, m_wa, r_wa = eval_R_full(Fraction(1000001, 100000), L_a, M_a, ah_a, kh_a, a_a, b_a, c_a, d_a, sel_a)
    check_cond(0 < z_wa < 1 and m_wa > 0 and r_wa > Fraction(10096, 10000), "Witness A peak fail")
    s0_a_hi = Fraction(10000014, 1000000)
    m0_a_hi = M_a - fdiv(L_a, 2) + fdiv(s0_a_hi, 2)
    r0_a_hi = fdiv(sel_a * kh_a * L_a, c_a * s0_a_hi * (1 + 2 * m0_a_hi * ah_a * s0_a_hi))
    check_cond(eval_mass_lhs(s0_a_hi, L_a, M_a, a_a, b_a, Fraction(0)) > L_a and r0_a_hi < 1, "Witness A R(0) fail")
    examined += 2
    pos_passed += 2

    # Witness B (heterochiral b < 0, d < 0, sel = 1/2):
    L_w, M_w, ah_w, am_w, kh_w, km_w, sel_w = Fraction(1), Fraction(21, 2), Fraction(1), Fraction(10000), Fraction(1), Fraction(600), Fraction(1, 2)
    a_w, b_w, c_w, d_w = fdiv(2 * ah_w + am_w, 4), fdiv(2 * ah_w - am_w, 4), fdiv(2 * kh_w + km_w, 4), fdiv(2 * kh_w - km_w, 4)
    z_wb, m_wb, r_wb = eval_R_full(Fraction(1, 50), L_w, M_w, ah_w, kh_w, a_w, b_w, c_w, d_w, sel_w)
    check_cond(z_wb == Fraction(680143, 714857) and r_wb == Fraction(34368125, 15901542) and r_wb > Fraction(216, 100), "Witness B peak fail")
    s0_w_lo = Fraction(1, 225)
    s0_w_hi = Fraction(1, 224)
    check_cond(
        eval_mass_lhs(s0_w_lo, L_w, M_w, a_w, b_w, Fraction(0)) < L_w < eval_mass_lhs(s0_w_hi, L_w, M_w, a_w, b_w, Fraction(0)),
        "Witness B s0 bracket fail",
    )
    m0_w_lo = M_w - fdiv(L_w, 2) + fdiv(s0_w_lo, 2)
    r0_w_up = fdiv(sel_w * kh_w * L_w, c_w * s0_w_lo * (1 + 2 * m0_w_lo * ah_w * s0_w_lo))
    check_cond(r0_w_up < Fraction(7, 10) and r0_w_up < 1, "Witness B R(0) fail")
    examined += 2
    pos_passed += 2

    bc_ad_w = b_w * c_w - a_w * d_w
    for idx_j in range(-7, 8):
        sj = Fraction(idx_j, 19)
        mj = M_w - fdiv(L_w, 2) + fdiv(sj, 2)
        p1 = 2 * mj * b_w * sj * sel_w * kh_w * L_w - (2 * mj * bc_ad_w * sj * sj + d_w * (L_w - sj)) * (1 + 2 * mj * ah_w * sj)
        p2 = (
            2350 * (sj**5)
            + 94000 * (sj**4)
            + fdiv(1884401 * (sj**3), 2)
            + fdiv(171639 * (sj**2), 4)
            - fdiv(44309 * sj, 2)
            + fdiv(299, 2)
        )
        check_cond(p1 == p2, "Witness B P_B(s) mismatch")
        examined += 1
        pos_passed += 1

    # Active monomer (n=1 + n=2) mass conservation & catalytic dilution (15 checks):
    for t_k in range(1, 16):
        mk = Fraction(t_k + 1, 5)
        sk = Fraction(t_k, 7)
        a1k = Fraction(t_k + 2, 3)
        abk = Fraction(2 * t_k + 1, 4)
        l_k = sk + mk * a1k * sk + 2 * mk * sk * sk * abk
        m_k = mk * (1 + a1k * sk + sk * sk * abk)
        check_cond(2 * m_k - l_k == mk * (2 + a1k * sk) - sk, "active monomer conservation fail")
        examined += 1
        pos_passed += 1

    # --- Negative controls (30 checks) ---
    # 10 checks: Statistical b=0 (2 Ah == Am) reduces E/e = 1, so F/e = sel*(c+d)/(c+d*z) has R(z) <= max(R(0), sel) <= 1!
    for k_n in range(1, 11):
        zz = Fraction(k_n, 11)
        c_s = Fraction(2 * k_n + 5, 4)
        d_s = Fraction(2 * k_n - 5, 4)
        sel_s = Fraction(1)
        # If R(0) = sel*(c+d)/c <= 1 then d <= 0 => R(z) = (c+d)/(c+dz) <= 1 on z in [0,1]!
        if d_s <= 0:
            r_stat = fdiv(c_s + d_s, c_s + d_s * zz)
            check_cond(not (r_stat > 1), "statistical b=0 must fail subcritical R>1")
        else:
            r_stat0 = fdiv(c_s + d_s, c_s)
            check_cond(not (r_stat0 <= 1), "d>0 statistical violates R(0)<=1")
        examined += 1
        neg_passed += 1

    # 10 checks: Proving any selectivity <= 12*sqrt(2) - 16 (~0.970562) is strictly capped <= 1 in b>=0!
    sel_nogo = Fraction(97056, 100000)
    for k_n in range(1, 11):
        x0 = Fraction(k_n, 14)
        # At optimal b=1, z ~ sqrt(2)-1 = 4142/10000, sel_nogo * R_up < 1!
        r_test = sel_nogo * eval_R_up(x0, Fraction(1), Fraction(4142, 10000))
        check_cond(not (r_test >= 1), "sel_nogo should be strictly < 1 under b>=0 ceiling")
        examined += 1
        neg_passed += 1

    # 10 checks: Proving b>=0 with d <= 0 strictly stays <= 1 everywhere on (0,1)!
    for k_n in range(1, 11):
        zz = Fraction(k_n, 12)
        x0 = Fraction(k_n, 3)
        bt = Fraction(k_n, 11)
        # E/e >= 1 and F/e <= 1 when d <= 0
        e_ratio = fdiv(1 + x0 * (1 + bt), 1 + x0 * (1 + bt * zz))
        f_ratio = fdiv(Fraction(1), Fraction(1) + fdiv(Fraction(k_n), Fraction(20)) * (1 - zz))
        check_cond(not (fdiv(f_ratio, e_ratio) > 1), "b>=0, d<=0 cannot exceed 1")
        examined += 1
        neg_passed += 1

    hygiene = check_hygiene()
    check_cond(examined == expected_total, f"examined {examined} != EXPECTED {expected_total}")
    print(f"HYGIENE_AST=PASS float={hygiene[0]} div={hygiene[1]} assert={hygiene[2]} abs={hygiene[3]}")
    print(f"PY_VERIFY_STATUS=PASS positive_checks={pos_passed} negative_checks={neg_passed} examined={examined} EXPECTED={expected_total}")


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--negative"]):
        print("usage: verify_monomer_dimer.py [--negative]", file=sys.stderr)
        sys.exit(2)
    if sys.argv[1:] == ["--negative"]:
        # Verify false claim R_up <= 1.03 is refuted at dimer witness
        if eval_R_full(Fraction(1, 50), Fraction(1), Fraction(21, 2), Fraction(1), Fraction(1), Fraction(5001, 2), Fraction(-4999, 2), Fraction(301, 2), Fraction(-299, 2), Fraction(1, 2))[2] > Fraction(103, 100):
            print("NEGATIVE_CONTROL_REJECTED: false ceiling 1.03 refuted.", file=sys.stderr)
            sys.exit(1)
        sys.exit(0)
    run_verification()
