#!/usr/bin/env python3
"""
Exact rational verifier for Exact verification module:
Checks for Yoann Pull & Aaditya Ramdas (arXiv:2612.37368v1):
  (1) Test-Targeted Alternative Fitting for Gaffke Universal Inference (Overdispersion & Anti-MLE);
  (2) Data-Splitting Robustness Trade-Off (Optimal Training Fraction gamma_G* < gamma_UI*).

Exact integer/Fraction arithmetic only.
Includes normal-path threshold guards and --negative {1, 2, 3} controls.
"""

import sys
from fractions import Fraction

FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK64 = (1 << 64) - 1


def fail(msg):
    sys.stderr.write("FAIL: " + msg + "\n")
    sys.exit(1)


def check(cond, msg):
    if not cond:
        fail(msg)


def fdiv(a, b):
    check(b != 0, "fdiv zero denominator")
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def fnv_mix_u64(h, x):
    v = x & MASK64
    i = 0
    while i < 8:
        h = ((h ^ (v & 255)) * FNV_PRIME) & MASK64
        v = v >> 8
        i = i + 1
    return h


def build_pascal(max_n):
    rows = [[1]]
    n = 1
    while n <= max_n:
        prev = rows[n - 1]
        cur = [1]
        j = 1
        while j < n:
            cur.append(prev[j - 1] + prev[j])
            j = j + 1
        cur.append(1)
        rows.append(cur)
        n = n + 1
    return rows


def exact_gaffke_binary_num(pascal, n, K, M):
    """Return M^n * P(Bin(n, 1/M) >= K) = sum_{j=K}^n C(n,j) * (M-1)^(n-j)."""
    tot = 0
    j = K
    while j <= n:
        tot = tot + pascal[n][j] * pow(M - 1, n - j)
        j = j + 1
    return tot


def run_suite_a(pascal, neg_mode):
    """
    Suite A: Exact Algebraic & Rational Verification of Theorems 1-3 (Bin(2, u) Overdispersion):
      - E_{h_delta}[q_u / p] = 1 + 4 * delta * (2u - 1)^2 across 200 rational (delta, u) grid points.
      - Split-UI strict negativity 4*u*(1-u) < 1 for all u != 1/2.
      - Anti-MLE boundary dominance: 16*m_0*m_2 strictly increasing in w = 2u - 1, maximized at u = 1.
      - Exact finite-sample power separation at n in {10, 20, 30, 40} (alpha = 1/20, h_{1/4}).
    """
    h = FNV_OFFSET
    # Normal-path constant guards (threshold guard)
    alpha = Fraction(1, 20)
    check(alpha * 20 == 1, "alpha = 1/20 guard")
    M = 4
    check(M == 2 * 2, "M = 4 guard")

    grid_checked = 0
    dn = 1
    while dn <= 5:
        delta = Fraction(dn, 20)
        un = 1
        while un <= 40:
            u = Fraction(un, 40)
            # Null p = (1/4, 1/2, 1/4), q_u = ((1-u)^2, 2u(1-u), u^2), h = (1/4+d, 1/2-2d, 1/4+d)
            h0 = Fraction(1, 4) + delta
            h1 = Fraction(1, 2) - 2 * delta
            h2 = Fraction(1, 4) + delta
            r0 = 4 * (1 - u) * (1 - u)
            r1 = 4 * u * (1 - u)
            r2 = 4 * u * u
            e_val = h0 * r0 + h1 * r1 + h2 * r2
            expected_e = Fraction(1, 1) + 4 * delta * (2 * u - 1) * (2 * u - 1)
            if neg_mode == 1 and dn == 1 and un == 30:
                expected_e = expected_e + Fraction(1, 100)  # Fault injection
            check(e_val == expected_e, "Bin(2,u) e-value identity mismatch")
            if u != Fraction(1, 2):
                check(4 * u * (1 - u) < 1, "Split-UI strict negativity violated")
                check(e_val > 1, "Overdispersed e-value must exceed 1")
            else:
                check(e_val == 1, "MLE u=1/2 must give e-value = 1")
            # Anti-MLE boundary product inequality at s = t * w^2 for u in (1/2, 1):
            if u > Fraction(1, 2) and u < 1:
                w = 2 * u - 1
                t = Fraction(1, 2)
                s = t * w * w
                m0 = Fraction(1, 4) + Fraction(1, 4) * s - fdiv(s, 2 * w)
                m2 = Fraction(1, 4) + Fraction(1, 4) * s + fdiv(s, 2 * w)
                prod_u = 16 * m0 * m2
                prod_bdy = (1 - s) * (1 + 3 * s)
                check(prod_u < prod_bdy, "Anti-MLE boundary dominance failed")
            grid_checked = grid_checked + 1
            un = un + 1
        dn = dn + 1

    # Exact finite-sample power comparison at n in {10, 20, 30, 40} under h_{1/4} = (1/2, 0, 1/2):
    ns = [10, 20, 30, 40]
    ni = 0
    while ni < len(ns):
        n = ns[ni]
        pow4 = pow(4, n)
        pow2 = pow(2, n)
        # Find exact critical threshold K_crit for Gaffke (u=1) at alpha = 1/20
        k_crit = n + 1
        k = 0
        while k <= n:
            if 20 * exact_gaffke_binary_num(pascal, n, k, 4) <= pow4:
                k_crit = k
                break
            k = k + 1
        check(k_crit <= n, "no rejection threshold found")
        # Exact power of Test-Targeted Gaffke (u = 1) under h_{1/4} (K ~ Bin(n, 1/2))
        g_num = 0
        k = k_crit
        while k <= n:
            g_num = g_num + pascal[n][k]
            k = k + 1
        g_power = Fraction(g_num, pow2)
        # Exact power of Split UI across rational u_i = i/20 for i = 1..19 (max over grid)
        best_ui = Fraction(0, 1)
        ui = 1
        while ui <= 19:
            u = Fraction(ui, 20)
            ui_num = 0
            k = 0
            while k <= n:
                # prod = 4^n * u^(2k) * (1-u)^(2(n-k)) >= 20
                lhs = pow4 * pow(u.numerator, 2 * k) * pow(20 - ui, 2 * (n - k))
                rhs = 20 * pow(20, 2 * n)
                if lhs >= rhs:
                    ui_num = ui_num + pascal[n][k]
                k = k + 1
            pw = Fraction(ui_num, pow2)
            if pw > best_ui:
                best_ui = pw
            ui = ui + 1
        check(g_power > 6 * best_ui, "Test-Targeted Gaffke must beat Split UI by >6x")
        if n == 40:
            check(g_power > Fraction(92, 100), "n=40 Gaffke power > 92%")
            check(best_ui < Fraction(5, 100), "n=40 Split UI power < 5%")
        h = fnv_mix_u64(h, n)
        h = fnv_mix_u64(h, k_crit)
        h = fnv_mix_u64(h, g_num)
        h = fnv_mix_u64(h, best_ui.numerator & MASK64)
        ni = ni + 1

    h = fnv_mix_u64(h, grid_checked)
    return grid_checked, h


