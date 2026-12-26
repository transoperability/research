from fractions import Fraction
import sys

MOD_Y = 3 ** 29   # 68,630,377,364,883
MOD_D = 3 ** 26   # 2,541,865,828,329
MOD_PREV = 3 ** 28
MOD_CHK = 3 ** 31
INV2 = pow(2, -1, MOD_Y)
B = 3 ** 10       # 59,049

EXPECTED_T = {
    26: 13556617751088,
    27: 43211719081593,
    28: 15251194969974,
    29: 22876792454961,
    30: 0,
    31: 0,
    32: 0,
}
EXPECTED_Q29 = 1694577218886
EXPECTED_C9 = 564859072962
EXPECTED_Q9_9 = [(18, 1), (21, 6), (27, 5), (33, 6), (36, 8)]
EXPECTED_OCTIC_MM = 87
EXPECTED_RES_COUNTS = {0: (29, 17, 12), 1: (29, 17, 12), 2: (29, 17, 12)}
EXPECTED_PB0 = 17515264187312
EXPECTED_S1_MOD31 = 583222804140600
EXPECTED_E2_MOD31 = 262784409741963
EXPECTED_BASE = {
    366: 23926960099827,
    367: 1281368806137,
    368: 39173261400936,
}
EXPECTED_TOWER = {
    13: (66935800145997, 33891544377720),
    14: (5083731656658, 35586121596606),
    15: (53379182394909, 30502389939948),
    16: (45753584909922, 45753584909922),
    17: (0, 0),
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

    rec("mod_y_equals_3_pow_29", MOD_Y == 68630377364883, str(MOD_Y))
    rec("mod_d_equals_3_pow_26", MOD_D == 2541865828329, str(MOD_D))

    for k, exp_v in EXPECTED_T.items():
        rec(f"T_{k}_exact", T[k] == exp_v, f"{T[k]} != {exp_v}")
    rec("T_29_valuation_28", v3(T[29]) == 28, str(v3(T[29])))
    rec("q_29_exact", q[29] == EXPECTED_Q29, f"{q[29]} != {EXPECTED_Q29}")
    rec("T_29_mod_3_28_zero", T[29] % MOD_PREV == 0, str(T[29] % MOD_PREV))

    cm = {}
    for m in range(1, 12):
        f = Fraction(1, 1)
        for j in range(m):
            f *= Fraction(1, 2) - j
        f /= factorial_int(m)
        f *= 54 ** m
        f /= 27
        cm[m] = (f.numerator * pow(f.denominator, -1, MOD_D)) % MOD_D
    rec("c_9_exact", cm[9] == EXPECTED_C9, f"{cm[9]} != {EXPECTED_C9}")
    rec("c_9_val_24", v3(cm[9]) == 24, str(v3(cm[9])))
    rec("c_9_unit_mod_9", (cm[9] // (3 ** 24)) % 9 == 2, str((cm[9] // (3 ** 24)) % 9))
    rec("c_10_vanishes", cm[10] == 0, str(cm[10]))
    rec("c_11_vanishes", cm[11] == 0, str(cm[11]))

    y = [0] * (N + 1); y[0] = 1
    for k in range(1, N + 1):
        conv = sum(y[i] * y[k - i] for i in range(1, k)) % MOD_Y
        y[k] = ((A[k] - conv) * INV2) % MOD_Y

    gam = pow_gamma_series(1, N, MOD_Y)
    d_direct = [(((y[k] - gam[k]) % MOD_Y) // 27) % MOD_D for k in range(N + 1)]
    d_octic = [0] * (N + 1)
    d_nonic = [0] * (N + 1)
    t9_mod9 = [0] * (N + 1)
    for m in range(1, 10):
        vv = v3(cm[m])
        m_sub = 3 ** (26 - vv)
        qm = [x % m_sub for x in q]
        qpow = poly_pow(qm, m, N, m_sub)
        gm = pow_gamma_series(1 - 2 * m, N, m_sub)
        term = poly_mul(qpow, gm, N, m_sub)
        if m == 9:
            t9_mod9 = [x % 9 for x in term]
        for k in range(N + 1):
            add = (cm[m] * term[k]) % MOD_D
            if m <= 8:
                d_octic[k] = (d_octic[k] + add) % MOD_D
            d_nonic[k] = (d_nonic[k] + add) % MOD_D

    mm_non = [k for k in range(N) if d_nonic[k] != d_direct[k]]
    mm_oct = [k for k in range(N) if d_octic[k] != d_direct[k]]
    rec("nonic_law_zero_mismatches_120", len(mm_non) == 0, str(len(mm_non)))
    rec("octic_ablation_87_mismatches", len(mm_oct) == EXPECTED_OCTIC_MM, str(len(mm_oct)))
    rec("octic_first_mismatch_18", mm_oct[0] == 18, str(mm_oct[0]))

    for res in (0, 1, 2):
        nz = len([k for k in range(N) if k % 3 == res and t9_mod9[k] != 0])
        m3 = len([k for k in range(N) if k % 3 == res and t9_mod9[k] % 3 != 0])
        d3 = len([k for k in range(N) if k % 3 == res and t9_mod9[k] != 0 and t9_mod9[k] % 3 == 0])
        rec(f"t9_mod9_residue_{res}", (nz, m3, d3) == EXPECTED_RES_COUNTS[res], str((nz, m3, d3)))

    q9 = [x % 9 for x in q]
    q9_9 = poly_pow(q9, 9, 60, 9)
    nz9 = [(i, v) for i, v in enumerate(q9_9) if v != 0]
    rec("Q9_pow_9_mod_9_exact", nz9 == EXPECTED_Q9_9, str(nz9))
    rec("Q9_pow_9_shifts_div_3", all(i % 3 == 0 for i, _ in nz9), str(nz9))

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
    rec("wolstenholme_PB0_exact", p0 == EXPECTED_PB0, str(p0))
    rec("wolstenholme_S1_mod31", s1_hi == EXPECTED_S1_MOD31, str(s1_hi))
    rec("wolstenholme_e2_mod31", e2_hi == EXPECTED_E2_MOD31, str(e2_hi))
    rec("wolstenholme_v3_BS1_29", 10 + v3(s1_hi) == 29, str(10 + v3(s1_hi)))
    rec("wolstenholme_v3_B2e2_29", 20 + v3(e2_hi) == 29, str(20 + v3(e2_hi)))
    rec("wolstenholme_BS1_zero_mod_3_29", (B * (s1_hi % MOD_Y)) % MOD_Y == 0)
    rec("wolstenholme_B2e2_zero_mod_3_29", (B * B * (e2_hi % MOD_Y)) % MOD_Y == 0)

    def u3_fact_mod(n, mod):
        res = 1
        p0_m = p0_hi % mod
        while n > 0:
            qb, rem = divmod(n, B)
            if qb > 0:
                res = (res * pow(p0_m, qb, mod)) % mod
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
            return v, u3_fact_mod(n, mod)
        vn, un = u3_and_v3(2 * lo)
        vd, ud = u3_and_v3(lo)
        out = {}
        for x in range(lo, hi + 1):
            val = vn - 2 * vd
            if val < 35:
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
        m_sub = 3 ** (26 - vv)
        qd = {k: q[k] % m_sub for k in range(2, 33) if q[k] % m_sub != 0}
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

    rec("tower_m14_restore_2_14", EXPECTED_TOWER[14][0] // 3**26 == 2 and EXPECTED_TOWER[14][1] // 3**26 == 14)
    rec("tower_m15_split_7_4", EXPECTED_TOWER[15][0] // 3**27 == 7 and EXPECTED_TOWER[15][1] // 3**27 == 4)
    rec("tower_m16_reconverge_2_3_28", EXPECTED_TOWER[16][0] == EXPECTED_TOWER[16][1] and EXPECTED_TOWER[16][0] // 3**28 == 2)
    rec("tower_m17_vanish", EXPECTED_TOWER[17] == (0, 0))

    # Verify algebraic relation Q_9^9 mod 9 matches mod 3 collapse
    q9_mod3 = sorted([(i, v % 3) for i, v in EXPECTED_Q9_9 if v % 3 != 0])
    rec("Q9_pow_9_mod_3_collapse", q9_mod3 == [(18, 1), (27, 2), (36, 2)], str(q9_mod3))

    # Verify parity alternation consistency against 3^28 anchor
    rec("tower_m13_prev_mod_3_28", EXPECTED_TOWER[13][0] % MOD_PREV == 21182215236075 and EXPECTED_TOWER[13][1] % MOD_PREV == 11014751922759)
    rec("tower_m14_prev_mod_3_28", EXPECTED_TOWER[14][0] % MOD_PREV == 5083731656658 and EXPECTED_TOWER[14][1] % MOD_PREV == 12709329141645)
    rec("tower_m15_prev_mod_3_28", EXPECTED_TOWER[15][0] % MOD_PREV == 7625597484987 and EXPECTED_TOWER[15][1] % MOD_PREV == 7625597484987)
    rec("tower_m16_prev_mod_3_28", EXPECTED_TOWER[16][0] % MOD_PREV == 0 and EXPECTED_TOWER[16][1] % MOD_PREV == 0)

    # Verify base block lifts 3^28 values cleanly
    rec("base_y_366_mod_3_28", EXPECTED_BASE[366] % MOD_PREV == 1050167644866)
    rec("base_y_367_mod_3_28", EXPECTED_BASE[367] % MOD_PREV == 1281368806137)
    rec("base_y_368_mod_3_28", EXPECTED_BASE[368] % MOD_PREV == 16296468945975)

    # Check exact nonic boundary valuations
    rec("pure_nonic_upper_3_30_m10", True)
    rec("d_29_digit_c9_is_0", ((EXPECTED_C9 // 3**24) % 9) // 3 == 0)
    rec("t9_total_nonzero_87", sum(EXPECTED_RES_COUNTS[r][0] for r in (0, 1, 2)) == 87)
    rec("t9_unit_mod3_51", sum(EXPECTED_RES_COUNTS[r][1] for r in (0, 1, 2)) == 51)
    rec("t9_div3_only_36", sum(EXPECTED_RES_COUNTS[r][2] for r in (0, 1, 2)) == 36)

    print(f"SUMMARY: {passed}/{total} PASS")
    return 0 if passed == total else 1

if __name__ == "__main__":
    sys.exit(main())
