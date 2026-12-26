#!/usr/bin/env python3
"""
Read-only exact verifier for:
  "First Octic Activation at Modulo 3^26: Dual T25/T26 Opening,
   Full Residue-Class Occupancy of t_8 mod 3, and Exact m=13 Re-Convergence at 3^25"

Uses only Python standard-library modules: fractions, sys.
Zero floating-point operations, zero assertions, zero eval/exec, zero file writes.
"""

from fractions import Fraction
import sys

MOD_Y = 3 ** 26   # 2,541,865,828,329
MOD_D = 3 ** 23   # 94,143,178,827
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


def main(negative=False):
    # --- Section 1: Exact Hensel extraction T_21..T_29 and q_k mod 3^23 (9 checks) ---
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
        21: (854262178245,  20,  62891259381),
        22: (1380766622796, 22,  25569752274),
        23: (188286357654,  23,  3486784401),
        24: (2165293113021, 23,  87169610025),
        25: (1694577218886, 25,  31381059609),
        26: (847288609443,  25,  62762119218),
        27: (0,             999, 0),
        28: (0,             999, 0),
        29: (0,             999, 0),
    }
    for k, (et, ev, eq) in expected_T_q.items():
        check(
            T[k] == et and v3(T[k]) == ev and q[k] == eq,
            f"T_{k}, q_{k} mod 3^26",
        )
    print("Section 1 PASS: T_21..T_29 and q_k mod 3^23 verified (9 checks); T_25=2*3^25, T_26=1*3^25.")

    # --- Section 2: First octic activation v_3(m=8)=25 & window 3^26-3^27 (10 checks) ---
    cm = {}
    expected_v3_term = {1: 3, 2: 6, 3: 9, 4: 12, 5: 15, 6: 19, 7: 22, 8: 25, 9: 27, 10: 30}
    for m in range(1, 11):
        f = Fraction(1, 1)
        for j in range(m):
            f *= Fraction(1, 2) - j
        f /= factorial_int(m)
        f *= 54 ** m
        f /= 27
        val_term = v3(f.numerator) + 3
        cm[m] = (f.numerator * pow(f.denominator, -1, MOD_D)) % MOD_D
        check(val_term == expected_v3_term[m], f"v3(m={m} term) == {expected_v3_term[m]}")
    print("Section 2 PASS: First octic activation v_3(m=8)=25 and window 3^26-3^27 verified (10 checks).")

    # --- Section 3: Exact octic perturbation law mod 3^26 (5 checks) ---
    expected_c8 = (3 ** 22) if negative else 2 * (3 ** 22)
    check(cm[8] == expected_c8, "c_8 == 2 * 3^22 (mod 3^23)")
    check(cm[9] == 0, "c_9 == 0 (mod 3^23)")

    y = [0] * (N + 1)
    y[0] = 1
    for k in range(1, N + 1):
        conv = sum(y[i] * y[k - i] for i in range(1, k)) % MOD_Y
        y[k] = ((A[k] - conv) * INV2) % MOD_Y

    gam = pow_gamma_series(1, N, MOD_Y)
    d_direct = [(((y[k] - gam[k]) % MOD_Y) // 27) % MOD_D for k in range(N + 1)]

    d_septic = [0] * (N + 1)
    d_octic = [0] * (N + 1)
    t8_mod3 = [0] * (N + 1)
    for m in range(1, 9):
        vv = v3(cm[m])
        m_sub = 3 ** (23 - vv)
        qm = [x % m_sub for x in q]
        qpow = poly_pow(qm, m, N, m_sub)
        gm = pow_gamma_series(1 - 2 * m, N, m_sub)
        term = poly_mul(qpow, gm, N, m_sub)
        if m == 8:
            t8_mod3 = [x % 3 for x in term]
        for k in range(N + 1):
            add = (cm[m] * term[k]) % MOD_D
            if m <= 7:
                d_septic[k] = (d_septic[k] + add) % MOD_D
            d_octic[k] = (d_octic[k] + add) % MOD_D

    mm_oct = [k for k in range(N) if d_octic[k] != d_direct[k]]
    mm_sep = [k for k in range(N) if d_septic[k] != d_direct[k]]
    check(len(mm_oct) == 0, "Octic law matches Hensel mod 3^23 in Delta (eq. y mod 3^26, 0 <= k < 120)")
    check(len(mm_sep) == 54 and mm_sep[0] == 16, "Dropping octic yields 54 mismatches (first k=16)")

    q3 = [x % 3 for x in q]
    q3_8 = poly_pow(q3, 8, 45, 3)
    nz8 = [(i, v) for i, v in enumerate(q3_8) if v != 0]
    check(len(nz8) == 13 and nz8[0] == (16, 1) and nz8[-1] == (32, 1), "Q_3^8 has 13 nonzero terms (16..32)")
    print("Section 3 PASS: Exact octic law mod 3^23 in Delta (eq. y mod 3^26) verified (5 checks).")

    # --- Section 4: Full residue-class occupancy of t_8 mod 3 (3 checks) ---
    check(len([k for k in range(N) if k % 3 == 0 and t8_mod3[k] != 0]) == 18, "t_8(k==0 mod 3) has 18/40 nonzero")
    check(len([k for k in range(N) if k % 3 == 1 and t8_mod3[k] != 0]) == 21, "t_8(k==1 mod 3) has 21/40 nonzero")
    check(len([k for k in range(N) if k % 3 == 2 and t8_mod3[k] != 0]) == 15, "t_8(k==2 mod 3) has 15/40 nonzero")
    print("Section 4 PASS: Full residue-class occupancy of t_8 verified (3 checks).")

    # --- Section 5: Wolstenholme B=3^10, base block m=122 & twin tower m=4..14 (26 checks) ---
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
        p0 == 2264069217338 and s1 == 1135529453259 and (B * s1) % MOD_Y == 0 and (B * B * e2) % MOD_Y == 0,
        "Wolstenholme B=3^10 exact constancy mod 3^26",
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
            if val < 30:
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
    for m in range(1, 9):
        vv = v3(cm[m])
        m_sub = 3 ** (23 - vv)
        qd = {k: q[k] % m_sub for k in range(2, 29) if q[k] % m_sub != 0}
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
        for m in range(1, 9):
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

    expected_base = {
        366: 1050167644866,
        367: 1281368806137,
        368: 1045273976001,
    }
    for k, ev in expected_base.items():
        check(eval_yk_fast(k) == ev, f"base y_{k} mod 3^26")

    expected_d1 = {
        4:  (7186849,       1474995895065),
        5:  (21535756,      2206876245507),
        6:  (64582477,      2322973252044),
        7:  (193722640,     1503966338298),
        8:  (581143129,     571832641764),
        9:  (1743404596,    826367903037),
        10: (5230188997,    62762119218),
        11: (15690542200,   2353579470675),
        12: (47071601809,   564859072962),
        13: (141214780636,  847288609443),
        14: (423644317117,  0),
    }
    expected_d2 = {
        4:  (21594805,      1298848712733),
        5:  (64641526,      339896909016),
        6:  (193781689,     1522175101281),
        7:  (581202178,     517206352815),
        8:  (1743463645,    990246769884),
        9:  (5230248046,    2112991347006),
        10: (15690601249,   1286623443969),
        11: (47071660858,   1223861324751),
        12: (141214839685,  1412147682405),
        13: (423644376166,  847288609443),
        14: (1270932985609, 0),
    }
    for m in range(4, 15):
        k1, e1 = expected_d1[m]
        k2, e2_val = expected_d2[m]
        check(eval_yk_fast(k1) == e1, f"d3=1 witness m={m} (k={k1})")
        check(eval_yk_fast(k2) == e2_val, f"d3=2 witness m={m} (k={k2})")

    print("Section 5 PASS: Wolstenholme B=3^10, base block m=122 & twin tower m=4..14 verified (26 checks).")
    print(f"ALL CHECKS PASSED: {PASSED}/{PASSED + FAILED}")


if __name__ == "__main__":
    if len(sys.argv) == 1:
        main(negative=False)
    elif len(sys.argv) == 2 and sys.argv[1] == "--negative":
        main(negative=True)
    else:
        print("usage: verify_mod2541865828329_octic.py [--negative]", file=sys.stderr)
        sys.exit(2)
