"""Pure-integer and Fraction verifier for the heptacosic expansion modulo 3^82.

Checks the Frobenius collapse of Q_3(sigma)^27 mod 3 (3 terms on [54,108]),
complete 54/54 full support of Q_243(sigma)^25 mod 243 (closing k=73 at v_3=4),
Q_729, Q_2187, Q_6561, and Q_19683 support lifts (closing {56} in Q_2187^27 at 729;
opening {112} in Q_19683^27), Jacobian determinant -16, q_k = 3^(k-4)*S_k/4,
Q_9(sigma)^26 mod 9 (50/54, 4 gaps), boundary terms T_k and q_k for
72 <= k <= 83, the B = 3^17 block engine (zero defect modulo 3^83 and 3^84),
the base block n = 122 (y_366, y_367, y_368), and the twin repunit tower
for 62 <= m <= 70 modulo 3^82.

Read-only, standard library only, deterministic under -I -B and -I -B -O.
Supports --mutate {1|2|3} (or --negative as alias for --mutate 1); unknown args exit 2.
"""

from fractions import Fraction
import math
import sys

MOD_Y = 3 ** 82
MOD_D = 3 ** 79
MOD_PREV = 3 ** 81
MOD_CHK = 3 ** 83
MOD_CHK2 = 3 ** 84
B_17 = 3 ** 17
N_SERIES = 120
INV2 = pow(2, -1, MOD_Y)

PASSED = 0
FAILED = 0


def check(name, got, expected):
    global PASSED, FAILED
    if got == expected:
        PASSED += 1
    else:
        FAILED += 1
        print(f"FAIL {name}: got={got} expected={expected}")


def v3(x):
    if x == 0:
        return 999
    c = 0
    while x % 3 == 0:
        x //= 3
        c += 1
    return c


def catalan(n):
    return math.comb(2 * n, n) // (n + 1)


def hensel_S_mod(N, mod):
    c3 = [0] * (N + 1)
    c3[0] = (-20) % mod
    c3[1] = 4 % mod
    c2 = [0] * (N + 1)
    c2[0] = 4 % mod
    c2[1] = 16 % mod
    c2[2] = 2 % mod
    c1 = [0] * (N + 1)
    c1[2] = (-4) % mod
    c1[3] = (-4) % mod
    c0 = [0] * (N + 1)
    c0[4] = 1 % mod
    inv4 = pow(4, -1, mod)
    p0 = [0] * (N + 1)
    r0 = [0] * (N + 1)
    P = [0] * (N + 1)
    R = [0] * (N + 1)
    P[0] = 20 % mod
    R[0] = 4 % mod
    for k in range(1, N + 1):
        s0 = sum(r0[i] * R[k - i] for i in range(k)) % mod
        r0[k] = ((c0[k] - s0) * inv4) % mod
        s1 = (sum(p0[i] * R[k - i] for i in range(k)) - sum(r0[i] * P[k - i] for i in range(k + 1))) % mod
        p0[k] = ((c1[k] - s1) * inv4) % mod
        P[k] = (p0[k] - c3[k]) % mod
        s2 = sum(p0[i] * P[k - i] for i in range(k + 1)) % mod
        R[k] = (c2[k] - r0[k] + s2) % mod
    rho = [0] * (N + 1)
    rho[0] = 2
    for k in range(1, N + 1):
        conv = sum(rho[i] * rho[k - i] for i in range(1, k)) % mod
        rho[k] = ((R[k] - conv) * inv4) % mod
    S = [((P[k] + 2 * rho[k]) * inv4) % mod for k in range(N + 1)]
    return S, (c3, c2, c1, c0, p0, r0, P, R, rho)


def pow_gamma_series(two_p, N, mod):
    out = [0] * (N + 1)
    num = 1
    den = 1
    out[0] = 1
    for k in range(1, N + 1):
        num *= two_p - 2 * (k - 1)
        den *= 4 * k
        while num % 3 == 0 and den % 3 == 0:
            num //= 3
            den //= 3
        out[k] = (num * pow(den, -1, mod)) % mod
    return out


def poly_mul(a, b, N, mod):
    out = [0] * (N + 1)
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        lim = min(len(b), N + 1 - i)
        for j in range(lim):
            out[i + j] = (out[i + j] + ai * b[j]) % mod
    return out