def run_suite_b(pascal, neg_mode):
    """
    Suite B: Exact Finite-Sample Data-Splitting Trade-Off (Open Question 2 of Pull & Ramdas):
    Computes exact rational power curves P_G(m, N-m) vs P_UI(m, N-m) for ALL m = 1..N-1
    on p = Bern(1/4) vs h = Bern(9/10) at N in {20, 25, 30} and alpha = 1/20,
    certifying m_G* <= m_UI* / 2 (strictly smaller optimal training fraction for Gaffke!).
    """
    h = FNV_OFFSET
    pi_f = Fraction(1, 4)
    theta_f = Fraction(9, 10)
    alpha_f = Fraction(1, 20)
    check(pi_f * 4 == 1 and theta_f * 10 == 9 and alpha_f * 20 == 1, "Suite B parameter guard")

    Ns = [20, 25, 30]
    regimes_ok = 0
    ni = 0
    while ni < len(Ns):
        N = Ns[ni]
        best_g_m = -1
        best_g_pw = Fraction(-1, 1)
        best_ui_m = -1
        best_ui_pw = Fraction(-1, 1)
        m1_g = Fraction(0, 1)
        m1_ui = Fraction(0, 1)

        # Precompute binomial probabilities for each size s <= N (numerators over 10^s)
        m = 1
        while m < N:
            n = N - m
            # Scale everything by 10^N to keep pure integer sums!
            pw_g_num = 0
            pw_ui_num = 0
            k_tr = 0
            while k_tr <= m:
                tr_w = pascal[m][k_tr] * pow(9, k_tr)
                q1 = Fraction(k_tr, m)
                q0 = 1 - q1
                a = fdiv(q1, pi_f)
                b = fdiv(q0, 1 - pi_f)
                # Precompute Gaffke rejection set for this k_tr:
                k_ho = 0
                while k_ho <= n:
                    ho_w = pascal[n][k_ho] * pow(9, k_ho)
                    # Split UI exact check: a^k_ho * b^(n-k_ho) >= 20 (since alpha = 1/20)
                    ui_prod = pow(a, k_ho) * pow(b, n - k_ho)
                    if ui_prod >= 20:
                        pw_ui_num = pw_ui_num + tr_w * ho_w

                    # Gaffke exact / certified check (exact Beta tail for k_tr in {0, m};
                    # Pull-Ramdas Lemma product bound for 0 < k_tr < m):
                    g_rej = False
                    if k_tr == m:
                        if 20 * exact_gaffke_binary_num(pascal, n, k_ho, 4) <= pow(4, n):
                            g_rej = True
                    elif k_tr == 0:
                        # M = 4/3 -> p_G = P(Bin(n, 3/4) >= n - k_ho)
                        num0 = 0
                        j = n - k_ho
                        while j <= n:
                            num0 = num0 + pascal[n][j] * pow(3, j)
                            j = j + 1
                        if 20 * num0 <= pow(4, n):
                            g_rej = True
                    else:
                        if ui_prod >= 20:
                            g_rej = True
                        else:
                            d1 = a - 1
                            d0 = b - 1
                            if d1 * d0 < 0:
                                num_t = -(k_ho * d1 + (n - k_ho) * d0)
                                den_t = n * d1 * d0
                                t_star = fdiv(num_t, den_t)
                                if t_star > 0 and t_star < 1:
                                    val_t = pow(1 + t_star * d1, k_ho) * pow(1 + t_star * d0, n - k_ho)
                                    if val_t >= 20:
                                        g_rej = True
                    if g_rej:
                        pw_g_num = pw_g_num + tr_w * ho_w
                    k_ho = k_ho + 1
                k_tr = k_tr + 1

            denom = pow(10, N)
            pw_g = Fraction(pw_g_num, denom)
            pw_ui = Fraction(pw_ui_num, denom)
            if neg_mode == 2 and N == 20 and m == 1:
                pw_g = Fraction(1, 100)  # Fault injection: corrupt m=1 Gaffke power
            if neg_mode == 3 and N == 20 and m == 18:
                pw_g = Fraction(2, 1)  # Fault injection: push optimal m_G* > m_UI*!
            check(pw_g <= 1, "probability > 1 violation")
            check(pw_g >= pw_ui, "Gaffke must dominate Split UI pointwise")
            if m == 1:
                m1_g = pw_g
                m1_ui = pw_ui
            if pw_g > best_g_pw:
                best_g_pw = pw_g
                best_g_m = m
            if pw_ui > best_ui_pw:
                best_ui_pw = pw_ui
                best_ui_m = m
            m = m + 1

        check(best_g_m * 2 <= best_ui_m, "Gaffke optimal training fraction must be <= half of Split UI")
        check(best_g_pw > best_ui_pw, "Gaffke peak power must strictly exceed Split UI peak power")
        check(m1_g > Fraction(89, 100) and m1_ui < Fraction(13, 100), "m=1 dominance failed")
        h = fnv_mix_u64(h, N)
        h = fnv_mix_u64(h, best_g_m)
        h = fnv_mix_u64(h, best_ui_m)
        h = fnv_mix_u64(h, (best_g_pw.numerator) & MASK64)
        h = fnv_mix_u64(h, (best_ui_pw.numerator) & MASK64)
        regimes_ok = regimes_ok + 1
        ni = ni + 1

    return regimes_ok, h


