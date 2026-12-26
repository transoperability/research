#!/usr/bin/env python3
"""
Exact rational verifier for:
  "When does sequential self-correction beat independent retries?
   An absorbing-chain answer"

Pure Python 3 standard library only (fractions.Fraction, sys).
Read-and-print only: no file writes, no directory creation, no environment
switches, no exec/eval, no float literals or float() calls, no assert
statements, no '/' or '//' division operators.

Usage:
  python3 -I -B verify_absorbing_chain.py
  python3 -I -B -O verify_absorbing_chain.py
  python3 -I -B verify_absorbing_chain.py --mutate {1,2,3,4}
"""

from fractions import Fraction
import sys


def fdiv(a, b):
    """Exact rational division a / b using integer cross-products."""
    if not isinstance(a, Fraction):
        a = Fraction(a)
    if not isinstance(b, Fraction):
        b = Fraction(b)
    if b.numerator == 0:
        raise ZeroDivisionError("Zero denominator in fdiv")
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def check(cond, label, failures):
    if not cond:
        failures.append(label)


def absorbing_trajectory(p, alpha, beta, r01, r11, max_t):
    """Exact finite-horizon accuracy A_t for t = 1..max_t."""
    one = Fraction(1)
    m_c = p
    m_w = one - p
    abs_c = Fraction(0)
    acc = {}
    for t in range(1, max_t + 1):
        acc[t] = abs_c + m_c
        abs_c = abs_c + alpha * m_c
        cont_c = (one - alpha) * m_c
        cont_w = (one - beta) * m_w
        m_c = cont_c * r11 + cont_w * r01
        m_w = cont_c * (one - r11) + cont_w * (one - r01)
    return acc


def absorbing_limit(p, alpha, beta, r01, r11):
    """
    Exact closed-form limiting accuracy A_inf = B_{1,C}*p + B_{0,C}*(1-p):
      Delta = alpha*beta + alpha*(1-beta)*r01 + beta*(1-alpha)*(1-r11)
      A_inf = alpha*(p*beta + (1-beta)*r01) / Delta
    """
    one = Fraction(1)
    delta = (
        alpha * beta
        + alpha * (one - beta) * r01
        + beta * (one - alpha) * (one - r11)
    )
    num = alpha * (p * beta + (one - beta) * r01)
    return fdiv(num, delta), delta


def verify_and_collapse(failures, mutate_id):
    """Theorem 1: repeated AND-verification with shared blind spot."""
    one = Fraction(1)
    passed = 0

    # Baseline independent best-of-k (6 parameter tuples x 5 horizons)
    for p in (Fraction(1, 5), Fraction(1, 2), Fraction(7, 10)):
        for alpha, beta in (
            (Fraction(4, 5), Fraction(1, 5)),
            (Fraction(9, 10), Fraction(1, 10)),
        ):
            q = p * alpha + (one - p) * beta
            p_ver = fdiv(p * alpha, q)
            traj_ind = absorbing_trajectory(p, alpha, beta, p, p, 16)
            ok = (p < p_ver < one) and (traj_ind[1] == p)
            prev_a = p
            for k in (1, 2, 4, 8, 16):
                rem = (one - q) ** (k - 1)
                a_k = p_ver * (one - rem) + p * rem
                if a_k != traj_ind[k]:
                    ok = False
                if k == 1:
                    if a_k != p:
                        ok = False
                else:
                    if not (prev_a < a_k < p_ver):
                        ok = False
                prev_a = a_k
            check(ok, "independent_best_of_k", failures)
            if ok:
                passed += 1

    # Perfect-TPR (alpha = 1) blind-spot ceiling p_inf = 4/5 and orthogonal k=2 -> 25/26
    p0 = Fraction(1, 2)
    rho0 = Fraction(1, 4)
    avis0 = Fraction(1, 5)
    p_inf = fdiv(p0, p0 + (one - p0) * rho0)
    ok_t2 = p_inf == Fraction(4, 5)
    prev = p0
    for k in range(1, 12):
        pk = fdiv(p0, p0 + (one - p0) * (rho0 + (one - rho0) * (avis0 ** k)))
        if not (prev < pk < p_inf):
            ok_t2 = False
        prev = pk
    pk_ortho = fdiv(p0, p0 + (one - p0) * (avis0 ** 2))
    ok_t2 = ok_t2 and (pk_ortho == Fraction(25, 26)) and (pk_ortho > p_inf)
    check(ok_t2, "perfect_tpr_blind_spot", failures)
    if ok_t2:
        passed += 1

    # Imperfect-TPR collapse: alpha = 9/10 under (p0=1/2, rho0=1/4, avis0=1/5)
    alpha_imp = Fraction(9, 10)
    p_and = {}
    for k in range(1, 21):
        num = p0 * (alpha_imp ** k)
        den = num + (one - p0) * (rho0 + (one - rho0) * (avis0 ** k))
        p_and[k] = fdiv(num, den)

    expected_peak = Fraction(81, 109)
    if mutate_id == 1:
        expected_peak = Fraction(82, 109)

    ok_col = (
        p_and[1] == Fraction(9, 13)
        and p_and[2] == expected_peak
        and p_and[3] == Fraction(729, 985)
        and p_and[1] > p0
        and p_and[2] > p_and[1]
        and p_and[3] < p_and[2]
        and p_and[13] > p0
        and p_and[14] == Fraction(22876792454961, 47876792467249)
        and p_and[14] < p0
        and alpha_imp ** 14 < rho0
    )
    for k in range(2, 20):
        if not (p_and[k + 1] < p_and[k]):
            ok_col = False
    check(ok_col, "and_imperfect_tpr_collapse", failures)
    if ok_col:
        passed += 1

    return passed


