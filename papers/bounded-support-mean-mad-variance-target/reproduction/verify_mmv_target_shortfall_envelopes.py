import fractions
import sys

F = fractions.Fraction


def verify_law_shortfall(weights_pts, mu, d, v, delta):
    total_w = F(0, 1)
    mean_y = F(0, 1)
    mad_y = F(0, 1)
    var_y = F(0, 1)
    sf_y = F(0, 1)
    for w, y in weights_pts:
        if w < 0 or not (F(0, 1) <= y <= F(1, 1)):
            return None
        total_w += w
        mean_y += w * y
    if total_w != F(1, 1) or mean_y != mu:
        return None
    for w, y in weights_pts:
        z = y - mu
        mad_y += w * abs(z)
        var_y += w * (z * z)
        gap = -z - delta
        if gap > 0:
            sf_y += w * gap
    if mad_y != d or var_y != v:
        return None
    return sf_y


def verify_quad_exact_on_domain(a, b, c, e, L, R, d, v, delta, expected_bound, xm, xp):
    # Check moment evaluation E[Q(Z)] = a + c*d + e*v
    if a + c * d + e * v != expected_bound:
        return False
    # For z in [0, R]: Q(z) = e*(z - xp)^2 >= 0 iff e >= 0 and matching coefficients hold
    if e < 0:
        return False
    if a != e * xp * xp or b + c != -2 * e * xp:
        return False
    # For z = -t, t in [0, L]: Q(-t) = (t - delta) + e*(t - xm)^2
    if b - c != 2 * e * xm - 1:
        return False
    if a != e * xm * xm - delta:
        return False
    # On [delta, L]: Q(-t) - (t - delta) = e*(t - xm)^2 >= 0 automatically.
    # On [0, delta]: need f(t) = e*(t - xm)^2 + t - delta >= 0 for all t in [0, delta].
    # Exact check via convexity: vertex t_star = xm - 1/(2e) (when e > 0).
    if e > 0:
        f0 = e * xm * xm - delta
        fd = e * (delta - xm) * (delta - xm)
        if f0 < 0 or fd < 0:
            return False
        t_star = xm - F(1, 2) / e
        if F(0, 1) <= t_star <= delta:
            f_star = e * (t_star - xm) * (t_star - xm) + t_star - delta
            if f_star < 0:
                return False
    return True


def verify_khintchine_shortfall(weights_pts, mu, d_x, v_x, delta):
    total_w = F(0, 1)
    mean_x = F(0, 1)
    mad_x = F(0, 1)
    var_x = F(0, 1)
    sf_uni = F(0, 1)
    for w, x in weights_pts:
        if w < 0 or not (-mu <= x <= F(1, 1) - mu):
            return None
        total_w += w
        mean_x += w * x
        mad_x += w * abs(x)
        var_x += w * (x * x)
        if x < -delta:
            xm = -x
            sf_uni += w * ((xm - delta) * (xm - delta)) / (2 * xm)
    if total_w != F(1, 1) or mean_x != F(0, 1) or mad_x != d_x or var_x != v_x:
        return None
    return sf_uni


def verify_region_equivalence_grid():
    # Exact rational grid verifying the equivalence:
    # (2*e*xm <= 1 or delta <= xm - 1/(4*e))  <==>  delta <= (xm + xp)/2
    # for xm > xp > 0 and e = delta / (xm^2 - xp^2).
    pairs = [
        (F(1, 2), F(1, 8)),
        (F(1, 2), F(1, 6)),
        (F(1, 2), F(1, 4)),
        (F(2, 3), F(1, 4)),
        (F(3, 4), F(1, 3)),
        (F(3, 5), F(1, 5)),
        (F(5, 6), F(1, 6)),
        (F(7, 8), F(1, 8)),
        (F(4, 5), F(2, 5)),
        (F(9, 10), F(3, 10)),
        (F(11, 12), F(5, 12)),
        (F(2, 5), F(1, 10)),
        (F(3, 4), F(1, 8)),
        (F(5, 8), F(1, 4)),
        (F(7, 10), F(1, 5)),
        (F(4, 7), F(2, 7)),
        (F(5, 7), F(1, 7)),
        (F(6, 7), F(3, 7)),
        (F(3, 8), F(1, 8)),
    ]
    checked = 0
    mismatches = 0
    for xm, xp in pairs:
        D = xm * xm - xp * xp
        for k in range(1, 22):
            delta = xm * F(k, 22)
            e = delta / D
            lhs = (2 * e * xm <= F(1, 1)) or (delta <= xm - F(1, 4) / e)
            rhs = delta <= (xm + xp) / F(2, 1)
            checked += 1
            if lhs != rhs:
                mismatches += 1
    return checked, mismatches


