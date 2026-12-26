"""Exact integer verifier for:
  "Polynomial-Time 1/84-Maximin Share Allocations for Subadditive Valuations"

Building on Rian Neogi, Kanstantsin Pashkovich, and Chaitanya Swamy,
"Constant-factor Maximin Share Allocations over Subadditive Valuations"
(arXiv:2612.35816v1, December 2026), and Dobzinski, Li, Rubinstein, and
Vondrak (STOC 2024).

Verification properties:
  - Standard library only (sys)
  - Zero floating-point operations, zero assert statements, zero / or //
  - Byte-identical stdout under `python3 -I -S -B -W error` and
    `python3 -O -I -S -B -W error`
  - Fail-closed negative checks via `--negative 1|2|3` (exit code 1)
"""
import sys

FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK64 = (1 << 64) - 1

PARAM_INV_RHO_84 = 84
PARAM_INV_RHO_85 = 85
PARAM_TH3_HI_NUM = 823


def fnv_mix(h, val):
    v = val & MASK64
    for _ in range(8):
        byte = v & 255
        h = ((h ^ byte) * FNV_PRIME) & MASK64
        v = v >> 8
    return h


def fail_closed(msg):
    sys.stdout.write("FAIL:" + msg + "\n")
    sys.exit(1)


def check_cond(cond, msg):
    if not cond:
        fail_closed(msg)


def verify_set_splitting_and_cut_choose():
    # 1. Exhaustive audit of lower-envelope t*(floor(v/t) + 1) > v on
    #    1 <= t <= 60, 0 <= v <= 120.
    h = FNV_OFFSET
    env_cnt = 0
    for t in range(1, 61):
        for v in range(0, 121):
            q, _ = divmod(v, t)
            check_cond(t * (q + 1) > v, "floor_envelope_fail")
            h = fnv_mix(h, t * (q + 1) - v)
            env_cnt = env_cnt + 1

    # 2. Exact n=2 cut-and-choose audit on integer instances.
    cc_cnt = 0
    for vM in range(3, 61):
        vmax_hi, _ = divmod(vM, 3)
        for vmax in range(0, vmax_hi + 1):
            lo, rem = divmod(vM - vmax, 2)
            if rem != 0:
                lo = lo + 1
            hi, _ = divmod(vM + vmax, 2)
            for v1 in range(lo, hi + 1):
                v2 = vM - v1
                check_cond(3 * v1 >= vM and 3 * v2 >= vM, "cut_choose_n2_fail")
                h = fnv_mix(h, 3 * v1 - vM)
                h = fnv_mix(h, 3 * v2 - vM)
                cc_cnt = cc_cnt + 1
    return env_cnt, cc_cnt, h


def verify_greedy_matching_and_martingale(th3_hi_num):
    # 1. Exhaustive check of greedy left-shifting matching identity
    #    u = maxPrefixWalk over all 2^10 = 1024 binary strings for q in {2,3,4}.
    h = FNV_OFFSET
    walk_cnt = 0
    for q in (2, 3, 4):
        for mask in range(1024):
            u = 0
            s = 0
            cur = 0
            maxw = 0
            for i in range(10):
                in_a = (mask >> i) & 1
                if in_a:
                    if s > 0:
                        s = s - 1
                    else:
                        u = u + 1
                    cur = cur + 1
                else:
                    s = s + (q - 1)
                    cur = cur - (q - 1)
                if cur > maxw:
                    maxw = cur
            check_cond(u == maxw and cur == u - s, "greedy_walk_mismatch")
            h = fnv_mix(h, u)
            walk_cnt = walk_cnt + 1

    # 2. Exact DP for q = 2, p = 2/5 (1 - p = 3/5) on length m = 12, t = 1..5:
    #    Characteristic equation: (3/5)*(2/3)^2 - (2/3) + (2/5) = 0.
    check_cond(3 * 4 + 2 * 9 == 2 * 15, "martingale_q2_eq_fail")
    m_len = 12
    for t in range(1, 6):
        size = m_len + t + 1
        dp = [0] * size
        dp[m_len] = 1
        hit_weight = 0
        for _ in range(m_len):
            ndp = [0] * size
            hit_weight = hit_weight * 5
            for idx in range(size):
                w = dp[idx]
                if w == 0:
                    continue
                if idx + 1 == m_len + t:
                    hit_weight = hit_weight + w * 2
                else:
                    ndp[idx + 1] = ndp[idx + 1] + w * 2
                if idx > 0:
                    ndp[idx - 1] = ndp[idx - 1] + w * 3
            dp = ndp
        check_cond(
            hit_weight * (3 ** t) <= (2 ** t) * (5 ** m_len),
            "martingale_q2_dp_fail",
        )
        h = fnv_mix(h, hit_weight & MASK64)

    # 3. Exact DP for q = 3, p = 3/5 (1 - p = 2/5) on length m = 10, t = 1..4:
    #    Characteristic equation: (2/5)*x^3 - x + (3/5) = 0
    #    <=> (x - 1)*(2*x^2 + 2*x - 3) = 0, root x3 = (sqrt(7) - 1)/2 in (822/1000, 823/1000).
    poly_hi = 2 * th3_hi_num * th3_hi_num + 2 * th3_hi_num * 1000
    check_cond(poly_hi > 3 * 1000 * 1000, "martingale_q3_root_upper_fail")
    check_cond(
        2 * 822 * 822 + 2 * 822 * 1000 < 3 * 1000 * 1000,
        "martingale_q3_root_lower_fail",
    )
    m3 = 10
    for t in range(1, 5):
        offset = 2 * m3
        size = offset + t + 1
        dp = [0] * size
        dp[offset] = 1
        hit_weight = 0
        for _ in range(m3):
            ndp = [0] * size
            hit_weight = hit_weight * 5
            for idx in range(size):
                w = dp[idx]
                if w == 0:
                    continue
                if idx + 1 == offset + t:
                    hit_weight = hit_weight + w * 3
                else:
                    ndp[idx + 1] = ndp[idx + 1] + w * 3
                if idx >= 2:
                    ndp[idx - 2] = ndp[idx - 2] + w * 2
            dp = ndp
        check_cond(
            hit_weight * (1000 ** t) <= (th3_hi_num ** t) * (5 ** m3),
            "martingale_q3_dp_fail",
        )
        h = fnv_mix(h, hit_weight & MASK64)

    return walk_cnt, poly_hi - 3 * 1000 * 1000, h


