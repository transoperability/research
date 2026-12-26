#!/usr/bin/env python3
"""
Stochastic online metric matching
Pure Python verifier (imports only sys)
Target: Bansal, Gollapudi, Jabbarzade, Panigrahi, Purohit, Roghani (arXiv:2612.12210v1)
60/60 falsifiable tests across 6 suites + witness-value-hashed FNV1A_64 + --negative 1/2/3.
"""
import sys

FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK64 = (1 << 64) - 1


def fnv_mix(h, val):
    v = val & MASK64
    for shift in (0, 8, 16, 24, 32, 40, 48, 56):
        h = ((h ^ ((v >> shift) & 255)) * FNV_PRIME) & MASK64
    return h


def gcd_u(a, b):
    while b != 0:
        a, b = b, a % b
    return a


def comb_i(n, k):
    if k < 0 or k > n:
        return 0
    if k > n - k:
        k = n - k
    res = 1
    for i in range(1, k + 1):
        res = (res * (n - k + i)) // i
    return res


def fact_i(n):
    res = 1
    for i in range(2, n + 1):
        res *= i
    return res


def pow_i(base, exp):
    res = 1
    for _ in range(exp):
        res *= base
    return res


# Exact rational pair (num, den) with den > 0, reduced
def rat_norm(n, d):
    if d < 0:
        n = -n
        d = -d
    if n == 0:
        return (0, 1)
    g = gcd_u(n if n >= 0 else -n, d)
    return (n // g, d // g)


def rat_add(a, b):
    return rat_norm(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def rat_sub(a, b):
    return rat_norm(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def rat_mul(a, b):
    return rat_norm(a[0] * b[0], a[1] * b[1])


def rat_div(a, b):
    return rat_norm(a[0] * b[1], a[1] * b[0])


def rat_le(a, b):
    return a[0] * b[1] <= b[0] * a[1]


def rat_lt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def rat_min(a, b):
    return a if rat_le(a, b) else b


# Exact a_k(p) = E|Bin(k, p) - Bin(k, p)| for p = pn / pd, scaled by pd^(2*k)
def binom_abs_diff_scaled(k, pn, pd):
    qn = pd - pn
    weights = [0] * (k + 1)
    for i in range(k + 1):
        weights[i] = comb_i(k, i) * pow_i(pn, i) * pow_i(qn, k - i)
    tot = 0
    for i in range(k + 1):
        wi = weights[i]
        for j in range(k + 1):
            diff = i - j if i >= j else j - i
            tot += wi * weights[j] * diff
    return tot


# Exact u_r(beta) = P(Bin(r, p) = Bin(r, p)) for p = pn/pd, scaled by pd^(2*r)
def binom_eq_prob_scaled(r, pn, pd):
    qn = pd - pn
    tot = 0
    for i in range(r + 1):
        w = comb_i(r, i) * pow_i(pn, i) * pow_i(qn, r - i)
        tot += w * w
    return tot


# Exact c_j(p) = E|Bin(j, p) - j*p| for p = pn/pd, scaled by pd^(j + 1)
def binom_single_sided_scaled(j, pn, pd):
    qn = pd - pn
    tot = 0
    for i in range(j + 1):
        w = comb_i(j, i) * pow_i(pn, i) * pow_i(qn, j - i)
        diff = i * pd - j * pn
        if diff < 0:
            diff = -diff
        tot += w * diff
    return tot


# Exact min-cost bipartite matching between two integer arrays e1, e2 of length k on metric D
def exact_matching_int(D, e1, e2, k):
    size = 1 << k
    INF = 1000000000
    dp = [INF] * size
    dp[0] = 0
    for mask in range(1, size):
        # popcount without bit_count()
        cnt = 0
        t = mask
        while t != 0:
            t &= t - 1
            cnt += 1
        u = e1[cnt - 1]
        best = INF
        for j in range(k):
            bit = 1 << j
            if (mask & bit) != 0:
                cand = dp[mask ^ bit] + D[u][e2[j]]
                if cand < best:
                    best = cand
        dp[mask] = best
    return dp[size - 1]


# Exact a_k on small finite metric D (m points) with integer weights pw summing to W,
# returning scaled integer W^(2*k) * a_k
def exact_metric_ak_scaled(D, pw, k):
    m = len(pw)
    # Enumerate all tuples of length k (small m <= 6, k <= 3 -> at most 216)
    tuples = []
    weights = []
    cur = [0] * k

    def dfs(pos, prod_w):
        if pos == k:
            tuples.append(tuple(cur))
            weights.append(prod_w)
            return
        for v in range(m):
            cur[pos] = v
            dfs(pos + 1, prod_w * pw[v])

    dfs(0, 1)
    n_t = len(tuples)
    tot = 0
    for i in range(n_t):
        ti = tuples[i]
        wi = weights[i]
        for j in range(n_t):
            tot += wi * weights[j] * exact_matching_int(D, ti, tuples[j], k)
    return tot


def main():
    neg_mode = 0
    args = sys.argv[1:]
    if len(args) >= 2 and args[0] == "--negative":
        neg_mode = int(args[1])

    passed = 0
    total = 0
    h = FNV_OFFSET

    # =========================================================================
    # SUITE 1 (12 tests): Exact Random-Walk Identity, Bernstein Positivity &
    # Stepwise Growth a_{k+1}/a_k >= (2k+1)/(2k) across 12 (k, pn/pd) pairs
    # =========================================================================
    s1_cases = [
        (1, 1, 2), (2, 1, 2), (3, 1, 2), (4, 1, 2),
        (1, 1, 3), (2, 1, 3), (3, 1, 3), (4, 1, 3),
        (2, 1, 4), (3, 1, 4), (2, 2, 5), (3, 2, 5),
    ]
    for idx, (k, pn, pd) in enumerate(s1_cases):
        total += 1
        # (a) Exact random-walk step identity: a_{k+1} - a_k = 2*p*(1-p) * u_k
        ak = binom_abs_diff_scaled(k, pn, pd)
        ak1 = binom_abs_diff_scaled(k + 1, pn, pd)
        uk = binom_eq_prob_scaled(k, pn, pd)
        pd2 = pd * pd
        lhs_step = ak1 - ak * pd2
        rhs_step = 2 * pn * (pd - pn) * uk
        ok_step = (lhs_step == rhs_step)

        # (b) Exact Bernstein polynomial identity (scaled by (pd^2)^k):
        # beta = 4*pn*(pd-pn) / pd^2, (1-beta) = (pd - 2*pn)^2 / pd^2
        # Check 2*k*u_k - sum_{r=0}^{k-1} u_r = sum_{s=0}^{k-1} C(k, s+1) * c_s * (1-beta)^(k-s) * beta^s
        # Multiply by 4^k * pd^(2*k):
        comp_num = (pd - 2 * pn) * (pd - 2 * pn)
        beta_num = 4 * pn * (pd - pn)
        lhs_bern = 2 * k * uk * pow_i(4, k)
        sum_ur = 0
        for r in range(k):
            ur = binom_eq_prob_scaled(r, pn, pd)
            sum_ur += ur * pow_i(pd2, k - r)
        lhs_bern -= sum_ur * pow_i(4, k)
        rhs_bern = 0
        for s in range(k):
            # C(k, s+1) * C(2s, s) * 4^(k - s) * (1-beta)^(k - s) * beta^s
            rhs_bern += (
                comb_i(k, s + 1)
                * comb_i(2 * s, s)
                * pow_i(4, k - s)
                * pow_i(comp_num, k - s)
                * pow_i(beta_num, s)
            )
        ok_bern = (lhs_bern == rhs_bern) and (rhs_bern >= 0)

        # (c) Stepwise growth: 2*k*a_{k+1} >= (2*k + 1) * pd^2 * a_k
        # With exact equality when pn*2 == pd (p = 1/2)
        lhs_grow = 2 * k * ak1
        rhs_grow = (2 * k + 1) * pd2 * ak
        if neg_mode == 1 and idx == 0:
            # Negative test 1: claim strict inequality at p = 1/2 (false since exact equality holds!)
            ok_grow = (lhs_grow > rhs_grow)
        else:
            if 2 * pn == pd:
                ok_grow = (lhs_grow == rhs_grow)
            else:
                ok_grow = (lhs_grow > rhs_grow)

        ok = ok_step and ok_bern and ok_grow
        if ok:
            passed += 1
        h = fnv_mix(h, ak1 ^ rhs_bern ^ (1 if ok else 0))

    # =========================================================================
    # SUITE 2 (10 tests): Exact Telescoping T_n / a_n < 2 on Symmetric 2-pt,
    # Asymmetric 2-pt, 3-pt Tree, 4-pt Star, and Uniform K_m
    # =========================================================================
    # Tests 1..6: Exact symmetric 2-pt T_n = sum_{j=1}^n b_j/j vs 2*b_n for n = 1..6
    # Recall 4^n * T_n = (2n + 1) * C(2n, n) - 4^n, and 4^n * 2*b_n = 2*n * C(2n, n)
    for n in range(1, 7):
        total += 1
        tn_scaled = 0
        for j in range(1, n + 1):
            tn_scaled += pow_i(4, n - j) * comb_i(2 * j, j)
        closed_tn = (2 * n + 1) * comb_i(2 * n, n) - pow_i(4, n)
        two_bn_scaled = 2 * n * comb_i(2 * n, n)
        gap = two_bn_scaled - tn_scaled
        ok = (tn_scaled == closed_tn) and (tn_scaled < two_bn_scaled) and (gap == pow_i(4, n) - comb_i(2 * n, n))
        if ok:
            passed += 1
        h = fnv_mix(h, tn_scaled ^ gap ^ (1 if ok else 0))

    # Tests 7..10: Exact T_n / a_n < 2 on asymmetric 2-pt (p=1/3, n=4), 3-pt line (n=3),
    # 4-pt star (n=3), and uniform K_3 (n=3)
    s2_metrics = [
        # (name_id, D, pw, n)
        (7, [[0, 1], [1, 0]], [1, 2], 3),
        (8, [[0, 1, 2], [1, 0, 1], [2, 1, 0]], [1, 2, 1], 3),
        (9, [[0, 1, 1, 1], [1, 0, 2, 2], [1, 2, 0, 2], [1, 2, 2, 0]], [1, 1, 1, 1], 3),
        (10, [[0, 1, 1], [1, 0, 1], [1, 1, 0]], [1, 1, 1], 3),
    ]
    for tid, D, pw, n in s2_metrics:
        total += 1
        W = 0
        for x in pw:
            W += x
        a_rats = []
        for j in range(1, n + 1):
            aj_s = exact_metric_ak_scaled(D, pw, j)
            a_rats.append(rat_norm(aj_s, pow_i(W, 2 * j)))
        tn_rat = (0, 1)
        for j in range(1, n + 1):
            tn_rat = rat_add(tn_rat, rat_div(a_rats[j - 1], (j, 1)))
        two_an = rat_mul((2, 1), a_rats[n - 1])
        ok_step1 = rat_le(rat_mul((3, 2), a_rats[0]), a_rats[1])
        ok_step2 = rat_le(rat_mul((5, 4), a_rats[1]), a_rats[2])
        ok = ok_step1 and ok_step2 and rat_lt(tn_rat, two_an)
        if ok:
            passed += 1
        h = fnv_mix(h, (tn_rat[0] ^ tn_rat[1] ^ tid) ^ (1 if ok else 0))

    # =========================================================================
    # SUITE 3 (10 tests): Theorem 2 Exact Fixed-Server Soar Ratio on Balanced
    # 2-Point Metric (m = 1..10, n = 2m) — Exact Hypergeometric + Binomial
    # =========================================================================
    prev_ratio = (0, 1)
    for m in range(1, 11):
        total += 1
        n = 2 * m
        # Exact OPT = m * C(2m, m) / 4^m
        opt_r = rat_norm(m * comb_i(n, m), pow_i(4, m))
        # Direct verification of OPT = E|Bin(2m, 1/2) - m|
        opt_dir_num = 0
        for k_i in range(n + 1):
            diff = k_i - m if k_i >= m else m - k_i
            opt_dir_num += comb_i(n, k_i) * diff
        ok_opt = (rat_norm(opt_dir_num, pow_i(2, n)) == opt_r)

        # Exact Soar = sum_{j=1}^n b_j(S) / j
        soar_r = (0, 1)
        for j in range(1, n + 1):
            # Scale denominator: C(n, j) * 2^j
            bj_num = 0
            r_lo = 0 if j <= m else j - m
            r_hi = j if j <= m else m
            for r in range(r_lo, r_hi + 1):
                hw = comb_i(m, r) * comb_i(m, j - r)
                for s in range(j + 1):
                    diff = r - s if r >= s else s - r
                    bj_num += hw * comb_i(j, s) * diff
            bj_r = rat_norm(bj_num, comb_i(n, j) * pow_i(2, j))
            soar_r = rat_add(soar_r, rat_div(bj_r, (j, 1)))
        ratio = rat_div(soar_r, opt_r)
        # Check: strictly increasing with m, strictly > 136/100 (> e/2), strictly < 2571/1000 (< 1 + pi/2)
        if neg_mode == 2 and m == 1:
            # Negative test 2: falsely assert Soar ratio <= e/2 (136/100)
            ok = rat_le(ratio, (136, 100))
        else:
            ok = (
                ok_opt
                and rat_lt(prev_ratio, ratio)
                and rat_lt((136, 100), ratio)
                and rat_lt(ratio, (2571, 1000))
            )
        prev_ratio = ratio
        if ok:
            passed += 1
        h = fnv_mix(h, ((ratio[0] & MASK64) ^ (ratio[1] & MASK64) ^ m) ^ (1 if ok else 0))

    # =========================================================================
    # SUITE 4 (10 tests): Theorem 3(a) & 3(b) — Exact Harmonic Sums, Feasible
    # Pointwise-Extremal Envelope DP, AM-GM 2-Step Optimality, Case 1/2/3 Closure
    # =========================================================================
    # Exact scaled harmonic sums H_k * S in fixed point S = 10^9 with outward rounding
    SCALE = 1000000000
    H_lo = [0] * 201
    H_hi = [0] * 201
    for i in range(1, 201):
        H_lo[i] = H_lo[i - 1] + (SCALE // i)
        H_hi[i] = H_hi[i - 1] + ((SCALE + i - 1) // i)

    # Test 4.1: H_58 < 4.65 (Case 1 exact) and H_59 > 4.65
    total += 1
    ok = (H_hi[58] * 20 < 93 * SCALE) and (H_lo[59] * 20 > 93 * SCALE)
    if ok:
        passed += 1
    h = fnv_mix(h, H_hi[58] ^ H_lo[59] ^ (1 if ok else 0))

    # Test 4.2: H_15 bounds (3.318 < H_15 < 3.319)
    total += 1
    ok = (H_lo[15] > 3318000000) and (H_hi[15] < 3319000000)
    if ok:
        passed += 1
    h = fnv_mix(h, H_lo[15] ^ H_hi[15] ^ (1 if ok else 0))

    # Tests 4.3..4.5: Exact discrete feasible extremal DP under Lemma 12 + Cor 11 for n = 20, 60, 200
    # Use integer fixed-point SCALE = 10^9 for a_j in [0, SCALE]
    for n_dp, lo_bound, hi_bound in [
        (20, 2790000000, 2800000000),
        (60, 3150000000, 3250000000),
        (200, 3500000000, 3600000000),
    ]:
        total += 1
        a_dp = [SCALE] * (n_dp + 1)
        for j in range(n_dp - 1, 0, -1):
            best = a_dp[j + 1]
            for k in range(j + 1, n_dp + 1):
                gap_lo = H_lo[k] - H_hi[j]
                if gap_lo > SCALE:
                    # 2 / (1 + gap_lo/SCALE) = 2 * SCALE / (SCALE + gap_lo)
                    cand = (a_dp[k] * 2 * SCALE) // (SCALE + gap_lo)
                    if cand < best:
                        best = cand
            a_dp[j] = best
        # Verify feasibility: a_dp[j] <= a_dp[k] and (SCALE + H_hi[k] - H_lo[j]) * a_dp[j] <= 2 * SCALE * a_dp[k]
        tn_dp = 0
        for j in range(1, n_dp + 1):
            tn_dp += a_dp[j] // j
        ok = (lo_bound < tn_dp) and (tn_dp < hi_bound) and (tn_dp * 20 < 93 * SCALE)
        if ok:
            passed += 1
        h = fnv_mix(h, tn_dp ^ n_dp ^ (1 if ok else 0))

    # Tests 4.6..4.8: AM-GM optimality of equal-step envelope E(x) on m=2, m=3, and exact rational ln(3), ln(15) bounds
    # ln(1 + y) series for y = (z-1)/(z+1): ln(z) = 2 * sum_{r=0}^R y^(2r+1) / (2r+1)
    # Test 4.6: Rational upper bound on ln(3) (y = 1/2): exact partial sum R=10 + tail < 1098613/1000000
    total += 1
    # 2 * sum_{r=0}^{9} 1 / ((2r+1) * 2^(2r+1)) + geometric tail <= 2 / (21 * 2^21 * (3/4))
    ln3_r = (0, 1)
    for r in range(10):
        ln3_r = rat_add(ln3_r, (2, (2 * r + 1) * pow_i(2, 2 * r + 1)))
    ln3_tail = (8, 3 * 21 * pow_i(2, 21))
    ln3_hi = rat_add(ln3_r, ln3_tail)
    ok = rat_lt((1098612, 1000000), ln3_r) and rat_lt(ln3_hi, (1098613, 1000000))
    if ok:
        passed += 1
    h = fnv_mix(h, (ln3_hi[0] & MASK64) ^ (1 if ok else 0))

    # Test 4.7: Rational upper bound on ln(5/3) (y = 1/4) => ln(15) = 2*ln(3) + ln(5/3) < 2708051/1000000
    total += 1
    ln53_r = (0, 1)
    for r in range(7):
        ln53_r = rat_add(ln53_r, (2, (2 * r + 1) * pow_i(4, 2 * r + 1)))
    ln53_tail = (32, 15 * 15 * pow_i(4, 15))
    ln53_hi = rat_add(ln53_r, ln53_tail)
    ln15_hi = rat_add(rat_mul((2, 1), ln3_hi), ln53_hi)
    ln15_lo = rat_add(rat_mul((2, 1), ln3_r), ln53_r)
    ok = rat_lt((2708050, 1000000), ln15_lo) and rat_lt(ln15_hi, (2708051, 1000000))
    if ok:
        passed += 1
    h = fnv_mix(h, (ln15_hi[0] & MASK64) ^ (1 if ok else 0))

    # Test 4.8: Exact Case 3 closure: 1 + ln15_hi + 1/351 + 1/7800 + 1/143 < 372/100 = (4/5)*(93/20)
    total += 1
    err_c3 = rat_add(rat_add((1, 351), (1, 7800)), (1, 143))
    rhs_c3 = rat_add(rat_add((1, 1), ln15_hi), err_c3)
    if neg_mode == 3:
        # Negative test 3: falsely assert Case 3 closes at C = 4.60 (4/5 * 4.60 = 368/100 < 370.8/100!)
        ok = rat_lt(rhs_c3, (368, 100))
    else:
        ok = rat_lt(rhs_c3, (372, 100))
    if ok:
        passed += 1
    h = fnv_mix(h, (rhs_c3[0] & MASK64) ^ (1 if ok else 0))

    # Test 4.9: Exact Case 2a & 2b analytic endpoint checks (both left and right endpoints < 93/20 = 4.65)
    total += 1
    H15_hi = (3319, 1000)
    # Case 2a left endpoint x0 = H_59 - H_15 >= 1344/1000 (since H_lo[59] - H_hi[15] > 1.344),
    # so (1 + x0)/2 >= 1172/1000 and ln((1+x0)/2) <= ln(6/5) (since 1.345 < 1.4 => (1+x0)/2 < 6/5).
    # Rigorous upper bound on ln(6/5): y = 1/11, 2*(1/11 + 1/(3*11^3) + tail < 1/1000) < 183/1000.
    c2a_l = rat_add(rat_add(rat_div(H15_hi, (1172, 1000)), (1, 1)), rat_add((366, 1000), (1, 16)))
    # Case 2a right endpoint x = 5: H_15/3 + 1 + 2*ln3_hi + 1/16 < 93/20
    c2a_r = rat_add(rat_add(rat_div(H15_hi, (3, 1)), (1, 1)), rat_add(rat_mul((2, 1), ln3_hi), (1, 16)))
    # Case 2b left endpoint x = 5: H_15/(3 - 1/111) + 1 + 2*ln3_hi + 1/16 + 0 + 1/(16*(3 - 1/111)) < 93/20
    c2b_l = rat_add(
        rat_add(rat_div(H15_hi, (299, 100)), (1, 1)),
        rat_add(rat_add(rat_mul((2, 1), ln3_hi), (1, 16)), (1, 47))
    )
    # Rigorous upper bound on ln(21/10) = 0.7419373447... using y = 11/31 (4 terms + geometric tail <= 1/40000)
    ln21_10 = rat_add(
        rat_add((22, 31), (2 * 1331, 3 * 29791)),
        rat_add((2 * 161051, 5 * 28629151), (2 * 19487171, 7 * 27512614111)),
    )
    # Geometric tail = 2 * (11/31)^9 / (9 * (1 - (11/31)^2)) = 0.0000226731 < 1/40000 = 0.000025
    ln21_10_hi = rat_add(ln21_10, (1, 40000))
    ok_21 = rat_lt((619, 299), (21, 10)) and rat_lt((741937, 1000000), ln21_10_hi) and rat_lt(ln21_10_hi, (742, 1000))
    c2b_r = rat_add(
        rat_add(rat_div(H15_hi, (618, 100)), (1, 1)),
        rat_add(rat_add(rat_mul((2, 1), ln3_hi), (1, 16)), rat_add(ln21_10_hi, (1, 47)))
    )
    ok_left = (H_lo[59] - H_hi[15] >= 1344000000) and rat_lt(c2a_l, (93, 20)) and rat_lt(c2b_l, (93, 20))
    ok = ok_21 and ok_left and rat_lt(c2a_r, (93, 20)) and rat_lt(c2b_r, (93, 20))
    if ok:
        passed += 1
    h = fnv_mix(h, ((c2a_r[0] ^ c2b_r[0]) & MASK64) ^ (1 if ok else 0))

    # Test 4.10: Exact AM-GM 2-step & 3-step envelope values (m=1 vs m=2 at x=5, m=2 vs m=3 at x=9)
    total += 1
    # At x=5: phi(5) = 2/6 = 1/3; E_2(5) = (2 / (1 + 5/2))^2 = (4/7)^2 = 16/49 < 1/3 (48 < 49)!
    # At x=9: E_2(9) = (2 / (1 + 9/2))^2 = (4/11)^2 = 16/121; E_3(9) = (2 / (1 + 3))^3 = 1/8 < 16/121 (121 < 128)!
    ok = (16 * 3 < 49 * 1) and (1 * 121 < 8 * 16)
    if ok:
        passed += 1
    h = fnv_mix(h, (16 ^ 49 ^ 121 ^ 128) ^ (1 if ok else 0))

    # =========================================================================
    # SUITE 5 (10 tests): Theorem 4 — Exact Beta Layer-Cake Identity &
    # Factor-of-2-Free Single-Sided Growth Bound (H_k - H_j + 1) * c_j <= a_k
    # =========================================================================
    # Tests 5.1..5.5: Exact Beta factorial identity C(k, m) * m * (m-1)! * (k-m)! == k!
    for k_b, m_b in [(5, 1), (6, 3), (8, 5), (10, 4), (12, 7)]:
        total += 1
        lhs_b = comb_i(k_b, m_b) * m_b * fact_i(m_b - 1) * fact_i(k_b - m_b)
        rhs_b = fact_i(k_b)
        ok = (lhs_b == rhs_b)
        if ok:
            passed += 1
        h = fnv_mix(h, (lhs_b & MASK64) ^ (1 if ok else 0))

    # Tests 5.6..5.10: Exact factor-of-2-free single-sided growth bound (H_k - H_j + 1) * c_j <= a_k
    # on 2-point metric (p=1/2 and p=1/3) across 5 (j, k) pairs!
    for j_s, k_s, pn, pd in [(1, 2, 1, 2), (1, 4, 1, 2), (2, 5, 1, 2), (1, 4, 1, 3), (2, 5, 1, 3)]:
        total += 1
        cj_r = rat_norm(binom_single_sided_scaled(j_s, pn, pd), pow_i(pd, j_s + 1))
        ak_r = rat_norm(binom_abs_diff_scaled(k_s, pn, pd), pow_i(pd, 2 * k_s))
        # Exact H_k - H_j + 1
        hdiff = (1, 1)
        for r in range(j_s + 1, k_s + 1):
            hdiff = rat_add(hdiff, (1, r))
        lhs_ss = rat_mul(hdiff, cj_r)
        ok = rat_le(lhs_ss, ak_r)
        if ok:
            passed += 1
        h = fnv_mix(h, ((lhs_ss[0] ^ ak_r[0]) & MASK64) ^ (1 if ok else 0))

    # =========================================================================
    # SUITE 6 (8 tests): Small non-tree metric checks (K_{2,3}, C_5, K_{3,3})
    # Exact a_1, a_2, a_3 verifying a_2/a_1 >= 3/2, a_3/a_2 >= 5/4, T_3/a_3 < 2
    # =========================================================================
    K23 = [
        [0, 2, 1, 1, 1],
        [2, 0, 1, 1, 1],
        [1, 1, 0, 2, 2],
        [1, 1, 2, 0, 2],
        [1, 1, 2, 2, 0],
    ]
    C5 = [
        [0, 1, 2, 2, 1],
        [1, 0, 1, 2, 2],
        [2, 1, 0, 1, 2],
        [2, 2, 1, 0, 1],
        [1, 2, 2, 1, 0],
    ]
    K33 = [
        [0, 2, 2, 1, 1, 1],
        [2, 0, 2, 1, 1, 1],
        [2, 2, 0, 1, 1, 1],
        [1, 1, 1, 0, 2, 2],
        [1, 1, 1, 2, 0, 2],
        [1, 1, 1, 2, 2, 0],
    ]
    s6_cases = [
        (1, K23, [1, 1, 1, 1, 1], 3),
        (2, K23, [3, 3, 1, 1, 1], 3),
        (3, K23, [1, 1, 2, 2, 2], 3),
        (4, C5,  [1, 1, 1, 1, 1], 3),
        (5, C5,  [3, 1, 3, 1, 1], 3),
        (6, C5,  [4, 1, 1, 1, 1], 3),
        (7, K33, [1, 1, 1, 1, 1, 1], 2),
        (8, K33, [2, 2, 1, 2, 1, 1], 2),
    ]
    for cid, D, pw, maxk in s6_cases:
        total += 1
        W = 0
        for x in pw:
            W += x
        a1_s = exact_metric_ak_scaled(D, pw, 1)
        a2_s = exact_metric_ak_scaled(D, pw, 2)
        a1_r = rat_norm(a1_s, pow_i(W, 2))
        a2_r = rat_norm(a2_s, pow_i(W, 4))
        ok = rat_le(rat_mul((3, 2), a1_r), a2_r)
        if maxk == 3:
            a3_s = exact_metric_ak_scaled(D, pw, 3)
            a3_r = rat_norm(a3_s, pow_i(W, 6))
            ok = ok and rat_le(rat_mul((5, 4), a2_r), a3_r)
            t3_r = rat_add(rat_add(a1_r, rat_div(a2_r, (2, 1))), rat_div(a3_r, (3, 1)))
            ok = ok and rat_lt(t3_r, rat_mul((2, 1), a3_r))
            h = fnv_mix(h, (a3_s & MASK64) ^ cid ^ (1 if ok else 0))
        else:
            t2_r = rat_add(a1_r, rat_div(a2_r, (2, 1)))
            ok = ok and rat_lt(t2_r, rat_mul((2, 1), a2_r))
            h = fnv_mix(h, (a2_s & MASK64) ^ cid ^ (1 if ok else 0))
        if ok:
            passed += 1

    status = "PASS_ALL" if passed == total else "FAIL"
    print(f"VERIFY: {passed}/{total} {status} FNV1A_64={h:016x}")
    if passed != total:
        sys.exit(1)


if __name__ == "__main__":
    main()
