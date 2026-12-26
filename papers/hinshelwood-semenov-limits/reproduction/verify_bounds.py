import sys
from fractions import Fraction as F


def qdiv(num, den):
    n = F(num)
    d = F(den)
    if d == 0:
        sys.exit(1)
    return n * F(d.denominator, d.numerator)


def check(cond, label):
    if not cond:
        print("FAIL:", label)
        sys.exit(1)
    print("PASS:", label)


def run_all_gates():
    # Gate 1: Theorem 1 branched-chain geometric amplification and supercritical pole inversion
    w0, g, f_sub, f_sup = F(6), F(10), F(8), F(12)
    n_unb = qdiv(w0, g)
    alpha = qdiv(f_sub, g)
    n_ss = qdiv(w0, g - f_sub)
    check(n_ss == F(3) and qdiv(n_ss, n_unb) == qdiv(F(1), F(1) - alpha), "G1_geometric_amplification")
    check(n_ss - n_unb == qdiv(alpha, F(1) - alpha) * n_unb and n_ss - n_unb == F(12, 5), "G1_amplification_excess")
    phi_sup = f_sup - g
    check(qdiv(w0, g - f_sup) == F(-3) and phi_sup * w0 == F(12) and phi_sup > 0, "G1_supercritical_pole_inversion")

    # Gate 2: Theorem 2A quadratic explosion peninsula open regime and dual naive-limit bias
    kt, kb, kw = F(1), F(5), F(16)
    H_quad = qdiv(kb * kb, kt * kw)
    P1, P2 = F(2), F(8)
    check(H_quad == F(25, 16) and H_quad > F(1), "G2_quad_peninsula_number")
    check(-kt * P1 * P1 + F(2) * kb * P1 - kw == 0 and -kt * P2 * P2 + F(2) * kb * P2 - kw == 0, "G2_quad_roots")
    check(P1 * P2 == qdiv(kw, kt) and P1 + P2 == qdiv(F(2) * kb, kt), "G2_quad_vieta")
    P_peak = qdiv(P1 + P2, F(2))
    phi_max = -kt * P_peak * P_peak + F(2) * kb * P_peak - kw
    check(phi_max == kw * (H_quad - F(1)) and phi_max == F(9), "G2_quad_peak_branching")
    P2_approx = qdiv(F(2) * kb, kt)
    P1_approx = qdiv(kw, F(2) * kb)
    check(P2_approx - P2 == P1 and P1 - P1_approx == qdiv(P1 * P1, P1 + P2) and P1 - P1_approx == F(2, 5), "G2_dual_naive_bias")

    # Gate 3: Theorem 2B quadratic peninsula tip and sub-tip no-explosion regime
    kb_tip, kb_sub = F(4), F(3)
    check(qdiv(kb_tip * kb_tip, kt * kw) == F(1), "G3_quad_tip_criterion")
    for p_test in [F(3), F(4), F(5)]:
        val = -kt * p_test * p_test + F(2) * kb_tip * p_test - kw
        check(val == -kt * (p_test - F(4)) * (p_test - F(4)), "G3_quad_tip_square")
    H_sub = qdiv(kb_sub * kb_sub, kt * kw)
    check(H_sub < F(1) and kw * (H_sub - F(1)) == F(-7) and kw * (H_sub - F(1)) < 0, "G3_quad_no_explosion")

    # Gate 4: Theorem 3A diffusion-controlled cubic peninsula open regime
    kt3, kb3, kw3 = F(1), F(7, 2), F(36)
    H_diff = qdiv(F(32) * kb3 * kb3 * kb3, F(27) * kt3 * kt3 * kw3)
    check(H_diff == F(343, 243) and H_diff > F(1), "G4_cubic_peninsula_number")
    cP1, cP2, cP0 = F(3), F(6), F(2)
    check(cP0 == qdiv(cP1 * cP2, cP1 + cP2), "G4_cubic_negative_root_vieta")
    for r_val in [cP1, cP2, -cP0]:
        q_val = -kt3 * r_val * r_val * r_val + F(2) * kb3 * r_val * r_val - kw3
        check(q_val == 0, "G4_cubic_exact_roots")
    P_star = qdiv(F(4) * kb3, F(3) * kt3)
    Q_star = -kt3 * P_star * P_star * P_star + F(2) * kb3 * P_star * P_star - kw3
    check(Q_star == kw3 * (H_diff - F(1)) and Q_star == F(400, 27), "G4_cubic_peak")
    cP2_approx = qdiv(F(2) * kb3, kt3)
    check(cP2_approx - cP2 == cP1 - cP0 and cP2_approx - cP2 == qdiv(cP1 * cP1, cP1 + cP2) and cP2_approx - cP2 == F(1), "G4_cubic_upper_bias")

    # Gate 5: Theorem 3B diffusion-controlled cubic tip tangent factorization
    kt5, kb5, kw5 = F(1), F(3), F(32)
    check(qdiv(F(32) * kb5 * kb5 * kb5, F(27) * kt5 * kt5 * kw5) == F(1), "G5_cubic_tip_criterion")
    for p_test in [F(1), F(4), F(7)]:
        q_lhs = -kt5 * p_test * p_test * p_test + F(2) * kb5 * p_test * p_test - kw5
        q_rhs = -kt5 * (p_test - F(4)) * (p_test - F(4)) * (p_test + F(2))
        check(q_lhs == q_rhs and q_lhs <= 0, "G5_cubic_tip_factorization")

    # Gate 6: Theorem 4A Riccati-Semenov quadratic radical-termination finite ceiling
    phi6, kq6, w06 = F(3), F(2), F(2)
    disc6 = phi6 * phi6 + F(4) * kq6 * w06
    check(disc6 == F(25), "G6_riccati_discriminant")
    n_eq = qdiv(phi6 + F(5), F(2) * kq6)
    n0 = qdiv(phi6, kq6)
    nr = F(1)
    check(kq6 * n_eq * n_eq - phi6 * n_eq - w06 == 0 and nr * nr == qdiv(w06, kq6), "G6_riccati_steady_state")
    check(n_eq - n0 == qdiv(w06, kq6 * n_eq) and n_eq > n0 and n_eq > nr and n_eq < n0 + nr, "G6_riccati_bounds")
    check(qdiv(w06, kq6 * n_eq * n_eq) + qdiv(phi6, kq6 * n_eq) == F(1), "G6_riccati_partition")

    # Gate 7: Theorem 4B Semenov degenerate-branching spectrum and exact QSSA overestimation
    g7, km7, kp7 = F(8), F(3), F(6)
    det7 = km7 * (g7 - F(2) * kp7)
    check(F(2) * kp7 > g7 and det7 == F(-12) and det7 < 0, "G7_degenerate_ignition")
    lam_p, lam_m = F(1), F(-12)
    check(lam_p + lam_m == -(g7 + km7) and lam_p * lam_m == det7, "G7_degenerate_eigenvalues")
    lam_qssa = km7 * (qdiv(F(2) * kp7, g7) - F(1))
    check(lam_qssa == F(3, 2) and lam_qssa - lam_p == qdiv(lam_p * (lam_p + km7), g7) and lam_qssa - lam_p == F(1, 2), "G7_qssa_overestimation")

    # Gate 8: Cross-regime positivity and consistency audit
    check(P1 > 0 and cP1 > 0 and n_eq > 0 and lam_p > 0 and lam_p < lam_qssa, "G8_positivity_audit")
    print("ALL_8_GATES_PASSED")


if __name__ == "__main__":
    run_all_gates()