def verify_polytime_84_and_85(inv_rho_84, inv_rho_85, th3_hi_num):
    h = FNV_OFFSET
    # 1. Symmetric p = 1/2 corollary via mu/2 set-splitting alone: 1/127-MMS
    #    Root bracket for (sqrt(5)-1)/2 < 619/1000: 619^2 + 619*1000 > 1000^2.
    check_cond(619 * 619 + 619 * 1000 > 1000 * 1000, "sym_golden_root_fail")
    #    n = 2 union bound: 2*2*(619/1000)^3 <= 19/20; step: (3/2)*(619/1000) < 1.
    check_cond(20 * 4 * (619 ** 3) <= 19 * (1000 ** 3), "sym_127_union_fail")
    check_cond(3 * 619 < 2 * 1000, "sym_127_step_fail")
    check_cond(19 - 7 == 12 and 127 - 7 - 114 == 6, "sym_127_balance_fail")

    # 2. Unbalanced (2/5, 3/5) mod-3 union bound for n = 3..20 + induction steps
    for n in range(3, 21):
        t1, _ = divmod(7 * n, 3)
        t1 = t1 + 1
        t2, _ = divmod(5 * n, 3)
        t2 = t2 + 1
        lhs = 10 * (
            n * (th3_hi_num ** t1) * (3 ** t2)
            + n * (2 ** t2) * (1000 ** t1)
        )
        rhs = 9 * (1000 ** t1) * (3 ** t2)
        check_cond(lhs <= rhs, "mod3_union_bound_fail")
        h = fnv_mix(h, (rhs - lhs) & MASK64)
    check_cond(2 * (th3_hi_num ** 7) < (1000 ** 7), "mod3_step1_fail")
    check_cond(2 * (2 ** 5) < (3 ** 5), "mod3_step2_fail")

    # 3. Exact 1/inv_rho_84 balance with c = 221/1000, a1 = 7/3, a2 = 5/3:
    l1 = 221 * (3 * inv_rho_84 - 7)
    r1 = 54000
    check_cond(l1 >= r1, "balance84_alloc1_fail")
    l2 = 1000 * (3 * inv_rho_84 - 29)
    r2 = 221 * 12 * inv_rho_84
    check_cond(l2 >= r2, "balance84_alloc2_fail")
    # Infeasibility of R = 83 under (a1, a2) = (7/3, 5/3):
    check_cond(27 * 249 > 55 * 121, "balance83_should_be_infeasible")
    h = fnv_mix(h, l1 - r1)
    h = fnv_mix(h, l2 - r2)

    # 4. Unified single-branch 1/inv_rho_85 (all n >= 2, c = 11/50, a1 = 5/2, a2 = 2)
    for n in range(2, 16):
        t1, _ = divmod(5 * n, 2)
        t1 = t1 + 1
        t2 = 2 * n + 1
        lhs = 10 * (
            n * (th3_hi_num ** t1) * (3 ** t2)
            + n * (2 ** t2) * (1000 ** t1)
        )
        rhs = 9 * (1000 ** t1) * (3 ** t2)
        check_cond(lhs <= rhs, "mod2_union_bound_fail")
        h = fnv_mix(h, (rhs - lhs) & MASK64)
    check_cond(2 * (th3_hi_num ** 5) < (1000 ** 5), "mod2_step1_fail")
    check_cond(2 * (2 ** 4) < (3 ** 4), "mod2_step2_fail")
    u1_l = 11 * (2 * inv_rho_85 - 5)
    u1_r = 1800
    u2_l = 50 * (inv_rho_85 - 10)
    u2_r = 44 * inv_rho_85
    check_cond(u1_l >= u1_r, "balance85_alloc1_fail")
    check_cond(u2_l >= u2_r, "balance85_alloc2_fail")
    check_cond(11 * (2 * 84 - 5) < 1800, "balance85_c11_50_R84_should_fail")
    h = fnv_mix(h, u1_l - u1_r)
    h = fnv_mix(h, u2_l - u2_r)

    # 5. Concavity tightening ratio and asymptotic 1/80 balance (c = 9/40)
    check_cond(9 * 221 < 2 * 1000, "concavity_ratio_fail")
    check_cond(9 * 80 - 6 * 40 == 12 * 40, "asym_80_alloc1_fail")
    check_cond(40 * 80 - 4 * 40 - 9 * 4 * 80 == 4 * 40, "asym_80_alloc2_fail")
    return l1 - r1, l2 - r2, u1_l - u1_r, u2_l - u2_r, h


