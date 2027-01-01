#!/usr/bin/env python3
"""
Read-only exact verifier for:
  "Septic Activation, Universal Cancellation, and Re-Convergence Modulo 3^(23)"

Uses only Python standard-library modules: fractions, sys.
Zero floating-point operations, zero assertions, zero eval/exec, zero file writes.

Usage:
  python3 -I -B verify_mod94143178827_septic.py
  python3 -I -B verify_mod94143178827_septic.py --negative-drop-septic
  python3 -I -B verify_mod94143178827_septic.py --negative-flip-t22
  python3 -I -B verify_mod94143178827_septic.py --negative-wrong-m10
"""

from fractions import Fraction
import sys

MOD_Y = 3 ** 23   # 94,143,178,827
MOD_D = 3 ** 20   # 3,486,784,401
INV2 = pow(2, -1, MOD_Y)
B = 3 ** 10       # 59,049

PASSED = 0
FAILED = 0

KNOWN_FLAGS = {
    "--negative-drop-septic",
    "--negative-flip-t22",
    "--negative-wrong-m10",
}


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
    """Exact Hensel recurrence for S_k in the quartic-factorization system."""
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
    """Exact series for gamma(sigma)^(two_p / 2) = (1 + sigma/2)^(two_p / 2) mod `mod`."""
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


def b_mod3(n):
    """b_n = binom(2n, n) / 4^n == binom(2n, n) (mod 3) via Frobenius identity."""
    res = 1
    while n > 0:
        d = n % 3
        if d == 2:
            return 0
        if d == 1:
            res = (res * 2) % 3
        n //= 3
    return res


def factorial_int(n):
    r = 1
    for i in range(2, n + 1):
        r *= i
    return r


