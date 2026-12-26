#!/usr/bin/env python3
"""
Read-only exact verifier for:
  "Pure-Septic Lifting at Modulo 3^24: Dual Activation of T_23 and T_24,
   Mod-9 Splitting of t_7(3m+1), and Exact m = 11 Re-Convergence at 3^23"

Uses only Python standard-library modules: fractions, sys.
Zero floating-point operations, zero assertions, zero eval/exec, zero file writes.
"""

from fractions import Fraction
import sys

MOD_Y = 3 ** 24   # 282,429,536,481
MOD_D = 3 ** 21   # 10,460,353,203
INV2 = pow(2, -1, MOD_Y)
B = 3 ** 10       # 59,049

PASSED = 0
FAILED = 0


def check(cond, msg):
    global PASSED, FAILED
    if cond:
        PASSED += 1
    else:
        FAILED += 1
        print(f"FAIL: {msg}")
        sys.exit(1)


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
    # --- Section 1: Exact Hensel extraction T_2..T_27 and q_k mod 3^21 (26 checks) ---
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

    expected_T_q = {
        2:  (211822152354, 3,   3922632451),
        3:  (105911076258, 3,   1961316227),
        4:  (158866613118, 3,   2941974317),
        5:  (44129634300,  4,   817215450),
        6:  (150040347327, 6,   8008701552),
        7:  (101504563965, 7,   7109890749),
        8:  (186322527882, 7,   3450417183),
        9:  (247960115757, 9,   9822030597),
        10: (49318374339,  10,  6143479830),
        11: (105728061186, 12,  1957927059),
        12: (210470299317, 12,  9127774737),
        13: (77213062890,  13,  1429871535),
        14: (254433224601, 13,  9941902983),
        15: (221628434553, 14,  9334406871),
        16: (191859235497, 16,  8783125407),
        17: (263058512031, 18,  10101630528),
        18: (182475050319, 19,  8609344200),
        19: (216955473840, 18,  4017693960),
        20: (82520564157,  19,  6758335197),
        21: (6973568802,   20,  129140163),
        22: (251048476872, 22,  4649045868),
        23: (188286357654, 23,  3486784401),
        24: (188286357654, 23,  3486784401),
        25: (0,            999, 0),
        26: (0,            999, 0),
        27: (0,            999, 0),
    }
    for k, (et, ev, eq) in expected_T_q.items():
        check(
            T[k] == et and v3(T[k]) == ev and q[k] == eq,
            f"T_{k}, q_{k} mod 3^24",
        )
    print("Section 1 PASS: T_2..T_27 and q_k mod 3^21 verified (26 checks); T_23=T_24=2*3^23.")

    # --- Section 2: Pure-septic window v_3(m=1..8) (8 checks) ---
    cm = {}
    expected_v3_term = {1: 3, 2: 6, 3: 9, 4: 12, 5: 15, 6: 19, 7: 22, 8: 25}
    for m in range(1, 9):
        f = Fraction(1, 1)
        for j in range(m):
            f *= Fraction(1, 2) - j
        f /= factorial_int(m)
        f *= 54 ** m
        f /= 27
        val_term = v3(f.numerator) + 3
        cm[m] = (f.numerator * pow(f.denominator, -1, MOD_D)) % MOD_D
        check(val_term == expected_v3_term[m], f"v3(m={m} term) == {expected_v3_term[m]}")
    print("Section 2 PASS: Pure-septic window 3^23-3^25 verified (8 checks).")

    # --- Section 3: Exact septic perturbation law mod 3^24 (6 checks) ---
    check(cm[7] == 8 * (3 ** 19), "c_7 == 8 * 3^19 (mod 3^21)")
    check(cm[8] == 0, "c_8 == 0 (mod 3^21)")
    check((cm[6] // (3 ** 16)) % 243 == 197, "c_6 // 3^16 == 197 (mod 243)")

    y = [0] * (N + 1)
    y[0] = 1
    for k in range(1, N + 1):
        conv = sum(y[i] * y[k - i] for i in range(1, k)) % MOD_Y
        y[k] = ((A[k] - conv) * INV2) % MOD_Y

    gam = pow_gamma_series(1, N, MOD_Y)
    d_direct = [(((y[k] - gam[k]) % MOD_Y) // 27) % MOD_D for k in range(N + 1)]

    d_sextic = [0] * (N + 1)
    d_septic = [0] * (N + 1)
    t7_mod9 = [0] * (N + 1)
    for m in range(1, 8):
        vv = v3(cm[m])
        m_sub = 3 ** (21 - vv)
        qm = [x % m_sub for x in q]
        qpow = poly_pow(qm, m, N, m_sub)
        gm = pow_gamma_series(1 - 2 * m, N, m_sub)
        term = poly_mul(qpow, gm, N, m_sub)
        if m == 7:
            t7_mod9 = [x % 9 for x in term]
        for k in range(N + 1):
            add = (cm[m] * term[k]) % MOD_D
            if m <= 6:
                d_sextic[k] = (d_sextic[k] + add) % MOD_D
            d_septic[k] = (d_septic[k] + add) % MOD_D

    mm_sep = [k for k in range(N) if d_septic[k] != d_direct[k]]
    mm_sex = [k for k in range(N) if d_sextic[k] != d_direct[k]]
    check(len(mm_sep) == 0, "Septic law matches Hensel mod 3^24 (0 <= k < 120)")
    check(len(mm_sex) == 79 and mm_sex[0] == 14, "Dropping septic yields 79 mismatches (first k=14)")

    q9 = [x % 9 for x in q]
    q9_7 = poly_pow(q9, 7, 45, 9)
    nz9 = [(i, v) for i, v in enumerate(q9_7) if v != 0]
    check(len(nz9) == 16 and nz9[0] == (14, 1) and nz9[-1] == (29, 6), "Q_9^7 has 16 nonzero terms (14..29)")
    print("Section 3 PASS: Exact septic law mod 3^24 verified (6 checks).")

    # --- Section 4: Mod-9 splitting of t_7(3m+1) (3 checks) ---
    nz_1mod3_mod9 = [(k, t7_mod9[k]) for k in range(N) if k % 3 == 1 and t7_mod9[k] != 0]
    check(all(v % 3 == 0 for _, v in nz_1mod3_mod9), "t_7(3m+1) == 0 (mod 3) for all 3m+1 < 120")
    check(len(nz_1mod3_mod9) == 21 and nz_1mod3_mod9[0] == (16, 6), "21 nonzero mod-9 entries; first at k=16 (val 6)")
    check(nz_1mod3_mod9[1] == (19, 6) and nz_1mod3_mod9[2] == (22, 3), "Next nonzero entries k=19 (6), k=22 (3)")
    print("Section 4 PASS: Mod-9 splitting of t_7(3m+1) verified (3 checks).")

    # --- Section 5: Wolstenholme B=3^10, base block m=122 & twin tower m=4..12 (22 checks) ---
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
    check(
        p0 == 4632925490 and s1 == 5811307335 and (B * s1) % MOD_Y == 0 and (B * B * e2) % MOD_Y == 0,
        "Wolstenholme B=3^10 exact constancy mod 3^24",
    )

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
            if val < 28:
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
    for m in range(1, 8):
        vv = v3(cm[m])
        m_sub = 3 ** (21 - vv)
        qd = {k: q[k] % m_sub for k in range(2, 27) if q[k] % m_sub != 0}
        qp = poly_pow_dict(qd, m, m_sub)
        q_polys[m] = (m_sub, qp)
        if qp:
            ms = max(qp.keys())
            if ms > max_shift:
                max_shift = ms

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
        for m in range(1, 8):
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

    # Base block m = 122
    expected_base = {
        366: 202879035423,
        367: 151650660213,
        368: 197985366558,
    }
    for k, ev in expected_base.items():
        check(eval_yk_fast(k) == ev, f"base y_{k} mod 3^24")

    # Twin repunit tower m = 4..12
    expected_d1 = {
        4:  (7186849,     62848212660),
        5:  (21535756,    229869490140),
        6:  (64582477,    63536960196),
        7:  (193722640,   91818655893),
        8:  (581143129,   6973568802),
        9:  (1743404596,  261508830075),
        10: (5230188997,  62762119218),
        11: (15690542200, 94143178827),
        12: (47071601809, 0),
    }
    expected_d2 = {
        4:  (21594805,     169130566809),
        5:  (64641526,     57467372535),
        6:  (193781689,    110027418876),
        7:  (581202178,    234776816334),
        8:  (1743463645,   142958160441),
        9:  (5230248046,   135984591639),
        10: (15690601249,  156905298045),
        11: (47071660858,  94143178827),
        12: (141214839685, 0),
    }
    for m in range(4, 13):
        k1, e1 = expected_d1[m]
        k2, e2_val = expected_d2[m]
        check(eval_yk_fast(k1) == e1, f"d3=1 witness m={m} (k={k1})")
        check(eval_yk_fast(k2) == e2_val, f"d3=2 witness m={m} (k={k2})")

    print("Section 5 PASS: Wolstenholme B=3^10, base block m=122 & twin tower m=4..12 verified (22 checks).")
    print(f"ALL CHECKS PASSED: {PASSED}/{PASSED + FAILED}")


if __name__ == "__main__":
    main()
