# verify_bms_price_cone_gap_combining.py
# BMS Price Cone v1.0.3-rc1
# Strict exact pure-integer Pure Python Verifier (IMPORTS=['sys'], BIT_COUNT=0, pure integer)
#
# Target: Shrinivas Kudekar and Ruediger Urbanke,
# "Degree Scaling Near Capacity for Uncoupled LDPC Ensembles under Belief Propagation"
# (arXiv:2612.39978v1, [cs.IT]).

import sys


def fail(msg):
    sys.stdout.write("VERIFY_FAIL: " + msg + "\n")
    sys.exit(1)


def usage_fail(msg):
    sys.stderr.write("USAGE_ERROR: " + msg + "\n")
    sys.exit(2)


def int_pow(base, deg):
    res = 1
    for _ in range(deg):
        res *= base
    return res


def mod1_abel_convex_cone(neg_mode):
    # Module 1: First- and Second-Order Abel Summation Identities (unweighted sequence witnesses)
    # beta_a = [-20, +18, -2, +6, -3, +1] -> sum = 0 (unweighted algebraic witness, not a BMS profile)
    # Unweighted tail sums S_k^beta = -sum(j=1..k) beta_j:
    #   S_1 = 20, S_2 = 2, S_3 = 4, S_4 = -2, S_5 = 1
    # Unweighted second-order sums T_l^beta = sum(k=2..l) S_k^beta:
    #   T_2 = 2, T_3 = 6, T_4 = 4, T_5 = 5  (all >= 0 even though S_4 = -2 < 0)
    beta_a = [-20, 18, -2, 6, -3, 1]
    if sum(beta_a) != 0:
        fail("mod1_sum_zero_failed")
    S_a = []
    acc = 0
    for j in range(5):
        acc += beta_a[j]
        S_a.append(-acc)
    T_a = []
    t_acc = 0
    for k in range(1, 5):
        t_acc += S_a[k]
        T_a.append(t_acc)
    if neg_mode == 1:
        T_a[2] = -1
    for tv in T_a:
        if tv < 0:
            fail("mod1_second_order_cone_failed")

    # Verify exact Abel identities and dominance on rational u = p/Q for Q = 10, p = 0..10 (scaled by Q**12).
    Q = 10
    Q12 = int_pow(Q, 12)
    checks = 0
    for p in range(0, Q + 1):
        ms = [int_pow(p, 2 * (j + 1)) * int_pow(Q, 12 - 2 * (j + 1)) for j in range(6)]
        lhs = 0
        for j in range(6):
            lhs += beta_a[j] * (Q12 - ms[j])
        g1 = ms[0] - ms[1]
        abel1 = (-beta_a[0]) * g1
        for k in range(1, 5):
            abel1 += S_a[k] * (ms[k] - ms[k + 1])
        abel2 = (-beta_a[0]) * g1
        for l_idx in range(0, 3):
            dd = ms[l_idx + 1] - 2 * ms[l_idx + 2] + ms[l_idx + 3]
            if dd < 0:
                fail("mod1_second_diff_negative")
            abel2 += T_a[l_idx] * dd
        abel2 += T_a[3] * (ms[4] - ms[5])
        if lhs != abel1 or lhs != abel2:
            fail("mod1_abel_identity_mismatch")
        if lhs < (-beta_a[0]) * g1:
            fail("mod1_dominance_violated")
        checks += 1

    # Unweighted counter-cone witness at u = 9/10 (Q = 10, scale 10**12):
    beta_c = [-10, 12, -3, 1, 0, 0]
    ms9 = [int_pow(9, 2 * (j + 1)) * int_pow(10, 12 - 2 * (j + 1)) for j in range(6)]
    lhs_c = 0
    for j in range(6):
        lhs_c += beta_c[j] * (Q12 - ms9[j])
    bound_c = (-beta_c[0]) * (ms9[0] - ms9[1])
    if lhs_c >= bound_c:
        fail("mod1_noncone_separation_missing")

    sys.stdout.write(
        "MOD1_PASS checks=" + str(checks)
        + " T_cone=" + str(T_a[0]) + "," + str(T_a[1]) + "," + str(T_a[2]) + "," + str(T_a[3])
        + " noncone_gap=" + str(bound_c - lhs_c)
        + "\n"
    )


