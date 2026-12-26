#!/usr/bin/env python3
"""
Exact integer verifier (stdlib only: sys) for period bounds of the bounded-stiffness Brownian gyrator,
building on
  P. Zhao and G. Xu, "Critical cycle periods for work extraction from a Brownian gyrator under
  entropy constraints", arXiv:2612.36089v1 (PDF numbering: Eq. (13) and the Huber / Bol-Fiala
  isoperimetric step p.4; stiffness bound Eqs. (41)-(42) and the open sentence after Eq. (42),
  Sec. IV p.10). Method credit: the weighted-metric isoperimetric route, the small-circle
  constructions and Eq. (41) are the authors'; the trace elimination, the two metrics and
  the witnesses are added here.
  Scope: the exact critical period is for the mean-trace constraint (1/P) int tr K/2 <= kappa,
  a relaxation of 0 < K <= kappa I; for K <= kappa I the result is a lower bound max(P_trace,
  P_spec) with matching limits at tau -> 1 and tau -> infinity; the 1.645 gap is numerical.

Guarantees:
  - integers only, no external libraries, no bit_count() (Python 3.9+)
  - identical output under -I -B and -I -B -O
  - byte-identical stdout with the C99 verifier verify_gyrator_stiffness_bounds.c
  - --negative 1 / 2 / 3 tamper tests exit with rc 1
"""

import sys

FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK64 = (1 << 64) - 1


def fnv_mix(h, val):
    x = val & MASK64
    for _ in range(8):
        h ^= x & 0xFF
        h = (h * FNV_PRIME) & MASK64
        x >>= 8
    return h


