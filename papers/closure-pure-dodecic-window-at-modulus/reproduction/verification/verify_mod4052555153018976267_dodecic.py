from fractions import Fraction
import math
import sys

MOD_Y = 3 ** 39          # 4,052,555,153,018,976,267
MOD_D = 3 ** 36          # 150,094,635,296,999,121
MOD_PREV = 3 ** 38       # 1,350,851,717,672,992,089
MOD_CHK = 3 ** 41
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


def eval_PB_direct(B_val, mod):
    prod = 1
    for j in range(1, B_val):
        if j % 3 == 0:
            continue
        prod = (prod * (B_val + j)) % mod
    return prod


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
    check("mod_y_exact", MOD_Y == 4052555153018976267)
    check("mod_d_exact", MOD_D == 150094635296999121)
    check("mod_prev_exact", MOD_PREV == 1350851717672992089)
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
        34: 2534931618349318488,
        35: 900567811781994726,
        36: 350220815692997949,
        37: 3602271247127978904,
        38: 0,
        39: 1350851717672992089,
        40: 0,
        41: 0,
    }
    exp_q = {
        34: 46943178117579972,
        35: 16677181699666569,
        36: 81532888309481004,
        37: 66708726798666276,
        38: 0,
        39: 100063090197999414,
    }
    for k, val in exp_T.items():
        check(f"T_{k}_mod_3p39", T[k] == val, f"got={T[k]} exp={val}")
    for k, val in exp_q.items():
        check(f"q_{k}_mod_3p36", q[k] == val, f"got={q[k]} exp={val}")

    # 3. Exact Catalan valuation identity and c_m mod 3^36
    cm = {}
    cm_val = {}
    cat_ok = True
    for m in range(1, 16):
        c_cat = catalan(m - 1)
        f_cat = Fraction(((-1) ** (m - 1)) * (3 ** (3 * m - 3)) * c_cat, 2 ** (m - 1))
        f_bin = Fraction(1, 1)
        for j in range(m):
            f_bin *= Fraction(1, 2) - j
        f_bin /= math.factorial(m)
        f_bin *= 54 ** m
        f_bin /= 27
        if f_cat != f_bin or v3(f_bin.numerator) != 3 * m - 3 + v3(c_cat):
            cat_ok = False
        cm_val[m] = v3(f_cat.numerator)
        cm[m] = (f_cat.numerator * pow(f_cat.denominator, -1, MOD_D)) % MOD_D

    check("catalan_identity_m_1_to_15", cat_ok)
    check("c_11_mod_3p36", cm[11] == 116534380765571334 and cm_val[11] == 30)
    check("c_12_mod_3p36", cm[12] == 122299332464221506 and cm_val[12] == 33)
    check("c_12_u27_eq_22", ((cm[12] // (3 ** 33)) % 27) == 22)
    check("c_13_vanishes", cm[13] == 0 and cm_val[13] == 36)
    check("c_14_vanishes", cm[14] == 0 and cm_val[14] == 39)
    check("c_15_vanishes_v3_44", cm[15] == 0 and cm_val[15] == 44)

    # 4. Direct series y_k vs dodecic and undecic-only laws (0 <= k < 120)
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

    d_undec = [0] * (N_SERIES + 1)
    d_dodec = [0] * (N_SERIES + 1)
    t12_mod27 = [0] * (N_SERIES + 1)
    for m in range(1, 13):
        vv = v3(cm[m])
        m_sub = 3 ** (36 - vv)
        qm = [x % m_sub for x in q]
        qpow = poly_pow(qm, m, N_SERIES, m_sub)
        gm = pow_gamma_series(1 - 2 * m, N_SERIES, m_sub)
        term = poly_mul(qpow, gm, N_SERIES, m_sub)
        if m == 12:
            t12_mod27 = [x % 27 for x in term]
        for k in range(N_SERIES + 1):
            add = (cm[m] * term[k]) % MOD_D
            if m <= 11:
                d_undec[k] = (d_undec[k] + add) % MOD_D
            d_dodec[k] = (d_dodec[k] + add) % MOD_D

    mm_dod = [k for k in range(N_SERIES) if d_dodec[k] != d_direct[k]]
    mm_und = [k for k in range(N_SERIES) if d_undec[k] != d_direct[k]]
    check("dodecic_law_zero_mismatches", len(mm_dod) == 0, f"got={len(mm_dod)}")
    check("undecic_ablation_96_mismatches", len(mm_und) == 96, f"got={len(mm_und)}")
    check("undecic_ablation_starts_24_to_43", mm_und[:20] == list(range(24, 44)))

    for res in (0, 1, 2):
        ks = [k for k in mm_und if k % 3 == res]
        l0 = [k for k in ks if v3(t12_mod27[k]) == 0]
        l1 = [k for k in ks if v3(t12_mod27[k]) == 1]
        l2 = [k for k in ks if v3(t12_mod27[k]) == 2]
        check(f"res_class_{res}_total_32", len(ks) == 32, f"got={len(ks)}")
        check(f"res_class_{res}_mod3_23", len(l0) == 23, f"got={len(l0)}")
        check(f"res_class_{res}_mod9_9", len(l1) == 9, f"got={len(l1)}")
        check(f"res_class_{res}_mod27_0", len(l2) == 0, f"got={len(l2)}")

    # 5. Q_27^12 mod 27 exact 23-term structure and max_shift=49
    Q27 = {k: q[k] % 27 for k in range(2, N_SERIES) if q[k] % 27 != 0}
    check("Q27_nonzero_terms", sorted(Q27.items()) == [(2, 10), (3, 20), (4, 20), (5, 24)])
    Q27_12 = poly_pow_dict(Q27, 12, 27)
    terms27 = sorted((k, v) for k, v in Q27_12.items() if k < N_SERIES)
    exp_terms27 = [
        (24, 1), (25, 24), (26, 18), (27, 11), (28, 9), (29, 24), (30, 2), (31, 18),
        (32, 9), (33, 8), (34, 12), (35, 9), (36, 16), (38, 12), (39, 1), (40, 18),
        (42, 11), (43, 3), (44, 18), (45, 16), (47, 3), (48, 10), (49, 9),
    ]
    check("Q27_12_exact_23_terms", terms27 == exp_terms27)
    check("Q27_12_max_shift_49", max(k for k, _ in terms27) == 49)
    new_mod27 = [(k, v) for k, v in terms27 if v % 9 == 0]
    check(
        "Q27_12_8_mult_of_9_terms",
        new_mod27 == [(26, 18), (28, 9), (31, 18), (32, 9), (35, 9), (40, 18), (44, 18), (49, 9)],
    )
    proj9 = [(k, v % 9) for k, v in terms27 if v % 9 != 0]
    check(
        "Q27_12_projects_to_Q9_12",
        proj9 == [
            (24, 1), (25, 6), (27, 2), (29, 6), (30, 2),
            (33, 8), (34, 3), (36, 7), (38, 3), (39, 1),
            (42, 2), (43, 3), (45, 7), (47, 3), (48, 1),
        ],
    )

    # 6. Wolstenholme B = 3^10 quadratic shift mod 3^39 (cross-check mod 3^41)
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
    PB_direct = eval_PB_direct(B, MOD_CHK)
    check("wolstenholme_PB0_mod_3p39", (P0 % MOD_Y) == 645829366267736342)
    check("wolstenholme_PB0_d38_eq_0", ((P0 % MOD_Y) // MOD_PREV) == 0)
    check("wolstenholme_BS1_mod_3p39", ((B * S1) % MOD_Y) == 2018282137546479264)
    check("wolstenholme_B2e2_mod_3p39", ((B * B * e2) % MOD_Y) == 2018282137546479264)
    check("wolstenholme_balance_diff_zero_mod_3p39", ((B * S1 - B * B * e2) % MOD_Y) == 0)
    check("wolstenholme_BS1_d38_eq_1", (((B * S1) % MOD_Y) // MOD_PREV) == 1)
    check("wolstenholme_direct_vs_quad_mod_3p41", PB_direct == PB_quad)

    # 7. Independent Wolstenholme-shifted binomial evaluator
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
            if val < 45:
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
    for m in range(1, 13):
        vv = v3(cm[m])
        m_sub = 3 ** (36 - vv)
        qd = {k: q[k] % m_sub for k in range(2, 43) if q[k] % m_sub != 0}
        qp = poly_pow_dict(qd, m, m_sub)
        q_polys[m] = (m_sub, qp)
        if qp:
            max_shift = max(max_shift, max(qp.keys()))
    check("q_polys_max_shift_49", max_shift == 49)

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
        for m in range(1, 13):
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

    for kt in (56, 80, 119):
        check(f"fast_eval_sanity_k_{kt}", eval_yk_fast(kt) == y[kt])

    # 8. Base block m=122 mod 3^39
    b366 = eval_yk_fast(366)
    b367 = eval_yk_fast(367)
    b368 = eval_yk_fast(368)
    check("base_366_exact", b366 == 2517523429458738033 and v3(b366) == 3 and b366 // MOD_PREV == 1)
    check("base_367_exact", b367 == 1102273772226192000 and v3(b367) == 6 and b367 // MOD_PREV == 0)
    check("base_368_exact", b368 == 3977993106084749382 and v3(b368) == 3 and b368 // MOD_PREV == 2)

    # 9. Twin repunit tower m=23..27 mod 3^39
    exp_tower = {
        23: (3952492062820976853, 2001261803959988280, False),
        24: (300189270593998242, 2101324894157987694, False),
        25: (3151987341236981541, 1801135623563989452, False),
        26: (2701703435345984178, 2701703435345984178, True),
        27: (0, 0, True),
    }
    for m, (e1, e2_val, e_eq) in exp_tower.items():
        k1 = (3 ** (m + 11) + 1) // 2 + 12395
        k2 = (3 ** (m + 12) + 1) // 2 + 71444
        y1 = eval_yk_fast(k1)
        y2 = eval_yk_fast(k2)
        check(
            f"tower_m_{m}_exact",
            y1 == e1 and y2 == e2_val and (y1 == y2) == e_eq,
            f"got=({y1},{y2})",
        )
    check("tower_m_26_eq_2_3p38", exp_tower[26][0] == 2 * MOD_PREV)

    print(f"SUMMARY: passed={passed} failed={failed}")
    sys.exit(0 if failed == 0 else 1)


if __name__ == "__main__":
    main()
