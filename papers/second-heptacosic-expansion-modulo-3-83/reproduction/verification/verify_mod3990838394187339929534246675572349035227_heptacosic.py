"""Pure-integer and Fraction verifier for the heptacosic expansion modulo 3^83.

Checks the 3-adic lift of Q_9(sigma)^27 mod 9 (5 terms on [54,108]),
Q_27(sigma)^26 mod 27 (53/55 on [52,106], reducing gaps from 4 to 2: [81,85]),
complete 55/55 full support of Q_729(sigma)^25 mod 729 (k=73 at 405=5*3^4),
boundary terms T_k and q_k for 73 <= k <= 84, the B = 3^17 block engine
(zero defect modulo 3^84, first nonzero defect 2*3^84 modulo 3^85),
the base block m = 122 (y_366, y_367, y_368), the twin repunit tower
for 62 <= m <= 71 modulo 3^83, the repaired Frobenius/binomial sublattice
identity Q_9^27 == A^27 (mod 9), and the next-layer support profiles
Q_27^27 (mod 27) and Q_81^26 (mod 81).

Read-only, pure stdlib only (fractions, sys); zero math/floats/asserts/eval/exec/file writes.
Deterministic under -I -B and -I -B -O.

CLI flags:
  --skip-b        Skip the B = 3^17 sub-block and twin-repunit tower checks.
  --negative      Run an explicit negative sanity check (expects rc=1, failed=1).
  --mutate {1,2,3} Run single-defect mutation tests (expects rc=1, failed=1):
                    1: perturb Q_9^27 expected item (54, 1) -> (54, 2)
                    2: perturb B_17 defect expected value mod 3^85 by +1
                    3: perturb tower m=70 k1 expected value by +1
"""

from fractions import Fraction
import sys