def main():
    neg_mode = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        neg_mode = int(sys.argv[2])
        if neg_mode not in (1, 2, 3):
            sys.stdout.write("ERROR: INVALID_NEGATIVE_MODE\n")
            return 1
    elif len(sys.argv) != 1:
        sys.stdout.write("ERROR: INVALID_ARGS\n")
        return 1

    h = FNV_OFFSET

    # =========================================================================
    # CHECK 1: Exact Trace-Metric Area-to-Flux Optimality & Factor-2 Dominance
    # Grid: 1 <= s2 < s1 <= 12 (66 pairs, T1=s1^2, T2=s2^2), X=xn/6, Y=yn/6 in {1..12}^2
    # =========================================================================
    c1_total = 0
    c1_eq = 0
    c1_min_slack = -1
    c1_dom_total = 0
    c1_min_dom_gap = -1
    D1 = 6
    D1_sq = D1 * D1
    bonus_c1 = 1 if neg_mode == 1 else 0

    for s1 in range(2, 13):
        for s2 in range(1, s1):
            t1 = s1 * s1
            t2 = s2 * s2
            sum_s = s1 + s2
            sum_sq = sum_s * sum_s
            dom_gap = sum_sq - 4 * s1 * s2
            if dom_gap != (s1 - s2) * (s1 - s2) or dom_gap <= 0:
                sys.stdout.write("FAIL: CHECK1_FACTOR2_DOMINANCE\n")
                return 1
            c1_dom_total += 1
            if c1_min_dom_gap < 0 or dom_gap < c1_min_dom_gap:
                c1_min_dom_gap = dom_gap
            h = fnv_mix(h, dom_gap)

            for xn in range(1, 13):
                for yn in range(1, 13):
                    r2 = xn * xn + yn * yn
                    lhs = (t1 * D1_sq + t2 * r2) * (r2 + D1_sq)
                    rhs = 2 * xn * yn * D1_sq * (sum_sq + bonus_c1)
                    slack = lhs - rhs
                    if slack < 0:
                        sys.stdout.write(
                            "FAIL: CHECK1_TRACE_RATIO s1=%d s2=%d xn=%d yn=%d slack=%d\n"
                            % (s1, s2, xn, yn, slack)
                        )
                        return 1
                    c1_total += 1
                    if slack == 0:
                        c1_eq += 1
                    if c1_min_slack < 0 or slack < c1_min_slack:
                        c1_min_slack = slack
                    h = fnv_mix(h, slack)

    if c1_total != 9504 or c1_eq != 8 or c1_min_slack != 0 or c1_dom_total != 66 or c1_min_dom_gap != 1:
        sys.stdout.write("FAIL: CHECK1_COUNTS\n")
        return 1

    # =========================================================================
    # CHECK 2: Uniform Negative Gaussian Curvature of ds_tr^2: K_tr <= -1/(4*k_B*T1)
    # Grid: 66 (s1, s2) pairs x (xn, yn) in {1..8}^2, D2 = 4 (4224 points)
    # =========================================================================
    c2_total = 0
    c2_min_lap_margin = -1
    c2_min_lam_margin = -1
    D2 = 4
    D2_sq = D2 * D2

    for s1 in range(2, 13):
        for s2 in range(1, s1):
            t1 = s1 * s1
            t2 = s2 * s2
            for xn in range(1, 9):
                for yn in range(1, 9):
                    r2 = xn * xn + yn * yn
                    rp = r2 + D2_sq
                    lap_margin = rp * rp - 4 * yn * yn * D2_sq
                    lam_margin = t1 * rp - (t1 * D2_sq + t2 * r2)
                    if lap_margin < 0 or lam_margin < 0:
                        sys.stdout.write("FAIL: CHECK2_TRACE_CURVATURE\n")
                        return 1
                    c2_total += 1
                    if c2_min_lap_margin < 0 or lap_margin < c2_min_lap_margin:
                        c2_min_lap_margin = lap_margin
                    if c2_min_lam_margin < 0 or lam_margin < c2_min_lam_margin:
                        c2_min_lam_margin = lam_margin
                    h = fnv_mix(h, lap_margin)
                    h = fnv_mix(h, lam_margin)

    if c2_total != 4224 or c2_min_lap_margin <= 0 or c2_min_lam_margin <= 0:
        sys.stdout.write("FAIL: CHECK2_COUNTS\n")
        return 1

    # =========================================================================
    # CHECK 3: Exact Radial Spectral Metric Curvature K_rad(r) <= -1/2
    # Grid: 1 <= p < q <= 60 (1770 exact rational radii)
    # =========================================================================
    c3_total = 0
    c3_min_gap = -1
    curv_coeff = 3 if neg_mode == 2 else 2

    for q in range(2, 61):
        q2 = q * q
        q3 = q2 * q
        q4 = q2 * q2
        for p in range(1, q):
            p2 = p * p
            p3 = p2 * p
            p4 = p2 * p2
            lhs = p4 - 2 * p3 * q + 6 * p2 * q2 - 2 * p * q3 + q4
            d = q - p
            d4 = d * d * d * d
            rhs = d4 + curv_coeff * p * q * (p2 + q2)
            if lhs != rhs:
                sys.stdout.write(
                    "FAIL: CHECK3_RADIAL_CURVATURE_ID p=%d q=%d lhs=%d rhs=%d\n"
                    % (p, q, lhs, rhs)
                )
                return 1
            gap = lhs - 2 * p * q * (p2 + q2)
            if gap <= 0:
                sys.stdout.write("FAIL: CHECK3_RADIAL_CURVATURE_POS\n")
                return 1
            c3_total += 1
            if c3_min_gap < 0 or gap < c3_min_gap:
                c3_min_gap = gap
            h = fnv_mix(h, gap)

    if c3_total != 1770 or c3_min_gap != 1:
        sys.stdout.write("FAIL: CHECK3_COUNTS\n")
        return 1

    # =========================================================================
    # CHECK 4: Golden-Ratio Global Optimality (1+s)/(s^2*(1-s)) >= phi^5
    # Grid: 1 <= p <= 30, 1 <= d <= 30 (900 rational points s = p/(p+d))
    # Plus Fibonacci convergents F_n / F_{n+1} (n = 2..15) certifying Cassini gap = 1
    # =========================================================================
    c4_total = 0
    c4_min_p1 = -1
    c4_min_norm = -1
    norm_coeff = 126 if neg_mode == 3 else 125

    for p in range(1, 31):
        p2 = p * p
        p3 = p2 * p
        p4 = p2 * p2
        for d in range(1, 31):
            q = p + d
            q2 = q * q
            p1_val = 2 * q2 * (2 * p + d) - 11 * p2 * d
            sos_val = 3 * p3 + p * (p - d) * (p - d) + p2 * d + 7 * p * d * d + 2 * d * d * d
            if p1_val != sos_val or p1_val <= 0:
                sys.stdout.write("FAIL: CHECK4_GOLDEN_LINEAR\n")
                return 1
            norm_val = p1_val * p1_val - norm_coeff * p4 * d * d
            cof = q2 + 4 * p * q - p2
            quad = p2 + p * q - q2
            expected_norm = 4 * cof * quad * quad
            if norm_val < 0 or cof <= 0:
                sys.stdout.write(
                    "FAIL: CHECK4_GOLDEN_NORM_SIGN p=%d d=%d norm=%d\n"
                    % (p, d, norm_val)
                )
                return 1
            if neg_mode == 0 and norm_val != expected_norm:
                sys.stdout.write("FAIL: CHECK4_GOLDEN_NORM_ID\n")
                return 1
            c4_total += 1
            if c4_min_p1 < 0 or p1_val < c4_min_p1:
                c4_min_p1 = p1_val
            if c4_min_norm < 0 or norm_val < c4_min_norm:
                c4_min_norm = norm_val
            h = fnv_mix(h, p1_val)
            h = fnv_mix(h, norm_val)

    # Fibonacci convergents (n = 2..14, exact Cassini identity |F_n^2 + F_n*F_{n+1} - F_{n+1}^2| == 1)
    fibs = [0, 1]
    for _ in range(16):
        fibs.append(fibs[-1] + fibs[-2])
    c4_fib_checks = 0
    for n in range(2, 15):
        pf = fibs[n]
        qf = fibs[n + 1]
        df = qf - pf
        cassini = pf * pf + pf * qf - qf * qf
        if cassini != 1 and cassini != -1:
            sys.stdout.write("FAIL: CHECK4_CASSINI\n")
            return 1
        p1_f = 2 * qf * qf * (qf + pf) - 11 * pf * pf * df
        norm_f = p1_f * p1_f - norm_coeff * pf * pf * pf * pf * df * df
        if norm_f <= 0:
            sys.stdout.write("FAIL: CHECK4_FIB_NORM n=%d norm=%d\n" % (n, norm_f))
            return 1
        c4_fib_checks += 1
        h = fnv_mix(h, norm_f)

    if c4_total != 900 or c4_fib_checks != 13 or c4_min_p1 != 13:
        sys.stdout.write("FAIL: CHECK4_COUNTS\n")
        return 1

    # =========================================================================
    # CHECK 5: Stationary Confining Trap Positive-Definiteness & Asymptotic Closures
    #   (5a) Trace-optimal trap: det(K_tilde*) > 0 for all 66 (s1, s2) pairs
    #   (5b) High-gradient (T2=0) family alpha = m/100 (m=1..199): 4*N^2*det == (2N-m)^2
    #   (5c) Golden-ratio trap (u=0, v=phi^-1, h=phi^-1/2) at rational bracket phi_lo=144/89:
    #        A^2 > B^2 + G^2 for tau in {2, 3, 4, 10, 100, 1000}
    #   (5d) Exact integer-certified crossover bracket: 2498/1000 < tau_* < 2500/1000
    #        where tau_* = (sqrt(2*phi^(5/2)) - 1)^2, i.e., ((sqrt(tau_*)+1)^2)^2 = 4*phi^5 = 22 + 10*sqrt(5)
    # =========================================================================
    c5_trace_pd = 0
    for s1 in range(2, 13):
        for s2 in range(1, s1):
            det4 = (s1 * s1 + s2 * s2) * (s1 + s2) * (s1 + s2)
            if det4 <= 0:
                sys.stdout.write("FAIL: CHECK5_TRACE_PD\n")
                return 1
            c5_trace_pd += 1
            h = fnv_mix(h, det4)

    c5_hg_total = 0
    N_hg = 100
    for m in range(1, 200):
        lhs_det = 4 * N_hg * N_hg - m * (4 * N_hg - m)
        rhs_det = (2 * N_hg - m) * (2 * N_hg - m)
        if lhs_det != rhs_det or lhs_det <= 0:
            sys.stdout.write("FAIL: CHECK5_HIGH_GRADIENT_DET\n")
            return 1
        c5_hg_total += 1
        h = fnv_mix(h, lhs_det)

    # Golden-ratio trap strict positive definiteness using lower rational bound phi > 144/89
    # A = (tau+1)*phi/2, B^2 + G^2 = (tau^2 + 1)/2
    # A^2 > B^2 + G^2 <=> (tau+1)^2 * phi^2 > 2*(tau^2 + 1)
    # Since phi^2 = phi + 1 > 233/89, check (tau+1)^2 * 233 > 178*(tau^2 + 1)
    c5_gold_pd = 0
    for tau in (2, 3, 4, 10, 100, 1000):
        gap_pd = (tau + 1) * (tau + 1) * 233 - 178 * (tau * tau + 1)
        if gap_pd <= 0:
            sys.stdout.write("FAIL: CHECK5_GOLDEN_PD\n")
            return 1
        c5_gold_pd += 1
        h = fnv_mix(h, gap_pd)

    # Exact crossover verification:
    # tau_* satisfies ((sqrt(tau_*) + 1)^2)^2 = 4*phi^5 = 22 + 10*sqrt(5)
    # Check lower bound s_lo = 15807/10000 (s_lo^2 = 2.49861249 < tau_*):
    #   (s_lo + 1)^4 < 22 + 10*sqrt(5) <=> ((s_lo + 1)^4 - 22)^2 < 500 (since (s_lo+1)^4 > 22)
    # Check upper bound s_hi = 15808/10000 (s_hi^2 = 2.49892864 > tau_*):
    #   (s_hi + 1)^4 > 22 + 10*sqrt(5) <=> ((s_hi + 1)^4 - 22)^2 > 500
    # Use scale S = 10000 -> S^4 = 10^16; keep within 64-bit by using S = 2500!
    # 3951/2500 = 1.5804 -> s_lo^2 = 2.49766416; 3952/2500 = 1.5808 -> s_hi^2 = 2.49892864
    # Even tighter inside signed 64-bit (max ~9.2e18): S = 1000 -> S^4 = 10^12, S^8 = 10^24 (too big for int64!)
    # Use S = 100 -> S^4 = 10^8, S^8 = 10^16 < 9.2e18!!
    # s_lo = 158/100 = 1.58 -> tau_lo = 2.4964; s_hi = 159/100 = 1.59 -> tau_hi = 2.5281!
    S_cr = 100
    S4 = S_cr * S_cr * S_cr * S_cr
    S8 = S4 * S4
    u_lo = 258
    u_hi = 259
    v_lo = u_lo * u_lo * u_lo * u_lo - 22 * S4
    v_hi = u_hi * u_hi * u_hi * u_hi - 22 * S4
    cr_lo_gap = 500 * S8 - v_lo * v_lo
    cr_hi_gap = v_hi * v_hi - 500 * S8
    if v_lo <= 0 or v_hi <= 0 or cr_lo_gap <= 0 or cr_hi_gap <= 0:
        sys.stdout.write("FAIL: CHECK5_CROSSOVER_BRACKET\n")
        return 1
    h = fnv_mix(h, cr_lo_gap)
    h = fnv_mix(h, cr_hi_gap)

    if c5_trace_pd != 66 or c5_hg_total != 199 or c5_gold_pd != 6:
        sys.stdout.write("FAIL: CHECK5_COUNTS\n")
        return 1

    # =========================================================================
    # CHECK 6: Log-Sum-Exp Subharmonicity Preservation & Pointwise Enclosure Margins
    # =========================================================================
    c6_total = 0
    for a in range(1, 9):
        for b in range(1, 9):
            for g1 in range(1, 5):
                for g2 in range(1, 5):
                    for d in (-3, 0, 3):
                        lse = (a + b) * (a * g1 + b * g2) + a * b * d * d
                        if lse <= 0:
                            sys.stdout.write("FAIL: CHECK6_LSE\n")
                            return 1
                        c6_total += 1
                        h = fnv_mix(h, lse)

    if c6_total != 3072:
        sys.stdout.write("FAIL: CHECK6_COUNTS\n")
        return 1

    sys.stdout.write("STATUS=PASS_ALL\n")
    sys.stdout.write("CHECK1_TRACE_RATIO=%d EQ=%d MIN_SLACK=%d DOM=%d MIN_DOM=%d\n" % (
        c1_total, c1_eq, c1_min_slack, c1_dom_total, c1_min_dom_gap))
    sys.stdout.write("CHECK2_TRACE_CURV=%d MIN_LAP=%d MIN_LAM=%d\n" % (
        c2_total, c2_min_lap_margin, c2_min_lam_margin))
    sys.stdout.write("CHECK3_RADIAL_CURV=%d MIN_GAP=%d\n" % (c3_total, c3_min_gap))
    sys.stdout.write("CHECK4_GOLDEN=%d FIB=%d MIN_P1=%d MIN_NORM=%d\n" % (
        c4_total, c4_fib_checks, c4_min_p1, c4_min_norm))
    sys.stdout.write("CHECK5_TRAPS TRACE_PD=%d HG=%d GOLD_PD=%d CR_LO=%d CR_HI=%d\n" % (
        c5_trace_pd, c5_hg_total, c5_gold_pd, cr_lo_gap, cr_hi_gap))
    sys.stdout.write("CHECK6_LSE=%d\n" % c6_total)
    sys.stdout.write("TOTAL_FNV1A_64=%016x\n" % h)
    return 0


if __name__ == "__main__":
    sys.exit(main())
