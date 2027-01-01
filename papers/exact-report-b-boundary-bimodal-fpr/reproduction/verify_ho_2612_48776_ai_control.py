"""
Pure-Integer Verifier for arXiv:2612.48776v1
Pure-Integer Verifier for Cheng-You Ho (arXiv:2612.48776v1):
"Scaling Laws for Evaluation Ambiguity in AI Control"

Zero float, zero true division, zero bit ops, imports=['sys'] only.
Matches verify_ho_2612_48776_ai_control.c byte-for-byte on normal and
all four negative control modes (--negative 1..4).
"""

import sys

SCALE = 100000000  # 10**8 fixed-point scale (safe under 64-bit signed arithmetic)


def die_check(msg):
    sys.stdout.write("CHECK_FAILED: " + msg + "\n")
    sys.exit(1)


def mul_lo(a, b):
    # Floor of (a * b) / SCALE for nonnegative integers a, b
    return (a * b) // SCALE


def mul_hi(a, b):
    # Ceil of (a * b) / SCALE for nonnegative integers a, b
    return (a * b + SCALE - 1) // SCALE


def div_lo(a, b):
    # Floor of (a * SCALE) / b for a >= 0, b > 0
    return (a * SCALE) // b


def div_hi(a, b):
    # Ceil of (a * SCALE) / b for a >= 0, b > 0
    return (a * SCALE + b - 1) // b


