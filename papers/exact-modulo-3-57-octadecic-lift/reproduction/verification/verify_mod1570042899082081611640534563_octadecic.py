#!/usr/bin/env python3
"""Read-only exact verifier for MOD1570042899082081611640534563-OCTADECIC (3^57).

Pure Python standard library only (fractions, math, sys).
Zero floats, zero asserts, zero eval/exec, zero file writes, dual-mode deterministic.
"""

from fractions import Fraction
import math
import sys

MOD_Y = 3 ** 57          # 1,570,042,899,082,081,611,640,534,563
MOD_D = 3 ** 54          # 58,149,737,003,040,059,690,390,169
MOD_PREV = 3 ** 56       # 523,347,633,027,360,537,213,511,521
MOD_CHK = 3 ** 59        # 14,130,386,091,738,734,504,764,811,067
INV2 = pow(2, -1, MOD_Y)
B = 3 ** 12
N_SERIES = 120

PASSED = 0
FAILED = 0


def check(label, got, expected):
    global PASSED, FAILED
    if got == expected:
        PASSED += 1
    else:
        FAILED += 1
        print(f"FAIL: {label} (got={got}, expected={expected})")


def v3(n):
    if n == 0:
        return 999
    n = abs(n)
    c = 0
    while n % 3 == 0:
        c += 1
        n //= 3
    return c


def catalan(j):
    return math.comb(2 * j, j) // (j + 1)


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
    P[0] = 20 % mod
    R = [0] * (N + 1)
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


def parse_args(argv):
    if len(argv) == 1:
        return None
    if len(argv) == 3 and argv[1] in ("--negative", "--mutate") and argv[2] in ("1", "2", "3"):
        return int(argv[2])
    sys.stderr.write("Usage: verify_mod1570042899082081611640534563_octadecic.py [--negative {1,2,3} | --mutate {1,2,3}]\n")
    sys.exit(2)