def verify_absorbing_chain(failures, mutate_id):
    """Theorem 2, Corollaries 2.1, Propositions 2.2-2.3."""
    one = Fraction(1)
    passed = 0

    # Determinant cancellation & one-step gain over 24 rational tuples
    grid_ok = True
    grid_count = 0
    for p in (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)):
        for alpha, beta in (
            (Fraction(4, 5), Fraction(1, 5)),
            (Fraction(9, 10), Fraction(1, 10)),
        ):
            for r01 in (Fraction(1, 3), Fraction(1, 2)):
                for r11 in (Fraction(3, 4), Fraction(9, 10)):
                    d_raw = (
                        (one - (one - alpha) * r11)
                        * (one - (one - beta) * (one - r01))
                        - (one - alpha) * (one - r11) * (one - beta) * r01
                    )
                    _, d_simp = absorbing_limit(p, alpha, beta, r01, r11)
                    if d_raw != d_simp:
                        grid_ok = False
                    traj = absorbing_trajectory(p, alpha, beta, r01, r11, 6)
                    gain = (
                        (one - p) * (one - beta) * r01
                        - p * (one - alpha) * (one - r11)
                    )
                    if traj[2] - traj[1] != gain:
                        grid_ok = False
                    grid_count += 1
    grid_ok = grid_ok and (grid_count == 24)
    check(grid_ok, "delta_identity_and_step_gain_24", failures)
    if grid_ok:
        passed += 1

    # Reduction to independent retries: r01 = r11 = p -> A_inf = p_ver
    p_r, a_r, b_r = Fraction(1, 2), Fraction(4, 5), Fraction(1, 5)
    p_ver = fdiv(p_r * a_r, p_r * a_r + (one - p_r) * b_r)
    a_inf_retry, _ = absorbing_limit(p_r, a_r, b_r, p_r, p_r)
    ok_red = (a_inf_retry == p_ver) and (p_ver == Fraction(4, 5))
    check(ok_red, "retry_reduction", failures)
    if ok_red:
        passed += 1

    # Finite-horizon breakout past independent-retry ceiling 4/5 at T = 3
    a_inf_br, _ = absorbing_limit(p_r, a_r, b_r, Fraction(3, 5), Fraction(9, 10))
    traj_br = absorbing_trajectory(p_r, a_r, b_r, Fraction(3, 5), Fraction(9, 10), 20)
    expected_t3 = Fraction(161, 200)
    if mutate_id == 2:
        expected_t3 = Fraction(160, 200)
    ok_br = (
        a_inf_br == Fraction(116, 137)
        and a_inf_br > p_ver
        and traj_br[2] == Fraction(73, 100)
        and traj_br[2] < p_ver
        and traj_br[3] == expected_t3
        and traj_br[3] > p_ver
        and traj_br[20] < a_inf_br
        and (a_inf_br - traj_br[20]) < Fraction(1, 1000000)
    )
    check(ok_br, "finite_horizon_ceiling_breakout", failures)
    if ok_br:
        passed += 1

    # Permanent degradation despite alpha > beta (3/5 > 2/5)
    p_perm = Fraction(3, 4)
    traj_perm = absorbing_trajectory(
        p_perm, Fraction(3, 5), Fraction(2, 5), Fraction(1, 5), Fraction(1, 2), 10
    )
    a_inf_perm, _ = absorbing_limit(
        p_perm, Fraction(3, 5), Fraction(2, 5), Fraction(1, 5), Fraction(1, 2)
    )
    lhs_perm = (one - p_perm) * Fraction(3, 5) * (one - Fraction(2, 5)) * Fraction(1, 5)
    rhs_perm = p_perm * Fraction(2, 5) * (one - Fraction(3, 5)) * (one - Fraction(1, 2))
    ok_perm = (
        a_inf_perm == Fraction(9, 14)
        and traj_perm[2] < p_perm
        and a_inf_perm < p_perm
        and lhs_perm < rhs_perm
    )
    check(ok_perm, "permanent_degradation_alpha_gt_beta", failures)
    if ok_perm:
        passed += 1

    # Non-monotone dip then recovery (impossible under independent retries)
    p_dip = Fraction(3, 4)
    traj_dip = absorbing_trajectory(
        p_dip, Fraction(4, 5), Fraction(1, 5), Fraction(1, 5), Fraction(1, 2), 10
    )
    a_inf_dip, _ = absorbing_limit(
        p_dip, Fraction(4, 5), Fraction(1, 5), Fraction(1, 5), Fraction(1, 2)
    )
    ok_dip = (
        traj_dip[2] - traj_dip[1] == Fraction(-7, 200)
        and traj_dip[2] == Fraction(143, 200)
        and traj_dip[3] == Fraction(7411, 10000)
        and traj_dip[2] < p_dip
        and traj_dip[3] < p_dip
        and a_inf_dip == Fraction(62, 77)
        and a_inf_dip > p_dip
    )
    check(ok_dip, "nonmonotone_dip_then_recovery", failures)
    if ok_dip:
        passed += 1

    # Strict improvement despite zero-signal verifier (alpha = beta = 1/2)
    p_zs = Fraction(1, 3)
    traj_zs = absorbing_trajectory(
        p_zs, Fraction(1, 2), Fraction(1, 2), Fraction(1, 2), Fraction(3, 4), 10
    )
    a_inf_zs, _ = absorbing_limit(
        p_zs, Fraction(1, 2), Fraction(1, 2), Fraction(1, 2), Fraction(3, 4)
    )
    ok_zs = (
        traj_zs[2] - traj_zs[1] == Fraction(1, 8)
        and a_inf_zs == Fraction(10, 21)
        and traj_zs[2] > p_zs
        and a_inf_zs > p_zs
    )
    check(ok_zs, "zero_signal_improvement", failures)
    if ok_zs:
        passed += 1

    # Dominance threshold criterion, closed-form gap, and counterexample to A_inf>p_ver <=> A_2>A_1
    dom_ok = True
    # Explicit counterexample: (1/10, 1/10, 1/5, 0, 1) has A_2 - A_1 = 0 yet A_inf = 1/10 > 1/19 = p_ver
    p_ce, a_ce, b_ce, r01_ce, r11_ce = (
        Fraction(1, 10), Fraction(1, 10), Fraction(1, 5), Fraction(0), Fraction(1)
    )
    traj_ce = absorbing_trajectory(p_ce, a_ce, b_ce, r01_ce, r11_ce, 2)
    a_inf_ce, d_ce = absorbing_limit(p_ce, a_ce, b_ce, r01_ce, r11_ce)
    p_ver_ce = fdiv(p_ce * a_ce, p_ce * a_ce + (one - p_ce) * b_ce)
    if not (traj_ce[2] - traj_ce[1] == Fraction(0) and a_inf_ce == Fraction(1, 10) and p_ver_ce == Fraction(1, 19) and a_inf_ce > p_ver_ce):
        dom_ok = False
    # Exact gap formula and sign equivalence over a grid of 1,600 tuples
    mismatch_old = 0
    for p_g in (Fraction(1, 5), Fraction(2, 5), Fraction(1, 2), Fraction(3, 5), Fraction(4, 5)):
        for a_g in (Fraction(1, 5), Fraction(1, 2), Fraction(4, 5), Fraction(9, 10)):
            for b_g in (Fraction(1, 5), Fraction(1, 2), Fraction(4, 5), Fraction(9, 10)):
                q_g = p_g * a_g + (one - p_g) * b_g
                pv_g = fdiv(p_g * a_g, q_g)
                for r01_g in (Fraction(0), Fraction(1, 5), Fraction(1, 2), Fraction(3, 4), Fraction(1)):
                    for r11_g in (Fraction(0), Fraction(1, 5), Fraction(1, 2), Fraction(3, 4), Fraction(1)):
                        ai_g, del_g = absorbing_limit(p_g, a_g, b_g, r01_g, r11_g)
                        g_g = (one - p_g) * (one - b_g) * r01_g - p_g * (one - a_g) * (one - r11_g)
                        s_g = g_g - p_g * (one - p_g) * (a_g - b_g)
                        s_alt = (one - p_g) * (one - b_g) * (r01_g - p_g) + p_g * (one - a_g) * (r11_g - p_g)
                        if s_g != s_alt:
                            dom_ok = False
                        rhs_gap = fdiv(a_g * b_g * s_g, del_g * q_g)
                        if (ai_g - pv_g) != rhs_gap:
                            dom_ok = False
                        if (ai_g > pv_g) != (s_g > Fraction(0)):
                            dom_ok = False
                        if (ai_g > pv_g) != (g_g > Fraction(0)):
                            mismatch_old += 1
    if mismatch_old == 0:
        dom_ok = False
    check(dom_ok, "dominance_threshold_and_gap_grid", failures)
    if dom_ok:
        passed += 1

    # Expected number of verification steps E[T] = [p(d+b) + (1-p)(c+a)] / Delta
    et_ok = True
    for p_e, a_e, b_e, r01_e, r11_e in (
        (Fraction(1, 2), Fraction(4, 5), Fraction(1, 5), Fraction(1, 2), Fraction(1, 2)),
        (Fraction(1, 2), Fraction(4, 5), Fraction(1, 5), Fraction(3, 5), Fraction(9, 10)),
        (Fraction(3, 4), Fraction(3, 5), Fraction(2, 5), Fraction(1, 5), Fraction(1, 2)),
    ):
        a_m = one - (one - a_e) * r11_e
        b_m = (one - a_e) * (one - r11_e)
        c_m = (one - b_e) * r01_e
        d_m = one - (one - b_e) * (one - r01_e)
        _, del_e = absorbing_limit(p_e, a_e, b_e, r01_e, r11_e)
        et_val = fdiv(p_e * (d_m + b_m) + (one - p_e) * (c_m + a_m), del_e)
        # Verify (I-Q) * [t_C, t_W]^T = [1, 1]^T
        tc = fdiv(d_m + b_m, del_e)
        tw = fdiv(c_m + a_m, del_e)
        if not (a_m * tc - b_m * tw == one and -c_m * tc + d_m * tw == one and et_val == p_e * tc + (one - p_e) * tw):
            et_ok = False
    check(et_ok, "expected_absorption_steps", failures)
    if et_ok:
        passed += 1

    return passed



