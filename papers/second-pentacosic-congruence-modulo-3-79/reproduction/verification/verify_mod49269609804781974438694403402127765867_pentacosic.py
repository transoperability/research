"""Exact 3-adic verifier for MOD49269609804781974438694403402127765867-PENTACOSIC.

Certifies, on the finite tested range 0 <= k < 120, the second level of the
pentacosic window (m = 25) at precision 3^79 =
49269609804781974438694403402127765867 (M_D = 3^76, mod 9), documenting the
exactness ceiling of B = 3^16 (defect = 2*3^79 mod 3^80, v_3 = 79), promoting
the division-free 3-adic polynomial shift-lifting engine to B = 3^17 =
129140163 (defect = 0 mod 3^80), and verifying the twin repunit tower values
for 62 <= m <= 67 (coincidence at m = 66, 2*3^78 mod 3^79).

Pure Python standard library (fractions, math, sys). Read-only, zero floats,
zero asserts, deterministic across standard and -O modes.

CLI:
  python3 -I -B verify_..._pentacosic.py              # full exact verification
  python3 -I -B verify_..._pentacosic.py --mutate N   # negative control N in {1,2,3}
"""

from fractions import Fraction
import math
import sys

MOD_Y = 3 ** 79
MOD_D = 3 ** 76
MOD_PREV = 3 ** 78
MOD_CHK = 3 ** 80
N_SERIES = 120
INV2 = pow(2, -1, MOD_Y)
B_OLD = 3 ** 16
B_NEW = 3 ** 17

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


def hensel_S_components_mod(N, mod):
    """Hensel factor (w^2 - P w + R)(w^2 + p0 w + r0) = w^4 + c3 w^3 + c2 w^2 + c1 w + c0
    with c3 = -20 + 4*sigma, c2 = 4 + 16*sigma + 2*sigma^2,
    c1 = -4*sigma^2 - 4*sigma^3, c0 = sigma^4, and P(0) = 20, R(0) = 4, p0(0) = r0(0) = 0.
    Returns (S, P, R, p0, r0, c3, c2, c1, c0) where S = (P + 2*sqrt(R))/4 with sqrt(R)(0) = 2.
    """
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
    return S, P, R, p0, r0, c3, c2, c1, c0


def hensel_S_mod(N, mod):
    return hensel_S_components_mod(N, mod)[0]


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


def poly_pow_dict_full(a, e, mod):
    """Exact polynomial power without N_SERIES truncation (for finite Q_9^25 check)."""
    def mul_full(x, y):
        out = {}
        for ix, vx in x.items():
            for iy, vy in y.items():
                out[ix + iy] = (out.get(ix + iy, 0) + vx * vy) % mod
        return {k: v for k, v in out.items() if v != 0}

    res = {0: 1}
    base = {k: v % mod for k, v in a.items() if v % mod != 0}
    while e > 0:
        if e & 1:
            res = mul_full(res, base)
        base = mul_full(base, base)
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


def parse_args(argv):
    mutate = 0
    if len(argv) == 1:
        return mutate
    if len(argv) == 3 and argv[1] == "--mutate" and argv[2] in ("1", "2", "3"):
        return int(argv[2])
    sys.stderr.write("Usage: verify_..._pentacosic.py [--mutate {1,2,3}]\n")
    sys.exit(2)