def main(mutate=None):
    check("MOD_Y", MOD_Y, 1570042899082081611640534563)
    check("MOD_D", MOD_D, 58149737003040059690390169)
    check("MOD_PREV", MOD_PREV, 523347633027360537213511521)
    check("MOD_CHK", MOD_CHK, 14130386091738734504764811067)

    S = hensel_S_mod(N_SERIES, MOD_Y)
    T = [0] * (N_SERIES + 1)
    q = [0] * (N_SERIES + 1)
    A = [0] * (N_SERIES + 1)
    A[0] = 1
    A[1] = INV2
    for k in range(2, N_SERIES + 1):
        T[k] = (pow(3, k - 1, MOD_Y) * S[k] * INV2) % MOD_Y
        A[k] = T[k]
        q[k] = ((T[k] // 27) * INV2) % MOD_D

    expected_T = {
        51: 1293652173820718364963988698,
        52: 936856873937867628345174945,
        53: 432892486578187111028460147,
        54: 135682719673760139277577061,
        55: 1162994740060801193807803380,
        56: 872246055045600895355852535,
        57: 1046695266054721074427023042,
        58: 0,
        59: 0,
    }
    expected_q = {
        51: 23956521737420710462296087,
        52: 46424069870739800740476102,
        53: 37091396030745717086462865,
        54: 31587511458441513905890956,
        55: 21536939630755577663107470,
        56: 45227573224586713092525687,
        57: 19383245667680019896796723,
        58: 0,
        59: 0,
    }
    for k, val in expected_T.items():
        check(f"T[{k}]", T[k], val)
        check(f"q[{k}]", q[k], expected_q[k])

    cm = {}
    for m in range(1, 22):
        Cj = catalan(m - 1)
        f_cat = Fraction((-1) ** (m - 1) * (3 ** (3 * m - 3)) * Cj, 2 ** (m - 1))
        cm[m] = (f_cat.numerator * pow(f_cat.denominator, -1, MOD_D)) % MOD_D
    check("v3_C17", v3(catalan(17)), 1)
    check("v3_C18", v3(catalan(18)), 1)
    check("v3_C19", v3(catalan(19)), 1)
    check("v3_C20", v3(catalan(20)), 1)
    check("c15_mod_D", cm[15], 22249913763936512195713314)
    check("c16_mod_D", cm[16], 8721131109738061078394136)
    check("c17_mod_D", cm[17], 5025285913842968121391743)
    check("c18_mod_D", cm[18], 12922163778453346597864482)
    check("c18_v3", v3(cm[18]), 52)
    check("c18_u3", (cm[18] // (3 ** 52)) % 3, 1 if mutate == 1 else 2)
    check("c18_u9", (cm[18] // (3 ** 52)) % 9, 2)
    check("c18_u27", (cm[18] // (3 ** 52)) % 27, 2)
    check("c19_mod_D", cm[19], 0)
    check("c20_mod_D", cm[20], 0)
    check("c21_mod_D", cm[21], 0)

    y = [0] * (N_SERIES + 1)
    y[0] = 1
    for k in range(1, N_SERIES + 1):
        conv = sum(y[i] * y[k - i] for i in range(1, k)) % MOD_Y
        y[k] = ((A[k] - conv) * INV2) % MOD_Y

    gamma = pow_gamma_series(1, N_SERIES, MOD_Y)
    d_direct = [(((y[k] - gamma[k]) % MOD_Y) // 27) for k in range(N_SERIES)]

    d_hept = [0] * N_SERIES
    d_oct = [0] * N_SERIES
    q_pow = [0] * (N_SERIES + 1)
    q_pow[0] = 1
    for m in range(1, 19):
        q_pow = poly_mul(q_pow, q, N_SERIES, MOD_D)
        g_exp = pow_gamma_series(1 - 2 * m, N_SERIES, MOD_D)
        t_m = poly_mul(q_pow, g_exp, N_SERIES, MOD_D)
        for k in range(N_SERIES):
            add = (cm[m] * t_m[k]) % MOD_D
            if m <= 17:
                d_hept[k] = (d_hept[k] + add) % MOD_D
            d_oct[k] = (d_oct[k] + add) % MOD_D

    mm_oct = [k for k in range(N_SERIES) if d_oct[k] != d_direct[k]]
    mm_hept = [k for k in range(N_SERIES) if d_hept[k] != d_direct[k]]
    check("octadecic_mismatches", len(mm_oct), 0)
    check("heptadecic_only_mismatches", len(mm_hept), 65 if mutate == 2 else 66)
    check("heptadecic_only_first", mm_hept[0], 36)
    check("mm_hept_split", (sum(k % 3 == 0 for k in mm_hept), sum(k % 3 == 1 for k in mm_hept), sum(k % 3 == 2 for k in mm_hept)), (22, 22, 22))

    Q9 = {k: q[k] % 9 for k in range(2, N_SERIES) if q[k] % 9 != 0}
    check("Q9_terms", sorted(Q9.items()), [(2, 1), (3, 2), (4, 2), (5, 6)])
    Q9_18 = poly_pow_dict(Q9, 18, 9)
    terms9 = sorted((k, v) for k, v in Q9_18.items() if k < N_SERIES)
    expected_Q9_18 = [(36, 1), (39, 3), (45, 1), (48, 6), (51, 3), (54, 5), (57, 6), (60, 6), (63, 8), (69, 6), (72, 1)]
    check("Q9_18_terms", terms9, expected_Q9_18)
    check("Q9_18_count", len(terms9), 11)
    check("Q9_18_max_shift", max(k for k, _ in terms9), 72)
    check("Q9_18_split", (sum(k % 3 == 0 for k, _ in terms9), sum(k % 3 == 1 for k, _ in terms9), sum(k % 3 == 2 for k, _ in terms9)), (11, 0, 0))
    check("Q9_18_res_counts", {r: sum(v == r for _, v in terms9) for r in range(1, 9) if any(v == r for _, v in terms9)}, {1: 3, 3: 2, 5: 1, 6: 4, 8: 1})

    # Block size B = 3^12: exact quadratic shift mod 3^59
    P0 = 1
    S1 = 0
    S2 = 0
    for j in range(1, B):
        if j % 3 == 0:
            continue
        P0 = (P0 * j) % MOD_CHK
        ij = pow(j, -1, MOD_CHK)
        S1 = (S1 + ij) % MOD_CHK
        S2 = (S2 + ij * ij) % MOD_CHK
    e2 = ((S1 * S1 - S2) * pow(2, -1, MOD_CHK)) % MOD_CHK
    PB_quad = (P0 * (1 + B * S1 + B * B * e2)) % MOD_CHK
    PB_direct = 1
    for j in range(1, B):
        if j % 3 == 0:
            continue
        PB_direct = (PB_direct * (B + j)) % MOD_CHK
    check("B12_P0_mod_3p57", P0 % MOD_Y, 20636373212924089573429577)
    check("B12_BS1_mod_3p57", (B * S1) % MOD_Y, 1365759555377182834430151855)
    check("B12_B2e2_mod_3p57", (B * B * e2) % MOD_Y, 1365759555377182834430151855)
    check("B12_BS1_minus_B2e2_mod_3p59", (B * S1 - B * B * e2) % MOD_CHK, 1 if mutate == 3 else 0)
    check("B12_PB_direct_vs_quad_mod_3p59", PB_direct, PB_quad)

    def u3_fact_mod_shifted(n, mod):
        res = 1
        p0_m = P0 % mod
        bs1_m = (B * S1) % mod
        b2e2_m = (B * B * e2) % mod
        while n > 0:
            qb, rem = divmod(n, B)
            if qb > 0:
                s_r = (qb * (qb - 1) // 2) % mod
                s_r2 = (qb * (qb - 1) * (2 * qb - 1) // 6) % mod
                shift = (1 + s_r * bs1_m + s_r2 * b2e2_m) % mod
                res = (res * pow(p0_m, qb, mod) * shift) % mod
            if rem > 0:
                base = qb * B
                for j in range(1, rem + 1):
                    if j % 3 != 0:
                        res = (res * (base + j)) % mod
            n //= 3
        return res

    def comb_window_mod(lo, hi, mod):
        def u3_and_v3(n):
            v = 0
            t = n // 3
            while t > 0:
                v += t
                t //= 3
            return v, u3_fact_mod_shifted(n, mod)

        vn, un = u3_and_v3(2 * lo)
        vd, ud = u3_and_v3(lo)
        out = {}
        for x in range(lo, hi + 1):
            val = vn - 2 * vd
            if val < 65:
                u = (un * pow((ud * ud) % mod, -1, mod)) % mod
                out[x] = (u * pow(3, val, mod)) % mod
            else:
                out[x] = 0
            if x < hi:
                for t in (2 * x + 1, 2 * x + 2):
                    w = t
                    while w % 3 == 0:
                        vn += 1
                        w //= 3
                    un = (un * w) % mod
                w = x + 1
                while w % 3 == 0:
                    vd += 1
                    w //= 3
                ud = (ud * w) % mod
        return out

    q_polys = {}
    max_shift = 0
    for m in range(1, 19):
        vv = v3(cm[m])
        m_sub = 3 ** (54 - vv)
        qd = {k: q[k] % m_sub for k in range(2, 58) if q[k] % m_sub != 0}
        qp = poly_pow_dict(qd, m, m_sub)
        q_polys[m] = (m_sub, qp)
        if qp:
            max_shift = max(max_shift, max(qp.keys()))
    check("q_polys_max_shift", max_shift, 72)

    def eval_yk_fast(k):
        lo = max(0, k - max_shift)
        d0 = 2 * k - 1
        vd0 = v3(d0)
        extra = max(3, vd0)
        mod_w = MOD_Y * (3 ** extra)
        cw = comb_window_mod(lo, k, mod_w)
        du0 = d0 // (3 ** vd0)
        gk = ((cw[k] // (3 ** vd0)) * pow(du0, -1, MOD_Y)) % MOD_Y
        if (k - 1) % 2 == 1:
            gk = (-gk) % MOD_Y
        yk = (gk * pow(8, -k, MOD_Y)) % MOD_Y
        dk = 0
        for m in range(1, 19):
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

    for kt in (70, 85, 119):
        check(f"sanity_k{kt}", eval_yk_fast(kt), y[kt])

    check("y_366", eval_yk_fast(366), 1027222692431326486695110871)
    check("y_367", eval_yk_fast(367), 863456712429800991095124255)
    check("y_368", eval_yk_fast(368), 1354173778071489865092772941)

    expected_tower = {
        31: (632892891672330661685038707, 369145640024102799627452001),
        32: (1241407123147171238225953005, 462605979009773212758178560),
        33: (985907327804731120243744674, 182224962052761973365998883),
        34: (182363814749969862549835104, 1023368012923795691542537914),
        35: (1022951454832172023991029251, 69981759392776148653455384),
        36: (71231433667647151307981373, 1360097620903753165680168411),
        37: (1356348598079140157716590444, 629835834534985337881098456),
        38: (641082903008824361771832357, 1250578294559207209637773758),
        39: (1216837089137690137965572055, 958393813568623206008282415),
        40: (1059617429833174421024887524, 264904357458293605256221881),
        41: (1531276407746721571846941117, 775329826707200795871868920),
        42: (116299474006080119380780338, 814096318042560835665462366),
        43: (1221144477063841253498193549, 697796844036480716284682028),
        44: (1046695266054721074427023042, 1046695266054721074427023042),
        45: (0, 0),
    }
    for m, (e1, e2_val) in expected_tower.items():
        k1 = (3 ** (m + 11) + 1) // 2 + 12395
        k2 = (3 ** (m + 12) + 1) // 2 + 71444
        check(f"tower_m{m}_k1", eval_yk_fast(k1), e1)
        check(f"tower_m{m}_k2", eval_yk_fast(k2), e2_val)

    print(f"passed={PASSED} failed={FAILED}")
    sys.exit(0 if FAILED == 0 else 1)


if __name__ == "__main__":
    main(parse_args(sys.argv))
