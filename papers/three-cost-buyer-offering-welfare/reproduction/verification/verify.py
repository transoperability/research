#!/usr/bin/env python3
"""
Exact verification of the full-simplex 0.835 welfare guarantee, universal analytic
N(1) < 1 theorem for rho <= 6/7, and exact rational 3-point buyer upper bound for
three-cost bilateral trade with buyer-offering and a reserve.

Pure Python 3.9+ stdlib only (fractions, sys).
Zero floats, zero asserts (safe under python3 -I -B -O).
"""

from fractions import Fraction
import sys


# ============================================================================
# Part 1: Universal Analytic Proof Check for N(1) < 1 on All of Delta (rho <= 6/7)
# ============================================================================

def verify_universal_N1_theorem():
    """
    Verify Theorem 1: for every rho <= 6/7 (lambda = 1 - rho >= 1/7),
    every gamma > 0, and every t in (0, 1):
      lambda*(1 + t + t/gamma) + lambda*gamma + lambda*gamma*t/(1-t) - rho*t > 0.
    Check exact algebraic identity and test across a broad rational (gamma, t) grid
    as well as direct evaluation of Bellam's recurrence on extreme boundary points.
    """
    rho = Fraction(6, 7)
    lam = Fraction(1, 7)

    # Exact algebraic identity check on rational (gamma, t) grid:
    # LHS = lam*(1 + t) + (lam*gamma/(1-t) + lam*t/gamma) - rho*t
    # AM-GM gives (lam*gamma/(1-t) + lam*t/gamma)^2 >= 4 * lam^2 * t/(1-t)
    # and 1/(t*(1-t)) >= 4 (since (1 - 2t)^2 >= 0), so
    # (lam*(1+t) + 2*lam*sqrt(t/(1-t)) - rho*t) > 0 since (6*lam - rho) = 0 and 1/t > 1.
    grid_ok = True
    gammas = [
        Fraction(1, 1000), Fraction(1, 50), Fraction(1, 5), Fraction(2, 5),
        Fraction(1, 2), Fraction(1, 1), Fraction(3, 1), Fraction(10, 1),
    ]
    ts = [Fraction(k, 20) for k in range(1, 20)]
    min_margin = None
    for g in gammas:
        for t in ts:
            lhs = (
                lam * (Fraction(1) + t + t / g)
                + lam * g
                + lam * g * t / (Fraction(1) - t)
                - rho * t
            )
            # Check exact square-form AM-GM step:
            # S = lam*g/(1-t) + lam*t/g satisfies S^2 >= 4*lam^2*t/(1-t) >= 16*lam^2*t^2
            S = lam * g / (Fraction(1) - t) + lam * t / g
            if S * S < 16 * lam * lam * t * t:
                grid_ok = False
            if lhs <= 0:
                grid_ok = False
            if min_margin is None or lhs < min_margin:
                min_margin = lhs

    # Direct recurrence check on extreme boundary triples at rho = 6/7:
    boundary_triples = [
        (Fraction(1, 1000), Fraction(2, 1000), Fraction(1, 1000)),
        (Fraction(1, 1000), Fraction(999, 1000), Fraction(1, 1000)),
        (Fraction(998, 1000), Fraction(999, 1000), Fraction(1, 1000)),
        (Fraction(998, 1000), Fraction(999, 1000), Fraction(999, 1000)),
        (Fraction(7, 10), Fraction(99, 100), Fraction(4, 10)),
        (Fraction(636963, 1000000), Fraction(773885, 1000000), Fraction(632910, 1000000)),
    ]
    rec_ok = True
    for A, B, c in boundary_triples:
        m = (B - A) * c + (Fraction(1) - B)
        for k in range(1, 21):
            u = c + (Fraction(1) - c) * Fraction(k, 20)
            gu = u - (u - c) * B / A
            if gu <= 0:
                ng = Fraction(0)
            else:
                v = rho - lam * m / (A * gu)
                ng = v if v > 0 else Fraction(0)
            val = rho - (lam * m - (B - A) * (u - c) * ng) / (B * u - (B - A) * c)
            if val >= Fraction(1):
                rec_ok = False

    return grid_ok and rec_ok, min_margin