MOD_Y = 3 ** 83
MOD_D = 3 ** 80
MOD_PREV = 3 ** 82
MOD_CHK = 3 ** 84
MOD_CHK2 = 3 ** 85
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
    c = 1
    for i in range(n):
        c = c * (2 * (2 * i + 1)) // (i + 2)
    return c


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
    return [((P[k] + 2 * rho[k]) * inv4) % mod for k in range(N + 1)]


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
    d = (88 // r_start) + 1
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
    skip_b = False
    negative = False
    mutate = 0
    i = 0
    while i < len(argv):
        arg = argv[i]
        if arg == "--skip-b":
            skip_b = True
        elif arg == "--negative":
            negative = True
        elif arg == "--mutate":
            if i + 1 >= len(argv) or argv[i + 1] not in ("1", "2", "3"):
                print(f"ERROR: --mutate requires 1, 2, or 3", file=sys.stderr)
                sys.exit(2)
            mutate = int(argv[i + 1])
            i += 1
        else:
            print(f"ERROR: unknown argument: {arg}", file=sys.stderr)
            sys.exit(2)
        i += 1
    return skip_b, negative, mutate


def main():
    skip_b, negative, mutate = parse_args(sys.argv[1:])

    check("MOD_Y", MOD_Y, 3990838394187339929534246675572349035227)
    check("MOD_D", MOD_D, 147808829414345923316083210206383297601)
    check("MOD_PREV", MOD_PREV, 1330279464729113309844748891857449678409)
    check("MOD_CHK", MOD_CHK, 11972515182562019788602740026717047105681)
    check("MOD_CHK2", MOD_CHK2, 35917545547686059365808220080151141317043)
    check("B_17", B_17, 129140163)

    S = hensel_S_mod(N_SERIES, MOD_Y)
    gamma = pow_gamma_series(1, N_SERIES, MOD_Y)
    T = [0] * (N_SERIES + 1)
    q = [0] * (N_SERIES + 1)
    t_rem27 = 0
    for k in range(2, N_SERIES + 1):
        T[k] = (pow(3, k - 1, MOD_Y) * S[k] * INV2) % MOD_Y
        t_rem27 += T[k] % 27
        q[k] = ((T[k] // 27) * pow(2, -1, MOD_D)) % MOD_D
    check("T_div_27_exact", t_rem27, 0)

    cm = {}
    for m in range(1, 29):
        sign = 1 if (m - 1) % 2 == 0 else -1
        cm[m] = (sign * pow(3, 3 * m - 3) * catalan(m - 1) * pow(pow(2, m - 1), -1, MOD_D)) % MOD_D
        if m <= 3:
            frac_c = Fraction(sign * (3 ** (3 * m - 3)) * catalan(m - 1), 2 ** (m - 1))
            check(f"catalan_frac_m{m}", (frac_c.numerator * pow(frac_c.denominator, -1, MOD_D)) % MOD_D, cm[m])

    check("c25_mod_3p80", cm[25], 88604195410245772961767301591480797053)
    check("c26_mod_3p80", cm[26], 10948802178840438764154311867139503526)
    check("c27_mod_3p80", cm[27], 32846406536521316292462935601418510578)
    check("c27_v3", v3(cm[27]), 78)
    check("c27_u3", (cm[27] // (3 ** 78)) % 3, 3 if negative else 2)
    check("c28_vanishes_mod_3p80", cm[28], 0)

    Q = [0] * (N_SERIES + 1)
    for k in range(2, N_SERIES + 1):
        Q[k] = q[k]
    A_ser = [0] * (N_SERIES + 1)
    A_ser[0] = 1
    A_ser[1] = INV2
    for k in range(2, N_SERIES + 1):
        A_ser[k] = (54 * Q[k]) % MOD_Y
    y = [0] * (N_SERIES + 1)
    y[0] = 1
    for k in range(1, N_SERIES + 1):
        conv = sum(y[i] * y[k - i] for i in range(1, k)) % MOD_Y
        y[k] = ((A_ser[k] - conv) * INV2) % MOD_Y

    rem27 = sum(((y[k] - gamma[k]) % MOD_Y) % 27 for k in range(N_SERIES + 1))
    check("y_minus_gamma_div_27_exact", rem27, 0)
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
    check("hexacosic_mm_count", len(mm_26), 54)
    check("hexacosic_mm_min", mm_26[0], 54)
    check("hexacosic_mm_max", mm_26[-1], 119)
    check("hexacosic_mm_split", tuple(sum(1 for k in mm_26 if k % 3 == r) for r in range(3)), (18, 18, 18))
    check("pentacosic_mm_count", len(mm_25), 65)

    # Finite truncation valuation checks
    check("v3_q6_ge_3", v3(q[6]) >= 3, True)
    check("v3_q9_ge_6", v3(q[9]) >= 6, True)

    Q9_dict = {k: q[k] % 9 for k in range(2, 10) if q[k] % 9 != 0}
    Q9_27 = poly_pow_dict(Q9_dict, 27, 9)
    ks9 = sorted(Q9_27.keys())
    span9 = list(range(ks9[0], ks9[-1] + 1))
    gaps9 = [k for k in span9 if k not in Q9_27]
    exp_q9_items = [(54, 2 if mutate == 1 else 1), (63, 6), (81, 5), (99, 6), (108, 8)]
    check("Q9_27_span_len", len(span9), 55)
    check("Q9_27_items", sorted(Q9_27.items()), exp_q9_items)
    check("Q9_27_split_mod3", tuple(sum(1 for k in ks9 if k % 3 == r) for r in range(3)), (5, 0, 0))
    check("Q9_27_gaps_count", len(gaps9), 50)

    # Repaired Frobenius/binomial sublattice identity
    A_dict = {2: 1, 3: 2, 4: 2}
    A3_mod9 = poly_pow_dict(A_dict, 3, 9)
    check("A3_mod9_items", sorted(A3_mod9.items()), [(6, 1), (7, 6), (9, 5), (11, 6), (12, 8)])
    check("Q9_27_eq_A27_mod9", sorted(Q9_27.items()), sorted(poly_pow_dict(A_dict, 27, 9).items()))

    Q27_dict = {k: q[k] % 27 for k in range(2, 10) if q[k] % 27 != 0}
    Q27_26 = poly_pow_dict(Q27_dict, 26, 27)
    ks27 = sorted(Q27_26.keys())
    span27 = list(range(ks27[0], ks27[-1] + 1))
    gaps27 = [k for k in span27 if k not in Q27_26]
    check("Q27_26_span_len", len(span27), 55)
    check("Q27_26_support_len", len(ks27), 53)
    check("Q27_26_gaps", gaps27, [81, 85])
    check("Q27_26_split_mod3", tuple(sum(1 for k in ks27 if k % 3 == r) for r in range(3)), (17, 18, 18))
    v2_27 = [(k, v) for k, v in sorted(Q27_26.items()) if v3(v) == 2]
    check("Q27_26_v2_items", v2_27, [(89, 18), (93, 9), (106, 9)])

    Q729_dict = {k: q[k] % 729 for k in range(2, 10) if q[k] % 729 != 0}
    Q729_25 = poly_pow_dict(Q729_dict, 25, 729)
    ks729 = sorted(Q729_25.keys())
    span729 = list(range(ks729[0], ks729[-1] + 1))
    gaps729 = [k for k in span729 if k not in Q729_25]
    check("Q729_25_span_len", len(span729), 55)
    check("Q729_25_full_support", len(ks729), 55)
    check("Q729_25_gaps", gaps729, [])
    check("Q729_25_k73_val", Q729_25[73], 405)
    check("Q729_25_k73_v3", v3(Q729_25[73]), 4)

    # Next-layer (M_Y = 3^84) support gift checks
    Q27_27 = poly_pow_dict({k: q[k] % 27 for k in range(2, 12) if q[k] % 27 != 0}, 27, 27)
    check("Q27_27_len_mod27", len(Q27_27), 17)
    check("Q27_27_all_div3", all(k % 3 == 0 for k in Q27_27), True)
    Q81_26 = poly_pow_dict({k: q[k] % 81 for k in range(2, 12) if q[k] % 81 != 0}, 26, 81)
    check("Q81_26_full_56", sum(1 for k in range(52, 108) if k in Q81_26), 56)
    check("Q81_26_k81_k85", (Q81_26.get(81), Q81_26.get(85)), (54, 54))

    expected_boundary = {
        73: (1799117987658842468529554209279343110260, 33316999771460045713510263134802650190),
        74: (1082985222924315992325979588636070398152, 20055281906005851709740362752519822188),
        75: (9935024199318175915621505212774734681, 74088396636789964915738299644168958702),
        76: (3485368693597539673255789277706075289110, 64543864696250734689922023661223616465),
        77: (315690462823232651033115992169189018333, 79750534389084677417914123476695149140),
        78: (1253637849477230238495668708787473153727, 97119930438232780889442877488144855351),
        79: (2939753385018657808175432736326956696731, 128344292207518476624253322442579735777),
        80: (2660558929458226619689497783714899356818, 49269609804781974438694403402127765867),
        81: (0, 0),
        82: (0, 0),
        83: (2660558929458226619689497783714899356818, 49269609804781974438694403402127765867),
        84: (0, 0),
    }
    for k, (et, eq) in expected_boundary.items():
        check(f"T_{k}", T[k], et)
        check(f"q_{k}", q[k], eq)

    if skip_b:
        print(f"passed={PASSED} failed={FAILED} SKIPPED_B=1")
        sys.exit(0 if FAILED == 0 else 1)

    levels = lift_block_polys(7, 17, MOD_CHK2)
    B17, P0_17, F_17 = levels[17]
    BS1_17 = (B17 * F_17[1]) % MOD_CHK2
    B2e2_17 = (B17 * B17 * F_17[2]) % MOD_CHK2
    check("B17_P0_mod_3p83", P0_17 % MOD_Y, 825590502103108993334281280035263712643)
    check("B17_BS1_mod_3p83", BS1_17 % MOD_Y, 468159739700680512824451507484738752465)
    check("B17_B2e2_mod_3p83", B2e2_17 % MOD_Y, 468159739700680512824451507484738752465)
    check("B17_defect_mod_3p84", (BS1_17 - B2e2_17) % MOD_CHK, 0)
    exp_defect = 23945030365124039577205480053434094211363 if mutate == 2 else 23945030365124039577205480053434094211362
    check("B17_defect_mod_3p85", (BS1_17 - B2e2_17) % MOD_CHK2, exp_defect)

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

    for kt in (75, 98, 119):
        check(f"sanity_k{kt}", eval_yk_fast(kt), y[kt])

    prev_base = {
        366: 987088895953151372968047970053871288782,
        367: 649778665984501793973187582800776052927,
        368: 586764285685673238803025899731925765343,
    }
    curr_base = {
        366: 2317368360682264682812796861911320967191,
        367: 3310337595442728413662685366515675409745,
        368: 586764285685673238803025899731925765343,
    }
    for k in (366, 367, 368):
        val = eval_yk_fast(k)
        check(f"y_{k}", val, curr_base[k])
        check(f"y_{k}_prev", val % MOD_PREV, prev_base[k])

    expected_tower = {
        62: (181060747142676144747959268469547715717, 3457185665766820766066577252714734715219),
        63: (3447656152759311495290368870163705888076, 1600958185261557490403008268572842960024),
        64: (1629546724284085302731633416225929441453, 3178802232590007387859468545426169190382),
        65: (3093036615522423950873593102466909746095, 2436108484791997625024334390438539534535),
        66: (2693405335994747935981960719316317867396, 673351333998686983995490179829079466849),
        67: (3892299174577775980656857868768093503493, 1970784392191278977547776136085110634680),
        68: (295617658828691846632166420412766595202, 2069323611800842926425164942889366166414),
        69: (3103985417701264389637747414334049249621, 1773705952972151079792998522476599571212),
        70: (2660558929458226619689497783714899356818, 2660558929458226619689497783714899356818),
        71: (0, 0),
    }
    for m, (e1, e2_val) in expected_tower.items():
        k1 = (3 ** (m + 11) + 1) // 2 + 12395
        k2 = (3 ** (m + 12) + 1) // 2 + 71444
        exp1 = e1 + 1 if (mutate == 3 and m == 70) else e1
        check(f"tower_m{m}_k1", eval_yk_fast(k1), exp1)
        check(f"tower_m{m}_k2", eval_yk_fast(k2), e2_val)

    print(f"passed={PASSED} failed={FAILED}")
    sys.exit(0 if FAILED == 0 else 1)


if __name__ == "__main__":
    main()
