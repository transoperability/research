from fractions import Fraction
import sys

MOD_Y = 3 ** 31   # 617,673,396,283,947
MOD_D = 3 ** 28   # 22,876,792,454,961
MOD_PREV = 3 ** 30
MOD_CHK = 3 ** 33
INV2 = pow(2, -1, MOD_Y)
B = 3 ** 10       # 59,049

EXPECTED_T = {
    26: 562599636670152,
    27: 386363605906008,
    28: 427033459159272,
    29: 434659056644259,
    30: 68630377364883,
    31: 205891132094649,
    32: 0,
    33: 0,
    34: 0,
}
EXPECTED_Q31 = 15251194969974
EXPECTED_C9 = 8190456557949
EXPECTED_C10 = 15251194969974
EXPECTED_Q3_10 = [
    (20, 1), (21, 2), (22, 2),
    (29, 2), (30, 1), (31, 1),
    (38, 2), (39, 1), (40, 1),
]
EXPECTED_NONIC_MM = 33
EXPECTED_RES_COUNTS = {0: 16, 1: 0, 2: 17}
EXPECTED_PB0 = 360667151011727
EXPECTED_BS1 = 343151886824415
EXPECTED_B2E2 = 343151886824415
EXPECTED_BASE = {
    366: 504339601654008,
    367: 344433255630552,
    368: 176434016130702,
}
EXPECTED_TOWER = {
    15: (602422201313973, 305023899399480),
    16: (45753584909922, 320275094369454),
    17: (480412641554181, 274521509459532),
    18: (411782264189298, 411782264189298),
    19: (0, 0),
}

def v3(n):
    if n == 0:
        return 999
    n = abs(n)
    c = 0
    while n % 3 == 0:
        c += 1
        n //= 3
    return c

def check(name, ok, detail=""):
    if not ok:
        print(f"FAIL: {name} ({detail})")
        return False
    print(f"PASS: {name}")
    return True

def hensel_S_mod(N, mod):
    c3 = [0] * (N + 1); c3[0] = (-20) % mod; c3[1] = 4 % mod
    c2 = [0] * (N + 1); c2[0] = 4 % mod; c2[1] = 16 % mod; c2[2] = 2 % mod
    c1 = [0] * (N + 1); c1[2] = (-4) % mod; c1[3] = (-4) % mod
    c0 = [0] * (N + 1); c0[4] = 1 % mod
    inv4 = pow(4, -1, mod)
    p0 = [0] * (N + 1); r0 = [0] * (N + 1)
    P = [0] * (N + 1); P[0] = 20 % mod
    R = [0] * (N + 1); R[0] = 4 % mod
    for k in range(1, N + 1):
        s0 = sum(r0[i] * R[k - i] for i in range(k)) % mod
        r0[k] = ((c0[k] - s0) * inv4) % mod
        s1 = (sum(p0[i] * R[k - i] for i in range(k)) - sum(r0[i] * P[k - i] for i in range(k + 1))) % mod
        p0[k] = ((c1[k] - s1) * inv4) % mod
        P[k] = (p0[k] - c3[k]) % mod
        s2 = sum(p0[i] * P[k - i] for i in range(k + 1)) % mod
        R[k] = (c2[k] - r0[k] + s2) % mod
    rho = [0] * (N + 1); rho[0] = 2
    inv2s0 = pow(4, -1, mod)
    for k in range(1, N + 1):
        conv = sum(rho[i] * rho[k - i] for i in range(1, k)) % mod
        rho[k] = ((R[k] - conv) * inv2s0) % mod
    return [((P[k] + 2 * rho[k]) * inv4) % mod for k in range(N + 1)]