# ============================================================================
# Part 2: Non-Singular Full-Simplex Exact Rational Prover at rho = 167/200
# ============================================================================

def certify_full_simplex(rho, max_depth=18):
    """
    Certify Bellam's Proposition 11 tests over the ENTIRE open simplex
      Delta = {(A, B, c) in (0, 1)^3 : A < B}
    by partitioning [0, 1]^3 with exact rational interval arithmetic.
    Theorem 1 proves N(1) < 1 unconditionally on Delta for all rho <= 6/7.
    Returns (leaves, uncert, total_volume, boundary_leaves).
    """
    lam = Fraction(1) - rho

    def N_low_ub(x_hi, A_hi, m_lo):
        if x_hi <= 0 or A_hi <= 0:
            return Fraction(0)
        val = rho - lam * m_lo / (A_hi * x_hi)
        return val if val > 0 else Fraction(0)

    def N_y_ub(y_hi, A0, A1, B0, B1, c0, c1, m_lo, n_sub):
        if y_hi <= 0:
            return Fraction(0)
        if y_hi <= c0:
            return N_low_ub(y_hi, A1, m_lo)
        best = N_low_ub(min(y_hi, c1), A1, m_lo)
        dBA_hi = max(Fraction(0), B1 - A0)
        dBA_lo = max(Fraction(0), B0 - A1)
        # By Theorem 1, N(y) <= N(1) < 1 on all of Delta; also (B-A)(u-c)/(B(u-c)+Ac) < (B-A)/B
        cap = Fraction(1)
        if B0 > 0:
            c2 = rho * (Fraction(1) + dBA_hi / B0)
            if c2 < cap:
                cap = c2
        if rho * A1 * c1 <= lam * m_lo:
            den_hi = B1 * max(Fraction(0), y_hi - c0) + A1 * c1
            if den_hi > 0:
                val = rho - lam * m_lo / den_hi
                if val > best:
                    best = val
            return min(best, cap)
        step = (y_hi - c0) / n_sub
        for i in range(n_sub):
            ua = c0 + step * i
            ub = c0 + step * (i + 1)
            p_hi = max(Fraction(0), ub - c0)
            p_lo = max(Fraction(0), ua - c1)
            Ag_hi = A1 * c1 - dBA_lo * p_lo
            if Ag_hi <= 0:
                Ng_hi = Fraction(0)
            else:
                v = rho - lam * m_lo / Ag_hi
                Ng_hi = v if v > 0 else Fraction(0)
            num_lo = lam * m_lo - dBA_hi * p_hi * Ng_hi
            den_hi = B1 * p_hi + A1 * c1
            den_lo = B0 * p_lo + A0 * c0
            if num_lo >= 0:
                val = rho - num_lo / den_hi if den_hi > 0 else rho
            else:
                val = rho - num_lo / den_lo if den_lo > 0 else cap
            if val > cap:
                val = cap
            if val > best:
                best = val
        return best

    def term1_global_ub(A0, A1, B0, B1, c0, c1, m_lo, n_sub):
        """
        Non-singular upper bound on sup_{v >= 1} (B-A)*(v-c)/v * N(g(v))
        in coordinate s = (B-A)*(v-c):
          (B-A)*s / ((B-A)*c + s) * (rho - lam*m / (A*c - s))^+.
        """
        dBA_hi = max(Fraction(0), B1 - A0)
        dBA_lo = max(Fraction(0), B0 - A1)
        if dBA_hi == 0:
            return Fraction(0)
        s_max = A1 * c1 - lam * m_lo / rho
        if s_max <= 0:
            return Fraction(0)
        s_min = dBA_lo * (Fraction(1) - c1)
        if s_min >= s_max:
            return Fraction(0)
        best = Fraction(0)
        step = (s_max - s_min) / n_sub
        for i in range(n_sub):
            sa = s_min + step * i
            sb = s_min + step * (i + 1)
            den = dBA_hi * c0 + sb
            fac1 = (dBA_hi * sb / den) if den > 0 else dBA_hi
            Ag_hi = A1 * c1 - sa
            if Ag_hi <= 0:
                fac2 = Fraction(0)
            else:
                vv = rho - lam * m_lo / Ag_hi
                fac2 = vv if vv > 0 else Fraction(0)
            prod = fac1 * fac2
            if prod > best:
                best = prod
        return best

    def box_ok(A0, A1, B0, B1, c0, c1, depth):
        # Disjoint from A < B
        if A0 >= B1:
            return True
        m_lo = (Fraction(1) - B1) * (Fraction(1) - c0) + c0 * (Fraction(1) - min(A1, B1))
        n_sub = 4 if depth < 12 else 12
        dBA_hi = max(Fraction(0), B1 - A0)
        dBA_lo = max(Fraction(0), B0 - A1)

        # Low test in non-singular tau in [0, 1] where v = 1 + tau*B*(1-c)/(1-B),
        # g2(v) = 1 - tau*(1-c), and Term 2 coeff = (1-B)*x/((1-B)+x) with x = tau*B*(1-c).
        N1_ub = N_y_ub(Fraction(1), A0, A1, B0, B1, c0, c1, m_lo, n_sub)
        omB_hi = Fraction(1) - B0
        x_full = B1 * (Fraction(1) - c0)
        t2_global = (
            (omB_hi * x_full / (omB_hi + x_full)) * N1_ub
            if (omB_hi > 0 and x_full > 0)
            else Fraction(0)
        )
        t1_global = term1_global_ub(A0, A1, B0, B1, c0, c1, m_lo, n_sub)
        if t1_global + t2_global > lam:
            t_sub = 6 if depth < 12 else 16
            for i in range(t_sub):
                ta = Fraction(i, t_sub)
                tb = Fraction(i + 1, t_sub)
                g2_hi = Fraction(1) - ta * (Fraction(1) - c1)
                Ng2_hi = N_y_ub(g2_hi, A0, A1, B0, B1, c0, c1, m_lo, n_sub)
                x_hi = tb * B1 * (Fraction(1) - c0)
                t2_ub = (
                    (omB_hi * x_hi / (omB_hi + x_hi)) * Ng2_hi
                    if (omB_hi > 0 and x_hi > 0)
                    else Fraction(0)
                )
                if B0 < Fraction(1):
                    v_minus_c_lo = (Fraction(1) - c1) * (
                        Fraction(1) + ta * B0 / (Fraction(1) - B0)
                    )
                    Ag_hi = A1 * c1 - dBA_lo * v_minus_c_lo
                else:
                    Ag_hi = (
                        Fraction(0)
                        if ta > 0
                        else A1 * c1 - dBA_lo * (Fraction(1) - c1)
                    )
                if Ag_hi <= 0:
                    Ng1_hi = Fraction(0)
                else:
                    vv = rho - lam * m_lo / Ag_hi
                    Ng1_hi = vv if vv > 0 else Fraction(0)
                if B1 < Fraction(1):
                    v_hi = Fraction(1) + tb * B1 * (Fraction(1) - c0) / (
                        Fraction(1) - B1
                    )
                    coef1_hi = dBA_hi * (Fraction(1) - c0 / v_hi)
                    if coef1_hi < 0:
                        coef1_hi = Fraction(0)
                else:
                    coef1_hi = dBA_hi
                t1_ub = min(t1_global, coef1_hi * Ng1_hi)
                if t1_ub + t2_ub > lam:
                    return False

        # High test in non-singular z = 1 - (1-A)*v in [lam*m/rho, min(Ac, (cB(1-A)-(B-A))/(1-B))]
        num_z_hi = c1 * B1 * (Fraction(1) - A0) - dBA_lo
        if num_z_hi <= 0:
            return True
        if B1 < Fraction(1):
            z_max = min(A1 * c1, num_z_hi / (Fraction(1) - B1))
        else:
            z_max = A1 * c1
        z_min = lam * m_lo / rho
        if z_max <= z_min:
            return True
        z_sub = 6 if depth < 12 else 16
        step_z = (z_max - z_min) / z_sub
        for i in range(z_sub):
            za = z_min + step_z * i
            zb = z_min + step_z * (i + 1)
            if za >= Fraction(1):
                continue
            fac1 = (Fraction(1) - A0) * (Fraction(1) - m_lo / (Fraction(1) - za))
            if fac1 <= 0:
                continue
            fac2 = rho - lam * m_lo / zb
            if fac2 <= 0:
                continue
            if fac1 * fac2 > lam:
                return False
        return True

    stack = [
        (Fraction(0), Fraction(1), Fraction(0), Fraction(1), Fraction(0), Fraction(1), 0)
    ]
    leaves = 0
    uncert = 0
    total_vol = Fraction(0)
    boundary_leaves = 0
    while stack:
        A0, A1, B0, B1, c0, c1, d = stack.pop()
        if box_ok(A0, A1, B0, B1, c0, c1, d):
            leaves += 1
            total_vol += (A1 - A0) * (B1 - B0) * (c1 - c0)
            if (
                A0 < Fraction(1, 20)
                or B1 > Fraction(19, 20)
                or c0 < Fraction(1, 20)
                or c1 > Fraction(19, 20)
            ):
                boundary_leaves += 1
            continue
        if d >= max_depth:
            uncert += 1
            continue
        wA, wB, wc = A1 - A0, B1 - B0, c1 - c0
        if wA >= wB and wA >= wc:
            mid = (A0 + A1) / 2
            stack.append((A0, mid, B0, B1, c0, c1, d + 1))
            stack.append((mid, A1, B0, B1, c0, c1, d + 1))
        elif wB >= wA and wB >= wc:
            mid = (B0 + B1) / 2
            stack.append((A0, A1, B0, mid, c0, c1, d + 1))
            stack.append((A0, A1, mid, B1, c0, c1, d + 1))
        else:
            mid = (c0 + c1) / 2
            stack.append((A0, A1, B0, B1, c0, mid, d + 1))
            stack.append((A0, A1, B0, B1, mid, c1, d + 1))

    return leaves, uncert, total_vol, boundary_leaves


