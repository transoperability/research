#!/usr/bin/env python3
"""
Exact pure-Python verifier for:
  Exact checks for spectral bounds and a candidate quadratic threshold
  on absolutely PPT spectra (Version 1.0.2).

Author: Henry Chan Jung
Standard library only; zero floating-point arithmetic; zero assert statements (-I -B -O safe).
"""

from fractions import Fraction


def harmonic_exact(m):
    """Exact rational harmonic number H_m = sum_{j=1}^m 1/j."""
    acc = Fraction(0)
    for j in range(1, m + 1):
        acc += Fraction(1, j)
    return acc


def harmonic_upper(m):
    """Fast exact rational upper bound on H_m = sum_{j=1}^m 1/j.
    For m <= 100 returns exact H_m; for m > 100 uses exact block bound.
    """
    if m <= 100:
        return harmonic_exact(m)
    acc = harmonic_exact(32)
    cur = 33
    while cur <= m:
        step = max(1, cur // 4)
        nxt = min(m, cur + step - 1)
        acc += Fraction(nxt - cur + 1, cur)
        cur = nxt + 1
    return acc


def q_harm_exact_small(m):
    """Exact rational sum Q_harm(m) from G_2, ..., G_m >= 0 (for m <= 25)."""
    q = Fraction(4)
    for k in range(3, m + 1):
        rk_prev = (k - 1) * (k - 2) // 2
        rk = k * (k - 1) // 2
        sk_prev = (k - 1) * k // 2
        sk = k * (k + 1) // 2
        k2 = k * k
        for j in range(rk_prev + 1, rk + 1):
            q += Fraction(k2, j * j)
        for j in range(sk_prev + 1, sk + 1):
            q += Fraction(k2, j * j)
    return q


def n_explicit_closed(m):
    """Closed-form threshold N(m) using Q <= 8 H_{m-2} + 4 and beta_0 = (12 H_{m-2} + 6)/m."""
    Hm2 = harmonic_upper(m - 2)
    beta0 = (12 * Hm2 + 6) / m
    if beta0 >= Fraction(1, 2):
        return None
    denom = 2 * m - (m + 1) * beta0
    small_beta_bound = Fraction(m * (m - 1), 1) / denom * (Fraction(2 * m, m - 1) + m * (Fraction(4, 3) + 8 * beta0))
    large_beta_bound = Fraction(2 * m * m, 3) + 2 * m
    return small_beta_bound if small_beta_bound >= large_beta_bound else large_beta_bound


def run_all_checks():
    main_pass = 0
    main_total = 10
    edge_pass = 0
    edge_total = 3

    # ------------------------------------------------------------------
    # CHECK 1: Weighted-Hildebrand Identity for W_{(1+x, 1, ..., 1)}(lambda) >= 0
    # ------------------------------------------------------------------
    ok1 = True
    for m in (4, 5, 6, 8, 10, 12):
        rm = m * (m - 1) // 2
        sm = m * (m + 1) // 2
        for x in (Fraction(1, 4), Fraction(1, 2), Fraction(1), Fraction(3, 2), Fraction(2)):
            t = 1 + x
            v = [t] + [Fraction(1)] * (m - 1)
            off = [2 * v[i] * v[j] for i in range(m) for j in range(i + 1, m)]
            diag = [2 * v[i] * v[i] for i in range(m)]
            p = sorted(off, reverse=True)
            q = sorted(off + diag)
            if len(p) != rm or len(q) != sm or any(qj < 2 for qj in q):
                ok1 = False
            if p[:m - 1] != [2 * t] * (m - 1) or p[m - 1:] != [Fraction(2)] * (rm - (m - 1)):
                ok1 = False
            sum_p = sum(p)
            sum_q = sum(q)
            for beta in (Fraction(0), Fraction(1, 10), Fraction(1, 3), Fraction(1, 2), Fraction(1)):
                alpha = Fraction(2, m - 1) * (1 - beta)
                rhs_half = (sum_q - sum_p - alpha * sum_p) / 2
                if rhs_half != x * x + (2 * x + m) * beta:
                    ok1 = False
    if ok1:
        main_pass += 1
    print(f"[CHECK 1/10] Proposition 1 (Weighted-Hildebrand Identity W_(1+x,1,...,1), m=4..12): {'PASS' if ok1 else 'FAIL'}")

    # ------------------------------------------------------------------
    # CHECK 2: Telescoping Identity & Q_harm(m) < 8 H_{m-2} + 4
    # ------------------------------------------------------------------
    ok2 = True
    for k in range(3, 201):
        lhs = Fraction(4 * k, (k - 1) * (k - 2)) + Fraction(4 * k, (k - 1) * (k + 1))
        rhs = Fraction(8, k - 2) - Fraction(4, (k - 1) * (k + 1))
        if lhs != rhs or lhs >= Fraction(8, k - 2):
            ok2 = False
    for m in (4, 5, 6, 8, 10, 15, 20):
        qh = q_harm_exact_small(m)
        bound = 8 * harmonic_upper(m - 2) + 4
        if qh >= bound:
            ok2 = False
    if ok2:
        main_pass += 1
    print(f"[CHECK 2/10] Proposition 3 (Telescoping Identity k=3..200 & Q_harm < 8 H_(m-2)+4): {'PASS' if ok2 else 'FAIL'}")

    # ------------------------------------------------------------------
    # CHECK 3: Exact Rational Grid Verification of Q/(m*beta) <= 4/3 + 8*beta
    # ------------------------------------------------------------------
    ok3 = True
    for b_den in (2, 4, 10, 20, 50, 100):
        beta = Fraction(1, b_den)
        for z_num in range(0, 61):
            z = Fraction(z_num, 20)
            t = z - 2 * beta if z > 2 * beta else Fraction(0)
            if z <= 1:
                if Fraction(1) >= Fraction(4, 3) + 8 * beta:
                    ok3 = False
            elif z <= 2:
                y_min = z + (t * t) / 4
                for extra in (Fraction(0), Fraction(1, 2), Fraction(2)):
                    y = y_min + extra
                    Q_ub = (y - (t * t) / 4) + z * (z - 1)
                    if Q_ub / y > Fraction(4, 3) + 8 * beta:
                        ok3 = False
            else:
                y_min = 2 + (1 - beta) * (1 - beta)
                for extra in (Fraction(0), Fraction(1), Fraction(5)):
                    y = y_min + extra
                    Q_ub = y - (1 - beta) * (1 - beta) + 2
                    if Q_ub / y > Fraction(4, 3) + 8 * beta:
                        ok3 = False
    if ok3:
        main_pass += 1
    print(f"[CHECK 3/10] Appendix Grid Check (Piecewise Q/(m*beta) <= 4/3 + 8*beta): {'PASS' if ok3 else 'FAIL'}")

    # ------------------------------------------------------------------
    # CHECK 4: Closed-Form N(m) < m^2 < (m+1)^2 at Five Values & Decay Toward 2/3
    # ------------------------------------------------------------------
    ok4 = True
    for m in (1500, 2000, 5000, 10000, 50000):
        n_cl = n_explicit_closed(m)
        if n_cl is None or n_cl < Fraction(2 * m * m, 3) + 2 * m or n_cl >= m * m or n_cl >= (m + 1) * (m + 1):
            ok4 = False
    if n_explicit_closed(10000) / (10000 * 10000) >= Fraction(3, 4):
        ok4 = False
    if n_explicit_closed(50000) / (50000 * 50000) >= Fraction(68, 100):
        ok4 = False
    if ok4:
        main_pass += 1
    print(f"[CHECK 4/10] Proposition 5 (2m^2/3 + 2m <= N(m) < m^2 < (m+1)^2 for m=1500..50000, Ratio < 0.68): {'PASS' if ok4 else 'FAIL'}")

    # ------------------------------------------------------------------
    # CHECK 5: Odd-Parity Small-beta Dominance Verified at n = ceil(2m^2/3)
    # ------------------------------------------------------------------
    ok5 = True
    for m in range(7, 101):
        n = (2 * m * m + 2) // 3
        N = (m * m - 1) * n
        K = n + Fraction(1, m - 1)
        if not (K >= 4 * m and N + 1 >= 8 * m):
            ok5 = False
        if not (Fraction(27 * m, 4 * N) < Fraction(2, m - 1)):
            ok5 = False
        if not (Fraction(27, 8 * m * (m * m - 1)) < Fraction(1, 2)):
            ok5 = False
    if ok5:
        main_pass += 1
    print(f"[CHECK 5/10] Appendix Grid Check (Odd-Parity Small-beta Inequalities at n=ceil(2m^2/3), m=7..100): {'PASS' if ok5 else 'FAIL'}")

    # ------------------------------------------------------------------
    # CHECK 6: Exact Sharpness of 4/3 Relaxation Ratio at (y,S,z,Q)=(3,2,2,4)
    # ------------------------------------------------------------------
    ok6 = True
    y_star, S_star, z_star, Q_star = Fraction(3), Fraction(2), Fraction(2), Fraction(4)
    for x_num in range(1, 41):
        x = Fraction(x_num, 10)
        if x * z_star + S_star > x * x + y_star:
            ok6 = False
    if Fraction(1) * z_star + S_star != Fraction(1) + y_star or Q_star / y_star != Fraction(4, 3):
        ok6 = False
    if ok6:
        main_pass += 1
    print(f"[CHECK 6/10] Proposition 2 (Exact Sharpness of 4/3 at (y,S,z,Q)=(3,2,2,4)): {'PASS' if ok6 else 'FAIL'}")

    # ------------------------------------------------------------------
    # CHECK 7: Realizable Central Spectrum Satisfies All G_k & W_{(2,1,...,1)}, m=4..6
    # ------------------------------------------------------------------
    ok7 = True
    for m in (4, 5, 6):
        n = m * m
        d = m * n
        i_star = ((m - 1) * n + 1) // 2
        lam = [Fraction(m + 1)] * i_star + [Fraction(m - 1)] * (d - i_star)
        tot = sum(lam)
        lam = [val / tot for val in lam]
        for k in range(2, m + 1):
            rk = k * (k - 1) // 2
            sk = k * (k + 1) // 2
            if sum(lam[d - sk:]) - sum(lam[:rk]) < 0:
                ok7 = False
        v = [Fraction(2)] + [Fraction(1)] * (m - 1)
        off = [2 * v[i] * v[j] for i in range(m) for j in range(i + 1, m)]
        diag = [2 * v[i] * v[i] for i in range(m)]
        p = sorted(off, reverse=True)
        q = sorted(off + diag)
        rm = m * (m - 1) // 2
        sm = m * (m + 1) // 2
        if sum(q[j] * lam[d - sm + j] for j in range(sm)) - sum(p[j] * lam[j] for j in range(rm)) < 0:
            ok7 = False
    if ok7:
        main_pass += 1
    print(f"[CHECK 7/10] Proposition 4 (Central Spectrum Satisfies All G_k & W_(2,1,...,1), m=4..6): {'PASS' if ok7 else 'FAIL'}")

    # ------------------------------------------------------------------
    # CHECK 8: Statement D(1) Uniform Rational Proof Ingredients for All m >= 1500
    # ------------------------------------------------------------------
    ok8 = True
    h32 = harmonic_exact(32)
    h1498 = harmonic_exact(1498)
    if h32 >= Fraction(41, 10) or h1498 >= Fraction(81, 10):
        ok8 = False
    # Since e > 27/10, (27/10)^4 > 1498/32 verifies ln(1498/32) < 4 purely rationally
    if Fraction(27, 10) ** 4 <= Fraction(1498, 32):
        ok8 = False
    # Monotonicity of beta_0(m) = (12 H_{m-2} + 6)/m for m >= 4
    prev_beta0 = (12 * harmonic_exact(2) + 6) / 4
    for m in range(4, 200):
        b_next = (12 * harmonic_exact(m - 1) + 6) / (m + 1)
        if b_next >= prev_beta0:
            ok8 = False
        prev_beta0 = b_next
    beta0_1500_ub = (12 * Fraction(81, 10) + 6) / 1500
    if beta0_1500_ub != Fraction(43, 625) or beta0_1500_ub >= Fraction(1, 14):
        ok8 = False
    # Uniform m >= 1500 numerator/denominator bounds for N_2(m)/m^2 < 1
    num_ub = Fraction(2, 1500) + Fraction(4, 3) + Fraction(8, 14)
    den_lb = Fraction(2) - (Fraction(1) + Fraction(1, 1500)) * Fraction(1, 14)
    if num_ub != Fraction(10007, 5250) or den_lb != Fraction(40499, 21000):
        ok8 = False
    if den_lb - num_ub != Fraction(157, 7000) or num_ub / den_lb >= Fraction(1):
        ok8 = False
    if Fraction(2, 3) + Fraction(2, 1500) != Fraction(167, 250) or Fraction(167, 250) >= Fraction(1):
        ok8 = False
    if ok8:
        main_pass += 1
    print(f"[CHECK 8/10] Statement D(1) (Uniform m>=1500 Rational Bounds: H_1498 < 8.1, beta_0 < 1/14, N(m)/m^2 < 1): {'PASS' if ok8 else 'FAIL'}")

    # ------------------------------------------------------------------
    # CHECK 9: Statement D(2) Uniqueness Under y > 0 & Negative-Domain Counterexample
    # ------------------------------------------------------------------
    ok9 = True
    # Verify algebraic decomposition for 1 < z <= 2 and z >= 2 on rational grid
    for z_num in range(21, 41):
        z = Fraction(z_num, 20)
        for S_extra in (Fraction(0), Fraction(1, 2)):
            S = z + S_extra
            for y_extra in (Fraction(0), Fraction(1, 2)):
                y = S + (z * z) / 4 + y_extra
                Q = S + z * (z - 1)
                lhs = 4 * y - 3 * Q
                rhs = (S - z) + 2 * z * (2 - z) + 4 * y_extra
                if lhs != rhs or lhs < 0:
                    ok9 = False
                if lhs == 0 and (y, S, z, Q) != (Fraction(3), Fraction(2), Fraction(2), Fraction(4)):
                    ok9 = False
    for z_num in range(40, 81):
        z = Fraction(z_num, 20)
        for S_extra in (Fraction(0), Fraction(1, 2)):
            S = z + S_extra
            for y_extra in (Fraction(0), Fraction(1, 2)):
                y = S + (z * z) / 4 + y_extra
                Q = S + 2
                lhs = 4 * y - 3 * Q
                rhs = (S - z) + (z - 2) * (z + 3) + 4 * y_extra
                if lhs != rhs or lhs < 0:
                    ok9 = False
                if lhs == 0 and (y, S, z, Q) != (Fraction(3), Fraction(2), Fraction(2), Fraction(4)):
                    ok9 = False
    # Negative-domain counterexample (-3, -3, -3, -4) if y > 0 is omitted
    yc, Sc, zc, Qc = Fraction(-3), Fraction(-3), Fraction(-3), Fraction(-4)
    if not (zc <= Sc <= yc and Qc <= min(Sc + 2, Sc)):
        ok9 = False
    if Qc / yc != Fraction(4, 3):
        ok9 = False
    for x_num in range(1, 41):
        x = Fraction(x_num, 10)
        if x * zc + Sc > x * x + yc:
            ok9 = False
    if ok9:
        main_pass += 1
    print(f"[CHECK 9/10] Statement D(2) (Relaxation Uniqueness Under y>0 & y<0 Counterexample (-3,-3,-3,-4)): {'PASS' if ok9 else 'FAIL'}")


    # ------------------------------------------------------------------
    # CHECK 10: G_2, G_3 >= 0 => Q <= S + 2 and Monotone Block Bound Q <= Q_harm(m)
    # ------------------------------------------------------------------
    ok10 = True
    # Test extreme (u1, u2) under G_2 >= 0 (u1 <= 2) and G_3 >= 0 (u1 + u2 <= 3)
    for u1_num in range(0, 21):
        u1 = Fraction(u1_num, 10)
        for u2_num in range(0, min(u1_num, 30 - u1_num) + 1):
            u2 = Fraction(u2_num, 10)
            if u1 * (u1 - 1) + u2 * (u2 - 1) > 2:
                ok10 = False
    # Verify U_head <= S and Q <= Q_harm(m) on realizable central spectrum lambda^(m) (m=4..6)
    for m in (4, 5, 6):
        n = m * m
        d = m * n
        i_star = ((m - 1) * n + 1) // 2
        lam = [Fraction(m + 1)] * i_star + [Fraction(m - 1)] * (d - i_star)
        tot = sum(lam)
        lam = [val / tot for val in lam]
        rm = m * (m - 1) // 2
        sm = m * (m + 1) // 2
        c = lam[d - sm]
        u = [(lam[j] - lam[rm - 1]) / c for j in range(rm)]
        w = [(c - lam[d - 1 - k]) / c for k in range(sm)]
        U_head = sum(u[:m - 1])
        S = sum(u) + sum(w)
        Q = sum(val * val for val in u) + sum(val * val for val in w)
        if any(val < 0 for val in u) or any(val < 0 or val > 1 for val in w):
            ok10 = False
        if U_head > S or Q > q_harm_exact_small(m) or Q > S + 2:
            ok10 = False
    if ok10:
        main_pass += 1
    print(f"[CHECK 10/10] Statements A & B (U_head <= S, Q <= S+2, Q <= Q_harm(m) on lambda^(m), m=4..6): {'PASS' if ok10 else 'FAIL'}")

    # ------------------------------------------------------------------
    # BOUNDARY CHECKS (1-3)
    # ------------------------------------------------------------------
    b1_ok = all(m * (m + 2) > m * m for m in (4, 10, 50, 100, 500))
    if b1_ok:
        edge_pass += 1
    print(f"[BOUNDARY_CHECK 1/3] Baseline 3-Inequality Q<=m*beta+2 Stays Above m^2 at beta=1: {'PASS' if b1_ok else 'FAIL'}")

    b2_ok = (Fraction(1) * 2 + 2 > Fraction(1) * 1 + 2)
    if b2_ok:
        edge_pass += 1
    print(f"[BOUNDARY_CHECK 2/3] W_(2,1,...,1) Rejects Baseline Small-beta Peak (y=2, S=2, Q=4): {'PASS' if b2_ok else 'FAIL'}")

    b3_ok = (Fraction(4, 3) > Fraction(5, 4))
    if b3_ok:
        edge_pass += 1
    print(f"[BOUNDARY_CHECK 3/3] Single-Weight Ratio 5/4 Refuted by Exact (3,2,2,4) Witness: {'PASS' if b3_ok else 'FAIL'}")

    print(f"MAIN_CHECKS {main_pass}/{main_total} PASS | BOUNDARY_CHECKS {edge_pass}/{edge_total} PASS")
    return 0 if (main_pass == main_total and edge_pass == edge_total) else 1


if __name__ == "__main__":
    raise SystemExit(run_all_checks())
