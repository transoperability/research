"""Exact 3-adic verifier for MOD5474401089420219382077155933569751763-TETRACOSIC.

Certifies the third level of the tetracosic window (m = 24) at precision
3^77 = 5474401089420219382077155933569751763 (M_D = 3^74, mod 27), using the
division-free 3-adic polynomial shift-lifting engine at B = 3^16.

Pure Python standard library (fractions, math, sys). Read-only, zero floats,
zero asserts, deterministic across standard and -O modes.
"""

from fractions import Fraction
import math
import sys

MOD_Y = 3 ** 77
MOD_D = 3 ** 74
MOD_PREV = 3 ** 76
MOD_CHK = 3 ** 78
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
                sys.stderr.write("usage error: --mutate requires 1, 2, or 3\n")
                sys.exit(2)
            mutate = int(argv[i + 1])
            i += 2
        elif arg.startswith("--mutate="):
            val = arg.split("=", 1)[1]
            if val not in ("1", "2", "3"):
                sys.stderr.write("usage error: --mutate requires 1, 2, or 3\n")
                sys.exit(2)
            mutate = int(val)
            i += 1
        else:
            sys.stderr.write(f"usage error: unknown argument {arg!r}\n")
            sys.exit(2)
    return mutate


def main():
    mutate = parse_args(sys.argv[1:])
    check("MOD_Y", MOD_Y, 5474401089420219382077155933569751763)
    check("MOD_D", MOD_D, 202755595904452569706561330872953769)
    check("MOD_PREV", MOD_PREV, 1824800363140073127359051977856583921)
    check("MOD_CHK", MOD_CHK, 16423203268260658146231467800709255289)
    check("B_16", B, 43046721)

    S = hensel_S_mod(N_SERIES, MOD_Y)
    gamma = pow_gamma_series(1, N_SERIES, MOD_Y)
    T = [0] * (N_SERIES + 1)
    q = [0] * (N_SERIES + 1)
    T_div_bad = 0
    for k in range(2, N_SERIES + 1):
        T[k] = (pow(3, k - 1, MOD_Y) * S[k] * INV2) % MOD_Y
        if T[k] % 27 != 0:
            T_div_bad += 1
        q[k] = ((T[k] // 27) * pow(2, -1, MOD_D)) % MOD_D
    check("T_div_27_all", T_div_bad, 0)

    cm = {}
    for m in range(1, 28):
        sign = 1 if (m - 1) % 2 == 0 else -1
        cm[m] = (sign * pow(3, 3 * m - 3) * catalan(m - 1) * pow(pow(2, m - 1), -1, MOD_D)) % MOD_D
        if m <= 3:
            frac_c = Fraction(sign * (3 ** (3 * m - 3)) * catalan(m - 1), 2 ** (m - 1))
            check(f"catalan_frac_m{m}", (frac_c.numerator * pow(frac_c.denominator, -1, MOD_D)) % MOD_D, cm[m])

    check("c22_mod_3p74", cm[22], 182692581342483419258705518644284886)
    check("c23_mod_3p74", cm[23], 113569092356174850430058358627969075)
    check("c24_mod_3p74", cm[24], 105132531209716147255254023415605658)
    check("c24_v3", v3(cm[24]), 71)
    check("c24_u27", (cm[24] // (3 ** 71)) % 27, 13 if mutate == 1 else 14)
    for m in (25, 26, 27):
        check(f"c{m}_vanishes_mod_3p74", cm[m], 0)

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
    check("tricosic_mm_count", len(mm_23), 70)
    check("tricosic_mm_min", mm_23[0], 48)
    check("tricosic_mm_max", mm_23[-1], 119)
    check("tricosic_mm_split", tuple(sum(1 for k in mm_23 if k % 3 == r) for r in range(3)), (23, 23, 24))
    by_v3 = {}
    for k in mm_23:
        vv = v3((d_exact[k] - d_23[k]) % MOD_D)
        by_v3.setdefault(vv, []).append(k)
    check("tricosic_mm_v3_71_count", len(by_v3[71]), 48)
    check("tricosic_mm_v3_71_split", tuple(sum(1 for k in by_v3[71] if k % 3 == r) for r in range(3)), (16, 16, 16))
    check("tricosic_mm_v3_72_count", len(by_v3[72]), 17)
    check("tricosic_mm_v3_72_split", tuple(sum(1 for k in by_v3[72] if k % 3 == r) for r in range(3)), (4, 5, 8))
    check("tricosic_mm_v3_73_count", len(by_v3[73]), 5)
    check("tricosic_mm_v3_73_split", tuple(sum(1 for k in by_v3[73] if k % 3 == r) for r in range(3)), (3, 2, 0))

    Q27_dict = {k: q[k] % 27 for k in range(2, 10) if q[k] % 27 != 0}
    check("Q27_sigma", sorted(Q27_dict.items()), [(2, 10), (3, 20), (4, 20), (5, 24)])
    Q27_24 = poly_pow_dict(Q27_dict, 24, 27)
    ks_q27 = sorted(Q27_24.keys())
    span = list(range(ks_q27[0], ks_q27[-1] + 1))
    gaps = [k for k in span if k not in Q27_24]
    check("Q27_24_span_len", len(span), 50)
    check("Q27_24_support_len", len(ks_q27), 49)
    check("Q27_24_gaps", gaps, [95] if mutate == 2 else [94])
    check("Q27_24_split_mod3", tuple(sum(1 for k in ks_q27 if k % 3 == r) for r in range(3)), (17, 16, 16))
    v0s = [(k, v) for k, v in sorted(Q27_24.items()) if v3(v) == 0]
    v1s = [(k, v) for k, v in sorted(Q27_24.items()) if v3(v) == 1]
    v2s = [(k, v) for k, v in sorted(Q27_24.items()) if v3(v) == 2]
    check("Q27_24_v0_count", len(v0s), 13)
    check("Q27_24_v1_count", len(v1s), 34)
    check("Q27_24_v2_terms", v2s, [(50, 18), (97, 18)])

    Q3_dict = {k: q[k] % 3 for k in range(2, 10) if q[k] % 3 != 0}
    Q3_24 = poly_pow_dict(Q3_dict, 24, 3)
    ks_q3 = sorted(Q3_24.keys())
    span_q3 = list(range(ks_q3[0], ks_q3[-1] + 1))
    gaps_q3 = [k for k in span_q3 if k not in Q3_24]
    check("Q3_24_support_len", len(ks_q3), 13)
    check("Q3_24_gap_count", len(gaps_q3), 36)

    Q9_dict = {k: q[k] % 9 for k in range(2, 10) if q[k] % 9 != 0}
    Q9_24 = poly_pow_dict(Q9_dict, 24, 9)
    ks_q9 = sorted(Q9_24.keys())
    span_q9 = list(range(ks_q9[0], ks_q9[-1] + 1))
    gaps_q9 = [k for k in span_q9 if k not in Q9_24]
    check("Q9_24_support_len", len(ks_q9), 47)
    check("Q9_24_gaps", gaps_q9, [50, 94])

    expected_boundary = {
        67: (450660700361931386073888719420863407, 109723366477447236447241567647974355),
        68: (3216183986063723866342166954418673617, 160936760657110060155913386814600470),
        69: (2631094564137340616493923443152459060, 48723973409950752157294878576897390),
        70: (1279946848219877538806029142218564122, 23702719411479213681593132263306743),
        71: (3987526719454233870895706173834757457, 175220885349526912092090039026009430),
        72: (4332962179143301211877255107914604619, 181617838306731862851007611879339933),
        73: (3514430329010511208247063068464531996, 65082043129824281634204871638232074),
        74: (4528208308532774056779869722829300841, 185233507369499878497352326970352826),
        75: (4460623109897956533544349279204982918, 82604131664776972843413875540833017),
        76: (3649600726280146254718103955713167842, 67585198634817523235520443624317923),
        77: (3649600726280146254718103955713167842, 67585198634817523235520443624317923),
        78: (0, 0),
    }
    for k, (et, eq) in expected_boundary.items():
        check(f"T_{k}", T[k], et)
        check(f"q_{k}", q[k], eq)

    levels = lift_block_polys(4, 16, MOD_CHK)
    B16, P0_16, F_16 = levels[16]
    BS1_16 = (B16 * F_16[1]) % MOD_CHK
    B2e2_16 = (B16 * B16 * F_16[2]) % MOD_CHK
    check("B16_P0_mod_3p77", P0_16 % MOD_Y, 1852824009609290079500238331611466481)
    check("B16_BS1_mod_3p77", BS1_16 % MOD_Y, 916046350283064550970439883910698506)
    check("B16_B2e2_mod_3p77", B2e2_16 % MOD_Y, 916046350283064550970439883910698506)
    check("B16_defect_mod_3p78", (BS1_16 - B2e2_16) % MOD_CHK, 1 if mutate == 3 else 0)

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

    eval_div_bad = 0

    def eval_yk_fast(k):
        nonlocal eval_div_bad
        lo = max(0, k - max_shift)
        d0 = 2 * k - 1
        vd0 = v3(d0)
        mod_w = MOD_Y * (3 ** vd0)
        cw = comb_window_mod(lo, k, mod_w)
        du0 = d0 // (3 ** vd0)
        if cw[k] % (3 ** vd0) != 0:
            eval_div_bad += 1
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
                if total % (3 ** vden) != 0:
                    eval_div_bad += 1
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
        367: 149736706635760633365078683832177051,
        368: 1003369117709764920770214839962326702,
    }
    curr_base = {
        366: 1696699857511884194159902011315971442,
        367: 3799337432915906888083182639545344893,
        368: 1003369117709764920770214839962326702,
    }
    for k in (366, 367, 368):
        val = eval_yk_fast(k)
        check(f"y_{k}", val, curr_base[k])
        check(f"y_{k}_prev", val % MOD_PREV, prev_base[k])

    expected_tower = {
        62: (405511191808905139413122661745907538, 2838578342662335975891858632221352766),
        63: (4257867513993503963837787948332029149, 2433067150853430836478735970475445228),
        64: (3649600726280146254718103955713167842, 3649600726280146254718103955713167842),
        65: (0, 0),
    }
    for m, (e1, e2_val) in expected_tower.items():
        k1 = (3 ** (m + 11) + 1) // 2 + 12395
        k2 = (3 ** (m + 12) + 1) // 2 + 71444
        check(f"tower_m{m}_k1", eval_yk_fast(k1), e1)
        check(f"tower_m{m}_k2", eval_yk_fast(k2), e2_val)

    check("eval_exact_div_all", eval_div_bad, 0)
    print(f"passed={PASSED} failed={FAILED}")
    sys.exit(0 if FAILED == 0 else 1)


if __name__ == "__main__":
    main()
