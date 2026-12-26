"""Pure-integer and Fraction verifier for the hexacosic expansion modulo 3^81.

Checks the Catalan expansion entering the hexacosic window m = 26 (0/120
mismatches for m <= 26, 50/120 for m <= 25), the q_k valuation bound
v_3(q_k) >= k - 4 on [2, 120], Q_3(sigma)^26 mod 3, Q_81(sigma)^25 mod 81
(53/54 support, single gap [73]), boundary terms T_k and q_k for
71 <= k <= 82, the B = 3^17 factorial block engine (zero defect modulo
3^82 and 3^83, v_3(B*S_1) = 50, B^3*e_3 = 0 mod 3^83), the base block
m = 122 (y_366, y_367, y_368), and the twin repunit tower for 62 <= m <= 69
modulo 3^81.

CLI:
  (no args)       Run full verification (exit 0 on pass, 1 on fail).
  --skip-b        Run core verification without fast-engine base/tower checks.
  --negative      Run all 3 single-mutation tests (each exits non-zero; exit 1).
  --mutate {1,2,3} Run one single-mutation test (exit 1).
  Any other argument prints usage to stderr and exits 2.

Read-only, standard library only (fractions, sys), deterministic under
-I -B and -I -B -O.
"""

from fractions import Fraction
import sys