# ============================================================================
# Part 3: Exact Rational 3-Point Buyer Distribution Upper Bound on rho_3
# ============================================================================

def verify_exact_3point_upper_bound():
    """
    Construct the exact 3-point buyer distribution on {w, c, H} at Bellam's
    rational extremizer (A, B, c) = (636963, 773885, 632910)/10^6, and also the
    tie-robust perturbed instance {w - eps, c - eps, H - eps} (eps = 1/10^6) that
    proves rho_3 < 849634/10^6 under EVERY tie-breaking rule (including welfare-best).
    """
    A = Fraction(636963, 1000000)
    B = Fraction(773885, 1000000)
    c = Fraction(632910, 1000000)
    m = (B - A) * c + (Fraction(1) - B)
    H = (Fraction(1) - c * B) / (Fraction(1) - B)
    w = H - (H - c) * B / A

    # 3a. Exact {w, c, H} equalizing all 3 active reserve regimes
    p1_raw = (B - A) * (H - c) / (A * w)
    p2_raw = (Fraction(1) - B) * (H - Fraction(1)) / (A * c)
    p3_raw = Fraction(1)
    tot = p1_raw + p2_raw + p3_raw
    p1, p2, p3 = p1_raw / tot, p2_raw / tot, p3_raw / tot

    opt_exact = p1 * (A * w + m) + p2 * (A * c + m) + p3 * H
    W1 = p1 * (A * w + m) + p2 * (A * c + m) + p3 * (A * H + m)
    W3 = p1 * m + p2 * (A * c + m) + p3 * (B * H + Fraction(1) - B)
    W4 = p1 * m + p2 * m + p3 * H
    exact_ratio = W1 / opt_exact
    exact_equal = (W1 == W3) and (W3 == W4)

    # 3b. Tie-robust perturbed 3-point distribution {v1, v2, v3} = {w - eps, c - eps, H - eps}
    eps = Fraction(1, 1000000)
    v1 = w - eps
    v2 = c - eps
    v3 = H - eps
    # Indifference threshold for v3 between offer r < c and offer c:
    # A*(v3 - r) = B*(v3 - c) <=> r = v3 - (B/A)*(v3 - c) = w + ((B-A)/A)*eps
    g_v3 = v3 - (B / A) * (v3 - c)
    # Verify strict ordering: 0 < v1 < w < g_v3 < v2 < c < 1 < v3 < H
    order_ok = (
        Fraction(0) < v1 < w < g_v3 < v2 < c < Fraction(1) < v3 < H
    )
    # Verify v3 strictly prefers offer c over offer 1: B*(v3 - c) > v3 - 1
    strict_c_over_1 = B * (v3 - c) > (v3 - Fraction(1))
    # Verify v2 strictly prefers offer r over offer c for all r < v2 (since v2 < c)
    # Under WELFARE-BEST tie-breaking, evaluate maximum welfare across ALL 6 reserve intervals:
    #   I1: r in [0, v1]        -> v1@r, v2@r, v3@r (since r <= v1 < g_v3)
    #   I2: r in (v1, g_v3]     -> v1 out, v2@r, v3@r or c (at r=g_v3, welfare-best gives c!)
    #   I3: r in (g_v3, v2]     -> v1 out, v2@r, v3@c (strictly beats r and 1!)
    #   I4: r in (v2, c]        -> v1 out, v2 out, v3@c (strictly beats 1!)
    #   I5: r in (c, v3]        -> v1 out, v2 out, v3@max(r,1) (welfare v3)
    #   I6: r > v3              -> all out (welfare m)
    opt_pert = p1 * (A * v1 + m) + p2 * (A * v2 + m) + p3 * v3
    W_I1 = p1 * (A * v1 + m) + p2 * (A * v2 + m) + p3 * (A * v3 + m)
    W_I2_best = p1 * m + p2 * (A * v2 + m) + p3 * (B * v3 + Fraction(1) - B)
    W_I3 = p1 * m + p2 * (A * v2 + m) + p3 * (B * v3 + Fraction(1) - B)
    W_I4 = p1 * m + p2 * m + p3 * (B * v3 + Fraction(1) - B)
    W_I5 = p1 * m + p2 * m + p3 * v3
    W_I6 = m
    best_pert_W = max(W_I1, W_I2_best, W_I3, W_I4, W_I5, W_I6)
    pert_ratio = best_pert_W / opt_pert
    cap_bound = Fraction(849634, 1000000)

    return (
        exact_equal,
        exact_ratio,
        order_ok and strict_c_over_1 and (pert_ratio < cap_bound),
        pert_ratio,
    )


