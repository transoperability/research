from fractions import Fraction
import sys

MOD_Y = 3 ** 32          # 1,853,020,188,851,841
MOD_D = 3 ** 29          # 68,630,377,364,883
MOD_PREV = 3 ** 31       # 617,673,396,283,947
MOD_CHK = 3 ** 34
INV2 = pow(2, -1, MOD_Y)
B = 3 ** 10              # 59,049
N_SERIES = 120


def v3(n):
    if n == 0:
        return 999
    n = abs(n)
    c = 0
    while n % 3 == 0:
        c += 1
        n //= 3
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
    P[0] = 20 % mod
    R = [0] * (N + 1)
    R[0] = 4 % mod
    for k in range(1, N + 1):
        s0 = sum(r0[i] * R[k - i] for i in range(k)) % mod
        r0[k] = ((c0[k] - s0) * inv4) % mod
        s1 = (
            sum(p0[i] * R[k - i] for i in range(k))
            - sum(r0[i] * P[k - i] for i in range(k + 1))
        ) % mod
        p0[k] = ((c1[k] - s1) * inv4) % mod
        P[k] = (p0[k] - c3[k]) % mod
        s2 = sum(p0[i] * P[k - i] for i in range(k + 1)) % mod
        R[k] = (c2[k] - r0[k] + s2) % mod
    rho = [0] * (N + 1)
    rho[0] = 2
    inv2s0 = pow(4, -1, mod)
    for k in range(1, N + 1):
        conv = sum(rho[i] * rho[k - i] for i in range(1, k)) % mod
        rho[k] = ((R[k] - conv) * inv2s0) % mod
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


def poly_pow(a, e, N, mod):
    res = [0] * (N + 1)
    res[0] = 1
    base = [x % mod for x in a]
    while e > 0:
        if e & 1:
            res = poly_mul(res, base, N, mod)
        base = poly_mul(base, base, N, mod)
        e >>= 1
    return res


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


def factorial_int(n):
    r = 1
    for i in range(2, n + 1):
        r *= i
    return r