MOD_Y = 3 ** 81
MOD_D = 3 ** 78
MOD_PREV = 3 ** 80
MOD_CHK = 3 ** 82
MOD_CHK2 = 3 ** 83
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
    """Exact pure-integer Catalan number C_n = C(2n, n) / (n + 1)."""
    num = 1
    den = 1
    for i in range(1, n + 1):
        num *= n + i
        den *= i
    return num // (den * (n + 1))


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
    d = (85 // r_start) + 1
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


def run_suite(skip_b=False, mutate=0):
    global PASSED, FAILED
    PASSED = 0
    FAILED = 0

    check("MOD_Y", MOD_Y, 443426488243037769948249630619149892803)
    check("MOD_D", MOD_D, 16423203268260658146231467800709255289)
    check("MOD_PREV", MOD_PREV, 147808829414345923316083210206383297601)
    check("MOD_CHK", MOD_CHK, 1330279464729113309844748891857449678409)
    check("B_17", B_17, 129140163)

    S = hensel_S_mod(N_SERIES, MOD_Y)
    gamma = pow_gamma_series(1, N_SERIES, MOD_Y)
    T = [0] * (N_SERIES + 1)
    q = [0] * (N_SERIES + 1)
    for k in range(2, N_SERIES + 1):
        T[k] = (pow(3, k - 1, MOD_Y) * S[k] * INV2) % MOD_Y
        q[k] = ((T[k] // 27) * pow(2, -1, MOD_D)) % MOD_D

    min_q_slack = min(v3(q[k]) - (k - 4) for k in range(2, N_SERIES + 1) if q[k] != 0)
    check("qk_v3_ge_km4_slack", min_q_slack, 0)

    cm = {}
    for m in range(1, 29):
        sign = 1 if (m - 1) % 2 == 0 else -1
        cm[m] = (sign * pow(3, 3 * m - 3) * catalan(m - 1) * pow(pow(2, m - 1), -1, MOD_D)) % MOD_D
        if m <= 3:
            frac_c = Fraction(sign * (3 ** (3 * m - 3)) * catalan(m - 1), 2 ** (m - 1))
            check(f"catalan_frac_m{m}", (frac_c.numerator * pow(frac_c.denominator, -1, MOD_D)) % MOD_D, cm[m])

    check("c22_mod_3p78", cm[22], 4440560095335987383096493466976314035)
    check("c23_mod_3p78", cm[23], 8629304120343182778105634255292027373)
    check("c24_mod_3p78", cm[24], 8620867559196724074930829920079663956)
    check("c25_mod_3p78", cm[25], 6488179068942482230609962587934520608)
    check("c26_mod_3p78", cm[26], 10948802178840438764154311867139503526)
    check("c26_v3", v3(cm[26]), 77)
    check("c26_u3", (cm[26] // (3 ** 77)) % 3, 2)
    for m in (27, 28):
        check(f"c{m}_vanishes_mod_3p78", cm[m], 0)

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

    d_26 = [0] * (N_SERIES + 1)
    d_25 = [0] * (N_SERIES + 1)
    d_24 = [0] * (N_SERIES + 1)
    Q_pow = [0] * (N_SERIES + 1)
    Q_pow[0] = 1
    for m in range(1, 27):
        Q_pow = poly_mul(Q_pow, Q, N_SERIES, MOD_D)
        g_pow = pow_gamma_series(1 - 2 * m, N_SERIES, MOD_D)
        term_poly = poly_mul(Q_pow, g_pow, N_SERIES, MOD_D)
        for k in range(N_SERIES + 1):
            inc = (cm[m] * term_poly[k]) % MOD_D
            d_26[k] = (d_26[k] + inc) % MOD_D
            if m <= 25:
                d_25[k] = (d_25[k] + inc) % MOD_D
            if m <= 24:
                d_24[k] = (d_24[k] + inc) % MOD_D

    mm_26 = [k for k in range(N_SERIES) if (d_exact[k] - d_26[k]) % MOD_D != 0]
    mm_25 = [k for k in range(N_SERIES) if (d_exact[k] - d_25[k]) % MOD_D != 0]
    mm_24 = [k for k in range(N_SERIES) if (d_exact[k] - d_24[k]) % MOD_D != 0]
    check("hexacosic_mm_count", len(mm_26), 0)
    check("pentacosic_mm_count", len(mm_25), 51 if mutate == 1 else 50)
    check("pentacosic_mm_min", mm_25[0], 52)
    check("pentacosic_mm_max", mm_25[-1], 119)
    check("pentacosic_mm_split", tuple(sum(1 for k in mm_25 if k % 3 == r) for r in range(3)), (16, 18, 16))
    check("tetracosic_mm_count", len(mm_24), 70)
    by_v3 = {}
    for k in mm_24:
        vv = v3((d_exact[k] - d_24[k]) % MOD_D)
        by_v3.setdefault(vv, []).append(k)
    check("tetracosic_mm_v3_74_count", len(by_v3[74]), 32)
    check("tetracosic_mm_v3_75_count", len(by_v3[75]), 32)
    check("tetracosic_mm_v3_76_count", len(by_v3[76]), 5)
    check("tetracosic_mm_v3_77_count", len(by_v3[77]), 1)

    Q3_dict = {k: q[k] % 3 for k in range(2, N_SERIES + 1) if q[k] % 3 != 0}
    check("Q3_sigma", sorted(Q3_dict.items()), [(2, 1), (3, 2), (4, 2)])
    Q3_26 = poly_pow_dict(Q3_dict, 26, 3)
    ks3 = sorted(Q3_26.keys())
    span3 = list(range(ks3[0], ks3[-1] + 1))
    gaps3 = [k for k in span3 if k not in Q3_26]
    check("Q3_26_span_len", len(span3), 53)
    check("Q3_26_support_len", len(ks3), 41)
    check("Q3_26_gaps", gaps3, [55, 59, 63, 67, 71, 75, 81, 85, 89, 93, 97, 101])
    check("Q3_26_split_mod3", tuple(sum(1 for k in ks3 if k % 3 == r) for r in range(3)), (13, 14, 14))

    Q81_dict = {k: q[k] % 81 for k in range(2, N_SERIES + 1) if q[k] % 81 != 0}
    check("Q81_sigma", sorted(Q81_dict.items()), [(2, 10), (3, 47), (4, 47), (5, 51), (6, 54)])
    Q81_25 = poly_pow_dict(Q81_dict, 25, 81)
    ks81 = sorted(Q81_25.keys())
    span81 = list(range(ks81[0], ks81[-1] + 1))
    gaps81 = [k for k in span81 if k not in Q81_25]
    check("Q81_25_span_len", len(span81), 54)
    check("Q81_25_support_len", len(ks81), 53)
    check("Q81_25_gaps", gaps81, [74] if mutate == 2 else [73])
    check("Q81_25_split_mod3", tuple(sum(1 for k in ks81 if k % 3 == r) for r in range(3)), (18, 17, 18))
    v3s = [(k, v) for k, v in sorted(Q81_25.items()) if v3(v) == 3]
    check("Q81_25_v3_items", v3s, [(60, 27), (90, 54), (102, 54), (103, 27)])

    expected_boundary = {
        71: (80629141971337305219975889243811282139, 9704733892858797688300472590054836573),
        72: (283527417739574489697812207719971944532, 5250507735918046105515040883703184158),
        73: (25412034686691388736555686802743539048, 470593234938729421047327533384139612),
        74: (196132246438240452429480327397770612546, 3632078637745193563508894951810566899),
        75: (9935024199318175915621505212774734681, 8395583563747332330812428441331937546),
        76: (381383275896275283618041863372026039489, 15274254891468760251227620259095850598),
        77: (315690462823232651033115992169189018333, 14057721316042044832988252273858127984),
        78: (366784872991154698599169447549173368121, 15003914096929490158285538484598578906),
        79: (279194455560431188485934952612057339913, 13381869329693869600633047837614948754),
        80: (0, 0),
        81: (0, 0),
        82: (0, 0),
    }
    for k, (et, eq) in expected_boundary.items():
        check(f"T_{k}", T[k], et)
        check(f"q_{k}", q[k], eq)

    levels = lift_block_polys(7, 17, MOD_CHK2)
    B17, P0_17, F_17 = levels[17]
    BS1_17 = (B17 * F_17[1]) % MOD_CHK2
    B2e2_17 = (B17 * B17 * F_17[2]) % MOD_CHK2
    B3e3_17 = (B17 * B17 * B17 * F_17[3]) % MOD_CHK2
    check("B17_P0_mod_3p81", P0_17 % MOD_Y, 382164013860071223386031649416113819840)
    check("B17_BS1_mod_3p81", BS1_17 % MOD_Y, 24733251457642742876201876865588859662)
    check("B17_B2e2_mod_3p81", B2e2_17 % MOD_Y, 24733251457642742876201876865588859662)
    check("B17_BS1_v3", v3(BS1_17), 50)
    check("B17_B3e3_v3", v3(F_17[3]), 33)
    check("B17_B3e3_mod_3p83", B3e3_17, 0)
    check("B17_defect_mod_3p82", (BS1_17 - B2e2_17) % MOD_CHK, 0)
    check("B17_defect_mod_3p83", (BS1_17 - B2e2_17) % MOD_CHK2, 1 if mutate == 3 else 0)

    if skip_b:
        return PASSED, FAILED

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
    for m in range(1, 27):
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
        for m in range(1, 27):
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
        367: 58543348327118100708854741975242862523,
        368: 143337797442635468854776269112775872540,
    }
    curr_base = {
        366: 100235919467075833071548708815571503176,
        367: 206352177741464024024937952181626160124,
        368: 143337797442635468854776269112775872540,
    }
    for k in (366, 367, 368):
        val = eval_yk_fast(k)
        check(f"y_{k}", val, curr_base[k])
        check(f"y_{k}_prev", val % MOD_PREV, prev_base[k])

    expected_tower = {
        62: (181060747142676144747959268469547715717, 353200248065556376428829838380685465598),
        63: (343670735058047105652621455829656638455, 270678720532444180558259376715393281615),
        64: (299267259554971992886884524368479763044, 74816814888742998221721131092119940761),
        65: (432477686064197331184095318752010389277, 218976043576808775283086237342790070520),
        66: (32846406536521316292462935601418510578, 229924845755649214047240549209929574046),
        67: (344887268633473821070860823814894361069, 197078439219127897754777613608511063468),
        68: (295617658828691846632166420412766595202, 295617658828691846632166420412766595202),
        69: (0, 0),
    }
    for m, (e1, e2_val) in expected_tower.items():
        k1 = (3 ** (m + 11) + 1) // 2 + 12395
        k2 = (3 ** (m + 12) + 1) // 2 + 71444
        check(f"tower_m{m}_k1", eval_yk_fast(k1), e1)
        check(f"tower_m{m}_k2", eval_yk_fast(k2), e2_val)

    return PASSED, FAILED


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    skip_b = False
    negative = False
    mutate = 0

    i = 0
    while i < len(args):
        arg = args[i]
        if arg == "--skip-b":
            skip_b = True
        elif arg == "--negative":
            negative = True
        elif arg == "--mutate":
            if i + 1 >= len(args) or args[i + 1] not in ("1", "2", "3"):
                sys.stderr.write("Error: --mutate requires 1, 2, or 3\n")
                sys.exit(2)
            mutate = int(args[i + 1])
            i += 1
        else:
            sys.stderr.write(f"Error: unknown argument '{arg}'\n")
            sys.exit(2)
        i += 1

    if negative and (skip_b or mutate != 0):
        sys.stderr.write("Error: --negative cannot be combined with --skip-b or --mutate\n")
        sys.exit(2)

    if negative:
        all_caught = True
        for mut in (1, 2, 3):
            p, f = run_suite(skip_b=False, mutate=mut)
            print(f"passed={p} failed={f}")
            if f != 1:
                all_caught = False
        sys.exit(1 if all_caught else 2)

    p, f = run_suite(skip_b=skip_b, mutate=mutate)
    print(f"passed={p} failed={f}")
    sys.exit(0 if f == 0 else 1)


if __name__ == "__main__":
    main()