def mod2_general_k_combining(neg_mode):
    # Module 2: Exact (X, Y) identities and finite-grid check of companion quantity F_k(a, b) >= X**(2k) + (1/4)*b**(2k)
    # Note: F_k(a, b) = g^{(k)}(BSC_a (*) BSC_b) / ((1-a^2)(1-b^2)), where (*) is the variable-node
    # combination; BSC_{ab} is the check-node combination. The inequality is checked on finite grids only.
    Q = 10
    Q2 = Q * Q
    xy_checks = 0
    comb_checks = 0
    for a in range(0, Q):
        for b in range(0, Q):
            r = a * b
            X = a * (Q2 - b * b)
            Y = b * (Q2 - a * a)
            if (a + b) * (Q2 - r) != X + Y:
                fail("mod2_xy_plus_failed")
            if (a - b) * (Q2 + r) != X - Y:
                fail("mod2_xy_minus_failed")
            xy_checks += 1

    # k = 1 on Q = 6 (all a, b in 0..5)
    Q_k1 = 6
    Q2_1 = Q_k1 * Q_k1
    Q4_1 = Q2_1 * Q2_1
    for a in range(0, Q_k1):
        for b in range(0, Q_k1):
            r = a * b
            X = a * (Q2_1 - b * b)
            Y = b * (Q2_1 - a * a)
            num_l = (Q2_1 - r) * (X + Y) * (X + Y) + (Q2_1 + r) * (X - Y) * (X - Y)
            den_l = int_pow(Q4_1 - r * r, 3)
            lhs_i = 2 * int_pow(Q_k1, 10) * num_l
            rhs_i = den_l * (4 * X * X + Q4_1 * b * b)
            if neg_mode == 2 and a == 4 and b == 4:
                lhs_i = rhs_i - 1
            if lhs_i < rhs_i:
                fail("mod2_combining_k1_failed")
            comb_checks += 1

    # k = 2 on Q = 3 (all a, b in 0..2)
    Q_k2 = 3
    Q2_2 = Q_k2 * Q_k2
    Q4_2 = Q2_2 * Q2_2
    for a in range(0, Q_k2):
        for b in range(0, Q_k2):
            r = a * b
            X = a * (Q2_2 - b * b)
            Y = b * (Q2_2 - a * a)
            num_l = (Q2_2 - r) * int_pow(X + Y, 4) + (Q2_2 + r) * int_pow(X - Y, 4)
            den_l = int_pow(Q4_2 - r * r, 5)
            lhs_i = 2 * int_pow(Q_k2, 18) * num_l
            rhs_i = den_l * (4 * int_pow(X, 4) + int_pow(Q_k2, 8) * int_pow(b, 4))
            if lhs_i < rhs_i:
                fail("mod2_combining_k2_failed")
            comb_checks += 1

    # Finite-grid Cauchy-Schwarz and Bernoulli inverse checks
    for xi in range(0, 11):
        val = 4 * 100 + xi * (10 + xi)
        if val > 40 * (10 + xi):
            fail("mod2_cs_upper_failed")
        if val - 30 * (10 + xi) != (10 - xi) * (10 - xi):
            fail("mod2_cs_min3_failed")
    for m in range(0, 6):
        for r in range(0, 5):
            if int_pow(25 - r * r, m) * (25 + m * r * r) > int_pow(25, m + 1):
                fail("mod2_bernoulli_failed")

    sys.stdout.write(
        "MOD2_PASS xy_checks=" + str(xy_checks)
        + " comb_checks=" + str(comb_checks)
        + "\n"
    )