def verify_linear_regime_feasibility_identity():
    # Exact algebraic check of Lemma (Linear MAD feasibility):
    # v*(v - d^2) - (L*d - v)^2 == 2*L*d*v - d^2*(L^2 + v)
    # and for 2*v - L*d > 0:
    # 1 - d/(2*L) - d^2/(2*(2*v - L*d)) == (2*L*v - L^2*d - d*v) / (L*(2*v - L*d)).
    samples = [
        (F(1, 2), F(1, 5), F(1, 16)),
        (F(1, 2), F(1, 4), F(1, 12)),
        (F(1, 3), F(1, 3), F(1, 9)),
        (F(3, 4), F(1, 5), F(1, 10)),
        (F(2, 5), F(1, 5), F(3, 50)),
    ]
    ok = 0
    for L, d, v in samples:
        id1 = v * (v - d * d) - (L * d - v) * (L * d - v)
        id2 = 2 * L * d * v - d * d * (L * L + v)
        denom = 2 * v - L * d
        if id1 != id2:
            continue
        if denom > 0:
            lhs = F(1, 1) - d / (2 * L) - (d * d) / (2 * denom)
            rhs = (2 * L * v - L * L * d - d * v) / (L * denom)
            if lhs == rhs and (id1 >= 0) == (lhs >= 0):
                ok += 1
        elif id1 < 0:
            ok += 1
    return ok, len(samples)


