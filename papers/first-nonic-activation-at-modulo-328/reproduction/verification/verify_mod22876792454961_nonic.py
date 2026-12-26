#!/usr/bin/env python3
"""Read-only exact verifier for mod 3^28 pure-nonic activation and twin repunit tower (1.0.2).

Pure Python standard library only (fractions, sys). Zero floats, zero asserts,
zero eval/exec, zero file writes. Dual-mode deterministic (-I -B vs -I -B -O).
"""

import sys
from fractions import Fraction

MOD_Y = 3 ** 28   # 22,876,792,454,961
MOD_D = 3 ** 25   # 847,288,609,443
INV2 = pow(2, -1, MOD_Y)
B = 3 ** 10       # 59,049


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


def main(negative=False):
    passed = 0
    failed = 0
    sec_fail = 0

    def check(cond, msg):
        nonlocal passed, failed, sec_fail
        if cond:
            passed += 1
        else:
            failed += 1
            sec_fail += 1
            print(f"FAIL: {msg}")

    # Section 1: T_21..T_31 and q_k mod 3^28 / 3^25
    N = 120
    S = hensel_S_mod(N, MOD_Y)
    T = [0] * (N + 1)
    q = [0] * (N + 1)
    A = [0] * (N + 1)
    A[0] = 1
    A[1] = INV2
    for k in range(2, N + 1):
        T[k] = (pow(3, k - 1, MOD_Y) * S[k] * INV2) % MOD_Y
        A[k] = T[k]
        q[k] = ((T[k] // 27) * INV2) % MOD_D

    exp_T = {
        21: (18647322976548, 20, 345320795862),
        22: (19173827421099, 22, 778715182890),
        23: (5272018014312, 23, 97629963228),
        24: (9790890598008, 23, 181312788852),
        25: (6778308875544, 25, 125524238436),
        26: (13556617751088, 25, 251048476872),
        27: (20334926626632, 26, 376572715308),
        28: (15251194969974, 27, 282429536481),
        29: (0, 999, 0),
        30: (0, 999, 0),
        31: (0, 999, 0),
    }
    for k, (et, ev, eq) in exp_T.items():
        check(T[k] == et and v3(T[k]) == ev and q[k] == eq, f"T_{k}/q_{k} mismatch")
    exp_t28 = 2 * (3 ** 27) + (1 if negative else 0)
    check(T[28] == exp_t28, "T_28 != 2*3^27")
    check(q[28] == 3 ** 24, "q_28 != 3^24")
    if sec_fail == 0:
        print("Section 1 PASS: T_21..T_31 and q_k mod 3^25 verified (13 checks); T_28=2*3^27.")
    sec_fail = 0

    # Section 2: c_m mod 3^25 and pure-nonic window opening
    cm = {}
    exp_v3 = {1: 3, 2: 6, 3: 9, 4: 12, 5: 15, 6: 19, 7: 22, 8: 25, 9: 27, 10: 30, 11: 33}
    for m in range(1, 12):
        f = Fraction(1, 1)
        for j in range(m):
            f *= Fraction(1, 2) - j
        f /= factorial_int(m)
        f *= 54 ** m
        f /= 27
        vt = v3(f.numerator) + 3
        check(vt == exp_v3[m], f"v3_term m={m}")
        cm[m] = (f.numerator * pow(f.denominator, -1, MOD_D)) % MOD_D
    check(cm[9] == 564859072962 and cm[9] == 2 * (3 ** 24), "c_9 mismatch")
    check(cm[10] == 0 and cm[11] == 0, "c_10/c_11 nonzero mod 3^25")
    if sec_fail == 0:
        print("Section 2 PASS: First nonic activation v_3(m=9)=27, window 3^28-3^30 verified (13 checks).")
    sec_fail = 0

    # Section 3: Exact nonic law and octic-only ablation (0 <= k < 120)
    y = [0] * (N + 1)
    y[0] = 1
    for k in range(1, N + 1):
        conv = sum(y[i] * y[k - i] for i in range(1, k)) % MOD_Y
        y[k] = ((A[k] - conv) * INV2) % MOD_Y
    gam = pow_gamma_series(1, N, MOD_Y)
    d_direct = [(((y[k] - gam[k]) % MOD_Y) // 27) % MOD_D for k in range(N + 1)]

    d_octic = [0] * (N + 1)
    d_nonic = [0] * (N + 1)
    t9_mod3 = [0] * (N + 1)
    for m in range(1, 10):
        vv = v3(cm[m])
        m_sub = 3 ** (25 - vv)
        qm = [x % m_sub for x in q]
        qpow = poly_pow(qm, m, N, m_sub)
        gm = pow_gamma_series(1 - 2 * m, N, m_sub)
        term = poly_mul(qpow, gm, N, m_sub)
        if m == 9:
            t9_mod3 = [x % 3 for x in term]
        for k in range(N + 1):
            add = (cm[m] * term[k]) % MOD_D
            if m <= 8:
                d_octic[k] = (d_octic[k] + add) % MOD_D
            d_nonic[k] = (d_nonic[k] + add) % MOD_D

    mm_non = [k for k in range(N) if d_nonic[k] != d_direct[k]]
    mm_oct = [k for k in range(N) if d_octic[k] != d_direct[k]]
    check(len(mm_non) == 0, f"nonic mismatches={len(mm_non)}")
    check(len(mm_oct) == 51, f"octic-only mismatches={len(mm_oct)}")
    check(mm_oct[0] == 18, f"first octic mismatch={mm_oct[0]}")

    q3 = [x % 3 for x in q]
    q3_9 = poly_pow(q3, 9, 45, 3)
    nz9 = [(i, v) for i, v in enumerate(q3_9) if v != 0]
    exp_nz9 = [(18, 2), (27, 2), (36, 2)] if negative else [(18, 1), (27, 2), (36, 2)]
    check(nz9 == exp_nz9, f"Q_3^9 Frobenius collapse mismatch: {nz9}")
    if sec_fail == 0:
        print("Section 3 PASS: Exact nonic law mod 3^28 and Frobenius collapse Q_3^9 verified (4 checks).")
    sec_fail = 0

    # Section 4: Symmetric 17/17/17 occupancy of t_9 mod 3 and comparison m=3,6,7,8
    for res, first_k in ((0, 18), (1, 19), (2, 20)):
        nz_r = [k for k in range(N) if k % 3 == res and t9_mod3[k] != 0]
        check(len(nz_r) == 17 and nz_r[0] == first_k, f"t_9 res={res}")
    for m_cmp, exp_occ in ((3, (20, 20, 20)), (6, (18, 18, 18)), (7, (18, 0, 15)), (8, (18, 21, 15))):
        qp_m = poly_pow(q3, m_cmp, N, 3)
        gm_m = pow_gamma_series(1 - 2 * m_cmp, N, 3)
        tm_m = poly_mul(qp_m, gm_m, N, 3)
        occ_m = tuple(sum(1 for k in range(N) if k % 3 == r and tm_m[k] != 0) for r in range(3))
        check(occ_m == exp_occ, f"t_{m_cmp} mod 3 occ={occ_m} != {exp_occ}")
    if sec_fail == 0:
        print("Section 4 PASS: t_9 17/17/17 and m=3,6,7,8 mod-3 occupancies verified (7 checks).")
    sec_fail = 0

    # Section 5: Wolstenholme B=3^10, base block m=122, twin repunit tower m=4..16
    p0 = 1
    s1 = 0
    s2 = 0
    for j in range(1, B):
        if j % 3 == 0:
            continue
        p0 = (p0 * j) % MOD_Y
        invj = pow(j, -1, MOD_Y)
        s1 = (s1 + invj) % MOD_Y
        s2 = (s2 + invj * invj) % MOD_Y
    e2 = ((s1 * s1 - s2) * INV2) % MOD_Y
    check(p0 == 17515264187312, "P_B(0) mismatch")
    check(s1 == 11302992766575 and v3(s1) == 19 and (B * s1) % MOD_Y == 0, "S_1 mismatch")
    check(e2 == 11139692737392 and v3(e2) == 9 and (B * B * e2) % MOD_Y == 0, "e_2 mismatch")

    def u3_fact_mod(n, mod):
        res = 1
        p0_m = p0 % mod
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
            v = 0
            t = n // 3
            while t > 0:
                v += t
                t //= 3
            return v, u3_fact_mod(n, mod)

        vn, un = u3_and_v3(2 * lo)
        vd, ud = u3_and_v3(lo)
        out = {}
        for x in range(lo, hi + 1):
            val = vn - 2 * vd
            if val < 32:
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
        m_sub = 3 ** (25 - vv)
        qd = {k: q[k] % m_sub for k in range(2, 31) if q[k] % m_sub != 0}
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

    exp_base = {366: 1050167644866, 367: 1281368806137, 368: 16296468945975}
    for k, ey in exp_base.items():
        check(eval_yk_fast(k) == ey, f"base y_{k}")

    exp_tower = {
        4: (1474995895065, 6382580369391, 16, 2, 14),
        5: (14916205387152, 18132957707319, 17, 25, 13),
        6: (9948570737031, 21857101727913, 18, 2, 14),
        7: (4045832166627, 3059072181144, 19, 25, 13),
        8: (3113698470093, 13699575911529, 20, 2, 14),
        9: (13535697044682, 4654857175335, 21, 25, 13),
        10: (5146493775876, 8912220928956, 22, 2, 14),
        11: (7437311127333, 19016922123054, 23, 25, 13),
        12: (564859072962, 11579610995721, 24, 2, 14),
        13: (21182215236075, 11014751922759, 25, 25, 13),
        14: (5083731656658, 12709329141645, 26, 2, 5),
        15: (7625597484987, 7625597484987, 27, 1, 1),
        16: (0, 0, 999, 0, 0),
    }
    for m, (ey1, ey2, ev, eu1, eu2) in exp_tower.items():
        k1 = (3 ** (m + 11) + 1) // 2 + 12395
        k2 = (3 ** (m + 12) + 1) // 2 + 71444
        y1 = eval_yk_fast(k1)
        y2 = eval_yk_fast(k2)
        u1 = (y1 // (3 ** v3(y1))) % 27 if y1 else 0
        u2 = (y2 // (3 ** v3(y2))) % 27 if y2 else 0
        check(y1 == ey1 and y2 == ey2 and v3(y1) == ev and u1 == eu1 and u2 == eu2, f"tower m={m}")
    check(eval_yk_fast((3 ** 26 + 1) // 2 + 12395) == eval_yk_fast((3 ** 27 + 1) // 2 + 71444), "m=15 eq")
    exp_m15 = (3 ** 27) + (1 if negative else 0)
    check(eval_yk_fast((3 ** 26 + 1) // 2 + 12395) == exp_m15, "m=15 != 3^27")
    if sec_fail == 0:
        print("Section 5 PASS: Wolstenholme B=3^10, base block m=122 & twin tower m=4..16 verified (21 checks).")
    sec_fail = 0

    if negative:
        detected = int(failed == 3)
        print(f"NEGCTRL failed={failed}/3 (expected M1_T28_flip, M2_Q3_9_flip, M3_m15_flip)")
        return 1 if detected else 2
    if failed == 0:
        print(f"ALL CHECKS PASSED: {passed}/{passed}")
        return 0
    print(f"CHECKS FAILED: {failed} failed, {passed} passed")
    return 1


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1:] != ["--negative"]:
        print("usage: verify_mod22876792454961_nonic.py [--negative]", file=sys.stderr)
        sys.exit(2)
    sys.exit(main(negative=(sys.argv[1:] == ["--negative"])))