def main():
    args = sys.argv[1:]
    if set(args) - KNOWN_FLAGS:
        print("usage: verify_mod94143178827_septic.py [--negative-drop-septic] [--negative-flip-t22] [--negative-wrong-m10]")
        sys.exit(2)

    neg_drop_septic = "--negative-drop-septic" in args
    neg_flip_t22 = "--negative-flip-t22" in args
    neg_wrong_m10 = "--negative-wrong-m10" in args

    # --- Section 1: Exact Hensel extraction T_2..T_26 and q_k mod 3^20 (25 checks) ---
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
        2:  (23535794700, 3,  435848050),
        3:  (11767897431, 3,  1961316227),
        4:  (64723434291, 3,  2941974317),
        5:  (44129634300, 4,  817215450),
        6:  (55897168500, 6,  1035132750),
        7:  (7361385138,  7,  136321947),
        8:  (92179349055, 7,  3450417183),
        9:  (59673758103, 9,  2848461795),
        10: (49318374339, 10, 2656695429),
        11: (11584882359, 12, 1957927059),
        12: (22183941663, 12, 2154205935),
        13: (77213062890, 13, 1429871535),
        14: (66146866947, 13, 2968334181),
        15: (33342076899, 14, 2360838069),
        16: (3572877843,  16, 1809556605),
        17: (74772154377, 18, 3128061726),
        18: (88331871492, 19, 1635775398),
        19: (28669116186, 18, 530909559),
        20: (82520564157, 19, 3271550796),
        21: (6973568802,  20, 129140163),
        22: (62762119218, 22, 1162261467),
        23: (0,           999, 0),
        24: (0,           999, 0),
        25: (0,           999, 0),
        26: (0,           999, 0),
    }
    if neg_flip_t22:
        et22, ev22, eq22 = expected_T_q[22]
        expected_T_q[22] = (et22 - 1, ev22, eq22)

    for k, (et, ev, eq) in expected_T_q.items():
        check(
            T[k] == et and v3(T[k]) == ev and q[k] == eq,
            f"T_{k}, q_{k} mod 3^23",
        )
    print("Section 1 PASS: T_2..T_26 and q_k mod 3^20 verified (25 checks); T_22 activates at 2*3^22.")

    # --- Section 2: Exact septic activation v_3(m=7)=22 & window 3^23-3^25 (8 checks) ---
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
    print("Section 2 PASS: Septic activation v_3(m=7)=22 and window 3^23-3^25 verified (8 checks).")

    # --- Section 3: Exact septic perturbation law mod 3^23 (6 checks) ---
    check(cm[7] == 2 * (3 ** 19), "c_7 == 2 * 3^19 (mod 3^20)")
    check(cm[8] == 0, "c_8 == 0 (mod 3^20)")
    check((cm[6] // (3 ** 16)) % 81 == 35, "c_6 // 3^16 == 35 (mod 81)")

    y = [0] * (N + 1)
    y[0] = 1
    for k in range(1, N + 1):
        conv = sum(y[i] * y[k - i] for i in range(1, k)) % MOD_Y
        y[k] = ((A[k] - conv) * INV2) % MOD_Y

    gam = pow_gamma_series(1, N, MOD_Y)
    d_direct = [(((y[k] - gam[k]) % MOD_Y) // 27) % MOD_D for k in range(N + 1)]

    d_sextic = [0] * (N + 1)
    d_septic = [0] * (N + 1)
    for m in range(1, 8):
        vv = v3(cm[m])
        m_sub = 3 ** (20 - vv)
        qm = [x % m_sub for x in q]
        qpow = poly_pow(qm, m, N, m_sub)
        gm = pow_gamma_series(1 - 2 * m, N, m_sub)
        term = poly_mul(qpow, gm, N, m_sub)
        for k in range(N + 1):
            add = (cm[m] * term[k]) % MOD_D
            if m <= 6:
                d_sextic[k] = (d_sextic[k] + add) % MOD_D
            if not (neg_drop_septic and m == 7):
                d_septic[k] = (d_septic[k] + add) % MOD_D

    mm_sep = [k for k in range(N) if d_septic[k] != d_direct[k]]
    mm_sex = [k for k in range(N) if d_sextic[k] != d_direct[k]]
    check(len(mm_sep) == 0, "Septic law matches Hensel mod 3^23 (0 <= k < 120)")
    check(len(mm_sex) == 33 and mm_sex[0] == 14, "Dropping septic yields 33 mismatches (first k=14)")

    q3 = [x % 3 for x in q]
    q3_7 = poly_pow(q3, 7, 40, 3)
    nz7 = [(i, v) for i, v in enumerate(q3_7) if v != 0]
    check(len(nz7) == 15 and nz7[0] == (14, 1) and nz7[-1] == (28, 2), "Q_3^7 has 15 nonzero terms (14..28)")
    print("Section 3 PASS: Exact septic law mod 3^23 verified (6 checks).")

    # --- Section 4: Universal cancellation for all m == 1 (mod 3) and mod 9 failure (12 checks) ---
    N4 = 200
    g13 = pow_gamma_series(-13, N4, 3)
    q3_pad = [0] * (N4 + 1)
    q3_pad[2] = 1
    q3_pad[3] = 2
    q3_pad[4] = 2
    q3_7_pad = poly_pow(q3_pad, 7, 30, 3)
    t7 = poly_mul(q3_7_pad, g13, N4, 3)
    nz_1mod3 = [k for k in range(N4) if k % 3 == 1 and t7[k] != 0]
    check(len(nz_1mod3) == 0, "t_7(3n+1) == 0 (mod 3) for all 0 <= 3n+1 < 200")

    def g13_fast_mod3(k):
        s = 0
        for j in range(k // 3 + 1):
            c = (j + 1) % 3
            if c != 0:
                s = (s + c * b_mod3(k - 3 * j)) % 3
        return s

    check(all(g13_fast_mod3(k) == g13[k] for k in range(151)), "g13 Frobenius identity exact (0..150)")

    # Theorem 3: vanishing on k == 1 (mod 3) for ALL m == 1 (mod 3), parity-independent
    for m in (1, 4, 7, 10, 13):
        gm = pow_gamma_series(1 - 2 * m, N4, 3)
        qm = poly_pow(q3_pad, m, 4 * m + 2, 3)
        tm = poly_mul(qm, gm, N4, 3)
        bad = [k for k in range(N4 + 1) if k % 3 == 1 and tm[k] != 0]
        check(len(bad) == 0, f"m={m} (==1 mod 3): Q_3^m gamma^(1-2m) vanishes on k==1 mod 3 (k<=200)")

    # Immediate counterexamples for m not == 1 (mod 3)
    for m, k_ce in ((2, 4), (3, 7), (5, 10)):
        gm = pow_gamma_series(1 - 2 * m, k_ce + 1, 3)
        qm = poly_pow(q3_pad, m, k_ce + 1, 3)
        tm = poly_mul(qm, gm, k_ce + 1, 3)
        check(tm[k_ce] != 0, f"m={m} (!=1 mod 3): nonzero counterexample at k={k_ce}")

    # Mod 9 failure point for septic term: Q_9 = s^2 + 2s^3 + 2s^4 + 6s^5 (mod 9)
    q9_pad = [0] * 20
    for k in range(2, 20):
        q9_pad[k] = q[k] % 9
    check(q9_pad[2:6] == [1, 2, 2, 6], "Q_9 leading coefficients [1,2,2,6] mod 9")
    g13_9 = pow_gamma_series(-13, 19, 9)
    q9_7 = poly_pow(q9_pad, 7, 19, 9)
    t7_9 = poly_mul(q9_7, g13_9, 19, 9)
    check(
        all(t7_9[k] == 0 for k in (1, 4, 7, 10, 13)) and t7_9[16] == 6,
        "Mod-9 septic cancellation holds for k=1,4,7,10,13 and fails at k=16 with residue 6",
    )
    print("Section 4 PASS: Universal cancellation (m==1 mod 3) and mod-9 failure at k=16 verified (12 checks).")

    # --- Section 5: Block constancy B=3^10, base block m=122 & twin repunit tower m=4..10 (22 checks) ---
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
    check(p0 == 4632925490, "P_B(0) == 4632925490 mod 3^23")
    check(s1 == 5811307335 and v3(s1) == 19, "S_1 == 5811307335 and v3(S_1) == 19")
    check(v3(e2) == 9, "v3(e_2(B)) == 9")
    check((B * s1) % MOD_Y == 0 and (B * B * e2) % MOD_Y == 0, "B*S_1 == B^2*e_2 == 0 mod 3^23")

    # Direct verification of P_B(r*B) == P_B(0) (mod 3^23) for r = 1, 2
    for r in (1, 2):
        pr = 1
        base = r * B
        for j in range(1, B):
            if j % 3 != 0:
                pr = (pr * (base + j)) % MOD_Y
        check(pr == p0, f"Direct block product P_B({r}*B) == P_B(0) mod 3^23")

    # Fast cached u3_fact_mod using exact constancy P_B(rB) == P_B(0) (mod 3^23)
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
            if val < 25:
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

    q_polys = {}
    max_shift = 0
    for m in range(1, 8):
        vv = v3(cm[m])
        m_sub = 3 ** (20 - vv)
        qd = {k: q[k] % m_sub for k in range(2, 27) if q[k] % m_sub != 0}
        qp = poly_pow_dict(qd, m, m_sub)
        q_polys[m] = (m_sub, qp)
        if qp:
            ms = max(qp.keys())
            if ms > max_shift:
                max_shift = ms

    EXTRA_3 = 3
    def eval_yk_fast(k):
        lo = k - max_shift
        d0 = 2 * k - 1
        vd0 = v3(d0)
        extra = max(EXTRA_3, vd0)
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
        366: 14592677769,
        367: 57507481386,
        368: 9699008904,
    }
    for k, ev in expected_base.items():
        check(eval_yk_fast(k) == ev, f"base y_{k} mod 3^23")

    # Twin repunit tower m = 4..10
    expected_d1 = {
        4:  (7186849,    62848212660),
        5:  (21535756,   41583132486),
        6:  (64582477,   63536960196),
        7:  (193722640,  91818655893),
        8:  (581143129,  6973568802),
        9:  (1743404596, 73222472421),
        10: (5230188997, 62762119218),
    }
    expected_d2 = {
        4:  (21594805,    74987387982),
        5:  (64641526,    57467372535),
        6:  (193781689,   15884240049),
        7:  (581202178,   46490458680),
        8:  (1743463645,  48814981614),
        9:  (5230248046,  41841412812),
        10: (15690601249, 62762119218),
    }
    if neg_wrong_m10:
        k10, e10 = expected_d2[10]
        expected_d2[10] = (k10, e10 + 1)

    for m in range(4, 11):
        k1, e1 = expected_d1[m]
        k2, e2_val = expected_d2[m]
        check(eval_yk_fast(k1) == e1, f"d3=1 witness m={m} (k={k1})")
        check(eval_yk_fast(k2) == e2_val, f"d3=2 witness m={m} (k={k2})")

    print("Section 5 PASS: Block constancy B=3^10, base block m=122 & twin tower m=4..10 verified (23 checks).")
    print(f"ALL CHECKS PASSED: {PASSED}/{PASSED + FAILED}")


if __name__ == "__main__":
    main()