def run_all(negative=False):
    # Case 1: (1/2, 1/5, 1/16), delta = 2/5 -> 5x unimodal separation (linear MAD attained)
    mu1, d1, v1, del1 = F(1, 2), F(1, 5), F(1, 16), F(2, 5)
    L1, R1 = mu1, F(1, 1) - mu1
    law1_sup = [(F(1, 5), F(0, 1)), (F(4, 5), F(5, 8))]
    sup1 = verify_law_shortfall(law1_sup, mu1, d1, v1, del1)
    law1_x = [(F(2, 5), -F(1, 2)), (F(1, 7), F(0, 1)), (F(16, 35), F(7, 16))]
    uni1 = verify_khintchine_shortfall(law1_x, mu1, 2 * d1, 3 * v1, del1)
    c1_ok = (sup1 == F(1, 50) and uni1 == F(1, 250) and sup1 / uni1 == F(5, 1))
    print(f"CASE1 sup={sup1} uni={uni1} sep={sup1/uni1} ok={c1_ok}")

    # Case 2: (1/2, 1/4, 1/12), delta = 1/6 -> 3/2x unimodal separation vs Unif[0,1]
    mu2, d2, v2, del2 = F(1, 2), F(1, 4), F(1, 12), F(1, 6)
    L2, R2 = mu2, F(1, 1) - mu2
    law2_sup = [(F(1, 4), F(0, 1)), (F(3, 4), F(2, 3))]
    law2_inf = [(F(3, 4), F(1, 3)), (F(1, 4), F(1, 1))]
    sup2 = verify_law_shortfall(law2_sup, mu2, d2, v2, del2)
    inf2 = verify_law_shortfall(law2_inf, mu2, d2, v2, del2)
    q2_ok = verify_quad_exact_on_domain(
        F(1, 48), -F(1, 4), F(0, 1), F(3, 4), L2, R2, d2, v2, del2, sup2, F(1, 2), F(1, 6)
    )
    law2_x = [(F(1, 2), -F(1, 2)), (F(1, 2), F(1, 2))]
    uni2 = verify_khintchine_shortfall(law2_x, mu2, 2 * d2, 3 * v2, del2)
    c2_ok = (sup2 == F(1, 12) and inf2 == F(0, 1) and q2_ok and uni2 == F(1, 18) and sup2 / uni2 == F(3, 2))
    print(f"CASE2 sup={sup2} inf={inf2} q_ok={q2_ok} uni={uni2} sep={sup2/uni2} ok={c2_ok}")

    # Case 3: (2/3, 1/5, 1/16), delta = 1/6 -> variance-tightened cert 1/15 < 3/40 (linear MAD)
    mu3, d3, v3, del3 = F(2, 3), F(1, 5), F(1, 16), F(1, 6)
    L3, R3 = mu3, F(1, 1) - mu3
    law3_sup = [(F(1, 5), F(1, 6)), (F(4, 5), F(19, 24))]
    sup3 = verify_law_shortfall(law3_sup, mu3, d3, v3, del3)
    lin_mad3 = (L3 - del3) * d3 / (2 * L3)
    q3_ok = verify_quad_exact_on_domain(
        F(1, 90), -F(7, 30), F(1, 18), F(32, 45), L3, R3, d3, v3, del3, sup3, F(1, 2), F(1, 8)
    )
    e3, xm3 = F(32, 45), F(1, 2)
    thresh3_ok = (2 * e3 * xm3 <= 1) or (del3 <= xm3 - F(1, 4) / e3)
    lb3_lhs = v3 - del3 * d3 / 2
    lb3_rhs = R3 * d3 / 2
    lb3_ok = (lb3_lhs == F(11, 240) and lb3_rhs == F(8, 240) and lb3_lhs > lb3_rhs)
    c3_ok = (sup3 == F(1, 15) and lin_mad3 == F(3, 40) and sup3 < lin_mad3 and q3_ok and thresh3_ok and lb3_ok)
    print(f"CASE3 sup={sup3} lin={lin_mad3} q_ok={q3_ok} thresh_ok={thresh3_ok} lb_gap={lb3_lhs}>{lb3_rhs} ok={c3_ok}")

    # Case 4: (1/2, 1/5, 1/16), delta = 1/10 -> 2/25 with exact quadratic certificate (linear MAD)
    del4 = F(1, 10)
    sup4 = verify_law_shortfall(law1_sup, mu1, d1, v1, del4)
    q4_ok = verify_quad_exact_on_domain(
        F(1, 150), -F(17, 50), F(7, 30), F(32, 75), L1, R1, d1, v1, del4, sup4, F(1, 2), F(1, 8)
    )
    c4_ok = (sup4 == F(2, 25) and q4_ok)
    print(f"CASE4 sup={sup4} q_ok={q4_ok} ok={c4_ok}")

    # Side-condition counterexample at Case 3 parameters with delta = 2/5 (xp* = 1/8 < R = 1/3)
    del_bad = F(2, 5)
    xm_bad, xp_bad = F(1, 2), F(1, 8)
    e_bad = del_bad / (xm_bad * xm_bad - xp_bad * xp_bad)
    a_bad = e_bad * xp_bad * xp_bad
    b_bad = e_bad * (xm_bad - xp_bad) - F(1, 2)
    c_bad = F(1, 2) - e_bad * (xm_bad + xp_bad)
    law_ce = [(F(1, 10), F(1, 60)), (F(7, 30), F(31, 60)), (F(2, 3), F(49, 60))]
    sf_ce = verify_law_shortfall(law_ce, mu3, d3, v3, del_bad)
    q_ce_val = a_bad - b_bad * F(3, 10) + c_bad * F(3, 10) + e_bad * F(9, 100)
    q_bad_valid = verify_quad_exact_on_domain(a_bad, b_bad, c_bad, e_bad, L3, R3, d3, v3, del_bad, F(1, 50), xm_bad, xp_bad)
    ce_ok = (sf_ce == F(1, 40) and sf_ce > F(1, 50) and e_bad == F(128, 75) and q_ce_val == F(-119, 3750) and not q_bad_valid)
    print(f"SIDE_COND_CE sf={sf_ce} claimed=1/50 e={e_bad} Q(-3/10)={q_ce_val} dual_valid={q_bad_valid} ok={ce_ok}")

    # Variance-tightened unimodal separation counterexample at Case 3: (2/3, 1/5, 1/16), delta = 1/6
    law3_x = [(F(8, 25), F(-5, 8)), (F(1, 25), F(0, 1)), (F(16, 25), F(5, 16))]
    uni3 = verify_khintchine_shortfall(law3_x, mu3, 2 * d3, 3 * v3, del3)
    ratio3 = sup3 / uni3
    uni_ce_ok = (uni3 == F(121, 2250) and uni3 > F(3, 4) * sup3 and ratio3 == F(150, 121) and ratio3 < F(4, 3))
    print(f"UNI_TIGHTENED_CE uni={uni3} ratio={ratio3} L/(L-delta)={L3/(L3-del3)} ok={uni_ce_ok}")

    # Boundary exception xp* = R: (7/8, 1/5, 1/16), delta = 2/5
    mu5, d5, v5, del5 = F(7, 8), F(1, 5), F(1, 16), F(2, 5)
    L5, R5 = mu5, F(1, 1) - mu5
    u_sv5 = F(1, 20)
    xm5, xp5 = F(1, 2), F(1, 8)
    pm5, pp5 = d5 / (2 * xm5), d5 / (2 * xp5)
    law5_sup = [(pm5, mu5 - xm5), (pp5, mu5 + xp5)]
    sup5 = verify_law_shortfall(law5_sup, mu5, d5, v5, del5)
    e5 = del5 / (xm5 * xm5 - xp5 * xp5)
    a5 = e5 * xp5 * xp5
    b5 = e5 * (xm5 - xp5) - F(1, 2)
    c5 = F(1, 2) - e5 * (xm5 + xp5)
    q5_valid = verify_quad_exact_on_domain(a5, b5, c5, e5, L5, R5, d5, v5, del5, sup5, xm5, xp5)
    cs_prob_neg = (d5 / 2) * (d5 / 2) / u_sv5
    exc_ok = (
        xp5 == R5 and xm5 < L5 and pm5 + pp5 == F(1, 1)
        and v5 - u_sv5 == R5 * d5 / 2
        and cs_prob_neg == pm5
        and sup5 == F(1, 50)
        and 2 * e5 * xm5 == F(128, 75)
        and xm5 - F(1, 4) / e5 == F(181, 512)
        and del5 > xm5 - F(1, 4) / e5
        and not q5_valid
    )
    print(f"BOUNDARY_EXCEPTION sup={sup5} xp=R={xp5==R5} cs_pm={cs_prob_neg} thresh=181/512 dual_valid={q5_valid} ok={exc_ok}")

    # Region equivalence exact grid check (19 pairs x 21 delta points = 399)
    reg_checked, reg_mismatches = verify_region_equivalence_grid()
    reg_ok = (reg_checked == 399 and reg_mismatches == 0)
    print(f"REGION_EQUIV_CHECK={reg_checked - reg_mismatches}/{reg_checked} ({reg_mismatches} mismatches)")

    # Linear-regime feasibility identity check (p_- + p_+ <= 1 unconditionally)
    lin_ok_cnt, lin_tot = verify_linear_regime_feasibility_identity()
    lin_id_ok = (lin_ok_cnt == lin_tot)
    print(f"LINEAR_REGIME_FEAS_IDENTITY={lin_ok_cnt}/{lin_tot}")

    if negative:
        # Negative controls: (1) unguarded dual validity at delta = 2/5; (2) bogus upper bound claim
        bogus_ok = verify_quad_exact_on_domain(
            F(1, 90), -F(7, 30), F(1, 18), F(32, 45), L3, R3, d3, v3, del3, F(1, 16), F(1, 2), F(1, 8)
        )
        print(f"NEGATIVE_CONTROL_DUAL_VALID_AT_2_5={q_bad_valid}")
        print(f"NEGATIVE_CONTROL_BOGUS_BOUND_ACCEPTED={bogus_ok}")
        return 1 if (not q_bad_valid and not bogus_ok) else 0

    # Must-fix 1: Bernoulli d > L linear-regime counterexample to the old "d < L or L = d" step
    # mu = 1/4, Y in {0, 1}, P(Y=1) = 1/4 -> Z in {-1/4, 3/4} with weights (3/4, 1/4)
    mu_b, L_b, R_b = F(1, 4), F(1, 4), F(3, 4)
    d_b = F(3, 4) * F(1, 4) + F(1, 4) * F(3, 4)   # 3/8 > L_b = 1/4
    v_b = F(3, 4) * F(1, 16) + F(1, 4) * F(9, 16) # 3/16
    ld_b = L_b * d_b                              # 3/32 <= v_b
    # Old false intermediate expression Lv - dv < 0, while target 2Lv - L^2 d - dv == 0
    old_expr_neg = (L_b * v_b - d_b * v_b < 0)
    target_nonneg = (2 * L_b * v_b - L_b * L_b * d_b - d_b * v_b >= 0)
    target_zero = (2 * L_b * v_b - L_b * L_b * d_b - d_b * v_b == 0)
    # Cauchy-Schwarz lower bound at p = d/(2L) = 3/4
    p_b = d_b / (2 * L_b)
    cs_lb_b = (d_b * d_b / 4) * (F(1, 1) / p_b + F(1, 1) / (1 - p_b))
    bern_ok = (d_b > L_b) and (ld_b <= v_b) and old_expr_neg and target_nonneg and target_zero and (cs_lb_b == v_b) and (cs_lb_b == L_b * L_b * d_b / (2 * L_b - d_b))
    print(f"BERNOULLI_DL_CHECK d={d_b}>L={L_b} Ld={ld_b}<=v={v_b} Lv-dv={L_b*v_b-d_b*v_b} target={2*L_b*v_b-L_b*L_b*d_b-d_b*v_b} cs_eq={cs_lb_b==v_b} ok={bern_ok}")

    # Must-fix 2: Self-contained semivariance asymmetry check (s_- * s_+ >= v * d^2 / 4)
    # Verified on the extremal laws from Cases 1-4, the three-point CE, and Bernoulli
    laws_sv = [
        [(F(0), F(1, 5)), (F(5, 8), F(4, 5))],
        [(F(0), F(1, 4)), (F(2, 3), F(3, 4))],
        [(F(1, 6), F(1, 5)), (F(19, 24), F(4, 5))],
        [(F(1, 60), F(1, 10)), (F(31, 60), F(7, 30)), (F(49, 60), F(2, 3))],
        [(F(0), F(3, 4)), (F(1), F(1, 4))],
    ]
    sv_asym_ok = True
    for law in laws_sv:
        mu_l = sum(y * w for y, w in law)
        d_l = sum(abs(y - mu_l) * w for y, w in law)
        s_m = sum(((mu_l - y) ** 2) * w for y, w in law if y < mu_l)
        s_p = sum(((y - mu_l) ** 2) * w for y, w in law if y > mu_l)
        v_l = s_m + s_p
        if not (s_m * s_p >= v_l * d_l * d_l / 4 and (s_m - s_p) ** 2 <= v_l * (v_l - d_l * d_l)):
            sv_asym_ok = False
    print(f"SEMIVAR_ASYM_CHECK={int(sv_asym_ok)}/1 (5 laws)")

    total_ok = (
        int(c1_ok) + int(c2_ok) + int(c3_ok) + int(c4_ok)
        + int(ce_ok) + int(uni_ce_ok) + int(exc_ok)
        + int(reg_ok) + int(lin_id_ok)
        + int(bern_ok) + int(sv_asym_ok)
    )
    print(f"CASE_CHECKS={int(c1_ok)+int(c2_ok)+int(c3_ok)+int(c4_ok)}/4")
    print(f"SIDE_COND_NEGATIVE_CONTROL={int(ce_ok)}/1")
    print(f"UNIMODAL_TIGHTENED_CE={int(uni_ce_ok)}/1")
    print(f"BOUNDARY_EXCEPTION={int(exc_ok)}/1")
    print(f"SUMMARY={total_ok}/11")
    return 0 if total_ok == 11 else 1


if __name__ == "__main__":
    neg = "--negative" in sys.argv[1:]
    sys.exit(run_all(negative=neg))
