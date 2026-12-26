#!/usr/bin/env python3
"""
Exact Pure-Integer Verifier for
Deppert, Jansen, Loose, Pirotton & Schiller (arXiv:2612.35888v1)
Section 5 Open Questions (1b, 2a, 2b).

Zero floats, zero assert, zero try, zero /, zero //, zero bit_count.
Exact integer arithmetic with FNV-1a 64-bit transcript matching ISO C99.
"""
import sys
import math


def idiv(a, b):
    q, _ = divmod(a, b)
    return q


def ceil_div(a, b):
    q, r = divmod(a, b)
    return q + (1 if r > 0 else 0)


def check(cond, msg):
    if not cond:
        sys.stderr.write("FAIL: " + msg + "\n")
        sys.exit(1)


def fnv1a_init():
    return 14695981039346656037


def fnv1a_u64(h, x):
    mask = 18446744073709551615
    prime = 1099511628211
    val = x & mask
    for _ in range(8):
        b = val & 255
        h = ((h ^ b) * prime) & mask
        val = val >> 8
    return h


def rta_demand(tasks, idx, t):
    ci, ti, ji = tasks[idx]
    total = ci
    for j in range(idx):
        cj, tj, jj = tasks[j]
        total = total + ceil_div(t + jj, tj) * cj
    return total


def is_task_schedulable_exact(tasks, idx):
    ci, ti, ji = tasks[idx]
    li = ti - ji
    if li < ci or ci <= 0:
        return False
    # Exact fixed-point iteration from Audsley et al. (Theorem 13)
    w = ci
    while w <= li:
        nw = rta_demand(tasks, idx, w)
        if nw == w:
            return True
        if nw > li:
            return False
        w = nw
    return False


def is_set_schedulable_exact(tasks):
    for i in range(len(tasks)):
        if not is_task_schedulable_exact(tasks, i):
            return False
    return True


def is_task_unschedulable_all_int(tasks, idx):
    ci, ti, ji = tasks[idx]
    li = ti - ji
    for t in range(1, li + 1):
        if rta_demand(tasks, idx, t) <= t:
            return False
    return True


def check_valid_rms_set(tasks):
    for i in range(len(tasks)):
        ci, ti, ji = tasks[i]
        if not (ci >= 1 and ti >= 1 and ji >= 0 and ji <= ti - ci):
            return False
        if i > 0 and tasks[i - 1][1] > ti:
            return False
    return True


def exact_hyperbolic_pass(tasks):
    """Exact Theorem 1 per-task hyperbolic test in pure integers."""
    for i in range(len(tasks)):
        ci, ti, ji = tasks[i]
        li = ti - ji
        c_base = ci
        num = 1
        den = 1
        for j in range(i):
            cj, tj, jj = tasks[j]
            lj = tj - jj
            if lj > li:
                c_base = c_base + cj
            else:
                num = num * (lj + cj)
                den = den * lj
                g = math.gcd(num, den)
                num = idiv(num, g)
                den = idiv(den, g)
        num = num * (li + c_base)
        den = den * li
        g = math.gcd(num, den)
        num = idiv(num, g)
        den = idiv(den, g)
        if num > 2 * den:
            return False
    return True


def linear_jitter_thm3_pass(tasks):
    """Theorem 3 (thm:linearJitter) in pure integers."""
    for i in range(len(tasks)):
        ci, ti, ji = tasks[i]
        # U_i + sum_{j<i} (2 - J_i/T_i + J_j/T_j) * U_j <= 1 - J_i/T_i
        # Multiply by T_i * prod T_j^2 via exact fraction accumulation
        num = ci
        den = ti
        for j in range(i):
            cj, tj, jj = tasks[j]
            # coeff = (2*ti*tj - ji*tj + jj*ti) / (ti*tj)
            c_num = (2 * ti * tj - ji * tj + jj * ti) * cj
            c_den = ti * tj * tj
            num = num * c_den + c_num * den
            den = den * c_den
            g = math.gcd(num, den)
            num = idiv(num, g)
            den = idiv(den, g)
        # Compare num / den <= (ti - ji) / ti
        if num * ti > (ti - ji) * den:
            return False
    return True