def verify_confidence_voting(failures, mutate_id):
    """Theorem 3: confidence-weighted voting thresholds for N=2 and N=3."""
    one = Fraction(1)
    passed = 0

    p = Fraction(1, 2)
    acc_maj2 = p * p + p * (one - p)
    acc_win = p * p + Fraction(2) * p * (one - p) * (one - Fraction(1, 4))
    acc_tie = p * p + Fraction(2) * p * (one - p) * (one - Fraction(1, 2))
    acc_lose = p * p + Fraction(2) * p * (one - p) * (one - Fraction(3, 4))

    expected_win = Fraction(5, 8)
    if mutate_id == 3:
        expected_win = Fraction(4, 8)

    ok_n2 = (
        acc_maj2 == Fraction(1, 2)
        and acc_win == expected_win
        and acc_tie == Fraction(1, 2)
        and acc_lose == Fraction(3, 8)
        and acc_win > acc_maj2
        and acc_lose < acc_maj2
    )
    check(ok_n2, "n2_tie_breaking_threshold", failures)
    if ok_n2:
        passed += 1

    c_pos_vuln = Fraction(2, 5)
    c_blind = Fraction(9, 10)
    c_pos_safe = Fraction(3, 5)
    ok_n3 = (
        c_blind > Fraction(2) * c_pos_vuln
        and Fraction(2) * c_pos_vuln == Fraction(4, 5)
        and c_blind < Fraction(2) * c_pos_safe
    )
    check(ok_n3, "n3_overconfident_minority_reversal", failures)
    if ok_n3:
        passed += 1

    return passed


