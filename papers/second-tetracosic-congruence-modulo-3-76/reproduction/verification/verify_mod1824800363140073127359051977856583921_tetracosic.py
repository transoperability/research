"""Exact 3-adic verifier for MOD1824800363140073127359051977856583921-TETRACOSIC.

Certifies the second level of the tetracosic window (m = 24) at precision
3^76 = 1824800363140073127359051977856583921 (M_D = 3^73, mod 9), using the
division-free 3-adic polynomial shift-lifting engine at B = 3^16.

Pure Python standard library (fractions, math, sys). Read-only, zero floats,
zero asserts, deterministic across standard and -O modes, with --mutate {1,2,3} negative controls.
"""

from fractions import Fraction
import math
import sys

MOD_Y = 3 ** 76
MOD_D = 3 ** 73
MOD_PREV = 3 ** 75
MOD_CHK = 3 ** 77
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
    mutate = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--mutate" and sys.argv[2] in ("1", "2", "3"):
        mutate = int(sys.argv[2])
    elif len(sys.argv) != 1:
        print(
            "usage: verify_mod1824800363140073127359051977856583921_tetracosic.py [--mutate {1,2,3}]",
            file=sys.stderr,
        )
        sys.exit(2)

    check("MOD_Y", MOD_Y, 1824800363140073127359051977856583921)
    check("MOD_D", MOD_D, 67585198634817523235520443624317923)
    check("MOD_PREV", MOD_PREV, 608266787713357709119683992618861307)
    check("MOD_CHK", MOD_CHK, 5474401089420219382077155933569751763)
    check("B_16", B, 43046721)

    S = hensel_S_mod(N_SERIES, MOD_Y)
    gamma = pow_gamma_series(1, N_SERIES, MOD_Y)
    T = [0] * (N_SERIES + 1)
    q = [0] * (N_SERIES + 1)
    for k in range(2, N_SERIES + 1):
        T[k] = (pow(3, k - 1, MOD_Y) * S[k] * INV2) % MOD_Y
        q[k] = ((T[k] // 27) * pow(2, -1, MOD_D)) % MOD_D

    cm = {}
    for m in range(1, 28):
        sign = 1 if (m - 1) % 2 == 0 else -1
        cm[m] = (sign * pow(3, 3 * m - 3) * catalan(m - 1) * pow(pow(2, m - 1), -1, MOD_D)) % MOD_D
        if m <= 3:
            frac_c = Fraction(sign * (3 ** (3 * m - 3)) * catalan(m - 1), 2 ** (m - 1))
            check(f"catalan_frac_m{m}", (frac_c.numerator * pow(frac_c.denominator, -1, MOD_D)) % MOD_D, cm[m])

    check("c22_mod_3p73", cm[22], 47522184072848372787664631395649040)
    check("c23_mod_3p73", cm[23], 45983893721357327194537915003651152)
    c24_expected = 37547332574898624019733579791287735 + (1 if mutate == 3 else 0)
    check("c24_mod_3p73", cm[24], c24_expected)
    check("c24_v3", v3(cm[24]), 71)
    check("c24_u9", (cm[24] // (3 ** 71)) % 9, 5)
    # Exact rational units for c_24 (v_3(C_23)=2 => v_3(c_24)=71; mod 3^73 determines only u_9)
    C23 = catalan(23)
    check("C23_v3", v3(C23), 2)
    c24_unit_num = -(C23 // (3 ** 2))
    c24_u27 = (c24_unit_num * pow(2 ** 23, -1, 27)) % 27
    check("c24_exact_u27", c24_u27, 14)
    for m in (25, 26, 27):
        check(f"c{m}_vanishes_mod_3p73", cm[m], 0)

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

    d_24 = [0] * (N_SERIES + 1)
    d_23 = [0] * (N_SERIES + 1)
    Q_pow = [0] * (N_SERIES + 1)
    Q_pow[0] = 1
    for m in range(1, 25):
        Q_pow = poly_mul(Q_pow, Q, N_SERIES, MOD_D)
        g_pow = pow_gamma_series(1 - 2 * m, N_SERIES, MOD_D)
        term_poly = poly_mul(Q_pow, g_pow, N_SERIES, MOD_D)
        for k in range(N_SERIES + 1):
            inc = (cm[m] * term_poly[k]) % MOD_D
            d_24[k] = (d_24[k] + inc) % MOD_D
            if m <= 23:
                d_23[k] = (d_23[k] + inc) % MOD_D

    mm_24 = [k for k in range(N_SERIES) if (d_exact[k] - d_24[k]) % MOD_D != 0]
    mm_23 = [k for k in range(N_SERIES) if (d_exact[k] - d_23[k]) % MOD_D != 0]
    check("tetracosic_mm_count", len(mm_24), 0)
    check("tricosic_mm_count", len(mm_23), 65)
    check("tricosic_mm_min", mm_23[0], 48)
    check("tricosic_mm_max", mm_23[-1], 119)
    check("tricosic_mm_split", tuple(sum(1 for k in mm_23 if k % 3 == r) for r in range(3)), (20, 21, 24))
    by_v3 = {}
    for k in mm_23:
        vv = v3((d_exact[k] - d_23[k]) % MOD_D)
        by_v3.setdefault(vv, []).append(k)
    check("tricosic_mm_v3_71_count", len(by_v3[71]), 48)
    check("tricosic_mm_v3_71_split", tuple(sum(1 for k in by_v3[71] if k % 3 == r) for r in range(3)), (16, 16, 16))
    check("tricosic_mm_v3_72_count", len(by_v3[72]), 17)
    check("tricosic_mm_v3_72_split", tuple(sum(1 for k in by_v3[72] if k % 3 == r) for r in range(3)), (4, 5, 8))

    # Q_9(sigma)^24 mod 9: 34 of 36 gaps filled immediately
    Q9_dict = {k: q[k] % 9 for k in range(2, 10) if q[k] % 9 != 0}
    check("Q9_sigma", sorted(Q9_dict.items()), [(2, 1), (3, 2), (4, 2), (5, 6)])
    Q9_24 = poly_pow_dict(Q9_dict, 24, 9)
    ks_q9 = sorted(Q9_24.keys())
    span = list(range(ks_q9[0], ks_q9[-1] + 1))
    gaps = [k for k in span if k not in Q9_24]
    check("Q9_24_span_len", len(span), 49)
    check("Q9_24_support_len", len(ks_q9), 47)
    gaps_expected = [50, 93] if mutate == 2 else [50, 94]
    check("Q9_24_gaps", gaps, gaps_expected)
    check("Q9_24_split_mod3", tuple(sum(1 for k in ks_q9 if k % 3 == r) for r in range(3)), (17, 15, 15))
    units = [k for k, v in Q9_24.items() if v % 3 != 0]
    v1s = [k for k, v in Q9_24.items() if v % 3 == 0]
    check("Q9_24_units_count", len(units), 13)
    check("Q9_24_units_split", tuple(sum(1 for k in units if k % 3 == r) for r in range(3)), (13, 0, 0))
    check("Q9_24_v1_count", len(v1s), 34)
    check("Q9_24_v1_split", tuple(sum(1 for k in v1s if k % 3 == r) for r in range(3)), (4, 15, 15))

    expected_boundary = {
        66: (791295870070229794601885980473895731 + (1 if mutate == 1 else 0), 48446226540931535591869221450564438),
        67: (450660700361931386073888719420863407, 42138167842629713211721124023656432),
        68: (1391383622923650738983114976562089696, 25766363387475013684872499565964624),
        69: (806294200997267489134871465295875139, 48723973409950752157294878576897390),
        70: (1279946848219877538806029142218564122, 23702719411479213681593132263306743),
        71: (337925993174087616177602218121589615, 40050488079891865621049151777373584),
        72: (683361452863154957159151152201436777, 46447441037096816379966724630704087),
        73: (1689629965870438080888011090607948075, 65082043129824281634204871638232074),
        74: (878607582252627802061765767116132999, 50063110099864832026311439721716980),
        75: (811022383617810278826245323491815076, 15018933029959449607893431916515094),
        76: (0, 0),
        77: (0, 0),
    }
    for k, (et, eq) in expected_boundary.items():
        check(f"T_{k}", T[k], et)
        check(f"q_{k}", q[k], eq)

    levels = lift_block_polys(4, 16, MOD_CHK)
    B16, P0_16, F_16 = levels[16]
    BS1_16 = (B16 * F_16[1]) % MOD_CHK
    B2e2_16 = (B16 * B16 * F_16[2]) % MOD_CHK
    check("B16_P0_mod_3p76", P0_16 % MOD_Y, 28023646469216952141186353754882560)
    check("B16_BS1_mod_3p76", BS1_16 % MOD_Y, 916046350283064550970439883910698506)
    check("B16_B2e2_mod_3p76", B2e2_16 % MOD_Y, 916046350283064550970439883910698506)
    check("B16_defect_mod_3p77", (BS1_16 - B2e2_16) % MOD_CHK, 0)
    # Exactness ceiling certification modulo 3^82: v_3(BS1 - B^2 e_2) = 79, leading digit 2
    mod_ceil = 3 ** 82
    levels_ceil = lift_block_polys(4, 16, mod_ceil)
    B16_c, _, F_16_c = levels_ceil[16]
    defect_c = ((B16_c * F_16_c[1]) - (B16_c * B16_c * F_16_c[2])) % mod_ceil
    check("B16_ceiling_v3", v3(defect_c), 79)
    check("B16_ceiling_lead", (defect_c // (3 ** 79)) % 3, 2)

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
    for m in range(1, 25):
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
        for m in range(1, 25):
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

    for kt in (73, 94, 119):
        check(f"sanity_k{kt}", eval_yk_fast(kt), y[kt])

    prev_base = {
        366: 480166282085168775920534026078248828,
        367: 149736706635760633365078683832177051,
        368: 395102329996407211650530847343465395,
    }
    curr_base = {
        366: 1696699857511884194159902011315971442,
        367: 149736706635760633365078683832177051,
        368: 1003369117709764920770214839962326702,
    }
    for k in (366, 367, 368):
        val = eval_yk_fast(k)
        check(f"y_{k}", val, curr_base[k])
        check(f"y_{k}_prev", val % MOD_PREV, prev_base[k])

    expected_tower = {
        61: (1689629965870438080888011090607948075, 878607582252627802061765767116132999),
        62: (405511191808905139413122661745907538, 1013777979522262848532806654364768845),
        63: (608266787713357709119683992618861307, 608266787713357709119683992618861307),
        64: (0, 0),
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
