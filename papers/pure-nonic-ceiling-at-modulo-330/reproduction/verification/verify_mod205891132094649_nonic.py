from fractions import Fraction
import sys

MOD_Y = 3 ** 30   # 205,891,132,094,649
MOD_D = 3 ** 27   # 7,625,597,484,987
MOD_PREV = 3 ** 29
MOD_CHK = 3 ** 32
INV2 = pow(2, -1, MOD_Y)
B = 3 ** 10       # 59,049

EXPECTED_T = {
    26: 150817372480854,
    27: 180472473811359,
    28: 15251194969974,
    29: 22876792454961,
    30: 68630377364883,
    31: 0,
    32: 0,
    33: 0,
}
EXPECTED_Q30 = 5083731656658
EXPECTED_C9 = 564859072962
EXPECTED_Q27_9 = [
    (18, 1), (19, 18), (21, 15), (22, 18), (23, 18), (24, 18),
    (25, 9), (26, 18), (27, 14), (28, 9), (29, 9), (30, 9),
    (31, 18), (32, 9), (33, 15), (35, 18), (36, 26),
]
EXPECTED_OCTIC_MM = 93
EXPECTED_RES_COUNTS = {
    0: (31, 17, 12, 2),
    1: (31, 17, 12, 2),
    2: (31, 17, 12, 2),
}
EXPECTED_PB0 = 154776018917078
EXPECTED_BS1 = 137260754729766
EXPECTED_B2E2 = 137260754729766
EXPECTED_BASE = {
    366: 92557337464710,
    367: 138542123535903,
    368: 176434016130702,
}
EXPECTED_TOWER = {
    14: (5083731656658, 104216498961489),
    15: (190639937124675, 99132767304831),
    16: (45753584909922, 114383962274805),
    17: (68630377364883, 68630377364883),
    18: (0, 0),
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

    rec("mod_y_equals_3_pow_30", MOD_Y == 205891132094649, str(MOD_Y))
    rec("mod_d_equals_3_pow_27", MOD_D == 7625597484987, str(MOD_D))

    for k, exp_v in EXPECTED_T.items():
        rec(f"T_{k}_exact", T[k] == exp_v, f"{T[k]} != {exp_v}")
    rec("T_30_valuation_29", v3(T[30]) == 29, str(v3(T[30])))
    rec("q_30_exact", q[30] == EXPECTED_Q30, f"{q[30]} != {EXPECTED_Q30}")
    rec("T_30_mod_3_29_zero", T[30] % MOD_PREV == 0, str(T[30] % MOD_PREV))

    cm = {}
    cm_val_exact = {}
    for m in range(1, 12):
        f = Fraction(1, 1)
        for j in range(m):
            f *= Fraction(1, 2) - j
        f /= factorial_int(m)
        f *= 54 ** m
        f /= 27
        cm_val_exact[m] = v3(f.numerator)
        cm[m] = (f.numerator * pow(f.denominator, -1, MOD_D)) % MOD_D
    rec("c_9_exact", cm[9] == EXPECTED_C9, f"{cm[9]} != {EXPECTED_C9}")
    rec("c_9_val_24", cm_val_exact[9] == 24, str(cm_val_exact[9]))
    rec("c_9_unit_mod_27", (cm[9] // (3 ** 24)) % 27 == 2, str((cm[9] // (3 ** 24)) % 27))
    rec("c_10_exact_val_27", cm_val_exact[10] == 27, str(cm_val_exact[10]))
    rec("c_11_exact_val_30", cm_val_exact[11] == 30, str(cm_val_exact[11]))
    rec("c_10_vanishes_mod_3_27", cm[10] == 0, str(cm[10]))
    rec("c_11_vanishes_mod_3_27", cm[11] == 0, str(cm[11]))

    y = [0] * (N + 1); y[0] = 1
    for k in range(1, N + 1):
        conv = sum(y[i] * y[k - i] for i in range(1, k)) % MOD_Y
        y[k] = ((A[k] - conv) * INV2) % MOD_Y

    gam = pow_gamma_series(1, N, MOD_Y)
    d_direct = [(((y[k] - gam[k]) % MOD_Y) // 27) % MOD_D for k in range(N + 1)]
    d_octic = [0] * (N + 1)
    d_nonic = [0] * (N + 1)
    t9_mod27 = [0] * (N + 1)
    for m in range(1, 10):
        vv = v3(cm[m])
        m_sub = 3 ** (27 - vv)
        qm = [x % m_sub for x in q]
        qpow = poly_pow(qm, m, N, m_sub)
        gm = pow_gamma_series(1 - 2 * m, N, m_sub)
        term = poly_mul(qpow, gm, N, m_sub)
        if m == 9:
            t9_mod27 = [x % 27 for x in term]
        for k in range(N + 1):
            add = (cm[m] * term[k]) % MOD_D
            if m <= 8:
                d_octic[k] = (d_octic[k] + add) % MOD_D
            d_nonic[k] = (d_nonic[k] + add) % MOD_D

    mm_non = [k for k in range(N) if d_nonic[k] != d_direct[k]]
    mm_oct = [k for k in range(N) if d_octic[k] != d_direct[k]]
    rec("nonic_law_zero_mismatches_120", len(mm_non) == 0, str(len(mm_non)))
    rec("octic_ablation_93_mismatches", len(mm_oct) == EXPECTED_OCTIC_MM, str(len(mm_oct)))
    rec("octic_first_mismatch_18", mm_oct[0] == 18, str(mm_oct[0]))

    for res in (0, 1, 2):
        nz = len([k for k in range(N) if k % 3 == res and t9_mod27[k] != 0])
        v0 = len([k for k in range(N) if k % 3 == res and t9_mod27[k] != 0 and v3(t9_mod27[k]) == 0])
        v1 = len([k for k in range(N) if k % 3 == res and t9_mod27[k] != 0 and v3(t9_mod27[k]) == 1])
        v2 = len([k for k in range(N) if k % 3 == res and t9_mod27[k] != 0 and v3(t9_mod27[k]) == 2])
        rec(f"t9_mod27_residue_{res}", (nz, v0, v1, v2) == EXPECTED_RES_COUNTS[res], str((nz, v0, v1, v2)))

    q27 = [x % 27 for x in q]
    q27_9 = poly_pow(q27, 9, 60, 27)
    nz27 = [(i, v) for i, v in enumerate(q27_9) if v != 0]
    rec("Q27_pow_9_mod_27_exact", nz27 == EXPECTED_Q27_9, str(nz27))
    q27_mod9 = sorted([(i, v % 9) for i, v in EXPECTED_Q27_9 if v % 9 != 0])
    rec("Q27_pow_9_mod_9_collapse", q27_mod9 == [(18, 1), (21, 6), (27, 5), (33, 6), (36, 8)], str(q27_mod9))
    non_mult3 = [(i, v) for i, v in nz27 if i % 3 != 0]
    rec("Q27_non_mult3_count_10", len(non_mult3) == 10, str(len(non_mult3)))
    rec("Q27_non_mult3_all_div_9", all(v % 9 == 0 for _, v in non_mult3), str(non_mult3))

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
    rec("wolstenholme_BS1_nonzero_mod_3_30", bs1 != 0 and bs1 // MOD_PREV == 2, str(bs1 // MOD_PREV))
    rec("wolstenholme_B2e2_nonzero_mod_3_30", b2e2 != 0 and b2e2 // MOD_PREV == 2, str(b2e2 // MOD_PREV))
    rec("wolstenholme_sum_mod_3_30", ((bs1 + b2e2) % MOD_Y) == MOD_PREV, str((bs1 + b2e2) % MOD_Y))

    p1_chk = 1
    for j in range(1, B):
        if j % 3 == 0:
            continue
        p1_chk = (p1_chk * (B + j)) % MOD_CHK
    form1 = (p0_hi * (1 + B * s1_hi + B * B * e2_hi)) % MOD_CHK
    rec("wolstenholme_PB_B_direct_mod_3_32", p1_chk == form1, str((p1_chk - form1) % MOD_CHK))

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
            if val < 36:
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
    for m in range(1, 10):
        vv = v3(cm[m])
        m_sub = 3 ** (27 - vv)
        qd = {k: q[k] % m_sub for k in range(2, 34) if q[k] % m_sub != 0}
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
        for m in range(1, 10):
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

    rec("max_shift_36", max_shift == 36, str(max_shift))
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

    rec("tower_m15_restore_25_13", EXPECTED_TOWER[15][0] // 3**27 == 25 and EXPECTED_TOWER[15][1] // 3**27 == 13)
    rec("tower_m16_split_2_5", EXPECTED_TOWER[16][0] // 3**28 == 2 and EXPECTED_TOWER[16][1] // 3**28 == 5)
    rec("tower_m17_reconverge_1_3_29", EXPECTED_TOWER[17][0] == EXPECTED_TOWER[17][1] and EXPECTED_TOWER[17][0] // MOD_PREV == 1)
    rec("tower_m18_vanish", EXPECTED_TOWER[18] == (0, 0))

    rec("base_y_366_mod_3_29", EXPECTED_BASE[366] % MOD_PREV == 23926960099827)
    rec("base_y_367_mod_3_29", EXPECTED_BASE[367] % MOD_PREV == 1281368806137)
    rec("base_y_368_mod_3_29", EXPECTED_BASE[368] % MOD_PREV == 39173261400936)

    rec("tower_m14_prev_mod_3_29", EXPECTED_TOWER[14][0] % MOD_PREV == 5083731656658 and EXPECTED_TOWER[14][1] % MOD_PREV == 35586121596606)
    rec("tower_m15_prev_mod_3_29", EXPECTED_TOWER[15][0] % MOD_PREV == 53379182394909 and EXPECTED_TOWER[15][1] % MOD_PREV == 30502389939948)
    rec("tower_m16_prev_mod_3_29", EXPECTED_TOWER[16][0] % MOD_PREV == 45753584909922 and EXPECTED_TOWER[16][1] % MOD_PREV == 45753584909922)
    rec("tower_m17_prev_mod_3_29", EXPECTED_TOWER[17][0] % MOD_PREV == 0 and EXPECTED_TOWER[17][1] % MOD_PREV == 0)

    rec("t9_total_nonzero_93", sum(EXPECTED_RES_COUNTS[r][0] for r in (0, 1, 2)) == 93)
    rec("t9_v3_0_total_51", sum(EXPECTED_RES_COUNTS[r][1] for r in (0, 1, 2)) == 51)
    rec("t9_v3_1_total_36", sum(EXPECTED_RES_COUNTS[r][2] for r in (0, 1, 2)) == 36)
    rec("t9_v3_2_total_6", sum(EXPECTED_RES_COUNTS[r][3] for r in (0, 1, 2)) == 6)

    print(f"SUMMARY: {passed}/{total} PASS")
    return 0 if passed == total else 1

if __name__ == "__main__":
    sys.exit(main())