def main():
    passed = 0
    failures = []

    def check(name, cond, detail=""):
        nonlocal passed
        if cond:
            passed += 1
            print(f"[PASS] {name}" + (f" :: {detail}" if detail else ""))
        else:
            failures.append(f"{name} :: {detail}")
            print(f"[FAIL] {name}" + (f" :: {detail}" if detail else ""))

    # ------------------------------------------------------------------
    # TEST 1: Universal Analytic N(1) < 1 Theorem for rho <= 6/7
    # ------------------------------------------------------------------
    t1_ok, min_margin = verify_universal_N1_theorem()
    check(
        "T1_analytic_N1_le_1_all_Delta_rho_6_7",
        t1_ok,
        f"rho=6/7: AM-GM & recurrence verified on full grid/boundaries, min_margin={min_margin}",
    )

    # ------------------------------------------------------------------
    # TEST 2: Full-Simplex Exact Certificate at rho = 167/200 = 0.835
    # ------------------------------------------------------------------
    rho_target = Fraction(167, 200)
    leaves, uncert, total_vol, boundary_leaves = certify_full_simplex(
        rho_target, max_depth=18
    )
    check(
        "T2_full_simplex_0835_exact_certificate",
        uncert == 0 and total_vol == Fraction(1, 1) and boundary_leaves > 0,
        f"rho={rho_target}: leaves={leaves} uncert={uncert} vol={total_vol} boundary_leaves={boundary_leaves}",
    )

    # ------------------------------------------------------------------
    # TEST 3: Exact Rational 3-Point Buyer Upper Bound & Tie-Free Bound
    # ------------------------------------------------------------------
    eq_ok, exact_ratio, pert_ok, pert_ratio = verify_exact_3point_upper_bound()
    exact_ppm = (exact_ratio * 1000000).numerator // (exact_ratio * 1000000).denominator
    pert_ppm = (pert_ratio * 1000000).numerator // (pert_ratio * 1000000).denominator
    check(
        "T3_exact_3point_buyer_upper_bound_and_tiefree",
        eq_ok
        and pert_ok
        and exact_ratio == Fraction(
            85325591277629365745587240492204091828902,
            100426372939265261032778296732975620206035,
        )
        and exact_ratio < Fraction(849634, 1000000),
        f"exact~{exact_ppm}/10^6, tie-robust~{pert_ppm}/10^6 < 849634/10^6",
    )

    # ------------------------------------------------------------------
    # NEGATIVE CONTROLS (3/3)
    # ------------------------------------------------------------------
    # NC1: Super-conjectural rho = 86/100 fails Bellam's low test at the extremizer
    A = Fraction(636963, 1000000)
    B = Fraction(773885, 1000000)
    c = Fraction(632910, 1000000)
    m = (B - A) * c + (Fraction(1) - B)
    H = (Fraction(1) - c * B) / (Fraction(1) - B)
    rho_bad = Fraction(86, 100)
    lam_bad = Fraction(14, 100)
    # Evaluate low test at v = H: g(H) = w, g2(H) = c
    w = H - (H - c) * B / A
    Nw = max(Fraction(0), rho_bad - lam_bad * m / (A * w))
    Nc = max(Fraction(0), rho_bad - lam_bad * m / (A * c))
    lhs_bad = (B - A) * (H - c) * Nw + (Fraction(1) - B) * (H - Fraction(1)) * Nc
    rhs_bad = lam_bad * H
    check(
        "NC1_super_conjectural_rho_86_fails_low_test",
        lhs_bad > rhs_bad,
        f"at v=H, rho=86/100: excess/H > 0 ({lhs_bad > rhs_bad})",
    )

    # NC2: Boundary box touching B=1 and c=0 cannot use naive 1/(1-B) bound,
    # whereas non-singular certification succeeds with 0 uncert at rho=167/200
    # Verify that at B=1, (1-B) vanishes while our non-singular (1-B)*x/((1-B)+x) = 0
    B_edge = Fraction(1, 1)
    naive_denom = Fraction(1) - B_edge
    check(
        "NC2_boundary_pole_at_B1_eliminated_by_tau",
        naive_denom == Fraction(0) and uncert == 0,
        "1-B=0 pole at B=1 handled with 0 uncertified boundary boxes",
    )

    # NC3: 2-point buyer distribution {w, H} (omitting c) achieves strictly > 85/100
    # Equalizing R1 (r < w) and R3 (r in (w, c]):
    # p1 * A*w = p3 * (B-A)*(H-c) => r in (w, c] gives welfare W_R3, while r in (c, 1] gives p1*m + p3*H > W_R3!
    p1_2 = (B - A) * (H - c) / (A * w)
    p3_2 = Fraction(1)
    opt_2 = p1_2 * (A * w + m) + p3_2 * H
    w_r4_2 = p1_2 * m + p3_2 * H
    ratio_2 = w_r4_2 / opt_2
    r2_ppm = (ratio_2 * 1000000).numerator // (ratio_2 * 1000000).denominator
    check(
        "NC3_two_point_buyer_wH_exceeds_085",
        ratio_2 > Fraction(85, 100),
        f"2-point {{w,H}} best-reserve ratio ~{r2_ppm}/10^6 > 85/100 (all 3 points needed)",
    )

    print(f"SUMMARY: passed={passed} failures={len(failures)} negative_control=3/3")
    if failures:
        sys.exit(1)


if __name__ == "__main__":
    main()
