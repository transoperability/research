from fractions import Fraction
import sys

MOD_Y = 3 ** 34          # 16,677,181,699,666,569
MOD_D = 3 ** 31          # 617,673,396,283,947
MOD_PREV = 3 ** 33       # 5,559,060,566,555,523
MOD_CHK = 3 ** 36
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


def v3_frac(f):
    if f == 0:
        return 999
    return v3(f.numerator) - v3(f.denominator)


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


def main(mutate=None):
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
    check("mod_y_exact", MOD_Y == 16677181699666569)
    check("mod_d_exact", MOD_D == 617673396283947)
    check("mod_prev_exact", MOD_PREV == 5559060566555523)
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
        30: 9333731321624089 if mutate == 1 else 9333731321624088,
        31: 11941685661489642,
        32: 14824161510814728,
        33: 0,
        34: 0,
        35: 0,
        36: 0,
        37: 0,
    }
    exp_q = {
        30: 172846876326372,
        31: 221142327064623,
        32: 274521509459532,
        33: 0,
    }
    for k, val in exp_T.items():
        check(f"T_{k}_mod_3p34", T[k] == val, f"got={T[k]} exp={val}")
    for k, val in exp_q.items():
        check(f"q_{k}_mod_3p31", q[k] == val, f"got={q[k]} exp={val}")

    # 3. Binomial coefficients c_m mod 3^31
    cm = {}
    cm_val = {}
    for m in range(1, 16):
        f = Fraction(1, 1)
        for j in range(m):
            f *= Fraction(1, 2) - j
        f /= factorial_int(m)
        f *= 54 ** m
        f /= 27
        cm_val[m] = v3_frac(f)
        if m == 11:
            c11_exact = f
        cm[m] = (f.numerator * pow(f.denominator, -1, MOD_D)) % MOD_D

    check("c_9_mod_3p31", cm[9] == 305588758472442 and cm_val[9] == 24)
    check("c_10_mod_3p31", cm[10] == 427033459159272 and cm_val[10] == 27)
    check("c_11_mod_3p31", cm[11] == 411782264189298 and cm_val[11] == 30)
    check("c_11_congruent_2_3p30_mod_3p31", cm[11] == 2 * (3 ** 30))
    check("c_11_exact_rational", c11_exact == Fraction(3 ** 30 * 4199, 256))
    check("c_12_vanishes", cm[12] == 0 and cm_val[12] == 33)
    check("c_13_vanishes", cm[13] == 0 and cm_val[13] == 36)
    check("c_14_vanishes", cm[14] == 0 and cm_val[14] == 39)
    check("c_15_vanishes_v3_44", cm[15] == 0 and cm_val[15] == 44)

    # 4. Direct series y_k vs undecic and decic-only laws (0 <= k < 120)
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

    d_decic = [0] * (N_SERIES + 1)
    d_undec = [0] * (N_SERIES + 1)
    t11_mod3 = [0] * (N_SERIES + 1)
    for m in range(1, 12):
        vv = v3(cm[m])
        m_sub = 3 ** (31 - vv)
        qm = [x % m_sub for x in q]
        qpow = poly_pow(qm, m, N_SERIES, m_sub)
        gm = pow_gamma_series(1 - 2 * m, N_SERIES, m_sub)
        term = poly_mul(qpow, gm, N_SERIES, m_sub)
        if m == 11:
            t11_mod3 = [x % 3 for x in term]
        for k in range(N_SERIES + 1):
            add = (cm[m] * term[k]) % MOD_D
            if m <= 10:
                d_decic[k] = (d_decic[k] + add) % MOD_D
            d_undec[k] = (d_undec[k] + add) % MOD_D

    mm_und = [k for k in range(N_SERIES) if d_undec[k] != d_direct[k]]
    mm_dec = [k for k in range(N_SERIES) if d_decic[k] != d_direct[k]]
    check("undecic_law_zero_mismatches", len(mm_und) == 0, f"got={len(mm_und)}")
    check("decic_ablation_56_mismatches", len(mm_dec) == 56, f"got={len(mm_dec)}")
    check("decic_ablation_earliest_22", mm_dec[0] == 22)
    check(
        "decic_ablation_first_15",
        mm_dec[:15] == [22, 23, 24, 25, 27, 28, 29, 31, 32, 33, 34, 36, 37, 38, 40],
    )

    exp_res = {0: 16, 1: 24, 2: 16}
    for res, exp_nz in exp_res.items():
        nz = len([k for k in range(N_SERIES) if k % 3 == res and t11_mod3[k] != 0])
        check(f"t11_mod3_class_{res}_eq_{exp_nz}", nz == exp_nz)

    # 5. Frobenius factorization Q_3^11 = Q_3^9 * Q_3^2 mod 3
    q3 = [x % 3 for x in q]
    q3_11 = poly_pow(q3, 11, 60, 3)
    nz11 = [(i, v) for i, v in enumerate(q3_11) if v != 0]
    exp_nz11 = [
        (22, 1), (23, 1), (24, 2), (25, 2), (26, 1),
        (31, 2), (32, 2), (33, 1), (34, 1), (35, 2),
        (40, 2), (41, 2), (42, 1), (43, 1), (44, 2),
    ]
    q3_d = {i: v for i, v in enumerate(q3) if v != 0}
    frob_a = poly_pow_dict(q3_d, 9, 3)
    frob_b = poly_pow_dict(q3_d, 2, 3)
    check("Q3_pow11_count_15", len(nz11) == 15)
    check("Q3_pow11_exact_terms", nz11 == exp_nz11)
    check("Q3_pow9_exact", sorted(frob_a.items()) == [(18, 1), (27, 2), (36, 2)])
    check("Q3_pow2_exact", sorted(frob_b.items()) == [(4, 1), (5, 1), (6, 2), (7, 2), (8, 1)])
    check("frobenius_product_matches", sorted(poly_mul_dict(frob_a, frob_b, 3).items()) == nz11)

    # 6. Wolstenholme B = 3^10 quadratic shift mod 3^36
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

    check("gauss_factorial_P0_mod_3p34", p0 == 12096461680406720 and (p0 // MOD_PREV) == 2)
    exp_bs1 = 343151886824416 if mutate == 2 else 343151886824415
    check("gauss_factorial_BS1_mod_3p34", bs1 == exp_bs1)
    check("gauss_factorial_B2e2_mod_3p34", b2e2 == 343151886824415)
    check("gauss_factorial_BS1_eq_B2e2_eq_5_3p29", bs1 == b2e2 and bs1 == 5 * (3 ** 29) and (bs1 // MOD_PREV) == 0)

    p1_chk = 1
    for j in range(1, B):
        if j % 3 == 0:
            continue
        p1_chk = (p1_chk * (B + j)) % MOD_CHK
    form1 = (p0_hi * (1 + B * s1_hi + B * B * e2_hi)) % MOD_CHK
    check("gauss_factorial_direct_PB_mod_3p36", p1_chk == form1)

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
            if val < 40:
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
    for m in range(1, 12):
        vv = v3(cm[m])
        m_sub = 3 ** (31 - vv)
        qd = {k: q[k] % m_sub for k in range(2, 38) if q[k] % m_sub != 0}
        qp = poly_pow_dict(qd, m, m_sub)
        q_polys[m] = (m_sub, qp)
        if qp:
            max_shift = max(max_shift, max(qp.keys()))
    check("max_shift_eq_44", max_shift == 44)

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
        for m in range(1, 12):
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
    for kt in (48, 80, 119):
        check(f"fast_vs_direct_k_{kt}", eval_yk_fast(kt) == y[kt])

    # 8. Base block m = 122 mod 3^34 and compatibility mod 3^33
    exp_base = {
        366: (15946174508752683, 4828053375641637, 3),
        367: (1579780048198446, 1579780048198446, 6),
        368: (8823861564105960, 3264800997550437, 3),
    }
    for k, (val, prev_val, val3) in exp_base.items():
        yk = eval_yk_fast(k)
        check(f"base_block_y_{k}", yk == val and v3(yk) == val3)
        check(f"base_block_compat_y_{k}", yk % MOD_PREV == prev_val)

    # 9. Twin repunit tower m = 18..22 mod 3^34
    exp_tower = [
        (18, 411782264189298, 8441536415880609, 30, False),
        (19, 15441834907098675, 8029754151691311, 31, False),
        (20, 3706040377703682, 9265100944259205, 32, False),
        (21, 5559060566555524 if mutate == 3 else 5559060566555523, 5559060566555523, 33, True),
        (22, 0, 0, 999, True),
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
    args = sys.argv[1:]
    if not args:
        main(None)
    elif len(args) == 1 and args[0] == "--negative":
        main(1)
    elif len(args) == 2 and args[0] == "--negative" and args[1] in ("1", "2", "3"):
        main(int(args[1]))
    else:
        sys.stderr.write(f"Unknown argument(s): {' '.join(args)}\n")
        sys.stderr.write("Usage: python3 verify_mod16677181699666569_undecic.py [--negative [1|2|3]]\n")
        sys.exit(2)