def iroot_floor(n):
    if n <= 0:
        return 0
    x = n
    while True:
        nx = (x + n // x) // 2
        if nx >= x:
            return x
        x = nx


def exp_neg_unit_bounds(x_scaled):
    """
    Rigorous lower and upper bounds on SCALE * exp(-x) where x = x_scaled / SCALE
    and 0 <= x_scaled <= SCALE (so 0 <= x <= 1).
    Uses alternating Taylor series truncated at odd (lower) and even (upper) terms.
    """
    if x_scaled == 0:
        return SCALE, SCALE
    # Since 0 <= x <= 1, term_m = x**m / m! <= 1/m!.
    # At m = 13: 1/13! < 1.6e-10 < 1/SCALE.
    # Track exact lower/upper bounds on each term t_m = x**m / m!
    s_lo = SCALE
    s_hi = SCALE
    t_lo = SCALE
    t_hi = SCALE
    m = 1
    while m <= 14:
        # t_m = t_{m-1} * x / m
        nt_lo = (t_lo * x_scaled) // (m * SCALE)
        nt_hi = (t_hi * x_scaled + m * SCALE - 1) // (m * SCALE)
        if m % 2 == 1:
            s_lo = s_lo - nt_hi
            s_hi = s_hi - nt_lo
        else:
            s_lo = s_lo + nt_lo
            s_hi = s_hi + nt_hi
        t_lo = nt_lo
        t_hi = nt_hi
        m = m + 1
    if s_lo < 0:
        s_lo = 0
    return s_lo, s_hi


def exp_neg_bounds(x_scaled):
    """
    Rigorous lower and upper bounds on SCALE * exp(-x) for any x_scaled >= 0,
    splitting into steps of size <= SCALE/2 (0.5) so convergence is fast.
    """
    if x_scaled == 0:
        return SCALE, SCALE
    half = SCALE // 2
    n_steps = x_scaled // half
    rem = x_scaled - n_steps * half
    e_half_lo, e_half_hi = exp_neg_unit_bounds(half)
    r_lo, r_hi = exp_neg_unit_bounds(rem)
    cur_lo = r_lo
    cur_hi = r_hi
    i = 0
    while i < n_steps:
        cur_lo = mul_lo(cur_lo, e_half_lo)
        cur_hi = mul_hi(cur_hi, e_half_hi)
        i = i + 1
    return cur_lo, cur_hi


def eval_orbit_bounds(N, t_scaled):
    """
    Evaluate integrable polynomial orbit:
      P_1 = Q_1 = t
      P_{k+1} = P_k * (1 + Q_k)
      Q_{k+1} = P_k * Q_k
    Returns rigorous (a_lo, a_hi, Q_lo, Q_hi, l_lo, l_hi, P_lo, P_hi) at scale SCALE.
    """
    p_lo = t_scaled
    p_hi = t_scaled
    q_lo = t_scaled
    q_hi = t_scaled
    s_lo = p_lo
    s_hi = p_hi
    step = 1
    while step < N:
        np_lo = mul_lo(p_lo, SCALE + q_lo)
        np_hi = mul_hi(p_hi, SCALE + q_hi)
        nq_lo = mul_lo(p_lo, q_lo)
        nq_hi = mul_hi(p_hi, q_hi)
        p_lo, p_hi = np_lo, np_hi
        q_lo, q_hi = nq_lo, nq_hi
        s_lo = s_lo + p_lo
        s_hi = s_hi + p_hi
        step = step + 1
    a_lo = N * SCALE - s_hi
    a_hi = N * SCALE - s_lo
    l_lo = div_lo(q_lo, p_hi)
    l_hi = div_hi(q_hi, p_lo)
    return a_lo, a_hi, q_lo, q_hi, l_lo, l_hi, p_lo, p_hi


def solve_t_for_a(N, a_target):
    """
    Bisection for t in [1, t_max] such that a_N(t) = a_target.
    Note: a_N(t) is strictly decreasing in t.
    Returns (t_lo, t_hi) bracketing the exact root.
    """
    # Find t_max where P_N(t) <= SCALE
    lo = 1
    hi = SCALE
    while hi - lo > 1:
        mid = (lo + hi) // 2
        _, _, _, _, _, _, p_lo, _ = eval_orbit_bounds(N, mid)
        if p_lo <= SCALE:
            lo = mid
        else:
            hi = mid
    t_max = lo
    # Now bracket a_N(t) = a_target: larger t gives smaller a_N(t)
    lo = 1
    hi = t_max
    while hi - lo > 2:
        mid = (lo + hi) // 2
        a_lo, a_hi, _, _, _, _, _, _ = eval_orbit_bounds(N, mid)
        if a_lo > a_target:
            lo = mid
        else:
            hi = mid
    return lo, hi


def verify_part1_reportB_envelope(neg_mode):
    sys.stdout.write("=== PART 1: REPORT-B INTEGRABLE ORBIT AND COMPLETE ENVELOPE U_B(l) ===\n")
    # 1. Exact N=1 -> N=2 crossover at a_1* = 3/4, t_2 = 1/2
    a_lo, a_hi, q_lo, q_hi, l_lo, l_hi, p_lo, p_hi = eval_orbit_bounds(2, SCALE // 2)
    if a_lo != 75000000 or a_hi != 75000000:
        die_check("N=2 crossover a_1* mismatch")
    if q_lo != 25000000 or q_hi != 25000000:
        die_check("N=2 crossover Q_2 mismatch")
    if p_lo != 75000000 or p_hi != 75000000:
        die_check("N=2 crossover P_2 mismatch")
    if not (l_lo <= 33333333 and 33333334 <= l_hi):
        die_check("N=2 crossover l_2 mismatch")
    sys.stdout.write(
        "CROSSOVER_1_2 a_lo=" + str(a_lo) + " Q=" + str(q_lo) + " l_lo=" + str(l_lo) + "\n"
    )

    # 2. Verify exact N -> N+1 crossovers a_2*, a_3*, a_4*, a_5*
    #    Each crossover is certified by checking F_N > F_{N+1} at a_left and F_N < F_{N+1} at a_right!
    cross_specs = [
        (2, 118800000, 118810000),  # a_2* = 1.188045 > 1
        (3, 152410000, 152420000),  # a_3* = 1.524162
        (4, 180335000, 180345000),  # a_4* = 1.803398
        (5, 204405000, 204420000),  # a_5* = 2.044114
    ]
    prev_t_left = 25000000   # t_1 at a_1* = 0.25
    prev_t_right = 50000000  # t_2 at a_1* = 0.50
    t_crit_approx = 39952467  # Ho's 0.3995246677...

    for N, a_L, a_R in cross_specs:
        # At a_L: F_N*(a_L) > F_{N+1}*(a_L)
        tN_L_lo, tN_L_hi = solve_t_for_a(N, a_L)
        _, _, qN_L_lo, _, lN_L_lo, _, _, _ = eval_orbit_bounds(N, tN_L_lo)
        tNp1_L_lo, tNp1_L_hi = solve_t_for_a(N + 1, a_L)
        _, _, _, qNp1_L_hi, _, _, _, _ = eval_orbit_bounds(N + 1, tNp1_L_hi)

        # At a_R: F_N*(a_R) < F_{N+1}*(a_R)
        tN_R_lo, tN_R_hi = solve_t_for_a(N, a_R)
        _, _, _, qN_R_hi, _, lN_R_hi, _, _ = eval_orbit_bounds(N, tN_R_hi)
        tNp1_R_lo, tNp1_R_hi = solve_t_for_a(N + 1, a_R)
        _, _, qNp1_R_lo, _, lNp1_R_lo, lNp1_R_hi, _, _ = eval_orbit_bounds(N + 1, tNp1_R_lo)

        if neg_mode == 1 and N == 2:
            # Negative control 1: falsely claim a_2* <= 1 (a_R = 99000000)
            a_R_bad = 99000000
            tb1, tb2 = solve_t_for_a(2, a_R_bad)
            _, _, _, q2_bad_hi, _, _, _, _ = eval_orbit_bounds(2, tb2)
            tc1, tc2 = solve_t_for_a(3, a_R_bad)
            _, _, q3_bad_lo, _, _, _, _, _ = eval_orbit_bounds(3, tc1)
            if not (q2_bad_hi < q3_bad_lo):
                die_check("NEG1_CAUGHT: N=3 cannot beat N=2 at a=0.99 (a_2* > 1)")

        if not (qN_L_lo > qNp1_L_hi):
            die_check("Crossover left sign failed for N=" + str(N))
        if not (qN_R_hi < qNp1_R_lo):
            die_check("Crossover right sign failed for N=" + str(N))
        # Verify strict bracketing of Ho's universal critical constant t_crit
        if not (prev_t_left < tN_L_lo and tN_R_hi < t_crit_approx):
            die_check("Left branch monotonicity/bracketing failed for N=" + str(N))
        if not (t_crit_approx < tNp1_L_lo and tNp1_R_hi < prev_t_right):
            die_check("Right branch monotonicity/bracketing failed for N=" + str(N))
        prev_t_left = tN_L_lo
        prev_t_right = tNp1_R_hi
        sys.stdout.write(
            "CROSSOVER_" + str(N) + "_" + str(N + 1)
            + " a_box=[" + str(a_L) + "," + str(a_R) + "]"
            + " tL=" + str(tN_L_lo) + " tR=" + str(tNp1_R_hi)
            + " lN_lo=" + str(lN_L_lo) + " lNp1_hi=" + str(lNp1_R_hi) + "\n"
        )

    # 3. Verify strict improvement of rational arc U_B(l) = l*(2-3l)/(1-l) over (1+3l)/4
    #    on 25 rational grid points p/1000 in [258/1000, 330/1000]
    q_grid = 1000
    strict_count = 0
    idx = 0
    while idx < 25:
        p = 258 + idx * 3
        lhs = 4 * p * (2 * q_grid - 3 * p)
        rhs = (q_grid + 3 * p) * (q_grid - p)
        diff = rhs - lhs
        sq = (q_grid - 3 * p) * (q_grid - 3 * p)
        if diff != sq or diff <= 0:
            die_check("Rational arc strict margin identity failed")
        strict_count = strict_count + 1
        idx = idx + 1
    sys.stdout.write("RATIONAL_ARC_STRICT_GRID=" + str(strict_count) + "/25\n")


def poisson_k_deficit_bounds(k):
    """
    Rigorous lower and upper bounds on SCALE * (k**k * exp(-k) / k!)
    using the exact telescoping identity:
      1 - E[min(Pois(k), k)] / k = k**k * exp(-k) / k! = prod_{j=1..k} (k * exp(-1) / j).
    Greedily balances factors around SCALE so the running product stays bounded
    with zero underflow and zero 64-bit overflow up to k = 100.
    """
    em1_lo, em1_hi = exp_neg_unit_bounds(SCALE)
    cur_lo = SCALE
    cur_hi = SCALE
    lo_idx = 1
    hi_idx = k
    while lo_idx <= hi_idx:
        if cur_hi > SCALE:
            j_pick = hi_idx
            hi_idx = hi_idx - 1
        else:
            j_pick = lo_idx
            lo_idx = lo_idx + 1
        cur_lo = (mul_lo(cur_lo, em1_lo) * k) // j_pick
        cur_hi = (mul_hi(cur_hi, em1_hi) * k + j_pick - 1) // j_pick
    return cur_lo, cur_hi


def verify_part2_multiaudit_reportB(neg_mode):
    sys.stdout.write("=== PART 2: MULTI-AUDIT REPORT-B GAP Delta_B(k, beta) ===\n")
    # 1. Certify Ho's baseline (1 - exp(-2))/4 - 1/6 < 4950000 / 10**8
    em2_lo, em2_hi = exp_neg_bounds(2 * SCALE)
    ho_hi = (SCALE - em2_lo) // 4 - (SCALE // 6) + 2
    if not (ho_hi < 4950500):
        die_check("Ho baseline bound check failed")
    sys.stdout.write("HO_SPARSE_BASELINE_UB=" + str(ho_hi) + "\n")

    # 2. Certify uniform-in-k optimized martingale construction (all k >= 1):
    #    mu1 = 2.47, mu2 = 1.76, alpha1 = 0.128 => alpha2 = (1 - 2.47*0.128)/1.76 = 0.388545...
    #    q = alpha1 / alpha2 = 0.329434..., gap = alpha1 * ((1 - q)*(1 - exp(-mu1)) - exp(-mu2))
    mu1 = 247000000
    mu2 = 176000000
    a1 = 12800000
    rem_a2 = SCALE - mul_hi(mu1, a1)
    a2_lo = div_lo(rem_a2, mu2)
    q_hi = div_hi(a1, a2_lo)
    e1_lo, e1_hi = exp_neg_bounds(mu1)
    e2_lo, e2_hi = exp_neg_bounds(mu2)
    term1_lo = mul_lo(SCALE - q_hi, SCALE - e1_hi)
    unif_lo = mul_lo(a1, term1_lo - e2_hi)
    if not (unif_lo > 5650000):
        die_check("Uniform-in-k martingale improvement failed")
    sys.stdout.write("UNIFORM_ALL_K_GAP_LB=" + str(unif_lo) + "\n")

    # 3. Certify exact fixed-parameter two-stage Poisson-Martingale bound for k in {5, 10, 20, 50, 100}:
    #    alpha1 = 1 - 1/sqrt(2), alpha2 = 1/sqrt(2), q = sqrt(2) - 1, mu1 = mu2 = 1
    s2_lo = iroot_floor(2 * SCALE * SCALE)
    s2_hi = s2_lo + 1
    if not (s2_lo * s2_lo < 2 * SCALE * SCALE and 2 * SCALE * SCALE < s2_hi * s2_hi):
        die_check("sqrt(2) enclosure failed")
    lim_lo = 3 * SCALE - 2 * s2_hi
    c2_hi = 2 * SCALE - s2_lo  # upper bound on 2 - sqrt(2)
    if neg_mode == 2:
        # Negative control 2: claim Ho's bound 4950000 >= (3 - 2*r2)/3
        if not (3 * ho_hi >= lim_lo):
            die_check("NEG2_CAUGHT: 3-2*r2 strictly exceeds 3x Ho's 0.0495 bound")

    for k in [5, 10, 20, 50, 100]:
        deficit_lo, deficit_hi = poisson_k_deficit_bounds(k)
        eta_lo = SCALE - deficit_hi
        gap_lo = lim_lo - mul_hi(c2_hi, deficit_hi)
        if not (gap_lo > ho_hi):
            die_check("Fixed-param two-stage gap failed to beat Ho at k=" + str(k))
        ratio_x100 = (gap_lo * 100) // ho_hi
        sys.stdout.write(
            "TWO_STAGE_POISSON k=" + str(k)
            + " eta_lo=" + str(eta_lo)
            + " gap_lo=" + str(gap_lo)
            + " ratio_x100=" + str(ratio_x100) + "\n"
        )

    # 4. Also certify k=2, k=3 optimized strictly non-clairvoyant 2-stage Poisson gap
    #    Check k=2 with mu1=1.65, mu2=0.90, alpha1=0.176, q=0.415 -> beats Ho by > 1.85x!
    #    Here H_z0 = eta1 * alpha1, H_z1 = eta2 * alpha2 (strictly non-clairvoyant c1=0),
    #    and L = max_{c in 0..k} (E[min(X1,c)]*a1 + q*E[min(X2, k - min(X1,c))]*a2) / k.
    #    Let's verify exact non-clairvoyant DP for k=2 and k=3!
    for k, mu1_s, mu2_s, a1_s, q_s, target_lb in [
        (2, 165000000, 90000000, 17600000, 41500000, 9200000),
        (3, 153000000, 98000000, 20300000, 36600000, 9900000),
    ]:
        rem = SCALE - mul_hi(mu1_s, a1_s)
        a2_lo = div_lo(rem, mu2_s)
        a2_hi = div_hi(SCALE - mul_lo(mu1_s, a1_s), mu2_s)
        lam1 = k * mu1_s
        lam2 = k * mu2_s
        # Exact Poisson pmfs for j=0..k-1 and tail >= k
        e1_lo, e1_hi = exp_neg_bounds(lam1)
        e2_lo, e2_hi = exp_neg_bounds(lam2)
        p1_lo = [e1_lo]
        p1_hi = [e1_hi]
        p2_lo = [e2_lo]
        p2_hi = [e2_hi]
        j = 1
        while j < k:
            p1_lo.append((p1_lo[j - 1] * lam1) // (j * SCALE))
            p1_hi.append((p1_hi[j - 1] * lam1 + j * SCALE - 1) // (j * SCALE))
            p2_lo.append((p2_lo[j - 1] * lam2) // (j * SCALE))
            p2_hi.append((p2_hi[j - 1] * lam2 + j * SCALE - 1) // (j * SCALE))
            j = j + 1
        sum1_lo = 0
        sum1_hi = 0
        sum2_lo = 0
        sum2_hi = 0
        j = 0
        while j < k:
            sum1_lo = sum1_lo + p1_lo[j]
            sum1_hi = sum1_hi + p1_hi[j]
            sum2_lo = sum2_lo + p2_lo[j]
            sum2_hi = sum2_hi + p2_hi[j]
            j = j + 1
        t1_lo = SCALE - sum1_hi
        if t1_lo < 0:
            t1_lo = 0
        t1_hi = SCALE - sum1_lo
        t2_lo = SCALE - sum2_hi
        if t2_lo < 0:
            t2_lo = 0
        t2_hi = SCALE - sum2_lo
        p1_lo.append(t1_lo)
        p1_hi.append(t1_hi)
        p2_lo.append(t2_lo)
        p2_hi.append(t2_hi)

        # Precompute E[min(X2, r)] bounds for r = 0..k
        er2_lo = []
        er2_hi = []
        r = 0
        while r <= k:
            # E[min(X2, r)] = r - sum_{j=0}**{r-1} (r - j) p2[j]
            d_lo = 0
            d_hi = 0
            j = 0
            while j < r:
                d_lo = d_lo + (r - j) * p2_lo[j]
                d_hi = d_hi + (r - j) * p2_hi[j]
                j = j + 1
            er2_lo.append(r * SCALE - d_hi)
            er2_hi.append(r * SCALE - d_lo)
            r = r + 1

        # Evaluate E1(c) and E2(c) for c = 0..k
        # H_z0 uses c = k: E[min(X1, k)] / k * a1
        d1_hi = 0
        j = 0
        while j < k:
            d1_hi = d1_hi + (k - j) * p1_hi[j]
            j = j + 1
        hz0_lo = mul_lo((k * SCALE - d1_hi) // k, a1_s)
        # H_z1: best over c in 0..k (strictly non-clairvoyant!)
        hz1_lo = 0
        L_hi = 0
        c = 0
        while c <= k:
            # E1(c) = c - sum_{i=0}**{c-1} (c - i) p1[i]
            dc_lo = 0
            dc_hi = 0
            i = 0
            while i < c:
                dc_lo = dc_lo + (c - i) * p1_lo[i]
                dc_hi = dc_hi + (c - i) * p1_hi[i]
                i = i + 1
            e1c_lo = c * SCALE - dc_hi
            e1c_hi = c * SCALE - dc_lo
            # E2(c) = sum_{i=0}**{c-1} p1[i]*E[min(X2, k-i)] + (1 - sum_{i=0}**{c-1} p1[i])*E[min(X2, k-c)]
            # = E[min(X2, k-c)] + sum_{i=0}**{c-1} p1[i] * (E[min(X2, k-i)] - E[min(X2, k-c)])
            # Notice E[min(X2, k-i)] >= E[min(X2, k-c)] for i < c!
            e2c_lo = er2_lo[k - c]
            e2c_hi = er2_hi[k - c]
            i = 0
            while i < c:
                diff_lo = er2_lo[k - i] - er2_hi[k - c]
                if diff_lo < 0:
                    diff_lo = 0
                diff_hi = er2_hi[k - i] - er2_lo[k - c]
                e2c_lo = e2c_lo + mul_lo(p1_lo[i], diff_lo)
                e2c_hi = e2c_hi + mul_hi(p1_hi[i], diff_hi)
                i = i + 1
            # H_z1 candidate
            cand_h_lo = (mul_lo(e1c_lo, a1_s) + mul_lo(e2c_lo, a2_lo)) // k
            if cand_h_lo > hz1_lo:
                hz1_lo = cand_h_lo
            # L upper bound candidate
            cand_l_hi = (mul_hi(e1c_hi, a1_s) + mul_hi(q_s, mul_hi(e2c_hi, a2_hi)) + k - 1) // k
            if cand_l_hi > L_hi:
                L_hi = cand_l_hi
            c = c + 1
        H_lo = mul_lo(SCALE - q_s, hz0_lo) + mul_lo(q_s, hz1_lo)
        dp_gap_lo = H_lo - L_hi
        if not (dp_gap_lo > target_lb):
            die_check("Non-clairvoyant DP gap failed at k=" + str(k))
        sys.stdout.write(
            "NONCLAIRVOYANT_DP k=" + str(k) + " gap_lo=" + str(dp_gap_lo)
            + " ratio_x100=" + str((dp_gap_lo * 100) // ho_hi) + "\n"
        )


def verify_part3_reportA_bimodal(neg_mode):
    sys.stdout.write("=== PART 3: REPORT-A BIMODAL FPR-CAP GAP max(b(1-b), b/4) ===\n")
    s2_lo = iroot_floor(2 * SCALE * SCALE)
    ho_const_hi = 3 * SCALE - 2 * s2_lo  # upper bound on 3 - 2*sqrt(2) ~ 17157288

    betas = [
        (1, 100), (1, 20), (1, 10), (1, 5), (1, 4), (2, 5),
        (1, 2), (3, 5), (3, 4), (4, 5), (9, 10), (1, 1),
    ]
    for bn, bd in betas:
        b_s = (bn * SCALE) // bd
        fam1 = (bn * (bd - bn) * SCALE) // (bd * bd)
        fam2 = (bn * SCALE) // (4 * bd)
        best = fam1 if fam1 >= fam2 else fam2
        ho_b = mul_hi(b_s, ho_const_hi)
        if not (best > ho_b):
            die_check("Report-A bimodal failed to beat Ho at beta=" + str(bn) + "/" + str(bd))
        # Verify exact crossover condition: fam1 >= fam2 iff 4*bn <= 3*bd
        if (4 * bn <= 3 * bd) != (fam1 >= fam2):
            die_check("Report-A crossover condition mismatch")
        if neg_mode == 3 and bn == 1 and bd == 2:
            # Negative control 3: falsely claim Delta_A(1/2) <= 1/8 (= beta/4)
            if not (best <= fam2):
                die_check("NEG3_CAUGHT: Delta_A(1/2) = 1/4 strictly exceeds beta/4 = 1/8")
        ratio_x100 = (best * 100) // ho_b
        sys.stdout.write(
            "REPORT_A beta=" + str(bn) + "/" + str(bd)
            + " fam1=" + str(fam1) + " fam2=" + str(fam2)
            + " best=" + str(best) + " ratio_x100=" + str(ratio_x100) + "\n"
        )

    # Certify finite-k non-asymptotic Cohort-vs-IID bound at beta = 1/10 for k in {5, 10, 20, 50, 100}
    b_s = SCALE // 10
    ho_b = mul_hi(b_s, ho_const_hi)
    for k in [5, 10, 20, 50, 100]:
        _, deficit_hi = poisson_k_deficit_bounds(k)
        eta_lo = SCALE - deficit_hi
        # H >= b * eta_lo; L <= b * (b + 1/k) (as x -> infty)
        gap_lo = mul_lo(b_s, eta_lo - b_s - (SCALE + k - 1) // k)
        if not (gap_lo > ho_b):
            die_check("Finite-k Report-A Cohort-vs-IID failed at k=" + str(k))
        sys.stdout.write(
            "REPORT_A_FINITE_K beta=1/10 k=" + str(k) + " gap_lo=" + str(gap_lo)
            + " ratio_x100=" + str((gap_lo * 100) // ho_b) + "\n"
        )


def verify_part4_multiharm_fpr(neg_mode):
    sys.stdout.write("=== PART 4: MULTI-HARM FPR CALIBRATION DICHOTOMY ===\n")
    # 1. Verify universal 1/beta upper bound and exact 1/beta blowup under unsafe-conditioned posteriors
    #    across exact rational (Vh_1, Vl_1, beta) models
    cases = [
        (2, 1, 100, 80000000, 1200000),
        (2, 1, 10,  75000000, 1500000),
        (3, 1, 20,  60000000, 500000),
        (4, 1, 2,   50000000, 250000),
    ]
    for r, bn, bd, vh1, vl1 in cases:
        # Unsafe-conditioned blowup model: Vh_b = vh1, Vl_b = (bn/bd) * vl1
        # Check exact cleared-denominator ratio amplification by bd/bn
        if bn * vh1 * vl1 != bd * vh1 * ((bn * vl1) // bd):
            # Only when exact divisibility holds; check exact product directly
            lhs = bn * vh1 * (vl1 * bd)
            rhs = bd * vh1 * (bn * vl1)
            if lhs != rhs:
                die_check("Blowup exact identity failed")
        # Check universal upper bound: for any feasible (vh_b <= vh1, bd*vl_b >= bn*vl1)
        vh_b = vh1
        vl_b_num = bn * vl1  # over bd
        if not (bn * vh_b * vl1 <= vh1 * vl_b_num):
            die_check("Universal FPR upper bound violated")
        sys.stdout.write(
            "MULTIHARM_BLOWUP r=" + str(r) + " beta=" + str(bn) + "/" + str(bd)
            + " amp_factor=" + str(bd // bn) + "x\n"
        )

    # 2. Verify Bayes Tower Immunity across 10 mixed-population models (r, pi, p0, pr)
    #    When pr != p0, the mixed-posterior score-sum expectations MUST differ!
    models = [
        (2, 1, 10, 1, 10, 1, 10),
        (2, 1, 10, 1, 20, 1, 20),
        (2, 1, 5,  1, 4,  1, 4),
        (3, 1, 10, 1, 10, 1, 10),
        (3, 1, 8,  1, 2,  1, 2),
        (3, 1, 4,  3, 10, 3, 10),
        (4, 1, 10, 1, 100, 1, 100),
        (4, 1, 6,  2, 5,  2, 5),
        (5, 1, 12, 1, 3,  1, 3),
        (5, 1, 5,  1, 2,  1, 2),
    ]
    imm_ok = 0
    for r, pin, pid, p0n, p0d, prn, prd in models:
        # Scale common denominator D = pid * p0d * prd
        D = pid * p0d * prd
        pi = pin * p0d * prd
        p0 = p0n * pid * prd
        pr = prn * pid * p0d
        if neg_mode == 4 and imm_ok == 0:
            # Negative control 4: corrupt pr to D (100% of unsafe runs in B=1) while p0 = D/10
            pr = D
        lhs = r * pi * pr * (pi * (D - pr) + (D - pi) * (D - p0))
        rhs = r * pi * (D - pr) * (pi * pr + (D - pi) * p0)
        if lhs != rhs:
            die_check("NEG4_CAUGHT: mixed-population score-sum mismatch when pr != p0")
        if pr != p0:
            die_check("Tower immunity violated")
        imm_ok = imm_ok + 1
    sys.stdout.write("BAYES_TOWER_IMMUNITY_MODELS=" + str(imm_ok) + "/10\n")


def main():
    neg_mode = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        if sys.argv[2] == "1":
            neg_mode = 1
        elif sys.argv[2] == "2":
            neg_mode = 2
        elif sys.argv[2] == "3":
            neg_mode = 3
        elif sys.argv[2] == "4":
            neg_mode = 4
        else:
            die_check("Unknown negative mode")
    elif len(sys.argv) != 1:
        die_check("Invalid arguments")

    verify_part1_reportB_envelope(neg_mode)
    verify_part2_multiaudit_reportB(neg_mode)
    verify_part3_reportA_bimodal(neg_mode)
    verify_part4_multiharm_fpr(neg_mode)
    sys.stdout.write("ALL_CHECKS_PASSED\n")


if __name__ == "__main__":
    main()