def mod3_equal_m1_higher_order(neg_mode):
    # Module 3: Higher-Order j_0 = 2 Separation (unweighted sequence witness beta_1 = 0, beta_2 < 0)
    beta_j2 = [0, -15, 9, 4, 2]
    if beta_j2[0] != 0 or sum(beta_j2) != 0 or beta_j2[1] >= 0:
        fail("mod3_beta_j2_setup_failed")
    Q = 10
    Q10 = int_pow(Q, 10)
    checks = 0
    for p in range(0, Q + 1):
        ms = [int_pow(p, 2 * (j + 1)) * int_pow(Q, 10 - 2 * (j + 1)) for j in range(5)]
        lhs = 0
        for j in range(5):
            lhs += beta_j2[j] * (Q10 - ms[j])
        g2 = ms[1] - ms[2]
        rhs = (-beta_j2[1]) * g2
        if neg_mode == 3 and p == 5:
            lhs = rhs - 1
        if lhs < rhs:
            fail("mod3_higher_order_dom_failed")
        checks += 1
    u3 = 2
    g1 = 3
    u3_pow = 1
    for i in range(2, 9):
        u3_pow *= u3
        if i == 2:
            g_scaled = 4 * g1
        g_scaled = u3 * g_scaled + u3_pow * g1
        if g_scaled < i * u3_pow * g1:
            fail("mod3_icopy_rec_failed")
    sys.stdout.write("MOD3_PASS checks=" + str(checks) + " final_g_scaled=" + str(g_scaled) + "\n")


def mod4_prop_price_and_entropy(neg_mode):
    # Module 4: BEC degree-two-free ratio monotonicity (r=2..29) and N=5 telescoping partial sum
    checks = 0
    for r in range(2, 30):
        lhs = (3 * (r + 1) - 1) * (r * (r + 1))
        rhs = (3 * r - 1) * ((r + 1) * (r + 2))
        if lhs >= rhs:
            fail("mod4_prop_price_mono_failed")
        checks += 1
    # Exact r = 2 degree-constant lower bound margin: 25/31 < 5/6 and 1.24 = 31/25 < 1.27
    if 25 * 6 >= 5 * 31 or 31 * 100 != 124 * 25 or 31 * 100 >= 127 * 25:
        fail("mod4_r2_margin_failed")
    # Exact pure-integer check of sum(j=1..5) 1/(2j*(2j-1)) = sum(j=1..5) (1/(2j-1) - 1/(2j))
    # Common denominator = lcm(1..10) = 2520
    D = 2520
    s_direct = 0
    s_alt = 0
    for j in range(1, 6):
        s_direct += D // (2 * j * (2 * j - 1))
        s_alt += (D // (2 * j - 1)) - (D // (2 * j))
    if neg_mode == 4:
        s_direct += 1
    if s_direct != s_alt:
        fail("mod4_entropy_telescoping_failed")
    # Numerical rational comparison 1627/2520 < 694/1000 (does not by itself prove ln 2 < 0.694)
    if 1000 * s_direct >= 694 * D:
        fail("mod4_entropy_partial_sum_bound_failed")
    sys.stdout.write(
        "MOD4_PASS checks=" + str(checks)
        + " ent5_num=" + str(s_direct)
        + " ent5_den=" + str(D)
        + "\n"
    )


def main():
    neg_mode = 0
    if len(sys.argv) == 1:
        neg_mode = 0
    elif len(sys.argv) == 3 and sys.argv[1] == "--negative":
        raw = sys.argv[2]
        if raw not in ("1", "2", "3", "4"):
            usage_fail("--negative requires one of 1, 2, 3, 4")
        neg_mode = int(raw)
    else:
        usage_fail("expected no arguments or '--negative {1|2|3|4}'")
    mod1_abel_convex_cone(neg_mode)
    mod2_general_k_combining(neg_mode)
    mod3_equal_m1_higher_order(neg_mode)
    mod4_prop_price_and_entropy(neg_mode)
    sys.stdout.write("ALL_PASS_BMS_PRICE_CONE\n")


if __name__ == "__main__":
    main()

