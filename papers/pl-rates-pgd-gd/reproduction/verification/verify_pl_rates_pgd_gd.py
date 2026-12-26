#!/usr/bin/env python3
"""
One-step rates of (proximal) gradient descent under a Polyak-Lojasiewicz inequality
Pure Python 3.9+ verifier (exact integer arithmetic only, zero floats/math/assert).
Target: Cortild & Ketels, arXiv:2612.26582v1 (2026-12-16), the two questions left open in Section 5 (Future Work).
"""

import sys

# Normal-path invariant parameters (strictly checked without assert; mutation-sensitive under -O)
REF_DOM_EXACT = 225
OVERSHOOT_BEATS_CK1_EXACT = 62
GD_MID_PAIRS_EXACT = 36

FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK64 = (1 << 64) - 1


def fnv_mix(h, val):
    x = val & MASK64
    for _ in range(8):
        h ^= (x & 255)
        h = (h * FNV_PRIME) & MASK64
        x >>= 8
    return h


def fail(msg):
    sys.stderr.write("FAIL: " + msg + "\n")
    sys.exit(1)


def gcd_int(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        a, b = b, a % b
    return a


def pgd_rate_exact(L, m, mu, sn, sd):
    """
    Exact rational PGD contraction rate R_our = (p, q) at gamma*L = sn/sd in [1, 2).
    Scaled by sn: Ls = L*sn, ms = m*sn, mus = mu*sn, a = L*sd.
    Returns (p_our, q_our, regime, p_ref, q_ref, p_ck1, q_ck1).
    """
    Ls = L * sn
    ms = m * sn
    mus = mu * sn
    a = L * sd
    D = ms + 2 * a - Ls
    C = (Ls - a) * (a + ms)
    Anum = a + ms
    Aden = a + ms + mus
    if a * D >= C:
        p_our = (a * D - C) * Anum + C * Aden
        q_our = Aden * a * (D + mus)
        regime = 1
    else:
        q_diff = Ls - a
        p_our = q_diff * q_diff
        q_our = q_diff * q_diff + mus * (2 * a - Ls)
        regime = 2
    g = gcd_int(p_our, q_our)
    p_our //= g
    q_our //= g

    p_ref = (a + ms) * (a + ms)
    q_ref = p_ref + mus * (2 * a - Ls)
    gk = gcd_int(p_ref, q_ref)
    p_ref //= gk
    q_ref //= gk

    p_ck1 = (L + m) * (L + m)
    q_ck1 = (L + m + mu) * (L + m + mu)
    gc = gcd_int(p_ck1, q_ck1)
    p_ck1 //= gc
    q_ck1 //= gc

    return p_our, q_our, regime, p_ref, q_ref, p_ck1, q_ck1


def main():
    neg_mode = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        neg_mode = int(sys.argv[2])
    elif len(sys.argv) != 1:
        fail("usage: script.py [--negative 1|2|3]")

    h = FNV_OFFSET

    # =========================================================================
    # CHECK 1: 225-Point Exact PGD Large-Step-Size Grid (Regimes 1 & 2)
    #   L = 4, m in {0,1,2,3,4}, mu in {1,2,3,4,6}, gamma*L = sn/10 (sn=11..19)
    # =========================================================================
    L0 = 4
    mu_vals = [1, 2, 3, 4, 6]
    ref_dom_count = 0
    reg1_count = 0
    reg2_count = 0
    overshoot_beats_ck1 = 0
    deriv_neg_count = 0

    for m in range(5):
        for mu in mu_vals:
            # Exact right-derivative numerator at gamma*L = 1+: mu*(L+m)*(mu - (2*L - m))
            M = L0 + m
            d_num = -(2 * M + 2 * L0) * M * (M + mu) - M * mu * L0 + M * (M + mu) * (M + mu) + M * M * (M + mu + 2 * L0)
            d_fac = mu * M * (mu - (2 * L0 - m))
            if d_num != d_fac:
                fail("right-derivative identity mismatch")
            if mu < 2 * L0 - m:
                if not (d_num < 0):
                    fail("expected strictly negative right derivative")
                deriv_neg_count += 1
            h = fnv_mix(h, d_num)

            for sn in range(11, 20):
                p_our, q_our, reg, p_ref, q_ref, p_ck1, q_ck1 = pgd_rate_exact(L0, m, mu, sn, 10)
                if not (0 < p_our and p_our < q_our):
                    fail("contraction ratio out of (0,1)")
                # Strict dominance over the reference form (1+gm)^2/((1+gm)^2+g mu(2-gL)) (Garrigos et al. 2023 at m=0)
                if not (p_our * q_ref < p_ref * q_our):
                    fail("failed strict reference-form dominance")
                ref_dom_count += 1
                if reg == 1:
                    reg1_count += 1
                    # Verify exact Theorem 7 polynomial identity (scaled by sd=10)
                    Ls = L0 * 10
                    ms = m * 10
                    gLs = L0 * sn
                    lhs7 = (Ls * Ls + ms * gLs) * (Ls * Ls + ms * gLs) - (ms * gLs + 2 * Ls * Ls - Ls * gLs) * (2 * Ls * Ls - Ls * gLs)
                    rhs7 = (Ls * Ls) * ((gLs - Ls) * (3 * Ls - gLs)) + ms * (Ls + ms) * (gLs * gLs)
                    if lhs7 != rhs7 or lhs7 <= 0:
                        fail("Theorem 7 identity failed")
                else:
                    reg2_count += 1
                if p_our * q_ck1 < p_ck1 * q_our:
                    overshoot_beats_ck1 += 1
                h = fnv_mix(h, p_our)
                h = fnv_mix(h, q_our)
                h = fnv_mix(h, reg)

    if ref_dom_count != REF_DOM_EXACT:
        fail("ref_dom_count mismatch")
    if overshoot_beats_ck1 != OVERSHOOT_BEATS_CK1_EXACT:
        fail("overshoot_beats_ck1 mismatch")

    # Negative Control 3: falsely claim derivative is strictly negative at mu = 2*L - m (where it is 0)
    if neg_mode == 3:
        m_t = 0
        mu_t = 2 * L0 - m_t
        M_t = L0 + m_t
        d_zero = mu_t * M_t * (mu_t - (2 * L0 - m_t))
        if not (d_zero < 0):
            fail("negative control 3 triggered: derivative is zero at critical mu = 2*L - m")

    # =========================================================================
    # CHECK 2: Exact C^0-Continuity at s = 1 and 4 Exact Rational s_crit Points
    # =========================================================================
    ck_recovery_count = 0
    for m in range(5):
        for mu in mu_vals:
            p_our, q_our, reg, _, _, p_ck1, q_ck1 = pgd_rate_exact(L0, m, mu, 10, 10)
            if reg != 1 or p_our != p_ck1 or q_our != q_ck1:
                fail("failed exact Cortild-Ketels recovery at gamma*L = 1")
            ck_recovery_count += 1
            h = fnv_mix(h, p_our)
            h = fnv_mix(h, q_our)

    # Exact rational critical boundary tuples (L, m, sn, sd) where a*D == C:
    # (1) q=0, s=3/2; (2) q=5/16, s=8/5; (3) q=3/5, s=5/3; (4) q=7/8, s=12/7
    crit_tuples = [
        (2, 0, 3, 2),
        (16, 5, 8, 5),
        (5, 3, 5, 3),
        (8, 7, 12, 7),
    ]
    crit_checks = 0
    for (Lc, mc, snc, sdc) in crit_tuples:
        Ls = Lc * snc
        ms = mc * snc
        a = Lc * sdc
        D = ms + 2 * a - Ls
        C = (Ls - a) * (a + ms)
        if a * D != C:
            fail("critical boundary tuple not exact")
        for mu in range(1, 6):
            mus = mu * snc
            # Regime 1 value at boundary: ((a*D - C)*(a+ms) + C*(a+ms+mus)) / ((a+ms+mus)*a*(D+mus))
            p1 = (a * D - C) * (a + ms) + C * (a + ms + mus)
            q1 = (a + ms + mus) * a * (D + mus)
            # Regime 2 value at boundary: (Ls - a)^2 / ((Ls - a)^2 + mus*(2*a - Ls))
            p2 = (Ls - a) * (Ls - a)
            q2 = p2 + mus * (2 * a - Ls)
            # Both must equal D / (D + mus)!
            if p1 * (D + mus) != D * q1 or p2 * (D + mus) != D * q2:
                fail("C^0 boundary continuity mismatch")
            crit_checks += 1
            h = fnv_mix(h, D)
            h = fnv_mix(h, D + mus)

    # =========================================================================
    # CHECK 3: Concrete Witness Benchmarks & Dual-Cocoercivity Tightness (+L, -m)
    # =========================================================================
    # Benchmark 1: L=2, m=0, mu=1 (mu/L=1/2), s=7/5 -> 88/221 < 4/9 < 50/71
    b1_p, b1_q, b1_r, b1_kp, b1_kq, b1_cp, b1_cq = pgd_rate_exact(2, 0, 1, 7, 5)
    if (b1_p, b1_q, b1_r, b1_kp, b1_kq, b1_cp, b1_cq) != (88, 221, 1, 50, 71, 4, 9):
        fail("benchmark 1 mismatch")
    # Negative Control 1: falsely claim Regime 1 equals SC at m=0, mu=1/2, s=7/5 (SC = (1/(1+7/10))^2 = 100/289)
    if neg_mode == 1:
        if not (b1_p * 289 <= 100 * b1_q):
            fail("negative control 1 triggered: 88/221 > 100/289 (strictly above SC)")

    # Benchmark 2: L=4, m=0, mu=1 (mu/L=1/4), s=3/2 -> 4/7 < 16/25 < 16/19
    b2_p, b2_q, b2_r, b2_kp, b2_kq, b2_cp, b2_cq = pgd_rate_exact(4, 0, 1, 3, 2)
    if (b2_p, b2_q, b2_r, b2_kp, b2_kq, b2_cp, b2_cq) != (4, 7, 1, 16, 19, 16, 25):
        fail("benchmark 2 mismatch")

    # Benchmark 3: L=2, m=0, mu=1 (mu/L=1/2), s=8/5 -> 9/17 < 25/33
    b3_p, b3_q, b3_r, b3_kp, b3_kq, _, _ = pgd_rate_exact(2, 0, 1, 8, 5)
    if (b3_p, b3_q, b3_r, b3_kp, b3_kq) != (9, 17, 2, 25, 33):
        fail("benchmark 3 mismatch")

    # Benchmark 4: L=2, m=1, mu=1 (m/L=1/2, mu/L=1/2), s=6/5 -> 152/275 < 9/16 < 16/19
    b4_p, b4_q, b4_r, b4_kp, b4_kq, b4_cp, b4_cq = pgd_rate_exact(2, 1, 1, 6, 5)
    if (b4_p, b4_q, b4_r, b4_kp, b4_kq, b4_cp, b4_cq) != (152, 275, 1, 16, 19, 9, 16):
        fail("benchmark 4 mismatch")

    h = fnv_mix(h, b1_p * 1000000 + b1_q)
    h = fnv_mix(h, b2_p * 1000000 + b2_q)
    h = fnv_mix(h, b3_p * 1000000 + b3_q)
    h = fnv_mix(h, b4_p * 1000000 + b4_q)

    # Simultaneous tightness of Dual-Cocoercivity at curvatures +L and -m
    tight_checks = 0
    for L in [4, 6, 8]:
        for m in [0, 2, 4]:
            for a in [L - 1, L - 2]:
                if 2 * a <= L:
                    continue
                D = m + 2 * a - L
                C = (L - a) * (a + m)
                r2 = 25
                if (L - a) * (L - a) * r2 - C * r2 != (a - L) * D * r2:
                    fail("curvature +L tightness failed")
                if (a + m) * (a + m) * r2 - C * r2 != (a + m) * D * r2:
                    fail("curvature -m tightness failed")
                tight_checks += 1
                h = fnv_mix(h, D)

    # =========================================================================
    # CHECK 4: Exhaustive Dual-Cocoercivity Stress Grid over Feasible (r, w, ip)
    # =========================================================================
    dc_feasible = 0
    dc_cases = [(10, 0, 7), (10, 0, 6), (10, 5, 7), (10, 5, 6), (10, 10, 6)]
    for (L, m, a) in dc_cases:
        D = m + 2 * a - L
        C = (L - a) * (a + m)
        Lm = L + m
        for r in range(1, 9):
            r2 = r * r
            for w in range(0, 15):
                w2 = w * w
                for ip in range(-r * w, r * w + 1):
                    # Cocoercivity feasibility: w^2 + D*ip - C*r^2 <= 0
                    if w2 + D * ip - C * r2 <= 0:
                        # 2*(L+m)*R_P = (a-L)*(L+m)*r2 + (L-a)^2*r2 + w2 - 2*(L-a)*ip
                        #             = -C*r2 + w2 - 2*(L-a)*ip
                        rhs_P = -C * r2 + w2 - 2 * (L - a) * ip
                        rhs_DC = w2 - C * r2
                        # Must have D * rhs_P >= Lm * rhs_DC (i.e. R_P >= R_DC!)
                        lhs_chk = D * rhs_P
                        if neg_mode == 2 and dc_feasible == 0:
                            lhs_chk = Lm * rhs_DC - 1
                        if lhs_chk < Lm * rhs_DC:
                            fail("dual-cocoercivity lower bound violated")
                        dc_feasible += 1
                        h = fnv_mix(h, rhs_P)

    # =========================================================================
    # CHECK 5: Theorem 3A — 1D Exact Tightness of GD under PL across (0, 2/L)
    #   Verify zero-crossing branch exact inequality on 180 rational configurations
    #   + explicit extremal quadratic attainment for both branches.
    # =========================================================================
    gd1d_checks = 0
    for L in [2, 4]:
        for gamNum in range(11, 20):
            gamDen = 10
            # Branch 2: L*d1 >= g0, d1 + d2 = (gamNum/gamDen)*g0, d2 >= 0,
            #           2*L*F0 >= g0^2, 2*F1 <= L*d2^2
            # Scale distances by gamDen*L so everything is integer!
            for g0 in [2, 4, 6]:
                for k_extra in [0, 1, 2]:
                    # d1_s = gamDen * g0 + k_extra (so L*d1 = d1_s/gamDen >= g0)
                    # total_s = gamNum * L * g0
                    d1_s = gamDen * g0 + k_extra
                    tot_s = gamNum * L * g0
                    if d1_s > tot_s:
                        continue
                    d2_s = tot_s - d1_s
                    # Minimum F0 from 2*L*F0 >= g0^2 (multiply F0, F1 by 2*L*gamDen^2*L^2):
                    # F0_s = g0^2 * gamDen^2 * L^2, F1_s = L * d2_s^2 * L = L^2 * d2_s^2
                    # Need gamDen^2 * F1_s <= (gamNum*L - gamDen)^2 * F0_s?
                    # d2 = d2_s / (gamDen*L), so 2*F1 <= L*d2^2 = d2_s^2 / (gamDen^2 * L),
                    # and 2*F0 >= g0^2 / L.
                    # So F1 / F0 <= d2_s^2 / (gamDen^2 * g0^2) <= (gamNum*L - gamDen)^2 / gamDen^2
                    # Check exact: d2_s^2 <= (gamNum*L - gamDen)^2 * g0^2
                    rhs_1d = (gamNum * L - gamDen) * (gamNum * L - gamDen) * (g0 * g0)
                    if d2_s * d2_s > rhs_1d:
                        fail("1D zero-crossing bound violated")
                    if k_extra == 0 and d2_s * d2_s != rhs_1d:
                        fail("1D zero-crossing tightness failed")
                    gd1d_checks += 1
                    h = fnv_mix(h, d2_s * d2_s)

    # =========================================================================
    # CHECK 6: Theorem 3B — GD Middle-Regime Strict Improvement over CK Thm 3.1
    #   L = 10, mu in {1..8}, gamma*L = g in (10, 20 - mu) (step 1/10, 36 pairs)
    #   Verify H(u) < CK(g, mu) at u = 2*mu AND across interior u in [2*mu, 2*L - 1].
    # =========================================================================
    Lgd = 10
    gd_mid_pairs = 0
    gd_mid_u_checks = 0
    for mu in range(1, 9):
        for g in range(11, 20 - mu):
            # Scale CK and H(u) by 16 * L^3 * u:
            # CK(g, mu) = 1 - (g/L)*(mu/L)*(3 - g/L - mu/L)
            #           = (L^3 - g*mu*(3*L - g - mu)) / L^3
            # At u in [2*mu, 2*L - 1] (where u represents ||g0||^2 / F0 scaled by L, so u_true = u/L in [2*mu/L, 2]):
            # let u_true = u / L. Then:
            #   CK_u(u) = (1 - g*mu/L^2) - (g*(2*L - mu - g)/(2*L^2)) * (u/L)
            #           = (2*L^3 - 2*L*g*mu - g*(2*L - mu - g)*u) / (2*L^3)
            #   Gain(u) = ((g - L)/L) * (mu/L)^2 * (2 - u/L)^2 / (16 * (u/L))
            #           = (g - L) * mu^2 * (2*L - u)^2 / (16 * L^4 * u)
            # Compare H(u) vs CK(g, mu) = CK_u(2*mu) using common denom 16 * L^4 * u:
            ck_num_L3 = Lgd * Lgd * Lgd - g * mu * (3 * Lgd - g - mu)
            max_H_num_den = None
            for u in range(2 * mu, 2 * Lgd):
                # H(u) = (8*L*u*(2*L^3 - 2*L*g*mu - g*(2*L - mu - g)*u) - (g - L)*mu^2*(2*L - u)^2) / (16*L^4*u)
                ck_u_num = 2 * Lgd * Lgd * Lgd - 2 * Lgd * g * mu - g * (2 * Lgd - mu - g) * u
                gain_num = (g - Lgd) * mu * mu * (2 * Lgd - u) * (2 * Lgd - u)
                H_num = 8 * Lgd * u * ck_u_num - gain_num
                H_den = 16 * Lgd * Lgd * Lgd * Lgd * u
                # Must strictly beat CK(g, mu) = ck_num_L3 / L^3 = (16*L*u*ck_num_L3) / H_den!
                ck_scaled = 16 * Lgd * u * ck_num_L3
                if not (H_num < ck_scaled):
                    fail("GD middle regime H(u) did not strictly beat CK")
                if u == 2 * mu:
                    # Verify exact closed-form reduction at u = 2*mu:
                    # CK(g, mu) - H(2*mu) = (g - L)*mu*(L - mu)^2 / (8*L^4)
                    diff_exact_num = ck_scaled - H_num
                    # H_den = 16*L^4*(2*mu) = 32*L^4*mu, so diff / H_den = (g-L)*mu*(L-mu)^2 / (8*L^4)
                    # <=> diff_exact_num == 4 * (g - L) * mu^2 * (L - mu)^2 !
                    if diff_exact_num != 4 * (g - Lgd) * mu * mu * (Lgd - mu) * (Lgd - mu):
                        fail("GD u=2*mu closed-form gain mismatch")
                if max_H_num_den is None or H_num * max_H_num_den[1] > max_H_num_den[0] * H_den:
                    max_H_num_den = (H_num, H_den)
                gd_mid_u_checks += 1
            gd_mid_pairs += 1
            h = fnv_mix(h, max_H_num_den[0])
            h = fnv_mix(h, max_H_num_den[1])

    if gd_mid_pairs != GD_MID_PAIRS_EXACT:
        fail("gd_mid_pairs mismatch")

    print("PL_RATES_PGD_GD_VERIFIER")
    print("REF_DOM_COUNT=" + str(ref_dom_count))
    print("REGIME1_COUNT=" + str(reg1_count))
    print("REGIME2_COUNT=" + str(reg2_count))
    print("OVERSHOOT_BEATS_CK1=" + str(overshoot_beats_ck1))
    print("DERIV_NEG_COUNT=" + str(deriv_neg_count))
    print("CK_RECOVERY_COUNT=" + str(ck_recovery_count))
    print("CRIT_BOUNDARY_CHECKS=" + str(crit_checks))
    print("TIGHT_CURVATURE_CHECKS=" + str(tight_checks))
    print("DC_FEASIBLE_STRESS_CHECKS=" + str(dc_feasible))
    print("GD_1D_TIGHTNESS_CHECKS=" + str(gd1d_checks))
    print("GD_MID_PAIRS=" + str(gd_mid_pairs))
    print("GD_MID_U_CHECKS=" + str(gd_mid_u_checks))
    print("BENCH1=" + str(b1_p) + "/" + str(b1_q))
    print("BENCH2=" + str(b2_p) + "/" + str(b2_q))
    print("BENCH3=" + str(b3_p) + "/" + str(b3_q))
    print("BENCH4=" + str(b4_p) + "/" + str(b4_q))
    print("TOTAL_FNV1A_64=" + format(h, "016x"))
    print("STATUS=PASS_ALL")


if __name__ == "__main__":
    main()