def main():
    passed = 0
    failed = 0

    def check(label, cond, detail=""):
        nonlocal passed, failed
        if cond:
            passed += 1
            print(f"[PASS] {label}")
        else:
            failed += 1
            print(f"[FAIL] {label} {detail}")

    # 1. Modulus anchors
    check("mod_y_exact", MOD_Y == 1853020188851841)
    check("mod_d_exact", MOD_D == 68630377364883)
    check("mod_prev_exact", MOD_PREV == 617673396283947)
    check("mod_y_eq_27_mod_d", MOD_Y == 27 * MOD_D)

    # 2. Hensel series S_k, T_k, q_k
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

    exp_T = {
        28: 427033459159272,
        29: 1670005849212153,
        30: 68630377364883,
        31: 823564528378596,
        32: 0,
        33: 0,
        34: 0,
        35: 0,
    }
    exp_q = {
        28: 7908027021468,
        29: 65241222927111,
        30: 35586121596606,
        31: 15251194969974,
        32: 0,
    }
    for k, val in exp_T.items():
        check(f"T_{k}_mod_3p32", T[k] == val, f"got={T[k]} exp={val}")
    for k, val in exp_q.items():
        check(f"q_{k}_mod_3p29", q[k] == val, f"got={q[k]} exp={val}")

    # 3. Binomial coefficients c_m mod 3^29
    cm = {}
    cm_val = {}
    for m in range(1, 14):
        f = Fraction(1, 1)
        for j in range(m):
            f *= Fraction(1, 2) - j
        f /= factorial_int(m)
        f *= 54 ** m
        f /= 27
        cm_val[m] = v3(f.numerator)
        cm[m] = (f.numerator * pow(f.denominator, -1, MOD_D)) % MOD_D

    check("c_9_mod_3p29", cm[9] == 31067249012910 and cm_val[9] == 24)
    check("c_10_mod_3p29", cm[10] == 15251194969974 and cm_val[10] == 27)
    check("c_10_eq_2_3p27", cm[10] == 2 * (3 ** 27))
    check("c_11_vanishes", cm[11] == 0 and cm_val[11] == 30)
    check("c_12_vanishes", cm[12] == 0 and cm_val[12] == 33)
    check("c_13_vanishes", cm[13] == 0 and cm_val[13] == 36)

    # 4. Direct series y_k vs decic and nonic-only laws (0 <= k < 120)
    y = [0] * (N_SERIES + 1)
    y[0] = 1
    for k in range(1, N_SERIES + 1):
        conv = sum(y[i] * y[k - i] for i in range(1, k)) % MOD_Y
        y[k] = ((A[k] - conv) * INV2) % MOD_Y

    gam = pow_gamma_series(1, N_SERIES, MOD_Y)
    d_direct = [(((y[k] - gam[k]) % MOD_Y) // 27) % MOD_D for k in range(N_SERIES + 1)]
    check(
        "y_divisibility_by_27",
        all(((y[k] - gam[k]) % MOD_Y) % 27 == 0 for k in range(N_SERIES)),
    )

    d_nonic = [0] * (N_SERIES + 1)
    d_decic = [0] * (N_SERIES + 1)
    t10_mod9 = [0] * (N_SERIES + 1)
    for m in range(1, 11):
        vv = v3(cm[m])
        m_sub = 3 ** (29 - vv)
        qm = [x % m_sub for x in q]
        qpow = poly_pow(qm, m, N_SERIES, m_sub)
        gm = pow_gamma_series(1 - 2 * m, N_SERIES, m_sub)
        term = poly_mul(qpow, gm, N_SERIES, m_sub)
        if m == 10:
            t10_mod9 = [x % 9 for x in term]
        for k in range(N_SERIES + 1):
            add = (cm[m] * term[k]) % MOD_D
            if m <= 9:
                d_nonic[k] = (d_nonic[k] + add) % MOD_D
            d_decic[k] = (d_decic[k] + add) % MOD_D

    mm_dec = [k for k in range(N_SERIES) if d_decic[k] != d_direct[k]]
    mm_non = [k for k in range(N_SERIES) if d_nonic[k] != d_direct[k]]
    check("decic_law_zero_mismatches", len(mm_dec) == 0, f"got={len(mm_dec)}")
    check("nonic_ablation_60_mismatches", len(mm_non) == 60, f"got={len(mm_non)}")
    check("nonic_ablation_earliest_20", mm_non[0] == 20, f"got={mm_non[0]}")
    check(
        "nonic_ablation_first_12",
        mm_non[:12] == [20, 21, 22, 23, 24, 26, 29, 30, 31, 33, 35, 38],
    )

    exp_res = {0: (24, 16, 8), 1: (8, 0, 8), 2: (28, 17, 11)}
    for res, (exp_nz, exp_v0, exp_v1) in exp_res.items():
        nz = len([k for k in range(N_SERIES) if k % 3 == res and t10_mod9[k] != 0])
        v0 = len(
            [k for k in range(N_SERIES) if k % 3 == res and t10_mod9[k] != 0 and v3(t10_mod9[k]) == 0]
        )
        v1 = len(
            [k for k in range(N_SERIES) if k % 3 == res and t10_mod9[k] != 0 and v3(t10_mod9[k]) == 1]
        )
        check(
            f"t10_mod9_class_{res}",
            (nz, v0, v1) == (exp_nz, exp_v0, exp_v1),
            f"got={(nz, v0, v1)} exp={(exp_nz, exp_v0, exp_v1)}",
        )

    # 5. Sparse Q_9^10 mod 9
    q9 = [x % 9 for x in q]
    q9_10 = poly_pow(q9, 10, 50, 9)
    nz10 = [(i, v) for i, v in enumerate(q9_10) if v != 0]
    exp_nz10 = [
        (20, 1), (21, 2), (22, 2), (23, 3), (24, 3), (25, 3),
        (29, 5), (30, 1), (31, 1), (32, 3), (35, 6), (36, 3),
        (37, 3), (38, 8), (39, 7), (40, 7), (41, 3),
    ]
    check("Q9_pow10_count_17", len(nz10) == 17)
    check("Q9_pow10_exact_terms", nz10 == exp_nz10)

    # 6. Wolstenholme B = 3^10 quadratic shift mod 3^34
    p0_hi = 1
    s1_hi = 0
    s2_hi = 0
    for j in range(1, B):
        if j % 3 == 0:
            continue
        p0_hi = (p0_hi * j) % MOD_CHK
        invj = pow(j, -1, MOD_CHK)
        s1_hi = (s1_hi + invj) % MOD_CHK
        s2_hi = (s2_hi + invj * invj) % MOD_CHK
    inv2_hi = pow(2, -1, MOD_CHK)
    e2_hi = ((s1_hi * s1_hi - s2_hi) * inv2_hi) % MOD_CHK
    p0 = p0_hi % MOD_Y
    bs1 = (B * s1_hi) % MOD_Y
    b2e2 = (B * B * e2_hi) % MOD_Y

    check("wolstenholme_P0_mod_3p32", p0 == 978340547295674)
    check("wolstenholme_P0_compat_3p31", p0 % MOD_PREV == 360667151011727)
    check("wolstenholme_BS1_mod_3p32", bs1 == 343151886824415)
    check("wolstenholme_B2e2_mod_3p32", b2e2 == 343151886824415)
    check("wolstenholme_BS1_eq_B2e2", bs1 == b2e2)

    p1_chk = 1
    for j in range(1, B):
        if j % 3 == 0:
            continue
        p1_chk = (p1_chk * (B + j)) % MOD_CHK
    form1 = (p0_hi * (1 + B * s1_hi + B * B * e2_hi)) % MOD_CHK
    check("wolstenholme_direct_PB_mod_3p34", p1_chk == form1)

    def u3_fact_mod_shifted(n, mod):
        res = 1
        p0_m = p0_hi % mod
        bs1_m = (B * s1_hi) % mod
        b2e2_m = (B * B * e2_hi) % mod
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
            if val < 38:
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
    for m in range(1, 11):
        vv = v3(cm[m])
        m_sub = 3 ** (29 - vv)
        qd = {k: q[k] % m_sub for k in range(2, 36) if q[k] % m_sub != 0}
        qp = poly_pow_dict(qd, m, m_sub)
        q_polys[m] = (m_sub, qp)
        if qp:
            max_shift = max(max_shift, max(qp.keys()))
    check("max_shift_eq_41", max_shift == 41)

    def eval_yk_fast(k):
        lo = k - max_shift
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
        for m in range(1, 11):
            m_sub, qp = q_polys[m]
            r = m - 1
            den = 1
            for j in range(1, r + 1):
                den *= 2 * j - 1
            vden = v3(den)
            den_u = den // (3 ** vden)
            inv_den_u = pow(den_u, -1, m_sub)
            m_hi = m_sub * (3 ** vden)
            tm = 0
            for idx, coeff in qp.items():
                x = k - idx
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

    # 7. Cross-checks against direct series
    for kt in (45, 80, 119):
        check(f"fast_vs_direct_k_{kt}", eval_yk_fast(kt) == y[kt])

    # 8. Base block m = 122 mod 3^32 and compatibility mod 3^31
    exp_base = {
        366: (1122012997937955, 504339601654008, 3),
        367: (1579780048198446, 344433255630552, 6),
        368: (1411780808698596, 176434016130702, 3),
    }
    for k, (val, prev_val, val3) in exp_base.items():
        yk = eval_yk_fast(k)
        check(f"base_block_y_{k}", yk == val and v3(yk) == val3)
        check(f"base_block_compat_y_{k}", yk % MOD_PREV == prev_val)

    # 9. Twin repunit tower m = 16..20 mod 3^32
    exp_tower = [
        (16, 45753584909922, 937948490653401, 28, False),
        (17, 1715759434122075, 892194905743479, 29, False),
        (18, 411782264189298, 1029455660473245, 30, False),
        (19, 617673396283947, 617673396283947, 31, True),
        (20, 0, 0, 999, True),
    ]
    for m, ey1, ey2, ev3, eeq in exp_tower:
        k1 = (3 ** (m + 11) + 1) // 2 + 12395
        k2 = (3 ** (m + 12) + 1) // 2 + 71444
        y1 = eval_yk_fast(k1)
        y2 = eval_yk_fast(k2)
        check(f"tower_m_{m}_y1", y1 == ey1 and v3(y1) == ev3)
        check(f"tower_m_{m}_y2", y2 == ey2 and v3(y2) == ev3)
        check(f"tower_m_{m}_eq", (y1 == y2) == eeq)

    print(f"SUMMARY: {passed}/{passed + failed} PASS, {failed} FAIL")
    if failed > 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