def verify_boundary_checks(failures):
    """Five boundary consistency checks."""
    one = Fraction(1)
    passed = 0

    # B1: zero-signal independent verifier leaves accuracy unchanged
    p1, a1 = Fraction(3, 10), Fraction(2, 5)
    ok1 = fdiv(p1 * a1, p1 * a1 + (one - p1) * a1) == p1
    check(ok1, "boundary_zero_signal_independent", failures)
    if ok1:
        passed += 1

    # B2: total blind spot rho = 1 leaves accuracy unchanged for all k when alpha = 1
    p2 = Fraction(1, 2)
    ok2 = True
    for k2 in range(1, 6):
        if fdiv(p2, p2 + (one - p2) * (one + Fraction(0) * (Fraction(1, 5) ** k2))) != p2:
            ok2 = False
    check(ok2, "boundary_total_blind_spot", failures)
    if ok2:
        passed += 1

    # B3: perfect TPR alpha = 1 recovers monotone convergence to 4/5
    p3, rho3, avis3 = Fraction(1, 2), Fraction(1, 4), Fraction(1, 5)
    ok3 = True
    prev3 = p3
    for k in range(1, 15):
        pk3 = fdiv(p3, p3 + (one - p3) * (rho3 + (one - rho3) * (avis3 ** k)))
        if not (prev3 < pk3 < Fraction(4, 5)):
            ok3 = False
        prev3 = pk3
    check(ok3, "boundary_perfect_tpr_monotone", failures)
    if ok3:
        passed += 1

    # B4: perfect verifier (alpha = 1, beta = 0) gives A_inf = 1 for any r01 > 0
    a_inf_b4, _ = absorbing_limit(
        Fraction(1, 5), one, Fraction(0), Fraction(1, 10), Fraction(1, 2)
    )
    ok4 = a_inf_b4 == one
    check(ok4, "boundary_perfect_verifier", failures)
    if ok4:
        passed += 1

    # B5: equal confidence in N=3 preserves unweighted majority
    ok5 = Fraction(2) * Fraction(3, 5) > Fraction(3, 5)
    check(ok5, "boundary_equal_confidence_n3", failures)
    if ok5:
        passed += 1

    return passed