def jitter_elim_thm4_pass(tasks):
    """Theorem 4 (thm:jitter-elim-bound): U_tot <= (1-s)*n*(2^(1/n) - 1)."""
    n = len(tasks)
    # Find max sigma = s_num / s_den
    s_num = 0
    s_den = 1
    for ci, ti, ji in tasks:
        if ji * s_den > s_num * ti:
            s_num = ji
            s_den = ti
            g = math.gcd(s_num, s_den)
            s_num = idiv(s_num, g)
            s_den = idiv(s_den, g)
    # Total utilization u_num / u_den
    u_num = 0
    u_den = 1
    for ci, ti, ji in tasks:
        u_num = u_num * ti + ci * u_den
        u_den = u_den * ti
        g = math.gcd(u_num, u_den)
        u_num = idiv(u_num, g)
        u_den = idiv(u_den, g)
    # Condition: u_num / u_den <= (1 - s) * n * (2^(1/n) - 1)
    # <=> (u_num / (u_den * (1 - s) * n) + 1)^n <= 2
    one_m_s_num = s_den - s_num
    lhs_num = u_num * s_den + u_den * one_m_s_num * n
    lhs_den = u_den * one_m_s_num * n
    g = math.gcd(lhs_num, lhs_den)
    lhs_num = idiv(lhs_num, g)
    lhs_den = idiv(lhs_den, g)
    return (lhs_num ** n) <= 2 * (lhs_den ** n)


def total_util_frac(tasks):
    u_num = 0
    u_den = 1
    for ci, ti, ji in tasks:
        u_num = u_num * ti + ci * u_den
        u_den = u_den * ti
        g = math.gcd(u_num, u_den)
        u_num = idiv(u_num, g)
        u_den = idiv(u_den, g)
    return u_num, u_den


def int_nth_root_floor(val, n):
    lo = 0
    hi = 1
    while (hi ** n) <= val:
        hi = hi * 2
    while lo + 1 < hi:
        mid = idiv(lo + hi, 2)
        if (mid ** n) <= val:
            lo = mid
        else:
            hi = mid
    return lo