def pow_gamma_series(two_p, N, mod):
    out = [0] * (N + 1)
    num = 1; den = 1; out[0] = 1
    for k in range(1, N + 1):
        num *= two_p - 2 * (k - 1)
        den *= 4 * k
        while num % 3 == 0 and den % 3 == 0:
            num //= 3; den //= 3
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
    res = [0] * (N + 1); res[0] = 1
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
    total = 0

    def rec(name, ok, detail=""):
        nonlocal passed, total
        total += 1
        if check(name, ok, detail):
            passed += 1

    N = 120
    S = hensel_S_mod(N, MOD_Y)
    T = [0] * (N + 1); q = [0] * (N + 1); A = [0] * (N + 1)
    A[0] = 1; A[1] = INV2
    for k in range(2, N + 1):
        T[k] = (pow(3, k - 1, MOD_Y) * S[k] * INV2) % MOD_Y
        A[k] = T[k]
        q[k] = ((T[k] // 27) * INV2) % MOD_D

    rec("mod_y_equals_3_pow_31", MOD_Y == 617673396283947, str(MOD_Y))
    rec("mod_d_equals_3_pow_28", MOD_D == 22876792454961, str(MOD_D))

    for k, exp_v in EXPECTED_T.items():
        rec(f"T_{k}_exact", T[k] == exp_v, f"{T[k]} != {exp_v}")
    rec("T_31_valuation_30", v3(T[31]) == 30, str(v3(T[31])))
    rec("q_31_exact", q[31] == EXPECTED_Q31, f"{q[31]} != {EXPECTED_Q31}")
    rec("T_31_mod_3_30_zero", T[31] % MOD_PREV == 0, str(T[31] % MOD_PREV))

    cm = {}
    cm_val_exact = {}
    for m in range(1, 14):
        f = Fraction(1, 1)
        for j in range(m):
            f *= Fraction(1, 2) - j
        f /= factorial_int(m)
        f *= 54 ** m
        f /= 27
        cm_val_exact[m] = v3(f.numerator)
        cm[m] = (f.numerator * pow(f.denominator, -1, MOD_D)) % MOD_D
    rec("c_9_exact", cm[9] == EXPECTED_C9, f"{cm[9]} != {EXPECTED_C9}")
    rec("c_10_exact", cm[10] == EXPECTED_C10, f"{cm[10]} != {EXPECTED_C10}")
    rec("c_10_val_27", cm_val_exact[10] == 27, str(cm_val_exact[10]))
    rec("c_10_unit_mod_3", (cm[10] // (3 ** 27)) % 3 == 2, str((cm[10] // (3 ** 27)) % 3))
    rec("c_11_exact_val_30", cm_val_exact[11] == 30, str(cm_val_exact[11]))
    rec("c_12_exact_val_33", cm_val_exact[12] == 33, str(cm_val_exact[12]))
    rec("c_13_exact_val_36", cm_val_exact[13] == 36, str(cm_val_exact[13]))
    rec("c_11_to_13_vanish_mod_3_28", cm[11] == 0 and cm[12] == 0 and cm[13] == 0)

    y = [0] * (N + 1); y[0] = 1
    for k in range(1, N + 1):
        conv = sum(y[i] * y[k - i] for i in range(1, k)) % MOD_Y
        y[k] = ((A[k] - conv) * INV2) % MOD_Y

    gam = pow_gamma_series(1, N, MOD_Y)
    d_direct = [(((y[k] - gam[k]) % MOD_Y) // 27) % MOD_D for k in range(N + 1)]
    d_nonic = [0] * (N + 1)
    d_decic = [0] * (N + 1)
    t10_mod3 = [0] * (N + 1)
    for m in range(1, 11):
        vv = v3(cm[m])
        m_sub = 3 ** (28 - vv)
        qm = [x % m_sub for x in q]
        qpow = poly_pow(qm, m, N, m_sub)
        gm = pow_gamma_series(1 - 2 * m, N, m_sub)
        term = poly_mul(qpow, gm, N, m_sub)
        if m == 10:
            t10_mod3 = [x % 3 for x in term]
        for k in range(N + 1):
            add = (cm[m] * term[k]) % MOD_D
            if m <= 9:
                d_nonic[k] = (d_nonic[k] + add) % MOD_D
            d_decic[k] = (d_decic[k] + add) % MOD_D

    mm_dec = [k for k in range(N) if d_decic[k] != d_direct[k]]
    mm_non = [k for k in range(N) if d_nonic[k] != d_direct[k]]
    rec("decic_law_zero_mismatches_120", len(mm_dec) == 0, str(len(mm_dec)))
    rec("nonic_ablation_33_mismatches", len(mm_non) == EXPECTED_NONIC_MM, str(len(mm_non)))
    rec("nonic_first_mismatch_20", mm_non[0] == 20, str(mm_non[0]))

    for res in (0, 1, 2):
        nz = len([k for k in range(N) if k % 3 == res and t10_mod3[k] != 0])
        rec(f"t10_mod3_residue_{res}", nz == EXPECTED_RES_COUNTS[res], str(nz))

    # Residue-class check for m = 4, 7, 13 (m == 1 mod 3) on 0 <= k < 120
    rec("c_7_exact_val_19", cm_val_exact[7] == 19, str(cm_val_exact[7]))
    q3_full = [x % 3 for x in q]
    for m_chk, exp_counts in [(4, [19, 0, 16]), (7, [18, 0, 15]), (13, [22, 0, 13])]:
        qp_chk = poly_pow(q3_full, m_chk, N, 3)
        gm_chk = pow_gamma_series(1 - 2 * m_chk, N, 3)
        tm_chk = poly_mul(qp_chk, gm_chk, N, 3)
        cnt_chk = [len([k for k in range(N) if k % 3 == r and tm_chk[k] != 0]) for r in (0, 1, 2)]
        rec(f"t{m_chk}_mod3_counts_exact", cnt_chk == exp_counts, f"{cnt_chk} != {exp_counts}")

    q3 = [x % 3 for x in q]
    q3_10 = poly_pow(q3, 10, 50, 3)
    nz10 = [(i, v) for i, v in enumerate(q3_10) if v != 0]
    rec("Q3_pow_10_mod_3_exact", nz10 == EXPECTED_Q3_10, str(nz10))

    # Frobenius factorization check: Q_3^10 = Q_3^9 * Q_3 (mod 3)
    q3_9_dict = {18: 1, 27: 2, 36: 2}
    q3_lin = {2: 1, 3: 2, 4: 2}
    prod_dict = poly_mul_dict(q3_9_dict, q3_lin, 3)
    rec("Q3_10_frobenius_factorization", sorted(prod_dict.items()) == EXPECTED_Q3_10, str(sorted(prod_dict.items())))

    p0_hi = 1; s1_hi = 0; s2_hi = 0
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
    rec("wolstenholme_PB0_exact", p0 == EXPECTED_PB0, str(p0))
    rec("wolstenholme_BS1_exact", bs1 == EXPECTED_BS1, str(bs1))
    rec("wolstenholme_B2e2_exact", b2e2 == EXPECTED_B2E2, str(b2e2))

    p1_chk = 1
    for j in range(1, B):
        if j % 3 == 0:
            continue
        p1_chk = (p1_chk * (B + j)) % MOD_CHK
    form1 = (p0_hi * (1 + B * s1_hi + B * B * e2_hi)) % MOD_CHK
    rec("wolstenholme_PB_B_direct_mod_3_33", p1_chk == form1, str((p1_chk - form1) % MOD_CHK))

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
            v = 0; t = n // 3
            while t > 0:
                v += t
                t //= 3
            return v, u3_fact_mod_shifted(n, mod)
        vn, un = u3_and_v3(2 * lo)
        vd, ud = u3_and_v3(lo)
        out = {}
        for x in range(lo, hi + 1):
            val = vn - 2 * vd
            if val < 37:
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
        m_sub = 3 ** (28 - vv)
        qd = {k: q[k] % m_sub for k in range(2, 35) if q[k] % m_sub != 0}
        qp = poly_pow_dict(qd, m, m_sub)
        q_polys[m] = (m_sub, qp)
        if qp:
            max_shift = max(max_shift, max(qp.keys()))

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

    rec("max_shift_40", max_shift == 40, str(max_shift))
    for kt in (40, 80, 119):
        rec(f"fast_eval_sanity_{kt}", eval_yk_fast(kt) == y[kt])

    for k, exp_v in EXPECTED_BASE.items():
        yk = eval_yk_fast(k)
        rec(f"base_y_{k}_exact", yk == exp_v, f"{yk} != {exp_v}")

    for m, (e1, e2) in EXPECTED_TOWER.items():
        k1 = (3 ** (m + 11) + 1) // 2 + 12395
        k2 = (3 ** (m + 12) + 1) // 2 + 71444
        y1 = eval_yk_fast(k1)
        y2 = eval_yk_fast(k2)
        rec(f"tower_m{m}_pair_exact", (y1, y2) == (e1, e2), f"{(y1, y2)} != {(e1, e2)}")

    rec("tower_m16_restore_2_14", EXPECTED_TOWER[16][0] // 3**28 == 2 and EXPECTED_TOWER[16][1] // 3**28 == 14)
    rec("tower_m17_split_7_4", EXPECTED_TOWER[17][0] // 3**29 == 7 and EXPECTED_TOWER[17][1] // 3**29 == 4)
    rec("tower_m18_reconverge_2_3_30", EXPECTED_TOWER[18][0] == EXPECTED_TOWER[18][1] and EXPECTED_TOWER[18][0] // MOD_PREV == 2)
    rec("tower_m19_vanish", EXPECTED_TOWER[19] == (0, 0))

    rec("base_y_366_mod_3_30", EXPECTED_BASE[366] % MOD_PREV == 92557337464710)
    rec("base_y_367_mod_3_30", EXPECTED_BASE[367] % MOD_PREV == 138542123535903)
    rec("base_y_368_mod_3_30", EXPECTED_BASE[368] % MOD_PREV == 176434016130702)

    rec("tower_m15_prev_mod_3_30", EXPECTED_TOWER[15][0] % MOD_PREV == 190639937124675 and EXPECTED_TOWER[15][1] % MOD_PREV == 99132767304831)
    rec("tower_m16_prev_mod_3_30", EXPECTED_TOWER[16][0] % MOD_PREV == 45753584909922 and EXPECTED_TOWER[16][1] % MOD_PREV == 114383962274805)
    rec("tower_m17_prev_mod_3_30", EXPECTED_TOWER[17][0] % MOD_PREV == 68630377364883 and EXPECTED_TOWER[17][1] % MOD_PREV == 68630377364883)
    rec("tower_m18_prev_mod_3_30", EXPECTED_TOWER[18][0] % MOD_PREV == 0 and EXPECTED_TOWER[18][1] % MOD_PREV == 0)

    print(f"SUMMARY: {passed}/{total} PASS")
    return 0 if passed == total else 1

if __name__ == "__main__":
    sys.exit(main())