def verify_v102_extensions(failures, mutate_id):
    """Exact checks for v1.0.2 extensions: AND optimal budget, telescoping identity, stopping certificate."""
    one = Fraction(1)
    passed = 0

    # E1: Exact optimal verifier count for repeated AND verification (worked & tie)
    def r_val(k, alpha, v, rho):
        return fdiv(rho + (one - rho) * (v ** k), alpha ** k)

    ok_e1 = True
    for p_e, alpha, v, rho, exp_t, exp_m, exp_tie in (
        (Fraction(1, 2), Fraction(9, 10), Fraction(1, 5), Fraction(1, 4), Fraction(1, 21), 2, False),
        (Fraction(1, 2), Fraction(3, 4), Fraction(1, 2), Fraction(1, 3), Fraction(1, 2), 1, True),
    ):
        t_val = fdiv(rho * (one - alpha), (one - rho) * (alpha - v))
        if t_val != exp_t:
            ok_e1 = False
        for k in range(1, 8):
            lhs = (alpha ** (k + 1)) * (r_val(k + 1, alpha, v, rho) - r_val(k, alpha, v, rho))
            rhs = rho * (one - alpha) - (one - rho) * (alpha - v) * (v ** k)
            if lhs != rhs:
                ok_e1 = False
        m_found = 0
        for k in range(1, 8):
            if v ** k <= t_val:
                m_found = k
                break
        if m_found != exp_m:
            ok_e1 = False
        tie_flag = r_val(m_found, alpha, v, rho) == r_val(m_found + 1, alpha, v, rho)
        if tie_flag != exp_tie:
            ok_e1 = False
    check(ok_e1, "and_exact_budget_and_tie", failures)
    if ok_e1:
        passed += 1

    # E2: Time-varying telescoping identity A_seq(T) - A_retry(T)
    p = Fraction(1, 4)
    beta = Fraction(1, 4)
    r11 = Fraction(1, 4)
    r01 = Fraction(3, 4)

    def alpha_sched(t):
        cand = Fraction(3, 4) - Fraction(t - 1, 8)
        return cand if cand > Fraction(1, 4) else Fraction(1, 4)

    def retry_values(horizon):
        vals = {horizon: (one, Fraction(0))}
        for t in range(horizon - 1, 0, -1):
            vc, vw = vals[t + 1]
            m = p * vc + (one - p) * vw
            a = alpha_sched(t)
            vals[t] = (a + (one - a) * m, (one - beta) * m)
        return vals

    ok_e2 = True
    for horizon in (1, 4, 8, 12, 18):
        vals = retry_values(horizon)
        a_retry = p * vals[1][0] + (one - p) * vals[1][1]
        c_mass, w_mass, y_mass = p, one - p, Fraction(0)
        tele = Fraction(0)
        for t in range(1, horizon):
            a = alpha_sched(t)
            c_rej = (one - a) * c_mass
            w_rej = (one - beta) * w_mass
            tele = tele + (vals[t + 1][0] - vals[t + 1][1]) * (c_rej * (r11 - p) + w_rej * (r01 - p))
            y_mass = y_mass + a * c_mass
            c_mass = c_rej * r11 + w_rej * r01
            w_mass = c_rej * (one - r11) + w_rej * (one - r01)
        a_seq = y_mass + c_mass
        if a_seq - a_retry != tele:
            ok_e2 = False
    check(ok_e2, "time_varying_telescoping_identity", failures)
    if ok_e2:
        passed += 1

    # E3: Global finite stopping horizon certificate (T* = 4, UB_18 < A_4)
    c_mass, w_mass, y_mass = p, one - p, Fraction(0)
    accs = {}
    ubs = {}
    for t in range(1, 19):
        accs[t] = y_mass + c_mass
        ubs[t] = y_mass + c_mass + w_mass
        a = alpha_sched(t)
        c_rej = (one - a) * c_mass
        w_rej = (one - beta) * w_mass
        y_mass = y_mass + a * c_mass
        c_mass = c_rej * r11 + w_rej * r01
        w_mass = c_rej * (one - r11) + w_rej * (one - r01)
    expected_best = Fraction(5255, 8192)
    if mutate_id == 4:
        expected_best = Fraction(5256, 8192)
    ok_e3 = (
        accs[4] == expected_best
        and ubs[18] == Fraction(46193040046480795, 72057594037927936)
        and ubs[18] < accs[4]
    )
    for t in range(1, 19):
        if t != 4 and accs[t] >= accs[4]:
            ok_e3 = False
    check(ok_e3, "global_stopping_horizon_certificate", failures)
    if ok_e3:
        passed += 1

    return passed