def poly_mul_dict(a, b, mod):
    out = {}
    for ia, va in a.items():
        if va == 0:
            continue
        for ib, vb in b.items():
            if vb == 0:
                continue
            idx = ia + ib
            if idx < N_SERIES:
                out[idx] = (out.get(idx, 0) + va * vb) % mod
    return {k: v for k, v in out.items() if v != 0}


def poly_pow_dict(a, e, mod):
    res = {0: 1}
    base = {k: v % mod for k, v in a.items() if v % mod != 0}
    while e > 0:
        if e & 1:
            res = poly_mul_dict(res, base, mod)
        base = poly_mul_dict(base, base, mod)
        e >>= 1
    return res


def lift_block_polys(r_start, r_target, mod):
    """Exact division-free 3-adic polynomial shift-lifting for B_k = 3^k."""
    d = (86 // r_start) + 1
    Bk = 3 ** r_start
    P0 = 1
    F = [0] * (d + 1)
    F[0] = 1
    for j in range(1, Bk):
        if j % 3 == 0:
            continue
        P0 = (P0 * j) % mod
        ij = pow(j, -1, mod)
        for t in range(d, 0, -1):
            F[t] = (F[t] + ij * F[t - 1]) % mod

    def shift_poly(poly, c):
        res = [0] * (d + 1)
        for coef in reversed(poly):
            for t in range(d, 0, -1):
                res[t] = (res[t] * c + res[t - 1]) % mod
            res[0] = (res[0] * c + coef) % mod
        return res

    def pmul(a, b):
        res = [0] * (d + 1)
        for i in range(d + 1):
            ai = a[i]
            if ai == 0:
                continue
            for j in range(d + 1 - i):
                res[i + j] = (res[i + j] + ai * b[j]) % mod
        return res

    levels = {r_start: (Bk, P0, F[:])}
    for k in range(r_start, r_target):
        Bk = 3 ** k
        f1 = shift_poly(F, Bk)
        f2 = shift_poly(F, (2 * Bk) % mod)
        v1 = f1[0]
        v2 = f2[0]
        P0 = (pow(P0, 3, mod) * v1 * v2) % mod
        iv1 = pow(v1, -1, mod)
        iv2 = pow(v2, -1, mod)
        g1 = [(x * iv1) % mod for x in f1]
        g2 = [(x * iv2) % mod for x in f2]
        F = pmul(pmul(F, g1), g2)
        levels[k + 1] = (3 * Bk, P0, F[:])
    return levels


def eval_poly(poly, x, mod):
    res = 0
    for c in reversed(poly):
        res = (res * x + c) % mod
    return res


def parse_args(argv):
    mutate = 0
    i = 0
    while i < len(argv):
        arg = argv[i]
        if arg == "--negative":
            mutate = 1
            i += 1
        elif arg == "--mutate":
            if i + 1 >= len(argv) or argv[i + 1] not in ("1", "2", "3"):
                sys.stderr.write("ERROR: --mutate requires 1, 2, or 3\n")
                sys.exit(2)
            mutate = int(argv[i + 1])
            i += 2
        else:
            sys.stderr.write(f"ERROR: unknown or invalid argument: {arg}\n")
            sys.exit(2)
    return mutate


def main():
    mutate = parse_args(sys.argv[1:])
    check("MOD_Y", MOD_Y, 1330279464729113309844748891857449678409)
    check("MOD_D", MOD_D, 49269609804781974438694403402127765867)
    check("MOD_PREV", MOD_PREV, 443426488243037769948249630619149892803)
    check("MOD_CHK", MOD_CHK, 3990838394187339929534246675572349035227)
    check("B_17", B_17, 129140163)

    S, (c3_q, c2_q, c1_q, c0_q, p0_q, r0_q, P_q, R_q, rho_q) = hensel_S_mod(N_SERIES, MOD_Y)
    eq3_ok = all((p0_q[k] - P_q[k] - c3_q[k]) % MOD_Y == 0 for k in range(N_SERIES + 1))
    eq2_ok = all(
        (r0_q[k] + R_q[k] - sum(p0_q[i] * P_q[k - i] for i in range(k + 1)) - c2_q[k]) % MOD_Y == 0
        for k in range(N_SERIES + 1)
    )
    eq1_ok = all(
        (sum(p0_q[i] * R_q[k - i] for i in range(k + 1)) - sum(r0_q[i] * P_q[k - i] for i in range(k + 1)) - c1_q[k]) % MOD_Y == 0
        for k in range(N_SERIES + 1)
    )
    eq0_ok = all(
        (sum(r0_q[i] * R_q[k - i] for i in range(k + 1)) - c0_q[k]) % MOD_Y == 0
        for k in range(N_SERIES + 1)
    )
    rho_sq_ok = all(
        (sum(rho_q[i] * rho_q[k - i] for i in range(k + 1)) - R_q[k]) % MOD_Y == 0
        for k in range(N_SERIES + 1)
    )
    check("quartic_factorization_ok", (eq3_ok, eq2_ok, eq1_ok, eq0_ok), (True, True, True, True))
    check("rho_sq_eq_R", rho_sq_ok, True)
    check("S0_eq_6", S[0], 6)
    check("S0_not_quartic_root", S[0] ** 4 - 20 * S[0] ** 3 + 4 * S[0] ** 2, -2880)
    gamma = pow_gamma_series(1, N_SERIES, MOD_Y)
    T = [0] * (N_SERIES + 1)
    q = [0] * (N_SERIES + 1)
    for k in range(2, N_SERIES + 1):
        T[k] = (pow(3, k - 1, MOD_Y) * S[k] * INV2) % MOD_Y
        q[k] = ((T[k] // 27) * pow(2, -1, MOD_D)) % MOD_D
    check("T_div27_all_k", sum(T[k] % 27 for k in range(2, N_SERIES)), 0)
    check("54q_eq_T_all_k", sum((54 * q[k] - T[k]) % MOD_Y for k in range(2, N_SERIES)), 0)

    cm = {}
    for m in range(1, 29):
        sign = 1 if (m - 1) % 2 == 0 else -1
        cm[m] = (sign * pow(3, 3 * m - 3) * catalan(m - 1) * pow(pow(2, m - 1), -1, MOD_D)) % MOD_D
        if m <= 3:
            frac_c = Fraction(sign * (3 ** (3 * m - 3)) * catalan(m - 1), 2 ** (m - 1))
            check(f"catalan_frac_m{m}", (frac_c.numerator * pow(frac_c.denominator, -1, MOD_D)) % MOD_D, cm[m])

    check("c25_mod_3p79", cm[25], 39334585605463798523072898189353031186)
    check("c26_mod_3p79", cm[26], 10948802178840438764154311867139503526)
    check("c27_mod_3p79", cm[27], 32846406536521316292462935601418510578)
    check("c27_v3", v3(cm[27]), 78)
    check("c27_u3", (cm[27] // (3 ** 78)) % 3, 2)
    check("c28_vanishes_mod_3p79", cm[28], 0)
    check("v3_C24_C25_C26", (v3(catalan(24)), v3(catalan(25)), v3(catalan(26))), (2, 2, 0))

    Q = [0] * (N_SERIES + 1)
    for k in range(2, N_SERIES + 1):
        Q[k] = q[k]
    A = [0] * (N_SERIES + 1)
    A[0] = 1
    A[1] = INV2
    for k in range(2, N_SERIES + 1):
        A[k] = (54 * Q[k]) % MOD_Y
    y = [0] * (N_SERIES + 1)
    y[0] = 1
    for k in range(1, N_SERIES + 1):
        conv = sum(y[i] * y[k - i] for i in range(1, k)) % MOD_Y
        y[k] = ((A[k] - conv) * INV2) % MOD_Y

    rem27 = sum(((y[k] - gamma[k]) % MOD_Y) % 27 for k in range(N_SERIES + 1))
    check("diff_divisible_by_27", rem27, 0)
    d_exact = [((y[k] - gamma[k]) % MOD_Y) // 27 for k in range(N_SERIES + 1)]

    d_27 = [0] * (N_SERIES + 1)
    d_26 = [0] * (N_SERIES + 1)
    d_25 = [0] * (N_SERIES + 1)
    Q_pow = [0] * (N_SERIES + 1)
    Q_pow[0] = 1
    for m in range(1, 28):
        Q_pow = poly_mul(Q_pow, Q, N_SERIES, MOD_D)
        g_pow = pow_gamma_series(1 - 2 * m, N_SERIES, MOD_D)
        term_poly = poly_mul(Q_pow, g_pow, N_SERIES, MOD_D)
        for k in range(N_SERIES + 1):
            inc = (cm[m] * term_poly[k]) % MOD_D
            d_27[k] = (d_27[k] + inc) % MOD_D
            if m <= 26:
                d_26[k] = (d_26[k] + inc) % MOD_D
            if m <= 25:
                d_25[k] = (d_25[k] + inc) % MOD_D

    mm_27 = [k for k in range(N_SERIES) if (d_exact[k] - d_27[k]) % MOD_D != 0]
    mm_26 = [k for k in range(N_SERIES) if (d_exact[k] - d_26[k]) % MOD_D != 0]
    mm_25 = [k for k in range(N_SERIES) if (d_exact[k] - d_25[k]) % MOD_D != 0]
    check("heptacosic_mm_count", len(mm_27), 0)
    check("hexacosic_mm_count", len(mm_26), 33)
    check("hexacosic_mm_min", mm_26[0], 54)
    check("hexacosic_mm_max", mm_26[-1], 119)
    check("hexacosic_mm_split", tuple(sum(1 for k in mm_26 if k % 3 == r) for r in range(3)), (11, 11, 11))
    check("pentacosic_mm_count", len(mm_25), 62)

    Q3_dict = {k: q[k] % 3 for k in range(2, 10) if q[k] % 3 != 0}
    Q3_27 = poly_pow_dict(Q3_dict, 27, 3)
    check("Q3_27_frobenius", sorted(Q3_27.items()), [(54, 1), (81, 1 if mutate == 1 else 2), (108, 2)])

    Q9_dict = {k: q[k] % 9 for k in range(2, 10) if q[k] % 9 != 0}
    Q9_26 = poly_pow_dict(Q9_dict, 26, 9)
    ks9 = sorted(Q9_26.keys())
    span9 = list(range(ks9[0], ks9[-1] + 1))
    gaps9 = [k for k in span9 if k not in Q9_26]
    check("Q9_26_span_len", len(span9), 54)
    check("Q9_26_support_len", len(ks9), 50)
    check("Q9_26_gaps", gaps9, [81, 85, 89, 93])
    check("Q9_26_split_mod3", tuple(sum(1 for k in ks9 if k % 3 == r) for r in range(3)), (16, 17, 17))
    v1_9 = [(k, v) for k, v in sorted(Q9_26.items()) if v3(v) == 1]
    check("Q9_26_v1_items", v1_9, [(55, 3), (59, 6), (63, 6), (67, 3), (71, 6), (75, 3), (97, 6), (101, 3), (105, 6)])

    Q243_dict = {k: q[k] % 243 for k in range(2, 10) if q[k] % 243 != 0}
    Q243_25 = poly_pow_dict(Q243_dict, 25, 243)
    ks243 = sorted(Q243_25.keys())
    span243 = list(range(ks243[0], ks243[-1] + 1))
    gaps243 = [k for k in span243 if k not in Q243_25]
    check("Q243_25_span_len", len(span243), 54)
    check("Q243_25_full_support", len(ks243), 54)
    check("Q243_25_gaps", gaps243, [])
    check("Q243_q2_to_q8_mod243", [q[k] % 243 for k in range(2, 9)], [91, 47, 47, 132, 135, 162, 162])
    check("Q243_q9plus_vanish", all(q[k] % 243 == 0 for k in range(9, N_SERIES)), True)
    check("Q243_25_k73_val", Q243_25[73], 81 if mutate == 2 else 162)
    check("Q243_25_k73_v3", v3(Q243_25[73]), 4)
    Q9_27 = poly_pow_dict(Q9_dict, 27, 9)
    check("Q9_27_items", sorted(Q9_27.items()), [(54, 1), (63, 6), (81, 5), (99, 6), (108, 8)])
    Q27_dict = {k: q[k] % 27 for k in range(2, 10) if q[k] % 27 != 0}
    Q27_27 = poly_pow_dict(Q27_dict, 27, 27)
    check("Q27_27_term_count", len(Q27_27), 17)
    Q27_26 = poly_pow_dict(Q27_dict, 26, 27)
    span27_26 = list(range(52, 107))
    gaps27_26 = [k for k in span27_26 if k not in Q27_26]
    check("Q27_26_support_and_gaps", (len(Q27_26), gaps27_26, Q27_26.get(89), Q27_26.get(93)), (53, [81, 85], 18, 9))
    Q81_dict = {k: q[k] % 81 for k in range(2, N_SERIES) if q[k] % 81 != 0}
    Q81_27 = poly_pow_dict(Q81_dict, 27, 81)
    gaps81_27 = [k for k in range(54, 109) if k not in Q81_27]
    check("Q81_27_term_count", len(Q81_27), 43)
    check("Q81_27_gaps", gaps81_27, [56, 60, 64, 68, 76, 80, 82, 86, 94, 98, 102, 106])
    Q81_26 = poly_pow_dict(Q81_dict, 26, 81)
    gaps81_26 = [k for k in range(52, 108) if k not in Q81_26]
    check("Q81_26_support", (len(Q81_26), gaps81_26), (56, []))
    check("Q81_26_k81_k85", (Q81_26.get(81), Q81_26.get(85)), (54, 54))
    Q81_25 = poly_pow_dict(Q81_dict, 25, 81)
    gaps81_25 = [k for k in range(50, 104) if k not in Q81_25]
    check("Q81_25_gap", gaps81_25, [73])
    Q243_26 = poly_pow_dict(Q243_dict, 26, 243)
    gaps243_26 = [k for k in range(52, 108) if k not in Q243_26]
    check("Q243_26_support", (len(Q243_26), gaps243_26), (56, []))
    Q243_27 = poly_pow_dict(Q243_dict, 27, 243)
    gaps243_27 = [k for k in range(54, 110) if k not in Q243_27]
    check("Q243_27_support_and_gaps", (len(Q243_27), gaps243_27), (53, [56, 82, 106]))
    Q729_dict = {k: q[k] % 729 for k in range(2, N_SERIES) if q[k] % 729 != 0}
    check("Q729_q2_to_q8_mod729", [q[k] % 729 for k in range(2, 9)], [91, 47, 47, 618, 135, 405, 405])
    check("Q729_q9plus_vanish", all(q[k] % 729 == 0 for k in range(9, N_SERIES)), True)
    Q729_25 = poly_pow_dict(Q729_dict, 25, 729)
    check("Q729_25_support", (min(Q729_25), max(Q729_25), len(Q729_25), [k for k in range(50, 105) if k not in Q729_25]), (50, 104, 55, []))
    Q729_26 = poly_pow_dict(Q729_dict, 26, 729)
    check("Q729_26_support", (min(Q729_26), max(Q729_26), len(Q729_26), [k for k in range(52, 110) if k not in Q729_26]), (52, 109, 58, []))
    Q729_27 = poly_pow_dict(Q729_dict, 27, 729)
    check("Q729_27_support_and_gaps", (min(Q729_27), max(Q729_27), len(Q729_27), [k for k in range(54, 112) if k not in Q729_27]), (54, 111, 57, [56]))
    Q2187_dict = {k: q[k] % 2187 for k in range(2, N_SERIES) if q[k] % 2187 != 0}
    check("Q2187_q2_to_q9_mod2187", [q[k] % 2187 for k in range(2, 10)], [820, 1505, 47, 1347, 1593, 1863, 405, 1458])
    check("Q2187_q10plus_vanish", all(q[k] % 2187 == 0 for k in range(10, N_SERIES)), True)
    Q2187_25 = poly_pow_dict(Q2187_dict, 25, 2187)
    check("Q2187_25_support", (min(Q2187_25), max(Q2187_25), len(Q2187_25), [k for k in range(50, 107) if k not in Q2187_25]), (50, 106, 57, []))
    Q2187_26 = poly_pow_dict(Q2187_dict, 26, 2187)
    check("Q2187_26_support", (min(Q2187_26), max(Q2187_26), len(Q2187_26), [k for k in range(52, 111) if k not in Q2187_26]), (52, 110, 59, []))
    Q2187_27 = poly_pow_dict(Q2187_dict, 27, 2187)
    check("Q2187_27_support", (min(Q2187_27), max(Q2187_27), len(Q2187_27), [k for k in range(54, 112) if k not in Q2187_27]), (54, 111, 58, []))
    check("Q2187_27_k56_val", (Q2187_27[56], v3(Q2187_27[56])), (729, 6))
    check("v3_S80_S81_S82", (v3(S[80]), v3(S[81]), v3(S[82])), (3, 3, 3))

    # Jacobian determinant at sigma=0 for (f3, f2, f1, f0) wrt (p0, r0, P, R)
    J = [
        [1, 0, -1, 0],
        [-20, 1, 0, 1],
        [4, -20, 0, 0],
        [0, 4, 0, 0],
    ]
    def det4(M):
        if len(M) == 1:
            return M[0][0]
        return sum(((-1) ** c) * M[0][c] * det4([row[:c] + row[c+1:] for row in M[1:]]) for c in range(len(M)))
    check("jacobian_det_neg16", det4(J), -16)

    # Closed form q_k = 3^(k-4)*S_k/4 mod M_D (k >= 4) and S/q valuations at k=9..12
    inv4_d = pow(4, -1, MOD_D)
    check("qk_closed_form_mod_MD", all((pow(3, k - 4, MOD_D) * (S[k] % MOD_D) * inv4_d) % MOD_D == q[k] for k in range(4, N_SERIES)), True)
    check("v3_S9_to_S12", tuple(v3(S[k]) for k in (9, 10, 11, 12)), (1, 1, 2, 1))
    check("v3_q9_to_q12", tuple(v3(q[k]) for k in (9, 10, 11, 12)), (6, 7, 9, 9))
    check("Q9_q6plus_vanish", all(q[k] % 9 == 0 for k in range(6, N_SERIES)), True)

    Q3_26 = poly_pow_dict(Q3_dict, 26, 3)
    zeros3_26 = [k for k in range(52, 106) if k not in Q3_26]
    check("Q3_26_zeros", zeros3_26, [55, 59, 63, 67, 71, 75, 81, 85, 89, 93, 97, 101, 105])

    # Gift checks: mod 6561 and mod 19683
    Q6561_dict = {k: q[k] % 6561 for k in range(2, N_SERIES) if q[k] % 6561 != 0}
    check("Q6561_q2_to_q10", [q[k] % 6561 for k in range(2, 11)], [820, 3692, 2234, 3534, 3780, 4050, 405, 3645, 2187])
    check("Q6561_q11plus_vanish", all(q[k] % 6561 == 0 for k in range(11, N_SERIES)), True)
    Q6561_25 = poly_pow_dict(Q6561_dict, 25, 6561)
    Q6561_26 = poly_pow_dict(Q6561_dict, 26, 6561)
    Q6561_27 = poly_pow_dict(Q6561_dict, 27, 6561)
    check("Q6561_25_support", (min(Q6561_25), max(Q6561_25), len(Q6561_25), [k for k in range(50, 107) if k not in Q6561_25]), (50, 106, 57, []))
    check("Q6561_26_support", (min(Q6561_26), max(Q6561_26), len(Q6561_26), [k for k in range(52, 111) if k not in Q6561_26]), (52, 110, 59, []))
    check("Q6561_27_support", (min(Q6561_27), max(Q6561_27), len(Q6561_27), [k for k in range(54, 112) if k not in Q6561_27]), (54, 111, 58, []))
    check("Q6561_27_k56_val", (Q6561_27[56], v3(Q6561_27[56])), (5103, 6))

    Q19683_dict = {k: q[k] % 19683 for k in range(2, N_SERIES) if q[k] % 19683 != 0}
    check("Q19683_q2_to_q10", [q[k] % 19683 for k in range(2, 11)], [7381, 3692, 15356, 16656, 3780, 17172, 6966, 16767, 2187])
    Q19683_25 = poly_pow_dict(Q19683_dict, 25, 19683)
    Q19683_26 = poly_pow_dict(Q19683_dict, 26, 19683)
    Q19683_27 = poly_pow_dict(Q19683_dict, 27, 19683)
    check("Q19683_25_support", (min(Q19683_25), max(Q19683_25), len(Q19683_25), [k for k in range(50, 107) if k not in Q19683_25]), (50, 106, 57, []))
    check("Q19683_26_support", (min(Q19683_26), max(Q19683_26), len(Q19683_26), [k for k in range(52, 111) if k not in Q19683_26]), (52, 110, 59, []))
    check("Q19683_27_gaps", (min(Q19683_27), max(Q19683_27), len(Q19683_27), [k for k in range(54, 115) if k not in Q19683_27]), (54, 114, 60, [112]))

    expected_boundary = {
        72: (1170380394225650029594311468958271730138, 21673711004178704251746508684412439447),
        73: (468838522929729158684805317421893431851, 33316999771460045713510263134802650190),
        74: (1082985222924315992325979588636070398152, 20055281906005851709740362752519822188),
        75: (9935024199318175915621505212774734681, 24818786832007990477043896242041192835),
        76: (824809764139313053566291493991175932292, 15274254891468760251227620259095850598),
        77: (315690462823232651033115992169189018333, 30480924584302702979219720074567383273),
        78: (1253637849477230238495668708787473153727, 47850320633450806450748474086017089484),
        79: (279194455560431188485934952612057339913, 29805072597954527746864515638324204043),
        80: (0, 0),
        81: (0, 0),
        82: (0, 0),
        83: (0, 0),
    }
    for k, (et, eq) in expected_boundary.items():
        check(f"T_{k}", T[k], et)
        check(f"q_{k}", q[k], eq)

    levels = lift_block_polys(7, 17, MOD_CHK2)
    B17, P0_17, F_17 = levels[17]
    BS1_17 = (B17 * F_17[1]) % MOD_CHK2
    B2e2_17 = (B17 * B17 * F_17[2]) % MOD_CHK2
    check("B17_P0_mod_3p82", P0_17 % MOD_Y, 825590502103108993334281280035263712643)
    check("B17_BS1_mod_3p82", BS1_17 % MOD_Y, 468159739700680512824451507484738752465)
    check("B17_B2e2_mod_3p82", B2e2_17 % MOD_Y, 468159739700680512824451507484738752465)
    check("B17_defect_mod_3p83", (BS1_17 - B2e2_17) % MOD_CHK, 0)
    check("B17_defect_mod_3p84", (BS1_17 - B2e2_17) % MOD_CHK2, 1 if mutate == 3 else 0)
    levels86 = lift_block_polys(7, 17, 3 ** 86)
    B17_86, _, F17_86 = levels86[17]
    diff_86 = (B17_86 * F17_86[1] - B17_86 * B17_86 * F17_86[2]) % (3 ** 86)
    check("B17_defect_v3_84", v3(diff_86), 84)

    def u3_fact_fast(n, mod):
        res = 1
        p0_m = P0_17 % mod
        bs1_m = BS1_17 % mod
        b2e2_m = B2e2_17 % mod
        while n > 0:
            qb, rem = divmod(n, B_17)
            if qb > 0:
                s_r = (qb * (qb - 1) // 2) % mod
                s_r2 = (qb * (qb - 1) * (2 * qb - 1) // 6) % mod
                shift = (1 + s_r * bs1_m + s_r2 * b2e2_m) % mod
                res = (res * pow(p0_m, qb, mod) * shift) % mod
            offset = (qb * B_17) % mod
            for r in range(16, 6, -1):
                Br, P0r, Fr = levels[r]
                cnt, rem = divmod(rem, Br)
                for _ in range(cnt):
                    res = (res * (P0r % mod) * eval_poly(Fr, offset, mod)) % mod
                    offset = (offset + Br) % mod
            for j in range(1, rem + 1):
                if j % 3 != 0:
                    res = (res * (offset + j)) % mod
            n //= 3
        return res

    def v3_fact(n):
        c = 0
        while n > 0:
            n //= 3
            c += n
        return c

    def comb_window_mod(lo, hi, mod_w):
        u_2lo = u3_fact_fast(2 * lo, mod_w)
        u_lo = u3_fact_fast(lo, mod_w)
        v_2lo = v3_fact(2 * lo)
        v_lo = v3_fact(lo)
        cw = {}
        for x in range(lo, hi + 1):
            if x > lo:
                for val in (2 * x - 1, 2 * x):
                    vv = v3(val)
                    v_2lo += vv
                    u_2lo = (u_2lo * (val // (3 ** vv))) % mod_w
                vv = v3(x)
                v_lo += vv
                u_lo = (u_lo * (x // (3 ** vv))) % mod_w
            vc = v_2lo - 2 * v_lo
            uc = (u_2lo * pow((u_lo * u_lo) % mod_w, -1, mod_w)) % mod_w
            cw[x] = (uc * pow(3, vc, mod_w)) % mod_w
        return cw

    q_polys = {}
    max_shift = 0
    for m in range(1, 28):
        vm = v3(cm[m])
        m_sub = MOD_D // (3 ** vm)
        qm = {k: q[k] % m_sub for k in range(2, N_SERIES) if q[k] % m_sub != 0}
        qp = poly_pow_dict(qm, m, m_sub)
        qp = {k: v for k, v in qp.items() if k < N_SERIES and v != 0}
        q_polys[m] = (m_sub, qp)
        if qp and max(qp.keys()) > max_shift:
            max_shift = max(qp.keys())

    def eval_yk_fast(k):
        lo = max(0, k - max_shift)
        d0 = 2 * k - 1
        vd0 = v3(d0)
        mod_w = MOD_Y * (3 ** vd0)
        cw = comb_window_mod(lo, k, mod_w)
        du0 = d0 // (3 ** vd0)
        gk = ((cw[k] // (3 ** vd0)) * pow(du0, -1, MOD_Y)) % MOD_Y
        if (k - 1) % 2 == 1:
            gk = (-gk) % MOD_Y
        yk = (gk * pow(8, -k, MOD_Y)) % MOD_Y
        dk = 0
        for m in range(1, 28):
            m_sub, qp = q_polys[m]
            r = m - 1
            den = 1
            for j in range(1, r + 1):
                den *= 2 * j - 1
            vden = v3(den)
            inv_den_u = pow(den // (3 ** vden), -1, m_sub)
            m_hi = m_sub * (3 ** vden)
            tm = 0
            for idx, coeff in qp.items():
                x = k - idx
                if x < 0:
                    continue
                c_hi = cw[x] % m_hi
                prod_num = 1
                for j in range(1, r + 1):
                    prod_num = (prod_num * (2 * x + 2 * j - 1)) % m_hi
                total = (c_hi * prod_num) % m_hi
                total = ((total // (3 ** vden)) * inv_den_u) % m_sub
                if x % 2 == 1:
                    total = (-total) % m_sub
                gx = (total * pow(8, -x, m_sub)) % m_sub
                tm = (tm + coeff * gx) % m_sub
            dk = (dk + cm[m] * tm) % MOD_D
        return (yk + 27 * dk) % MOD_Y

    for kt in (74, 97, 119):
        check(f"sanity_k{kt}", eval_yk_fast(kt), y[kt])

    prev_base = {
        366: 100235919467075833071548708815571503176,
        367: 206352177741464024024937952181626160124,
        368: 143337797442635468854776269112775872540,
    }
    curr_base = {
        366: 987088895953151372968047970053871288782,
        367: 649778665984501793973187582800776052927,
        368: 586764285685673238803025899731925765343,
    }
    for k in (366, 367, 368):
        val = eval_yk_fast(k)
        check(f"y_{k}", val, curr_base[k])
        check(f"y_{k}_prev", val % MOD_PREV, prev_base[k])

    expected_tower = {
        62: (181060747142676144747959268469547715717, 796626736308594146377079468999835358401),
        63: (787097223301084875600871086448806531258, 270678720532444180558259376715393281615),
        64: (299267259554971992886884524368479763044, 518243303131780768169970761711269833564),
        65: (432477686064197331184095318752010389277, 1105829020062884315179585498581089856126),
        66: (32846406536521316292462935601418510578, 673351333998686983995490179829079466849),
        67: (1231740245119549360967360085053194146675, 640504927462165667703027244227660956271),
        68: (295617658828691846632166420412766595202, 739044147071729616580416051031916488005),
        69: (443426488243037769948249630619149892803, 443426488243037769948249630619149892803),
        70: (0, 0),
    }
    for m, (e1, e2_val) in expected_tower.items():
        k1 = (3 ** (m + 11) + 1) // 2 + 12395
        k2 = (3 ** (m + 12) + 1) // 2 + 71444
        check(f"tower_m{m}_k1", eval_yk_fast(k1), e1)
        check(f"tower_m{m}_k2", eval_yk_fast(k2), e2_val)

    print(f"passed={PASSED} failed={FAILED}")
    sys.exit(0 if FAILED == 0 else 1)


if __name__ == "__main__":
    main()