def run_suite(negative_mode):
    h = fnv1a_init()
    lines = []

    # =========================================================================
    # SUITE A: Theorem 1 Hyperbolic Strict Dominance over Thm 3 & Thm 4
    # =========================================================================
    suite_a_cases = [
        # (name, tasks=[(C, T, J), ...])
        ("A1_n2_het", [(10, 40, 8), (50, 100, 0)]),
        ("A2_n2_uni", [(2, 30, 6), (67, 100, 20)]),
        ("A3_n3_het", [(4, 20, 4), (7, 30, 3), (25, 100, 0)]),
        ("A4_n3_Hgt", [(10, 30, 0), (10, 31, 0), (1, 32, 10)]),
        ("A5_n4_het", [(2, 10, 2), (3, 20, 2), (5, 40, 2), (17, 100, 0)]),
        ("A6_n3_low", [(4, 20, 0), (6, 30, 0), (33, 100, 10)]),
    ]
    a_pass_cnt = 0
    a_dom_cnt = 0
    for name, tasks in suite_a_cases:
        check(check_valid_rms_set(tasks), "Suite A invalid RMS: " + name)
        hyp = exact_hyperbolic_pass(tasks)
        lin = linear_jitter_thm3_pass(tasks)
        jel = jitter_elim_thm4_pass(tasks)
        rta = is_set_schedulable_exact(tasks)
        check(hyp and rta, "Suite A hyperbolic/RTA failed: " + name)
        check((not lin) and (not jel), "Suite A did not dominate Thm3+Thm4: " + name)
        a_pass_cnt = a_pass_cnt + 1
        a_dom_cnt = a_dom_cnt + 1
        un, ud = total_util_frac(tasks)
        h = fnv1a_u64(h, un)
        h = fnv1a_u64(h, ud)
        lines.append(
            "SUITE_A " + name + " HYP=1 RTA=1 THM3=0 THM4=0 U=" + str(un) + "/" + str(ud)
        )
    if negative_mode:
        # NEG3: tampered claim that A1 passes Theorem 4 (it does not)
        check(jitter_elim_thm4_pass(suite_a_cases[0][1]), "NEG3_CAUGHT_THM4_DOMINANCE")

    # =========================================================================
    # SUITE B: Theorem 2B Exact Tightness for Non-Increasing Heterogeneous sigma
    # =========================================================================
    # B1: sigma = (1/2, 1/4, 0), a = (1/2, 3/4, 1), p* = 2, lambda = sqrt(3/4)
    # L1 = 1, L2 = lambda / a1 = 2*sqrt(3/4) = sqrt(3)
    # Scale by N = 2000 with D = 12 (divisible by 1, 3 -> L_k'/a_k integer)
    # Exact scaled sqrt(3) * 2000 = floor(sqrt(12000000)) = 3464 -> round down to mult of 12: 3456
    b1_L1 = 1992  # mult of 12
    b1_L2 = 3456  # mult of 12 (< 2 * 1992 = 3984)
    b1_T1 = b1_L1 * 2        # 3984, J1 = 1992, sigma1 = 1/2
    b1_T2 = idiv(b1_L2 * 4, 3)  # 4608, J2 = 1152, sigma2 = 1/4
    b1_C1 = b1_L2 - b1_L1    # 1464
    b1_C2 = 2 * b1_L1 - b1_L2 + 1  # 529
    b1_tasks = [(b1_C1, b1_T1, b1_T1 - b1_L1), (b1_C2, b1_T2, b1_T2 - b1_L2), (1, 1000000, 0)]
    check(check_valid_rms_set(b1_tasks), "B1 invalid RMS")
    check(is_task_unschedulable_all_int(b1_tasks, 1), "B1 task 2 must miss deadline")
    b1_un, b1_ud = total_util_frac(b1_tasks)
    # Check U_tot < sqrt(3) - 5/4 + 1/1000 <=> (U_tot + 5/4 - 1/1000)^2 < 3
    # (b1_un/b1_ud + 1249/1000)^2 < 3
    b1_lhs = b1_un * 1000 + b1_ud * 1249
    b1_rhs = b1_ud * 1000
    check(b1_lhs * b1_lhs < 3 * b1_rhs * b1_rhs, "B1 utilization gap > 1e-3")
    h = fnv1a_u64(h, b1_un)
    h = fnv1a_u64(h, b1_ud)
    lines.append("SUITE_B B1_1_2_1_4_0 UNSCHED=1 U=" + str(b1_un) + "/" + str(b1_ud))

    # B2: sigma = (1/3, 1/6, 0), a = (2/3, 5/6, 1), p* = 3, lambda = (10/9)^(1/3)
    # Scale by N = 3000, D = 10 (divisible by 2 and 5 -> T1=3L1/2, T2=6L2/5, T3=L3 integers)
    # lambda = (10/9)^(1/3), L1 = 1, L2 = (3/2)*lambda, L3 = (9/5)*lambda^2
    # Compute floor(3000 * L_k) via integer cube root:
    # (3000 * L2)^3 = 27000000000 * (27/8) * (10/9) = 101250000000
    # (3000 * L3)^3 = 27000000000 * (729/125) * (100/81) = 194400000000
    b2_L1 = 3000
    b2_L2_raw = int_nth_root_floor(101250000000, 3)
    b2_L3_raw = int_nth_root_floor(194400000000, 3)
    b2_L2 = b2_L2_raw - (b2_L2_raw % 10)
    b2_L3 = b2_L3_raw - (b2_L3_raw % 10)
    b2_T1 = idiv(b2_L1 * 3, 2)
    b2_T2 = idiv(b2_L2 * 6, 5)
    b2_T3 = b2_L3
    b2_C1 = b2_L2 - b2_L1 + 1
    b2_C2 = b2_L3 - b2_L2 + 1
    b2_C3 = 2 * b2_L1 - b2_L3 + 1
    b2_tasks = [
        (b2_C1, b2_T1, b2_T1 - b2_L1),
        (b2_C2, b2_T2, b2_T2 - b2_L2),
        (b2_C3, b2_T3, 0),
    ]
    check(check_valid_rms_set(b2_tasks), "B2 invalid RMS")
    check(is_task_unschedulable_all_int(b2_tasks, 2), "B2 task 3 must miss deadline")
    b2_un, b2_ud = total_util_frac(b2_tasks)
    # Check U_tot < 3*(10/9)^(1/3) - 5/2 + 1/200 <=> (U_tot + 499/200)^3 < 30
    b2_lhs = b2_un * 200 + b2_ud * 499
    b2_rhs = b2_ud * 200
    check((b2_lhs ** 3) < 30 * (b2_rhs ** 3), "B2 utilization gap > 5e-3")
    h = fnv1a_u64(h, b2_un)
    h = fnv1a_u64(h, b2_ud)
    lines.append("SUITE_B B2_1_3_1_6_0 UNSCHED=1 U=" + str(b2_un) + "/" + str(b2_ud))

    # =========================================================================
    # SUITE C: Theorem 3 Complete Single-Jitter Dichotomy (sigma = s * e_r)
    # =========================================================================
    # C1..C3: n=3, s=1/3 (< 1/2) at ALL THREE positions r = 1, 2, 3
    # lambda = (4/3)^(1/3), bound = 3*(4/3)^(1/3) - 8/3 = (36)^(1/3) - 8/3
    # Scale N = 2000, D = 2 (since 1 - s = 2/3, need L_r even for T_r = 3*L_r/2)
    for r_pos in (1, 2, 3):
        # Compute L1, L2, L3 via integer cube roots
        # x_k = lambda for k != r_pos, x_{r_pos} = (3/2)*lambda
        # L1 = 1
        # If r=1: L2 = (3/2)*lam, L3 = (3/2)*lam^2
        # If r=2: L2 = lam,       L3 = (3/2)*lam^2
        # If r=3: L2 = lam,       L3 = lam^2
        c_L1 = 2000
        if r_pos == 1:
            # (2000*L2)^3 = 8e9 * (27/8) * (4/3) = 36000000000
            # (2000*L3)^3 = 8e9 * (27/8) * (16/9) = 48000000000
            c_L2 = int_nth_root_floor(36000000000, 3)
            c_L3 = int_nth_root_floor(48000000000, 3)
        elif r_pos == 2:
            # (2000*L2)^3 = 8e9 * (4/3) = 10666666666
            # (2000*L3)^3 = 8e9 * (27/8) * (16/9) = 48000000000
            c_L2 = int_nth_root_floor(10666666666, 3)
            c_L3 = int_nth_root_floor(48000000000, 3)
        else:
            # (2000*L2)^3 = 8e9 * (4/3) = 10666666666
            # (2000*L3)^3 = 8e9 * (16/9) = 14222222222
            c_L2 = int_nth_root_floor(10666666666, 3)
            c_L3 = int_nth_root_floor(14222222222, 3)
        c_L2 = c_L2 - (c_L2 % 2)
        c_L3 = c_L3 - (c_L3 % 2)
        L_arr = [c_L1, c_L2, c_L3]
        C_arr = [c_L2 - c_L1 + 1, c_L3 - c_L2 + 1, 2 * c_L1 - c_L3 + 1]
        c_tasks = []
        for idx in range(3):
            lk = L_arr[idx]
            ck = C_arr[idx]
            if idx + 1 == r_pos:
                tk = idiv(lk * 3, 2)
                jk = tk - lk
            else:
                tk = lk
                jk = 0
            c_tasks.append((ck, tk, jk))
        check(check_valid_rms_set(c_tasks), "C r=" + str(r_pos) + " invalid RMS")
        check(is_task_unschedulable_all_int(c_tasks, 2), "C r=" + str(r_pos) + " must miss")
        cu, cd = total_util_frac(c_tasks)
        # Check U_tot < (36)^(1/3) - 8/3 + 1/200 <=> (U_tot + 1597/600)^3 < 36
        clhs = cu * 600 + cd * 1597
        crhs = cd * 600
        check((clhs ** 3) < 36 * (crhs ** 3), "C r=" + str(r_pos) + " util gap")
        h = fnv1a_u64(h, cu)
        h = fnv1a_u64(h, cd)
        lines.append(
            "SUITE_C C_n3_s1_3_r" + str(r_pos) + " UNSCHED=1 U=" + str(cu) + "/" + str(cd)
        )

    # C4..C7: n=3, s in {3/5, 4/5} (> 1/2), r in {2, 3} -> exact tight 1 - s
    for sp, sq in ((3, 5), (4, 5)):
        for r_pos in (2, 3):
            N_sc = 500
            T_base = sq * N_sc
            L_r = (sq - sp) * N_sc
            if r_pos == 2:
                c_tasks = [
                    (L_r, T_base, 0),
                    (1, T_base, sp * N_sc),
                    (1, T_base * 1000, 0),
                ]
            else:
                c_tasks = [
                    (1, T_base - 1, 0),
                    (L_r, T_base, 0),
                    (1, T_base, sp * N_sc),
                ]
            check(check_valid_rms_set(c_tasks), "C high-s invalid")
            check(is_task_unschedulable_all_int(c_tasks, r_pos - 1), "C high-s must miss")
            cu, cd = total_util_frac(c_tasks)
            # Check U_tot < (1 - s) + 1/100
            check(cu * sq * 100 < ((sq - sp) * 100 + sq) * cd, "C high-s util gap")
            h = fnv1a_u64(h, cu)
            h = fnv1a_u64(h, cd)
            lines.append(
                "SUITE_C C_n3_s" + str(sp) + "_" + str(sq) + "_r" + str(r_pos)
                + " UNSCHED=1 U=" + str(cu) + "/" + str(cd)
            )

    # =========================================================================
    # SUITE D: Theorem 4 Exact n=2 Priority-Order Phase Transition at s = 1/2
    # =========================================================================
    s_grid = [(1, 2), (3, 5), (2, 3), (3, 4), (4, 5), (9, 10)]
    for sp, sq in s_grid:
        # Closed-form bound for sigma = (s, 0):
        # s if 4*sp <= 3*sq else (2*sp^2 - 4*sp*sq + 3*sq^2) / (sq*(3*sq - 2*sp))
        if 4 * sp <= 3 * sq:
            b_num = sp
            b_den = sq
        else:
            b_num = 2 * sp * sp - 4 * sp * sq + 3 * sq * sq
            b_den = sq * (3 * sq - 2 * sp)
        g = math.gcd(b_num, b_den)
        b_num = idiv(b_num, g)
        b_den = idiv(b_den, g)

        # (1) Tight unschedulable witness for sigma = (0, s) approaching 1 - s
        N_d = 100
        w0s = [((sq - sp) * N_d, sq * N_d, 0), (1, sq * N_d, sp * N_d)]
        check(check_valid_rms_set(w0s), "D (0,s) invalid")
        check(is_task_unschedulable_all_int(w0s, 1), "D (0,s) must miss")
        u0n, u0d = total_util_frac(w0s)

        # (2) Tight unschedulable witness for sigma = (s, 0) approaching b_num/b_den
        if 4 * sp <= 3 * sq:
            # T1 = T2 = sq*N_d, C1 = (sq-sp)*N_d, J1 = sp*N_d, C2 = (2*sp - sq)*N_d + 1
            ws0 = [
                ((sq - sp) * N_d, sq * N_d, sp * N_d),
                ((2 * sp - sq) * N_d + 1, sq * N_d, 0),
            ]
        else:
            # T1 = sq*N_d, C1 = (sq-sp)*N_d, J1 = sp*N_d, T2 = (3*sq - 2*sp)*N_d, C2 = sp*N_d + 1
            ws0 = [
                ((sq - sp) * N_d, sq * N_d, sp * N_d),
                (sp * N_d + 1, (3 * sq - 2 * sp) * N_d, 0),
            ]
        check(check_valid_rms_set(ws0), "D (s,0) invalid")
        check(is_task_unschedulable_all_int(ws0, 1), "D (s,0) must miss")
        u1n, u1d = total_util_frac(ws0)
        # Check U_tot - bound = 1 / T2 exactly
        T2_w = ws0[1][1]
        check(u1n * b_den * T2_w == (b_num * T2_w + b_den) * u1d, "D (s,0) exact gap 1/T2")

        # (3) Exhaustive grid sufficiency check: T1 = sq*M (M=1..3), T2 in [T1..3*T1]
        tested_sched = 0
        for mult in (1, 2, 3):
            T1 = sq * mult
            J1 = sp * mult
            L1 = T1 - J1
            for T2 in range(T1, 3 * T1 + 1):
                for C1 in range(1, L1 + 1):
                    # Max C2 such that C1/T1 + C2/T2 <= b_num / b_den
                    # C2 <= floor((b_num*T1 - b_den*C1) * T2 / (b_den * T1))
                    rhs_c2_num = (b_num * T1 - b_den * C1) * T2
                    if rhs_c2_num <= 0:
                        continue
                    max_c2 = idiv(rhs_c2_num, b_den * T1)
                    if max_c2 > T2:
                        max_c2 = T2
                    if max_c2 >= 1:
                        # Worst case is C2 = max_c2
                        cand = [(C1, T1, J1), (max_c2, T2, 0)]
                        check(is_set_schedulable_exact(cand), "D grid counterexample!")
                        tested_sched = tested_sched + 1

        h = fnv1a_u64(h, b_num)
        h = fnv1a_u64(h, b_den)
        h = fnv1a_u64(h, u0n)
        h = fnv1a_u64(h, u1n)
        h = fnv1a_u64(h, tested_sched)
        lines.append(
            "SUITE_D s=" + str(sp) + "/" + str(sq)
            + " BOUND_S0=" + str(b_num) + "/" + str(b_den)
            + " U0S=" + str(u0n) + "/" + str(u0d)
            + " US0=" + str(u1n) + "/" + str(u1d)
            + " GRID_OK=" + str(tested_sched)
        )

    lines.append("SUMMARY A=" + str(a_pass_cnt) + " A_DOM=" + str(a_dom_cnt) + " B=2 C=7 D=6")
    lines.append("TOTAL_FNV1A_64=" + format(h, "016x"))
    return lines


