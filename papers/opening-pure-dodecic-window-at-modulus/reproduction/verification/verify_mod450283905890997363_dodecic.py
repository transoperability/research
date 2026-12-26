from fractions import Fraction
import math
import sys

MOD_Y = 3 ** 37          # 450,283,905,890,997,363
MOD_D = 3 ** 34          # 16,677,181,699,666,569
MOD_PREV = 3 ** 36       # 150,094,635,296,999,121
MOD_CHK = 3 ** 39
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
    check("mod_y_exact", MOD_Y == 450283905890997363)
    check("mod_d_exact", MOD_D == 16677181699666569)
    check("mod_prev_exact", MOD_PREV == 150094635296999121)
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
        33: 116740271897665983,
        34: 283512088894331673,
        35: 0,
        36: 350220815692997949,
        37: 0,
        38: 0,
        39: 0,
    }
    exp_q = {
        33: 10500447736827099,
        34: 13588814718246834,
        35: 0,
        36: 14824161510814728,
        37: 0,
    }
    for k, val in exp_T.items():
        check(f"T_{k}_mod_3p37", T[k] == val, f"got={T[k]} exp={val}")
    for k, val in exp_q.items():
        check(f"q_{k}_mod_3p34", q[k] == val, f"got={q[k]} exp={val}")

    # 3. Exact Catalan valuation identity and c_m mod 3^34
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
    check("c_10_mod_3p34", cm[10] == 5986094025714795 and cm_val[10] == 27)
    check("c_11_mod_3p34", cm[11] == 16471290567571920 and cm_val[11] == 30)
    check("c_12_mod_3p34", cm[12] == 5559060566555523 and cm_val[12] == 33)
    check("c_12_eq_1_3p33", cm[12] == 3 ** 33)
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
    t12_mod3 = [0] * (N_SERIES + 1)
    for m in range(1, 13):
        vv = v3(cm[m])
        m_sub = 3 ** (34 - vv)
        qm = [x % m_sub for x in q]
        qpow = poly_pow(qm, m, N_SERIES, m_sub)
        gm = pow_gamma_series(1 - 2 * m, N_SERIES, m_sub)
        term = poly_mul(qpow, gm, N_SERIES, m_sub)
        if m == 12:
            t12_mod3 = [x % 3 for x in term]
        for k in range(N_SERIES + 1):
            add = (cm[m] * term[k]) % MOD_D
            if m <= 11:
                d_undec[k] = (d_undec[k] + add) % MOD_D
            d_dodec[k] = (d_dodec[k] + add) % MOD_D

    mm_dod = [k for k in range(N_SERIES) if d_dodec[k] != d_direct[k]]
    mm_und = [k for k in range(N_SERIES) if d_undec[k] != d_direct[k]]
    check("dodecic_law_zero_mismatches", len(mm_dod) == 0, f"got={len(mm_dod)}")
    check("undecic_ablation_69_mismatches", len(mm_und) == 69, f"got={len(mm_und)}")
    check("undecic_ablation_contiguous_24_to_38", mm_und[:15] == list(range(24, 39)))

    for res in (0, 1, 2):
        ks = [k for k in mm_und if k % 3 == res]
        check(f"res_class_{res}_eq_23", len(ks) == 23, f"got={len(ks)}")

    # 5. Frobenius factorization of Q_3^12 mod 3
    Q3 = {k: q[k] % 3 for k in range(N_SERIES + 1) if q[k] % 3 != 0}
    Q3_3 = poly_pow_dict(Q3, 3, 3)
    Q3_9 = poly_pow_dict(Q3, 9, 3)
    Q3_12 = poly_pow_dict(Q3, 12, 3)
    Q3_frob = poly_mul_dict(Q3_9, Q3_3, 3)
    check("Q3_3_exact", sorted(Q3_3.items()) == [(6, 1), (9, 2), (12, 2)])
    check("Q3_9_exact", sorted(Q3_9.items()) == [(18, 1), (27, 2), (36, 2)])
    check("Q3_12_frobenius_match", Q3_12 == Q3_frob)
    exp_terms = [
        (24, 1), (27, 2), (30, 2), (33, 2), (36, 1), (39, 1), (42, 2), (45, 1), (48, 1),
    ]
    got_terms = sorted((k, v) for k, v in Q3_12.items() if k < N_SERIES)
    check("Q3_12_exact_9_terms", got_terms == exp_terms)
    check("Q3_12_max_shift_48", max(k for k, _ in got_terms) == 48)
    check("Q3_12_all_shifts_div_3", all(k % 3 == 0 for k, _ in got_terms))

    # 6. Wolstenholme B = 3^10 quadratic shift mod 3^37 (and cross-check mod 3^39)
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
    check("wolstenholme_PB0_mod_3p37", (P0 % MOD_Y) == 195545460376738979)
    check("wolstenholme_PB0_d36_eq_1", ((P0 % MOD_Y) // MOD_PREV) == 1)
    check("wolstenholme_BS1_mod_3p37", ((B * S1) % MOD_Y) == 217146513982489812)
    check("wolstenholme_B2e2_mod_3p37", ((B * B * e2) % MOD_Y) == 217146513982489812)
    check("wolstenholme_balance_diff_zero_mod_3p37", ((B * S1 - B * B * e2) % MOD_Y) == 0)
    check("wolstenholme_BS1_d36_eq_1", (((B * S1) % MOD_Y) // MOD_PREV) == 1)
    check("wolstenholme_direct_vs_quad_mod_3p39", PB_direct == PB_quad)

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
            if val < 43:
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
        m_sub = 3 ** (34 - vv)
        qd = {k: q[k] % m_sub for k in range(2, 41) if q[k] % m_sub != 0}
        qp = poly_pow_dict(qd, m, m_sub)
        q_polys[m] = (m_sub, qp)
        if qp:
            max_shift = max(max_shift, max(qp.keys()))
    check("q_polys_max_shift_48", max_shift == 48)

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

    for kt in (50, 80, 119):
        check(f"fast_eval_sanity_k_{kt}", eval_yk_fast(kt) == y[kt])

    # 8. Base block m=122 mod 3^37
    b366 = eval_yk_fast(366)
    b367 = eval_yk_fast(367)
    b368 = eval_yk_fast(368)
    check("base_366_exact", b366 == 266103900003751218 and v3(b366) == 3 and b366 // MOD_PREV == 1)
    check("base_367_exact", b367 == 201705960444197274 and v3(b367) == 6 and b367 // MOD_PREV == 1)
    check("base_368_exact", b368 == 375721858956770478 and v3(b368) == 3 and b368 // MOD_PREV == 2)

    # 9. Twin repunit tower m=21..25 mod 3^37
    exp_tower = {
        21: (439165784757886317, 222362422662220920, 33, False),
        22: (33354363399333138, 233480543795331966, 34, False),
        23: (350220815692997949, 200126180395998828, 35, False),
        24: (300189270593998242, 300189270593998242, 36, True),
        25: (0, 0, 999, True),
    }
    for m, (ey1, ey2, ev, eeq) in exp_tower.items():
        k1 = (3 ** (m + 11) + 1) // 2 + 12395
        k2 = (3 ** (m + 12) + 1) // 2 + 71444
        y1 = eval_yk_fast(k1)
        y2 = eval_yk_fast(k2)
        check(
            f"tower_m_{m}_exact",
            y1 == ey1 and y2 == ey2 and v3(y1) == ev and ((y1 == y2) == eeq),
            f"got=({y1},{y2})",
        )
    check("tower_m_24_eq_2_3p36", exp_tower[24][0] == 2 * MOD_PREV)

    print(f"SUMMARY: passed={passed} failed={failed}")
    sys.exit(0 if failed == 0 else 1)


if __name__ == "__main__":
    main()