def main():
    mutate_id = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--mutate":
        mutate_id = int(sys.argv[2])
    elif len(sys.argv) != 1:
        print("USAGE: python3 -I -B verify_absorbing_chain.py [--mutate 1|2|3|4]")
        sys.exit(2)

    failures = []
    c1 = verify_and_collapse(failures, mutate_id)
    c2 = verify_absorbing_chain(failures, mutate_id)
    c3 = verify_confidence_voting(failures, mutate_id)
    c4 = verify_boundary_checks(failures)
    c5 = verify_v102_extensions(failures, mutate_id)
    total = c1 + c2 + c3 + c4 + c5

    print("CHECK_AND_COLLAPSE", c1, "OF", 8)
    print("CHECK_ABSORBING_CHAIN", c2, "OF", 8)
    print("CHECK_CONFIDENCE_VOTING", c3, "OF", 2)
    print("CHECK_BOUNDARIES", c4, "OF", 5)
    print("CHECK_V102_EXTENSIONS", c5, "OF", 3)

    if failures:
        print("FAILURES", len(failures), failures)
        print(f"SUMMARY PASSED={total} FAILED={len(failures)} MUTATE={mutate_id}")
        sys.exit(1)

    print(f"SUMMARY PASSED={total} FAILED=0 MUTATE={mutate_id}")


if __name__ == "__main__":
    main()