def run_negative_tests():
    # NEG1: Tampered claim that B1 witness is schedulable
    b1_L1 = 1992
    b1_L2 = 3456
    b1_T1 = b1_L1 * 2
    b1_T2 = idiv(b1_L2 * 4, 3)
    b1_tasks = [(b1_L2 - b1_L1, b1_T1, b1_T1 - b1_L1), (2 * b1_L1 - b1_L2 + 1, b1_T2, b1_T2 - b1_L2), (1, 1000000, 0)]
    neg1_caught = not is_set_schedulable_exact(b1_tasks)

    # NEG2: Tampered claim that s=4/5 has sigma=(s,0) bound 4/5 instead of 27/35
    # Exact witness: C1=20, T1=100, J1=80; C2=81, T2=140, J2=0 -> U = 109/140 < 4/5 = 112/140
    w_neg2 = [(20, 100, 80), (81, 140, 0)]
    u2n, u2d = total_util_frac(w_neg2)
    neg2_caught = (u2n * 5 < 4 * u2d) and (not is_set_schedulable_exact(w_neg2))

    # NEG3: Tampered claim that A1 passes Theorem 4
    a1_tasks = [(10, 40, 8), (50, 100, 0)]
    neg3_caught = not jitter_elim_thm4_pass(a1_tasks)

    sys.stdout.write(
        "NEGATIVE_CONTROL NEG1=" + ("1" if neg1_caught else "0")
        + " NEG2=" + ("1" if neg2_caught else "0")
        + " NEG3=" + ("1" if neg3_caught else "0") + "\n"
    )
    if neg1_caught and neg2_caught and neg3_caught:
        sys.exit(1)
    sys.exit(2)


def main():
    args = sys.argv[1:]
    if not args:
        out = run_suite(False)
        for ln in out:
            sys.stdout.write(ln + "\n")
    elif args == ["--negative"]:
        run_negative_tests()
    else:
        sys.stderr.write("Usage: verify_deppert_jansen_loose_pirotton_schiller_2612_35888_jitter_hyperbolic.py [--negative]\n")
        sys.exit(2)


if __name__ == "__main__":
    main()
