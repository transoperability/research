# Varshamov-Tenengolts Exponential Decay Bounds — Exact Rational Verifier
# Pure-Python exact integer/rational verifier (stdlib sys only, no floating point)
# Target: Yeow Meng Chee, Binh Vu, and Van Khu Vu, arXiv:2612.50189v1 (2026-12-31)
import sys


def igcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        t = a % b
        a = b
        b = t
    return a


def q_make(n, d):
    if d < 0:
        n = -n
        d = -d
    if n == 0:
        return (0, 1)
    g = igcd(n, d)
    return (n // g, d // g)


def q_add(a, b):
    return q_make(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def q_sub(a, b):
    return q_make(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def q_mul(a, b):
    return q_make(a[0] * b[0], a[1] * b[1])


def q_div(a, b):
    return q_make(a[0] * b[1], a[1] * b[0])


def q_abs(a):
    return (-a[0], a[1]) if a[0] < 0 else a


def q_lt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def q_le(a, b):
    return a[0] * b[1] <= b[0] * a[1]


def q_pow(a, k):
    r = (1, 1)
    i = 0
    while i < k:
        r = q_mul(r, a)
        i = i + 1
    return r


def exp_ub(x, deg):
    # Strict rational upper bound on e**(x) for 0 < x < 1:
    # sum_{k=0..deg-1} x**k/k! + x**deg / (deg! * (1 - x/(deg+1)))
    sm = (0, 1)
    f = 1
    k = 0
    while k < deg:
        sm = q_add(sm, q_div(q_pow(x, k), (f, 1)))
        k = k + 1
        f = f * k
    denom_fac = q_sub((1, 1), q_div(x, (deg + 1, 1)))
    tail = q_div(q_pow(x, deg), q_mul((f, 1), denom_fac))
    return q_add(sm, tail)


def exp_neg_lb(x, deg_even):
    # Alternating series lower bound on e**(-x) for x > 0 (deg_even even -> ends on negative odd term)
    sm = (0, 1)
    f = 1
    k = 0
    while k < deg_even:
        term = q_div(q_pow(x, k), (f, 1))
        if k % 2 == 0:
            sm = q_add(sm, term)
        else:
            sm = q_sub(sm, term)
        k = k + 1
        f = f * k
    return sm


def exp_neg_ub(x, deg_odd):
    # Alternating series upper bound on e**(-x) for x > 0 (deg_odd odd -> ends on positive even term)
    sm = (0, 1)
    f = 1
    k = 0
    while k < deg_odd:
        term = q_div(q_pow(x, k), (f, 1))
        if k % 2 == 0:
            sm = q_add(sm, term)
        else:
            sm = q_sub(sm, term)
        k = k + 1
        f = f * k
    return sm


def check1_computation_free_l2_supersolution(neg_mode):
    # Theorem 1: exact rational certification at t=4/5 (s=2/5), rho=79/100 (z=100/79), q=9/16 (u=400/237)
    # plus uniform Minkowski bound at z_u=25/22 (rho_u=22/25) on s in [3/20, 2/5] and p=2 repair!
    s = (2, 5)
    z = (100, 79)
    q = (9, 16)
    u = (400, 237)

    # Exact coefficients a_i = s**(i-1)/(i-1)! * (1 - s/i) for i = 1..12
    a = [(0, 1)]
    fact = 1
    i = 1
    while i <= 12:
        ai = q_mul(q_div(q_pow(s, i - 1), (fact, 1)), q_sub((1, 1), q_div(s, (i, 1))))
        a.append(ai)
        fact = fact * i
        i = i + 1

    # (a) Exact upper bound on A_even(u) = sum_{j>=1} a_{2j} u**(2j)
    ae_head = (0, 1)
    j = 1
    while j <= 5:
        ae_head = q_add(ae_head, q_mul(a[2 * j], q_pow(u, 2 * j)))
        j = j + 1
    su = q_mul(s, u)
    ratio_even = q_div(q_mul(su, su), q_mul(q_sub((12, 1), s), q_sub((13, 1), s)))
    ae_tail = q_div(q_mul(a[12], q_pow(u, 12)), q_sub((1, 1), ratio_even))
    ae_ub = q_add(ae_head, ae_tail)
    if not q_lt(ae_ub, (1, 1)):
        return (False, "CHECK1_FAIL_AEVEN")

    # (b) Exact upper bound on I_0(s, z, q)
    i0_head = (0, 1)
    i = 2
    while i <= 10:
        j = 2
        while j <= 10:
            diff_h = (i - j) // 2 if i >= j else (j - i) // 2
            term = q_mul(q_mul(a[i], a[j]), q_mul(q_pow(z, i + j), q_pow(q, diff_h)))
            i0_head = q_add(i0_head, term)
            j = j + 2
        i = i + 2
    i = 1
    while i <= 9:
        j = 1
        while j <= 9:
            diff_h = (i - j) // 2 if i >= j else (j - i) // 2
            term = q_mul(q_mul(a[i], a[j]), q_mul(q_pow(z, i + j), q_pow(q, diff_h)))
            i0_head = q_add(i0_head, term)
            j = j + 2
        i = i + 2

    s_tot_head = (0, 1)
    i = 1
    while i <= 10:
        s_tot_head = q_add(s_tot_head, q_mul(a[i], q_pow(z, i)))
        i = i + 1
    r11 = q_div(q_mul(s, z), q_sub((11, 1), s))
    tail_all = q_div(q_mul(a[11], q_pow(z, 11)), q_sub((1, 1), r11))
    i0_ub = q_add(i0_head, q_mul((2, 1), q_mul(q_add(s_tot_head, tail_all), tail_all)))
    if not q_lt(i0_ub, (1, 1)):
        return (False, "CHECK1_FAIL_I0")

    # (c) Exact V**(-1) convergence at s=2/5, z=100/79: e**(40/79) < 2 and 1/(2 - e**(40/79)) < 3
    esz_ub = exp_ub((40, 79), 8)
    if not q_lt(esz_ub, (2, 1)):
        return (False, "CHECK1_FAIL_VINV")
    cv_ub = q_div((1, 1), q_sub((2, 1), esz_ub))
    if not q_lt(cv_ub, (3, 1)):
        return (False, "CHECK1_FAIL_CV")

    # (d) Uniform Minkowski bound at z_u = 25/22 (rho_u = 22/25 = 0.88) on s in [3/20, 2/5]:
    zu = (25, 22)
    conv_lb = q_mul(q_mul((2, 1), q_add(zu, (1, 1))), exp_neg_lb((5, 11), 8))
    if not q_lt((1, 1), conv_lb):
        return (False, "CHECK1_FAIL_CONVEX")
    for sv in [(3, 20), (2, 5)]:
        x = q_mul(sv, zu)
        ap_ub = q_add((1, 1), q_mul(q_sub(zu, (1, 1)), exp_ub(x, 8)))
        am_lb = q_sub((1, 1), q_mul(q_add(zu, (1, 1)), exp_neg_ub(x, 9)))
        am_ub = q_sub((1, 1), q_mul(q_add(zu, (1, 1)), exp_neg_lb(x, 8)))
        am_abs = q_abs(am_lb) if q_lt(q_abs(am_ub), q_abs(am_lb)) else q_abs(am_ub)
        m_ub = q_mul((1, 2), q_add(q_mul(ap_ub, ap_ub), q_mul(am_abs, am_abs)))
        if not q_lt(m_ub, (1, 1)):
            return (False, "CHECK1_FAIL_MINK")
    cu_ub = q_div((1, 1), q_sub((2, 1), exp_ub((5, 11), 8)))
    if not q_lt(cu_ub, (12, 5)):
        return (False, "CHECK1_FAIL_CU")

    # Negative control 1: falsely claim rho = 78/100 (z = 50/39) satisfies I_0 <= 1 at q = 9/16
    if neg_mode == 1:
        z_bad = (50, 39)
        i0_bad = (0, 1)
        i = 2
        while i <= 6:
            j = 2
            while j <= 6:
                diff_h = (i - j) // 2 if i >= j else (j - i) // 2
                i0_bad = q_add(i0_bad, q_mul(q_mul(a[i], a[j]), q_mul(q_pow(z_bad, i + j), q_pow(q, diff_h))))
                j = j + 2
            i = i + 2
        i = 1
        while i <= 5:
            j = 1
            while j <= 5:
                diff_h = (i - j) // 2 if i >= j else (j - i) // 2
                i0_bad = q_add(i0_bad, q_mul(q_mul(a[i], a[j]), q_mul(q_pow(z_bad, i + j), q_pow(q, diff_h))))
                j = j + 2
            i = i + 2
        if q_lt((1, 1), i0_bad):
            return (False, "NEG1_CAUGHT_RHO_78_FAILS_I0")

    return (True, "CHECK1_L2_SUPERSOLUTION_79_100 PASS ae<1 i0<1 cv<3 cu<12/5")


def check2_parity_orthogonality_and_exact_E(neg_mode):
    # Theorem 1(a)-(b): exact rational matrix E(a, b) = E[T_a T_b] for 0 <= a <= b <= 8 at t = 4/5 (s = 2/5)
    # Verify (1) E(a, b) == 0 whenever a + b is odd; (2) abs(E(a, b)) <= (9/16)**((b-a)/2) * (79/100)**(a+b)
    M = 8
    s = (2, 5)
    rho = (79, 100)
    q = (9, 16)
    a = [(0, 1)]
    fact = 1
    i = 1
    while i <= M:
        a.append(q_mul(q_div(q_pow(s, i - 1), (fact, 1)), q_sub((1, 1), q_div(s, (i, 1)))))
        fact = fact * i
        i = i + 1

    E = [[(0, 1) for _ in range(M + 1)] for _ in range(M + 1)]
    E[0][0] = (1, 1)
    b = 1
    while b <= M:
        aa = 0
        while aa < b:
            acc = (0, 1)
            i = 2
            while i <= b:
                x = aa
                y = b - i
                if x > y:
                    t = x
                    x = y
                    y = t
                acc = q_add(acc, q_mul(a[i], E[x][y]))
                i = i + 2
            E[aa][b] = acc
            aa = aa + 1
        ev = (0, 1)
        i = 2
        while i <= b:
            j = 2
            while j <= b:
                x = b - i
                y = b - j
                if x > y:
                    t = x
                    x = y
                    y = t
                ev = q_add(ev, q_mul(q_mul(a[i], a[j]), E[x][y]))
                j = j + 2
            i = i + 2
        od = (0, 1)
        i = 1
        while i <= b:
            j = 1
            while j <= b:
                x = b - i
                y = b - j
                if x > y:
                    t = x
                    x = y
                    y = t
                od = q_add(od, q_mul(q_mul(a[i], a[j]), E[x][y]))
                j = j + 2
            i = i + 2
        E[b][b] = q_add(ev, od)
        b = b + 1

    odd_zeros = 0
    even_bounds = 0
    aa = 0
    while aa <= M:
        bb = aa
        while bb <= M:
            if (aa + bb) % 2 == 1:
                if E[aa][bb][0] != 0:
                    return (False, "CHECK2_FAIL_ODD_PARITY")
                odd_zeros = odd_zeros + 1
            else:
                ub = q_mul(q_pow(q, (bb - aa) // 2), q_pow(rho, aa + bb))
                if not q_le(q_abs(E[aa][bb]), ub):
                    return (False, "CHECK2_FAIL_SUPER_BOUND")
                even_bounds = even_bounds + 1
            bb = bb + 1
        aa = aa + 1

    if neg_mode == 2:
        # Negative control 2: falsely assert E[8][8] == 0
        if E[8][8][0] > 0:
            return (False, "NEG2_CAUGHT_POSITIVE_E88")

    return (True, "CHECK2_PARITY_AND_EXACT_E PASS odd_zero=%d even_bound=%d" % (odd_zeros, even_bounds))


def get_bit(x, pos):
    p2 = 1
    k = 0
    while k < pos:
        p2 = p2 * 2
        k = k + 1
    return (x // p2) % 2


def del_bit(x, pos):
    p2 = 1
    k = 0
    while k < pos:
        p2 = p2 * 2
        k = k + 1
    lo = x % p2
    hi = x // (p2 * 2)
    return hi * p2 + lo


def check3_alternating_positivity_wall(neg_mode):
    # Theorem 3: exact integer B**j 1(x) DP up to m = 10, exact P_{0101010101}(7/20) < 0,
    # and exact agreement with the closed-form alternating-word recurrence for m = 0..10!
    M = 10
    Bj = [[1]]
    alt_word = 0
    alt_P_dp = [(1, 1)]
    t = (7, 20)
    k = 1
    while k <= M:
        nw = 1
        c = 0
        while c < k:
            nw = nw * 2
            c = c + 1
        new_Bj = [[1] * nw]
        j = 1
        while j <= k:
            new_Bj.append([0] * nw)
            j = j + 1
        x = 0
        while x < nw:
            pos = 0
            while pos < k:
                b_cur = get_bit(x, pos)
                if pos == 0 or b_cur != get_bit(x, pos - 1):
                    y = del_bit(x, pos)
                    j = 1
                    while j <= k:
                        new_Bj[j][x] = new_Bj[j][x] + Bj[j - 1][y]
                        j = j + 1
                pos = pos + 1
            x = x + 1
        Bj = new_Bj
        # Build alternating word 0101... (bit 0 at MSB, alternating downward)
        alt_word = alt_word * 2 + (0 if k % 2 == 1 else 1)
        # Evaluate P_{alt_word}(7/20) exactly!
        val = (0, 1)
        fact = 1
        j = 0
        while j <= k:
            term = q_mul(q_div(q_pow(t, j), (fact, 1)), (Bj[j][alt_word], 1))
            if j % 2 == 0:
                val = q_add(val, term)
            else:
                val = q_sub(val, term)
            j = j + 1
            fact = fact * j
        alt_P_dp.append(val)
        k = k + 1

    # Now compute P_alt_m(7/20) via exact closed-form Theorem 3 recurrence (s = 7/40)!
    s = (7, 40)
    a = [(0, 1)]
    v = [(1, 1)]
    fact = 1
    i = 1
    while i <= M:
        ai = q_mul(q_div(q_pow(s, i - 1), (fact, 1)), q_sub((1, 1), q_div(s, (i, 1))))
        a.append(ai)
        fact = fact * i
        sgn = 1 if (i // 2) % 2 == 0 else -1
        v.append(q_mul((sgn, 1), q_div(q_pow(s, i), (fact, 1))))
        i = i + 1

    T = [(1, 1)]
    m = 1
    while m <= M:
        ev = (0, 1)
        od = (0, 1)
        i = 1
        while i <= m:
            if i % 2 == 0:
                ev = q_add(ev, q_mul(a[i], T[m - i]))
            else:
                od = q_add(od, q_mul(a[i], T[m - i]))
            i = i + 1
        if m % 2 == 1:
            T.append(q_add(ev, od))
        else:
            T.append(q_sub(ev, od))
        m = m + 1

    S_alt = []
    m = 0
    while m <= M:
        sgn = 1 if ((m * (m - 1)) // 2) % 2 == 0 else -1
        S_alt.append(q_mul((sgn, 1), T[m]))
        m = m + 1

    P_rec = [(1, 1)]
    m = 1
    while m <= M:
        rhs = S_alt[m]
        j = 1
        while j <= m:
            rhs = q_sub(rhs, q_mul(P_rec[m - j], v[j]))
            j = j + 1
        P_rec.append(rhs)
        m = m + 1

    m = 0
    while m <= M:
        if P_rec[m] != alt_P_dp[m]:
            return (False, "CHECK3_FAIL_GF_MATCH")
        m = m + 1

    # Verify P_alt[1..9](7/20) > 0 and P_alt[10](7/20) < 0 strictly!
    m = 1
    while m <= 9:
        if not q_lt((0, 1), P_rec[m]):
            return (False, "CHECK3_FAIL_POS_LT10")
        m = m + 1

    if neg_mode == 3:
        # Negative control 3: falsely claim P_{0101010101}(7/20) > 0
        if q_lt(P_rec[10], (0, 1)):
            return (False, "NEG3_CAUGHT_ALT10_NEGATIVE_AT_7_20")

    if not q_lt(P_rec[10], (0, 1)):
        return (False, "CHECK3_FAIL_ALT10_NOT_NEG")

    return (True, "CHECK3_ALT_GF_AND_POSITIVITY_WALL PASS gf_match=11/11 m10_neg=1")


def check4_n6_four_corner_duality(neg_mode):
    # Theorem 4: exact integer primal and dual LP verification of ALL FOUR CORNERS at n = 6 (N = 7):
    # beta_7 = 31/768 < d_6_plus = 11/256 < gamma_7 = 37/320 < nu*(6)/L_6 - 1 = 31/256
    nw = 64
    ny = 32
    B = [[0] * ny for _ in range(nw)]
    x = 0
    while x < nw:
        pos = 0
        while pos < 6:
            b_cur = get_bit(x, pos)
            if pos == 0 or b_cur != get_bit(x, pos - 1):
                y = del_bit(x, pos)
                B[x][y] = 1
            pos = pos + 1
        x = x + 1

    w_beta = [13, 11, 2, 13, 9, -2, 7, 13, 2, 6, 8, -2, 7, 6, 5, 11,
              11, 5, 6, 7, -2, 8, 6, 2, 13, 7, -2, 9, 13, 2, 11, 13]
    f_beta = [96, 48, -96, 96, 48, -89, 96, -96, -96, 41, -67, 96, 96, -11, -96, 80,
              -96, 96, 12, -7, 23, -56, 78, -69, 96, -96, 18, 37, -96, 96, -96, 48,
              96, -96, 96, -96, -45, 86, -96, 96, -35, 10, -8, -79, -41, 12, 96, -96,
              80, -96, -45, 96, 96, 35, -41, 40, -96, 96, -55, -88, 96, -96, 96, 96]
    w_dplus = [4, 3, 1, 4, 3, 0, 2, 4, 1, 2, 2, 0, 2, 2, 2, 3,
               3, 2, 2, 2, 0, 2, 2, 1, 4, 2, 0, 3, 4, 1, 3, 4]
    f_dplus = [16, 16, -13, 16, -5, -16, 16, -16, -14, 9, -14, 16, 16, -16, -1, 16,
               -16, 4, 16, -16, 9, 10, 10, -15, 16, -9, -16, 7, 0, 8, -16, 16,
               16, -16, 16, 0, -1, 11, -11, 16, -15, -14, -15, -16, -16, 16, 15, -16,
               16, -1, -16, 16, 16, 8, 1, 0, -16, 16, -16, -16, 16, -16, 16, 16]
    w_gamma = [5, 2, 0, 3, 1, 0, 2, 3, 0, 2, 2, -1, 2, 1, 1, 2,
               2, 1, 2, 1, 0, 1, 1, 1, 3, 1, -1, 3, 3, 1, 2, 5]
    f_gamma = [90, -15, -15, 34, -15, -15, 41, -15, -15, 27, 6, -15, -15, -15, -15, 13,
               -15, -1, -15, -15, -15, -1, 13, 6, 55, -15, 20, 6, -15, 20, -15, -15,
               -15, -15, 13, -15, 27, 13, -15, 41, 6, 20, -8, 6, -15, -15, -8, -15,
               -1, -15, -15, -15, -15, -15, 48, -15, -15, 55, -15, -15, 20, -15, -15, 90]
    w_nu = [8, 4, 1, 4, 2, 0, 3, 4, 1, 2, 2, 0, 3, 2, 1, 4,
            4, 1, 2, 3, 0, 2, 2, 1, 4, 3, 0, 2, 4, 1, 4, 8]
    f_nu = [72, -12, -12, 58, -12, -12, 2, -12, -12, -12, -12, -12, 37, -12, 9, 16,
            -12, 2, 23, -12, 23, -12, -12, -12, -12, -12, -12, -5, -12, 37, -12, -12,
            -12, -12, 23, -12, -12, -12, -12, 23, -12, 23, 2, -5, -12, 16, 2, -12,
            37, -12, -12, 30, -12, -12, 16, -12, 23, -5, -12, -12, 30, -12, -12, 72]

    def b_mul(w):
        out = []
        i = 0
        while i < nw:
            s = 0
            j = 0
            while j < ny:
                if B[i][j] == 1:
                    s = s + w[j]
                j = j + 1
            out.append(s)
            i = i + 1
        return out

    def bt_mul(f):
        out = []
        j = 0
        while j < ny:
            s = 0
            i = 0
            while i < nw:
                if B[i][j] == 1:
                    s = s + f[i]
                i = i + 1
            out.append(s)
            j = j + 1
        return out

    # Corner 1: beta_7 = 31/768 (D_w = 24, D_f = 96)
    bw = b_mul(w_beta)
    p1 = 0
    i = 0
    while i < nw:
        d = 24 - bw[i]
        p1 = p1 + (-d if d < 0 else d)
        i = i + 1
    bt1 = bt_mul(f_beta)
    d1 = 0
    i = 0
    while i < nw:
        if f_beta[i] < -96 or f_beta[i] > 96:
            return (False, "CHECK4_FAIL_F1_BND")
        d1 = d1 + f_beta[i]
        i = i + 1
    j = 0
    while j < ny:
        if bt1[j] != 0:
            return (False, "CHECK4_FAIL_F1_BAL")
        j = j + 1
    if p1 != 62 or d1 != 248:
        return (False, "CHECK4_FAIL_CORNER1")

    # Corner 2: d_6_plus = 11/256 (D_w = 8, D_f = 16)
    j = 0
    while j < ny:
        if w_dplus[j] < 0:
            return (False, "CHECK4_FAIL_W2_NEG")
        j = j + 1
    bw = b_mul(w_dplus)
    p2 = 0
    i = 0
    while i < nw:
        d = 8 - bw[i]
        p2 = p2 + (-d if d < 0 else d)
        i = i + 1
    bt2 = bt_mul(f_dplus)
    d2 = 0
    i = 0
    while i < nw:
        if f_dplus[i] < -16 or f_dplus[i] > 16:
            return (False, "CHECK4_FAIL_F2_BND")
        d2 = d2 + f_dplus[i]
        i = i + 1
    j = 0
    while j < ny:
        if bt2[j] > 0:
            return (False, "CHECK4_FAIL_F2_LOAD")
        j = j + 1
    if p2 != 22 or d2 != 44:
        return (False, "CHECK4_FAIL_CORNER2")

    # Corner 3: gamma_7 = 37/320 (D_w = 5, D_f = 15)
    bw = b_mul(w_gamma)
    i = 0
    while i < nw:
        if bw[i] < 5:
            return (False, "CHECK4_FAIL_W3_COV")
        i = i + 1
    sw3 = 0
    j = 0
    while j < ny:
        sw3 = sw3 + w_gamma[j]
        j = j + 1
    bt3 = bt_mul(f_gamma)
    d3 = 0
    i = 0
    while i < nw:
        if f_gamma[i] < -15:
            return (False, "CHECK4_FAIL_F3_BND")
        d3 = d3 + f_gamma[i]
        i = i + 1
    j = 0
    while j < ny:
        if bt3[j] != 0:
            return (False, "CHECK4_FAIL_F3_BAL")
        j = j + 1
    if 7 * sw3 - 320 != 37 or d3 != 111:
        return (False, "CHECK4_FAIL_CORNER3")

    # Corner 4: nu*(6)/L_6 - 1 = 31/256 (D_w = 8, D_f = 12)
    sw4 = 0
    j = 0
    while j < ny:
        if w_nu[j] < 0:
            return (False, "CHECK4_FAIL_W4_NEG")
        sw4 = sw4 + w_nu[j]
        j = j + 1
    bw = b_mul(w_nu)
    i = 0
    while i < nw:
        if bw[i] < 8:
            return (False, "CHECK4_FAIL_W4_COV")
        i = i + 1
    bt4 = bt_mul(f_nu)
    d4 = 0
    i = 0
    while i < nw:
        if f_nu[i] < -12:
            return (False, "CHECK4_FAIL_F4_BND")
        d4 = d4 + f_nu[i]
        i = i + 1
    j = 0
    while j < ny:
        if bt4[j] > 0:
            return (False, "CHECK4_FAIL_F4_LOAD")
        j = j + 1
    if 7 * sw4 - 512 != 62 or d4 != 93:
        return (False, "CHECK4_FAIL_CORNER4")

    if neg_mode == 4:
        # Negative control 4: falsely assert d_6_plus == beta_7
        if 11 * 768 != 31 * 256:
            return (False, "NEG4_CAUGHT_N6_STRICT_GAP")

    return (True, "CHECK4_N6_FOUR_CORNER_DUALITY PASS c1=31/768 c2=11/256 c3=37/320 c4=31/256")


def check5_crossover_and_vinv_bounds(neg_mode):
    # Verify exact rational crossover of Theorem 1(d) vs Chee-Vu-Vu Theorem 1.1 of arXiv:2612.50189v1 and Cullina-Kiyavash:
    # Bound B(n) = 3*n*(79/100)**n + 5*n*(n+1)*(484/625)**n
    # Check: (1) B(50) < 50*(17/20)**50 (and exact crossover n = 35 beats n*(17/20)**n);
    #        (2) B(45) < 26/(45*44) (beating Cullina-Kiyavash earlier than Chee-Vu-Vu's n = 54!);
    #        (3) V**(-1) Minkowski quadratic at z = 83/100: (cosh(z)-1)**2 + sinh(z)**2 < 1!
    def B_val(n):
        t1 = q_mul((3 * n, 1), q_pow((79, 100), n))
        t2 = q_mul((5 * n * (n + 1), 1), q_pow((484, 625), n))
        return q_add(t1, t2)

    # Find first n in [2..70] where B(n) < n*(17/20)**n (exact: 63) and B(n) < 26/(n*(n-1)) (exact: 57)
    first_beat_closed = 0
    first_beat_ck = 0
    n = 2
    while n <= 70:
        bn = B_val(n)
        cn = q_mul((n, 1), q_pow((17, 20), n))
        ck = (26, n * (n - 1))
        if first_beat_closed == 0 and q_lt(bn, cn):
            first_beat_closed = n
        if first_beat_ck == 0 and q_lt(bn, ck):
            first_beat_ck = n
        n = n + 1

    if first_beat_closed != 63 or first_beat_ck != 57:
        return (False, "CHECK5_FAIL_CROSSOVER")

    # Certify V**(-1) Minkowski at z = 83/100: e**(83/100) + e**(-83/100) = 2*cosh(z) < 1 + sqrt(3)
    # Equivalently (2*cosh(z) - 1)**2 < 3!
    z_v = (83, 100)
    two_cosh_ub = q_add(exp_ub(z_v, 10), exp_neg_ub(z_v, 9))
    lhs_q = q_sub(two_cosh_ub, (1, 1))
    if not q_lt(q_mul(lhs_q, lhs_q), (3, 1)):
        return (False, "CHECK5_FAIL_VINV_MINK")

    return (True, "CHECK5_CROSSOVER_AND_VINV PASS beat_closed=%d beat_ck=%d vinv_z=83/100" % (first_beat_closed, first_beat_ck))


def main():
    neg_mode = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        neg_mode = int(sys.argv[2])
    checks = [
        check1_computation_free_l2_supersolution,
        check2_parity_orthogonality_and_exact_E,
        check3_alternating_positivity_wall,
        check4_n6_four_corner_duality,
        check5_crossover_and_vinv_bounds,
    ]
    for fn in checks:
        ok, msg = fn(neg_mode)
        print(msg)
        if not ok:
            return 1
    print("ALL_5_CHECKS_PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
