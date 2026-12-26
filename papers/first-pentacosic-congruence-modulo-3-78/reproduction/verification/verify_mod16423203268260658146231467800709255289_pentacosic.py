"""Exact 3-adic verifier for MOD16423203268260658146231467800709255289-PENTACOSIC.

Certifies the first level of the pentacosic window (m = 25) at precision
3^78 = 16423203268260658146231467800709255289 (M_D = 3^75, mod 3 for c_25
and mod 81 closure of c_24), using the division-free 3-adic polynomial
shift-lifting engine at B = 3^16 (exactness ceiling v_3 = 79).

Pure Python standard library (fractions, math, sys). Read-only, zero floats,
zero asserts, deterministic across standard and -O modes.
"""

from fractions import Fraction
import math
import sys

MOD_Y = 3 ** 78
MOD_D = 3 ** 75
MOD_PREV = 3 ** 77
MOD_CHK = 3 ** 79
N_SERIES = 120
INV2 = pow(2, -1, MOD_Y)
B = 3 ** 16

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
        n //= 3
        c += 1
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
    d = (84 // r_start) + 1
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


def main():
    check("MOD_Y", MOD_Y, 16423203268260658146231467800709255289)
    check("MOD_D", MOD_D, 608266787713357709119683992618861307)
    check("MOD_PREV", MOD_PREV, 5474401089420219382077155933569751763)
    check("MOD_CHK", MOD_CHK, 49269609804781974438694403402127765867)
    check("B_16", B, 43046721)

    S = hensel_S_mod(N_SERIES, MOD_Y)
    gamma = pow_gamma_series(1, N_SERIES, MOD_Y)
    T = [0] * (N_SERIES + 1)
    q = [0] * (N_SERIES + 1)
    for k in range(2, N_SERIES + 1):
        T[k] = (pow(3, k - 1, MOD_Y) * S[k] * INV2) % MOD_Y
        q[k] = ((T[k] // 27) * pow(2, -1, MOD_D)) % MOD_D

    cm = {}
    for m in range(1, 29):
        sign = 1 if (m - 1) % 2 == 0 else -1
        cm[m] = (sign * pow(3, 3 * m - 3) * catalan(m - 1) * pow(pow(2, m - 1), -1, MOD_D)) % MOD_D
        if m <= 3:
            frac_c = Fraction(sign * (3 ** (3 * m - 3)) * catalan(m - 1), 2 ** (m - 1))
            check(f"catalan_frac_m{m}", (frac_c.numerator * pow(frac_c.denominator, -1, MOD_D)) % MOD_D, cm[m])

    check("c22_mod_3p75", cm[22], 182692581342483419258705518644284886)
    check("c23_mod_3p75", cm[23], 113569092356174850430058358627969075)
    check("c24_mod_3p75", cm[24], 105132531209716147255254023415605658)
    check("c24_v3", v3(cm[24]), 71)
    check("c24_u81", (cm[24] // (3 ** 71)) % 81, 14)
    check("c25_mod_3p75", cm[25], 405511191808905139413122661745907538)
    check("c25_v3", v3(cm[25]), 74)
    check("c25_u3", (cm[25] // (3 ** 74)) % 3, 2)
    for m in (26, 27, 28):
        check(f"c{m}_vanishes_mod_3p75", cm[m], 0)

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

    d_25 = [0] * (N_SERIES + 1)
    d_24 = [0] * (N_SERIES + 1)
    Q_pow = [0] * (N_SERIES + 1)
    Q_pow[0] = 1
    for m in range(1, 26):
        Q_pow = poly_mul(Q_pow, Q, N_SERIES, MOD_D)
        g_pow = pow_gamma_series(1 - 2 * m, N_SERIES, MOD_D)
        term_poly = poly_mul(Q_pow, g_pow, N_SERIES, MOD_D)
        for k in range(N_SERIES + 1):
            inc = (cm[m] * term_poly[k]) % MOD_D
            d_25[k] = (d_25[k] + inc) % MOD_D
            if m <= 24:
                d_24[k] = (d_24[k] + inc) % MOD_D

    mm_25 = [k for k in range(N_SERIES) if (d_exact[k] - d_25[k]) % MOD_D != 0]
    mm_24 = [k for k in range(N_SERIES) if (d_exact[k] - d_24[k]) % MOD_D != 0]
    check("pentacosic_mm_count", len(mm_25), 0)
    check("tetracosic_mm_count", len(mm_24), 32)
    check("tetracosic_mm_min", mm_24[0], 50)
    check("tetracosic_mm_max", mm_24[-1], 116)
    check("tetracosic_mm_split", tuple(sum(1 for k in mm_24 if k % 3 == r) for r in range(3)), (16, 0, 16))
    v3_set = sorted({v3((d_exact[k] - d_24[k]) % MOD_D) for k in mm_24})
    check("tetracosic_mm_v3_levels", v3_set, [74])

    # Q_3(sigma)^25 mod 3 (first pentacosic support)
    Q3_dict = {k: q[k] % 3 for k in range(2, 10) if q[k] % 3 != 0}
    check("Q3_sigma", sorted(Q3_dict.items()), [(2, 1), (3, 2), (4, 2)])
    Q3_25 = poly_pow_dict(Q3_dict, 25, 3)
    ks3 = sorted(Q3_25.keys())
    span3 = list(range(ks3[0], ks3[-1] + 1))
    gaps3 = [k for k in span3 if k not in Q3_25]
    check("Q3_25_span_len", len(span3), 51)
    check("Q3_25_support_len", len(ks3), 39)
    check("Q3_25_gaps", gaps3, [59, 60, 61, 71, 72, 73, 77, 78, 79, 89, 90, 91])
    check("Q3_25_split_mod3", tuple(sum(1 for k in ks3 if k % 3 == r) for r in range(3)), (13, 13, 13))

    # Q_81(sigma)^24 mod 81 (full tetracosic gap closure!)
    Q81_dict = {k: q[k] % 81 for k in range(2, 10) if q[k] % 81 != 0}
    check("Q81_sigma", sorted(Q81_dict.items()), [(2, 10), (3, 47), (4, 47), (5, 51), (6, 54)])
    Q81_24 = poly_pow_dict(Q81_dict, 24, 81)
    ks81 = sorted(Q81_24.keys())
    span81 = list(range(ks81[0], ks81[-1] + 1))
    gaps81 = [k for k in span81 if k not in Q81_24]
    check("Q81_24_span_len", len(span81), 52)
    check("Q81_24_support_len", len(ks81), 52)
    check("Q81_24_gaps", gaps81, [])
    check("Q81_24_split_mod3", tuple(sum(1 for k in ks81 if k % 3 == r) for r in range(3)), (18, 17, 17))
    v0s = [(k, v) for k, v in sorted(Q81_24.items()) if v3(v) == 0]
    v1s = [(k, v) for k, v in sorted(Q81_24.items()) if v3(v) == 1]
    v2s = [(k, v) for k, v in sorted(Q81_24.items()) if v3(v) == 2]
    v3s = [(k, v) for k, v in sorted(Q81_24.items()) if v3(v) == 3]
    check("Q81_24_v0_count", len(v0s), 13)
    check("Q81_24_v1_count", len(v1s), 34)
    check("Q81_24_v2_terms", v2s, [(50, 18), (97, 18)])
    check("Q81_24_v3_terms", v3s, [(94, 54), (98, 54), (99, 54)])

    expected_boundary = {
        68: (3216183986063723866342166954418673617, 363692356561562629862474717687554239),
        69: (13579896742977779380648235310291962586, 251479569314403321863856209449851159),
        70: (6754347937640096920883185075788315885, 429213911220384353094715794009214281),
        71: (14936328898294672635050018040974260983, 580732077158432051505212700771916968),
        72: (4332962179143301211877255107914604619, 384373434211184432557568942752293702),
        73: (8988831418430730590324219002034283759, 470593234938729421047327533384139612),
        74: (15477010487373212820934181589968804367, 590744699178405017910474988716260364),
        75: (9935024199318175915621505212774734681, 488115323473682112256536537286740555),
        76: (3649600726280146254718103955713167842, 67585198634817523235520443624317923),
        77: (3649600726280146254718103955713167842, 67585198634817523235520443624317923),
        78: (5474401089420219382077155933569751763, 405511191808905139413122661745907538),
        79: (0, 0),
    }
    for k, (et, eq) in expected_boundary.items():
        check(f"T_{k}", T[k], et)
        check(f"q_{k}", q[k], eq)

    levels = lift_block_polys(4, 16, MOD_CHK)
    B16, P0_16, F_16 = levels[16]
    BS1_16 = (B16 * F_16[1]) % MOD_CHK
    B2e2_16 = (B16 * B16 * F_16[2]) % MOD_CHK
    check("B16_P0_mod_3p78", P0_16 % MOD_Y, 7327225099029509461577394265181218244)
    check("B16_BS1_mod_3p78", BS1_16 % MOD_Y, 916046350283064550970439883910698506)
    check("B16_B2e2_mod_3p78", B2e2_16 % MOD_Y, 916046350283064550970439883910698506)
    check("B16_defect_mod_3p79", (BS1_16 - B2e2_16) % MOD_CHK, 0)

    def u3_fact_fast(n, mod):
        res = 1
        p0_m = P0_16 % mod
        bs1_m = BS1_16 % mod
        b2e2_m = B2e2_16 % mod
        while n > 0:
            qb, rem = divmod(n, B16)
            if qb > 0:
                s_r = (qb * (qb - 1) // 2) % mod
                s_r2 = (qb * (qb - 1) * (2 * qb - 1) // 6) % mod
                shift = (1 + s_r * bs1_m + s_r2 * b2e2_m) % mod
                res = (res * pow(p0_m, qb, mod) * shift) % mod
            offset = (qb * B16) % mod
            for r in range(15, 6, -1):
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
    for m in range(1, 26):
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
        for m in range(1, 26):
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
        366: 1696699857511884194159902011315971442,
        367: 3799337432915906888083182639545344893,
        368: 1003369117709764920770214839962326702,
    }
    curr_base = {
        366: 1696699857511884194159902011315971442,
        367: 9273738522336126270160338573115096656,
        368: 11952171296550203684924526707101830228,
    }
    for k in (366, 367, 368):
        val = eval_yk_fast(k)
        check(f"y_{k}", val, curr_base[k])
        check(f"y_{k}_prev", val % MOD_PREV, prev_base[k])

    expected_tower = {
        62: (405511191808905139413122661745907538, 8312979432082555357969014565791104529),
        63: (15206669692833942727992099815471532675, 7907468240273650218555891904045196991),
        64: (3649600726280146254718103955713167842, 9124001815700365636795259889282919605),
        65: (5474401089420219382077155933569751763, 5474401089420219382077155933569751763),
        66: (0, 0),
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