def main():
    mutate = parse_args(sys.argv)

    check("MOD_Y", MOD_Y, 49269609804781974438694403402127765867)
    check("MOD_D", MOD_D, 1824800363140073127359051977856583921)
    check("MOD_PREV", MOD_PREV, 16423203268260658146231467800709255289)
    check("MOD_CHK", MOD_CHK, 147808829414345923316083210206383297601)
    check("B_16", B_OLD, 43046721)
    check("B_17", B_NEW, 129140163)

    S, P, R, p0, r0, c3, c2, c1, c0 = hensel_S_components_mod(N_SERIES, MOD_Y)

    # Verify Hensel quartic factorization and defining relation for S
    r0_R = poly_mul(r0, R, N_SERIES, MOD_Y)
    p0_R = poly_mul(p0, R, N_SERIES, MOD_Y)
    r0_P = poly_mul(r0, P, N_SERIES, MOD_Y)
    p0_P = poly_mul(p0, P, N_SERIES, MOD_Y)
    q_res0 = sum((r0_R[k] - c0[k]) % MOD_Y for k in range(N_SERIES + 1))
    q_res1 = sum((p0_R[k] - r0_P[k] - c1[k]) % MOD_Y for k in range(N_SERIES + 1))
    q_res2 = sum((R[k] + r0[k] - p0_P[k] - c2[k]) % MOD_Y for k in range(N_SERIES + 1))
    q_res3 = sum((p0[k] - P[k] - c3[k]) % MOD_Y for k in range(N_SERIES + 1))
    check("quartic_factor_res_w0", q_res0, 0)
    check("quartic_factor_res_w1", q_res1, 0)
    check("quartic_factor_res_w2", q_res2, 0)
    check("quartic_factor_res_w3", q_res3, 0)
    diff_SP = [(4 * S[k] - P[k]) % MOD_Y for k in range(N_SERIES + 1)]
    diff_SP_sq = poly_mul(diff_SP, diff_SP, N_SERIES, MOD_Y)
    check("S_defining_quadratic_exact", sum((diff_SP_sq[k] - 4 * R[k]) % MOD_Y for k in range(N_SERIES + 1)), 0)

    gamma = pow_gamma_series(1, N_SERIES, MOD_Y)
    T = [0] * (N_SERIES + 1)
    q = [0] * (N_SERIES + 1)
    for k in range(2, N_SERIES + 1):
        T[k] = (pow(3, k - 1, MOD_Y) * S[k] * INV2) % MOD_Y
        q[k] = ((T[k] // 27) * pow(2, -1, MOD_D)) % MOD_D

    check("T_div27_all_k", sum(T[k] % 27 for k in range(2, N_SERIES + 1)), 0)

    cm = {}
    for m in range(1, 29):
        sign = 1 if (m - 1) % 2 == 0 else -1
        cm[m] = (sign * pow(3, 3 * m - 3) * catalan(m - 1) * pow(pow(2, m - 1), -1, MOD_D)) % MOD_D
        if m <= 3:
            frac_c = Fraction(sign * (3 ** (3 * m - 3)) * catalan(m - 1), 2 ** (m - 1))
            check(f"catalan_frac_m{m}", (frac_c.numerator * pow(frac_c.denominator, -1, MOD_D)) % MOD_D, cm[m])

    check("c22_mod_3p76", cm[22], 790959369055841128378389511263146193)
    check("c23_mod_3p76", cm[23], 1330102667782890268669426343865691689)
    check("c24_mod_3p76", cm[24], 1321666106636431565494622008653328272)
    check("c25_mod_3p76", cm[25], 1013777979522262848532806654364768845)
    check("c25_v3", v3(cm[25]), 74)
    check("c25_u9", (cm[25] // (3 ** 74)) % 9, 5)
    for m, ev in ((26, 77), (27, 78), (28, 81)):
        check(f"c{m}_vanishes_mod_3p76", cm[m], 0)
        check(f"c{m}_exact_v3", v3((3 ** (3 * m - 3)) * catalan(m - 1)), ev)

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
    check("tetracosic_mm_count", len(mm_24), 64)
    check("tetracosic_mm_min", mm_24[0], 50)
    check("tetracosic_mm_max", mm_24[-1], 119)
    check("tetracosic_mm_split", tuple(sum(1 for k in mm_24 if k % 3 == r) for r in range(3)), (21, 19, 24))
    by_v3 = {}
    for k in mm_24:
        vv = v3((d_exact[k] - d_24[k]) % MOD_D)
        by_v3.setdefault(vv, []).append(k)
    check("tetracosic_mm_v3_74_count", len(by_v3[74]), 32)
    check("tetracosic_mm_v3_74_split", tuple(sum(1 for k in by_v3[74] if k % 3 == r) for r in range(3)), (16, 0, 16))
    check("tetracosic_mm_v3_75_count", len(by_v3[75]), 32)
    check("tetracosic_mm_v3_75_split", tuple(sum(1 for k in by_v3[75] if k % 3 == r) for r in range(3)), (5, 19, 8))

    Q9_dict = {k: q[k] % 9 for k in range(2, 10) if q[k] % 9 != 0}
    check("Q9_sigma", sorted(Q9_dict.items()), [(2, 1), (3, 2), (4, 2), (5, 6)])
    Q9_25 = poly_pow_dict_full(Q9_dict, 25, 9)
    ks9 = sorted(Q9_25.keys())
    span9 = list(range(ks9[0], ks9[-1] + 1))
    gaps9 = [k for k in span9 if k not in Q9_25]
    check("Q9_25_min_deg", ks9[0], 50)
    check("Q9_25_max_deg", ks9[-1], 101)
    check("Q9_25_above_101_zero", sum(v for k, v in Q9_25.items() if k > 101), 0)
    check("Q9_25_span_len", len(span9), 52)
    check("Q9_25_support_len", len(ks9), 47)
    check("Q9_25_gaps", gaps9, [60, 73, 79, 89, 90])
    check("Q9_25_split_mod3", tuple(sum(1 for k in ks9 if k % 3 == r) for r in range(3)), (15, 15, 17))
    v0s = [(k, v) for k, v in sorted(Q9_25.items()) if v3(v) == 0]
    v1s = [(k, v) for k, v in sorted(Q9_25.items()) if v3(v) == 1]
    check("Q9_25_v0_count", len(v0s), 39)
    check("Q9_25_v1_count", len(v1s), 8)

    expected_boundary = {
        69: (13579896742977779380648235310291962586, 251479569314403321863856209449851159),
        70: (23177551205900755067114652876497571174, 429213911220384353094715794009214281),
        71: (31359532166555330781281485841683516272, 580732077158432051505212700771916968),
        72: (37179368715664617504340190709333115197, 1600907009637899850796936927990016316),
        73: (25412034686691388736555686802743539048, 470593234938729421047327533384139612),
        74: (48323417023894529113397117191387314945, 1807278274605120436149842973953982978),
        75: (9935024199318175915621505212774734681, 1096382111187039821376220529905601862),
        76: (36496007262801462547181039557131678420, 675851986348175232355204436243179230),
        77: (20072803994540804400949571756422423131, 1284118774061532941474888428862040537),
        78: (21897604357680877528308623734279007052, 405511191808905139413122661745907538),
        79: (32846406536521316292462935601418510578, 608266787713357709119683992618861307),
        80: (0, 0),
    }
    if mutate == 1:
        t69, q69 = expected_boundary[69]
        expected_boundary[69] = (t69 + 1, q69)
    for k, (et, eq) in expected_boundary.items():
        check(f"T_{k}", T[k], et)
        check(f"q_{k}", q[k], eq)

    levels = lift_block_polys(4, 17, MOD_CHK)
    B16, P0_16, F_16 = levels[16]
    BS1_16 = (B16 * F_16[1]) % MOD_CHK
    B2e2_16 = (B16 * B16 * F_16[2]) % MOD_CHK
    check("B16_ceiling_defect_mod_3p80", (BS1_16 - B2e2_16) % MOD_CHK, 98539219609563948877388806804255531734)
    check("B16_ceiling_v3", v3((BS1_16 - B2e2_16) % MOD_CHK), 79)

    B17, P0_17, F_17 = levels[17]
    BS1_17 = (B17 * F_17[1]) % MOD_CHK
    B2e2_17 = (B17 * B17 * F_17[2]) % MOD_CHK
    check("B17_P0_mod_3p79", P0_17 % MOD_Y, 37276745226597402315170825601219458771)
    check("B17_BS1_mod_3p79", BS1_17 % MOD_Y, 24733251457642742876201876865588859662)
    check("B17_B2e2_mod_3p79", B2e2_17 % MOD_Y, 24733251457642742876201876865588859662)
    expected_b17_defect = 1 if mutate == 2 else 0
    check("B17_defect_mod_3p80", (BS1_17 - B2e2_17) % MOD_CHK, expected_b17_defect)

    def u3_fact_fast(n, mod):
        res = 1
        p0_m = P0_17 % mod
        bs1_m = BS1_17 % mod
        b2e2_m = B2e2_17 % mod
        while n > 0:
            qb, rem = divmod(n, B17)
            if qb > 0:
                s_r = (qb * (qb - 1) // 2) % mod
                s_r2 = (qb * (qb - 1) * (2 * qb - 1) // 6) % mod
                shift = (1 + s_r * bs1_m + s_r2 * b2e2_m) % mod
                res = (res * pow(p0_m, qb, mod) * shift) % mod
            offset = (qb * B17) % mod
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
        367: 9273738522336126270160338573115096656,
        368: 11952171296550203684924526707101830228,
    }
    curr_base = {
        366: 1696699857511884194159902011315971442,
        367: 9273738522336126270160338573115096656,
        368: 44798577833071519977387462308520340806,
    }
    for k in (366, 367, 368):
        val = eval_yk_fast(k)
        check(f"y_{k}", val, curr_base[k])
        check(f"y_{k}_prev", val % MOD_PREV, prev_base[k])

    expected_tower = {
        62: (33251917728330221431876058263164418116, 8312979432082555357969014565791104529),
        63: (48053076229355259020455035416890043253, 24330671508534308364787359704754452280),
        64: (3649600726280146254718103955713167842, 25547205083961023783026727689992174894),
        65: (38320807625941535674540091534988262341, 21897604357680877528308623734279007052),
        66: (32846406536521316292462935601418510578, 32846406536521316292462935601418510578),
        67: (0, 0),
    }
    if mutate == 3:
        e1, e2_val = expected_tower[66]
        expected_tower[66] = (e1 + 1, e2_val)
    tower_vals = {}
    for m, (e1, e2_val) in expected_tower.items():
        k1 = (3 ** (m + 11) + 1) // 2 + 12395
        k2 = (3 ** (m + 12) + 1) // 2 + 71444
        v1 = eval_yk_fast(k1)
        v2 = eval_yk_fast(k2)
        tower_vals[m] = (v1, v2)
        check(f"tower_m{m}_k1", v1, e1)
        check(f"tower_m{m}_k2", v2, e2_val)
    check("tower_m66_coincidence_2x3p78", tower_vals[66][0] == tower_vals[66][1] == 2 * MOD_PREV, True)

    status = "PASS" if FAILED == 0 else "FAIL"
    print(f"passed={PASSED} failed={FAILED} VERIFY_STATUS={status}")
    sys.exit(0 if FAILED == 0 else 1)


if __name__ == "__main__":
    main()
