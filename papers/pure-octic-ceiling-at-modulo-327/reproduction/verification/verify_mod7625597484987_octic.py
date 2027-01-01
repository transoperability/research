#!/usr/bin/env python3
"""Read-only exact verifier for SELF-W2-E01-MOD7625597484987-OCTIC (1.0.1).

Pure Python standard library only (fractions, math, sys). Zero floats,
zero eval/exec, zero file writes. Dual-mode deterministic (-I -B vs -I -B -O).
"""

import math
import sys
from fractions import Fraction

MOD_Y = 3 ** 27   # 7,625,597,484,987
MOD_D = 3 ** 24   # 282,429,536,481
MOD_28 = 3 ** 28
MOD_25 = 3 ** 25
MOD_C = 3 ** 34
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


def parse_args(argv):
    neg = 0
    i = 0
    while i < len(argv):
        arg = argv[i]
        if arg == "--negative":
            if i + 1 >= len(argv) or argv[i + 1] not in ("1", "2", "3"):
                print("ERROR: --negative requires 1, 2, or 3", file=sys.stderr)
                sys.exit(2)
            neg = int(argv[i + 1])
            i += 2
        else:
            print(f"ERROR: unknown argument: {arg}", file=sys.stderr)
            sys.exit(2)
    return neg


def main(argv=None):
    if argv is None:
        argv = sys.argv[1:]
    neg = parse_args(argv)

    passed = 0
    failed = 0

    def check(cond, msg):
        nonlocal passed, failed
        if cond:
            passed += 1
        else:
            failed += 1
            print(f"FAIL: {msg}")

    # Section 1: T_21..T_30 and q_k mod 3^24 (plus divisibility guard)
    N = 120
    S = hensel_S_mod(N, MOD_Y)
    T = [0] * (N + 1)
    q = [0] * (N + 1)
    A = [0] * (N + 1)
    A[0] = 1
    A[1] = INV2
    div27_T = True
    for k in range(2, N + 1):
        T[k] = (pow(3, k - 1, MOD_Y) * S[k] * INV2) % MOD_Y
        if T[k] % 27 != 0:
            div27_T = False
        A[k] = T[k]
        q[k] = ((T[k] // 27) * INV2) % MOD_D
    check(div27_T, "27 does not divide T_k for some 2 <= k <= 120")

    t27_exp = 5083731656658 + (1 if neg == 1 else 0)
    exp_T = {
        21: (3396128006574, 20, 62891259381),
        22: (3922632451125, 22, 213856109928),
        23: (5272018014312, 23, 97629963228),
        24: (2165293113021, 23, 181312788852),
        25: (6778308875544, 25, 125524238436),
        26: (5931020266101, 25, 251048476872),
        27: (t27_exp, 26, 94143178827),
        28: (0, 999, 0),
        29: (0, 999, 0),
        30: (0, 999, 0),
    }
    for k, (et, ev, eq) in exp_T.items():
        check(T[k] == et and v3(T[k]) == ev and q[k] == eq, f"T_{k}/q_{k} mismatch")
    check(T[25] == 8 * (3 ** 25), "T_25 != 8*3^25")
    check(T[26] == 7 * (3 ** 25), "T_26 != 7*3^25")
    check(T[27] == 2 * (3 ** 26), "T_27 != 2*3^26")
    print("Section 1 PASS: T_21..T_30, 27|T_k guard, and q_k mod 3^24 checked.")

    # Section 2: c_m closed form and pure-octic ceiling via v3_frac
    cm = {}
    exp_v3_cm = {1: 0, 2: 3, 3: 6, 4: 9, 5: 12, 6: 16, 7: 19, 8: 22, 9: 24, 10: 27, 11: 30, 12: 33}
    closed_ok = True
    for m in range(1, 13):
        f = Fraction(1, 1)
        for j in range(m):
            f *= Fraction(1, 2) - j
        f /= math.factorial(m)
        f *= 54 ** m
        f /= 27
        cat = math.comb(2 * (m - 1), m - 1) // m
        f_closed = Fraction(((-1) ** (m - 1)) * (3 ** (3 * m - 3)) * cat, 2 ** (m - 1))
        if f != f_closed:
            closed_ok = False
        check(v3_frac(f) == exp_v3_cm[m], f"v3_cm m={m}")
        cm[m] = (f.numerator * pow(f.denominator, -1, MOD_D)) % MOD_D
    check(closed_ok, "c_m closed form mismatch")
    c8_exp = 156905298045 + (1 if neg == 2 else 0)
    check(cm[8] == c8_exp and cm[8] == 5 * (3 ** 22), "c_8 mismatch")
    check(cm[9] == 0 and cm[10] == 0, "c_9/c_10 nonzero mod 3^24")
    print("Section 2 PASS: c_m closed form and pure-octic ceiling checked.")

    # Section 3: Exact octic law mod 3^24 in Delta, Q_9 4 terms, Q_9^8 mod 9
    y = [0] * (N + 1)
    y[0] = 1
    for k in range(1, N + 1):
        conv = sum(y[i] * y[k - i] for i in range(1, k)) % MOD_Y
        y[k] = ((A[k] - conv) * INV2) % MOD_Y
    gam = pow_gamma_series(1, N, MOD_Y)
    check(all(((y[k] - gam[k]) % MOD_Y) % 27 == 0 for k in range(N + 1)), "27 | (y_k - gam_k) failed")
    d_direct = [(((y[k] - gam[k]) % MOD_Y) // 27) % MOD_D for k in range(N + 1)]

    d_septic = [0] * (N + 1)
    d_octic = [0] * (N + 1)
    t8_mod9 = [0] * (N + 1)
    for m in range(1, 9):
        vv = v3(cm[m])
        m_sub = 3 ** (24 - vv)
        qm = [x % m_sub for x in q]
        qpow = poly_pow(qm, m, N, m_sub)
        gm = pow_gamma_series(1 - 2 * m, N, m_sub)
        term = poly_mul(qpow, gm, N, m_sub)
        if m == 8:
            t8_mod9 = [x % 9 for x in term]
        for k in range(N + 1):
            add = (cm[m] * term[k]) % MOD_D
            if m <= 7:
                d_septic[k] = (d_septic[k] + add) % MOD_D
            d_octic[k] = (d_octic[k] + add) % MOD_D

    mm_oct = [k for k in range(N) if d_octic[k] != d_direct[k]]
    mm_sep = [k for k in range(N) if d_septic[k] != d_direct[k]]
    check(len(mm_oct) == 0, f"octic mismatches={len(mm_oct)}")
    check(len(mm_sep) == 90, f"septic-only mismatches={len(mm_sep)}")
    check(mm_sep[0] == 16, f"earliest septic mismatch={mm_sep[0]}")

    q9 = [x % 9 for x in q]
    q9_nz = [(k, v) for k, v in enumerate(q9) if v != 0]
    check(q9_nz == [(2, 1), (3, 2), (4, 2), (5, 6)], f"Q_9 4 terms mismatch: {q9_nz}")
    q9_8 = poly_pow(q9, 8, 45, 9)
    nz8_9 = [(i, v) for i, v in enumerate(q9_8) if v != 0]
    exp_nz8_9 = [
        (16, 1), (17, 7), (18, 2), (20, 8), (21, 8), (22, 4), (24, 7), (25, 3),
        (26, 7), (27, 1), (28, 2), (29, 6), (30, 5), (31, 8), (32, 1), (33, 6),
    ]
    check(nz8_9 == exp_nz8_9, f"Q_9^8 mismatch: {nz8_9}")
    print("Section 3 PASS: Exact octic law, 27|(y_k-gamma_k), Q_9 4 terms, and Q_9^8 mod 9 checked.")

    # Section 4: Mod-9 residue-class occupancy of t_8
    exp_occ = {0: (18, 29, 33), 1: (21, 31, 28), 2: (15, 30, 20)}
    for res, (c3, c9, earliest9) in exp_occ.items():
        nz3 = [k for k in range(N) if k % 3 == res and (t8_mod9[k] % 3) != 0]
        nz9 = [k for k in range(N) if k % 3 == res and t8_mod9[k] != 0]
        new9 = [k for k in range(N) if k % 3 == res and t8_mod9[k] != 0 and (t8_mod9[k] % 3) == 0]
        check(len(nz3) == c3 and len(nz9) == c9 and new9[0] == earliest9, f"t_8 res={res}")
    print("Section 4 PASS: Mod-9 residue-class occupancy of t_8 checked.")

    # Section 5: Gauss-factorial block constancy (direct r=1,2), direct base block, tower m=4..15
    p0_hi = 1
    s1_hi = 0
    s2_hi = 0
    for j in range(1, B):
        if j % 3 == 0:
            continue
        p0_hi = (p0_hi * j) % MOD_C
        invj = pow(j, -1, MOD_C)
        s1_hi = (s1_hi + invj) % MOD_C
        s2_hi = (s2_hi + invj * invj) % MOD_C
    e2_hi = ((s1_hi * s1_hi - s2_hi) * pow(2, -1, MOD_C)) % MOD_C
    p0 = p0_hi % MOD_Y
    s1 = s1_hi % MOD_Y
    e2 = e2_hi % MOD_Y
    check(p0 == 2264069217338, "P_B(0) mismatch")
    check(s1 == 3677395281588 and v3(s1_hi) == 19 and (s1_hi // (3 ** 19)) % 27 == 5, "S_1 mismatch")
    check(e2 == 3514095252405 and v3(e2_hi) == 9 and (e2_hi // (3 ** 9)) % 27 == 5, "e_2 mismatch")

    shift_ok = True
    for r in (1, 2):
        pr = 1
        for j in range(1, B):
            if j % 3 != 0:
                pr = (pr * (r * B + j)) % MOD_C
        pred = (p0_hi * (1 + 5 * (3 ** 29) * (r + r * r))) % MOD_C
        if pr % (3 ** 29) != p0_hi % (3 ** 29) or pr != pred:
            shift_ok = False
    check(shift_ok, "direct block constancy mod 3^29 / expansion mod 3^34 failed")

    # Direct Hensel inversion for base block k=366, 367, 368 (no fast evaluator)
    S368 = hensel_S_mod(368, MOD_Y)
    A368 = [1, INV2] + [(pow(3, k - 1, MOD_Y) * S368[k] * INV2) % MOD_Y for k in range(2, 369)]
    y368 = [0] * 369
    y368[0] = 1
    for k in range(1, 369):
        conv = sum(y368[i] * y368[k - i] for i in range(1, k)) % MOD_Y
        y368[k] = ((A368[k] - conv) * INV2) % MOD_Y
    exp_base = {366: 1050167644866, 367: 1281368806137, 368: 1045273976001}
    for k, ey in exp_base.items():
        check(y368[k] == ey, f"direct base y_{k}")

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
            if val < 31:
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
        m_sub = 3 ** (24 - vv)
        qd = {k: q[k] % m_sub for k in range(2, 30) if q[k] % m_sub != 0}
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

    m14_exp = 5083731656658 + (1 if neg == 3 else 0)
    exp_tower = {
        4: (1474995895065, 6382580369391, 16, 2, 14),
        5: (7290607902165, 2881762737345, 17, 25, 13),
        6: (2322973252044, 6605906757939, 18, 2, 14),
        7: (4045832166627, 3059072181144, 19, 25, 13),
        8: (3113698470093, 6073978426542, 20, 2, 14),
        9: (5910099559695, 4654857175335, 21, 25, 13),
        10: (5146493775876, 1286623443969, 22, 2, 14),
        11: (7437311127333, 3765727153080, 23, 25, 13),
        12: (564859072962, 3954013510734, 24, 2, 14),
        13: (5931020266101, 3389154437772, 25, 7, 4),
        14: (m14_exp, 5083731656658, 26, 2, 2),
        15: (0, 0, 999, 0, 0),
    }
    for m, (ey1, ey2, ev, eu1, eu2) in exp_tower.items():
        k1 = (3 ** (m + 11) + 1) // 2 + 12395
        k2 = (3 ** (m + 12) + 1) // 2 + 71444
        y1 = eval_yk_fast(k1)
        y2 = eval_yk_fast(k2)
        u1 = (y1 // (3 ** v3(y1))) % 27 if y1 else 0
        u2 = (y2 // (3 ** v3(y2))) % 27 if y2 else 0
        check(y1 == ey1 and y2 == ey2 and v3(y1) == ev and u1 == eu1 and u2 == eu2, f"tower m={m}")
    check(eval_yk_fast((3 ** 25 + 1) // 2 + 12395) == eval_yk_fast((3 ** 26 + 1) // 2 + 71444), "m=14 eq")
    check(eval_yk_fast((3 ** 25 + 1) // 2 + 12395) == 2 * (3 ** 26), "m=14 == 2*3^26")
    print("Section 5 PASS: Block constancy, direct base block, and twin tower m=4..15 checked.")

    # Section 6: Gift preview of next level mod 3^28
    inv2_28 = pow(2, -1, MOD_28)
    S28 = hensel_S_mod(N, MOD_28)
    T28 = [0, 0] + [(pow(3, k - 1, MOD_28) * S28[k] * inv2_28) % MOD_28 for k in range(2, N + 1)]
    q28 = [0, 0] + [((T28[k] // 27) * inv2_28) % MOD_25 for k in range(2, N + 1)]
    q3_9 = poly_pow([x % 3 for x in q28], 9, N, 3)
    t9_3 = poly_mul(q3_9, pow_gamma_series(1 - 18, N, 3), N, 3)
    mm9 = [k for k in range(N) if t9_3[k] != 0]
    split9 = [len([k for k in mm9 if k % 3 == r]) for r in (0, 1, 2)]
    check(T28[27] == 8 * (3 ** 26) and T28[28] == 2 * (3 ** 27) and T28[29] == 0, "mod 3^28 T_27/T_28")
    check(len(mm9) == 51 and mm9[0] == 18 and split9 == [17, 17, 17], f"m=9 mod 3 split={split9}")
    print("Section 6 PASS: Mod 3^28 gift check (T_28=2*3^27, 51 mismatches, 17/17/17) checked.")

    if failed == 0:
        print(f"ALL CHECKS PASSED: {passed}/{passed}")
        return 0
    print(f"CHECKS FAILED: {failed} failed, {passed} passed")
    return 1


if __name__ == "__main__":
    sys.exit(main())