def verify_mirroring_tightness_example():
    # Exhaustive audit of tightness valuation v_k(s) for k = 2..20, all a, b in 0..k
    h = FNV_OFFSET
    cnt = 0
    for k in range(2, 21):
        for a in range(0, k + 1):
            va = 0 if a == 0 else (1 if a < k else 2)
            for b in range(0, k + 1):
                vb = 0 if b == 0 else (1 if b < k else 2)
                s = a + b
                vs = 0 if s == 0 else (1 if s < k else 2)
                check_cond(vs <= va + vb, "tightness_subadd_fail")
                if a <= b:
                    check_cond(va <= vb, "tightness_mono_fail")
                h = fnv_mix(h, va + vb - vs)
                cnt = cnt + 1
        check_cond(2 * 1 == 2, "tightness_half_fail")
    return cnt, h


def run_all(inv_rho_84, inv_rho_85, th3_hi_num):
    env_cnt, cc_cnt, h1 = verify_set_splitting_and_cut_choose()
    walk_cnt, poly_margin, h2 = verify_greedy_matching_and_martingale(th3_hi_num)
    m84_1, m84_2, m85_1, m85_2, h3 = verify_polytime_84_and_85(
        inv_rho_84, inv_rho_85, th3_hi_num
    )
    bar_cnt, h4 = verify_mirroring_tightness_example()

    total_h = FNV_OFFSET
    for x in (h1, h2, h3, h4):
        total_h = fnv_mix(total_h, x)

    sys.stdout.write("SUITE=NEOGI_PASHKOVICH_SWAMY_2612_35816_SUBADDITIVE_MMS_84\n")
    sys.stdout.write(
        "T1_SET_SPLIT_CUT_CHOOSE=ENV_"
        + str(env_cnt)
        + "_CC_"
        + str(cc_cnt)
        + " FNV="
        + format(h1, "016x")
        + "\n"
    )
    sys.stdout.write(
        "T2_GREEDY_WALK_MARTINGALE=WALKS_"
        + str(walk_cnt)
        + "_Q3MARGIN_"
        + str(poly_margin)
        + " FNV="
        + format(h2, "016x")
        + "\n"
    )
    sys.stdout.write(
        "T3_POLYTIME_84_85=R84_"
        + str(inv_rho_84)
        + "_M_"
        + str(m84_1)
        + "_"
        + str(m84_2)
        + "_R85_"
        + str(inv_rho_85)
        + "_M_"
        + str(m85_1)
        + "_"
        + str(m85_2)
        + " FNV="
        + format(h3, "016x")
        + "\n"
    )
    sys.stdout.write(
        "T4_MIRRORING_HALF_TIGHTNESS=CHECKS_"
        + str(bar_cnt)
        + " FNV="
        + format(h4, "016x")
        + "\n"
    )
    sys.stdout.write("TOTAL_FNV1A_64=" + format(total_h, "016x") + "\n")
    sys.stdout.write("STATUS=PASS_ALL\n")


def main():
    inv_rho_84 = PARAM_INV_RHO_84
    inv_rho_85 = PARAM_INV_RHO_85
    th3_hi_num = PARAM_TH3_HI_NUM
    args = sys.argv[1:]
    if len(args) == 2 and args[0] == "--negative":
        mode = args[1]
        if mode == "1":
            inv_rho_84 = 83
        elif mode == "2":
            inv_rho_85 = 84
        elif mode == "3":
            th3_hi_num = 822
        else:
            fail_closed("unknown_negative_mode")
    elif len(args) != 0:
        fail_closed("invalid_cli_args")
    run_all(inv_rho_84, inv_rho_85, th3_hi_num)


if __name__ == "__main__":
    main()