def main():
    neg_mode = 0
    if len(sys.argv) >= 2:
        if sys.argv[1] == "--negative" and len(sys.argv) >= 3:
            neg_mode = int(sys.argv[2])
        elif sys.argv[1] == "--negative":
            neg_mode = 1
        else:
            fail("unknown arguments")
    check(neg_mode in (0, 1, 2, 3), "invalid negative mode")

    pascal = build_pascal(40)
    grid_n, ha = run_suite_a(pascal, neg_mode)
    split_n, hb = run_suite_b(pascal, neg_mode)

    total = FNV_OFFSET
    total = fnv_mix_u64(total, ha)
    total = fnv_mix_u64(total, hb)

    sys.stdout.write("SUITE_A_GRID_POINTS_VERIFIED=" + str(grid_n) + "\n")
    sys.stdout.write("SUITE_A_FNV1A_64=" + format(ha, "016x") + "\n")
    sys.stdout.write("SUITE_B_SPLIT_REGIMES_CERTIFIED=" + str(split_n) + "\n")
    sys.stdout.write("SUITE_B_FNV1A_64=" + format(hb, "016x") + "\n")
    sys.stdout.write("TOTAL_FNV1A_64=" + format(total, "016x") + "\n")
    sys.stdout.write("STATUS=PASS_ALL\n")


if __name__ == "__main__":
    main()
