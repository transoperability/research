"""Exact 3-adic verifier for MOD7509466514979724803946715958257547-TRICOSIC.

Certifies the first level of the tricosic window (m = 23) at precision
3^71 = 7509466514979724803946715958257547 (M_D = 3^68, mod 3), using the
division-free 3-adic polynomial shift-lifting block engine at B = 3^15.

Pure Python standard library (fractions, math, sys). Read-only, zero floats,
zero asserts, deterministic across standard and -O modes.
"""

from fractions import Fraction
import math
import sys

MOD_Y = 3 ** 71
MOD_D = 3 ** 68
MOD_PREV = 3 ** 70
MOD_CHK = 3 ** 74
MOD_75 = 3 ** 75
N_SERIES = 120
INV2 = pow(2, -1, MOD_Y)
B = 3 ** 15

PASSED = 0
FAILED = 0


def check(label, got, expected):
    global PASSED, FAILED
    if got == expected:
        PASSED += 1
    else:
        FAILED += 1
        print(f"FAIL: {label} (got={got}, expected={expected})")


def v3(n):
    if n == 0:
        return 999
    n = abs(n)
    c = 0
    while n % 3 == 0:
        n //= 3
        c += 1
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
    R = [0] * (N + 1)
    P[0] = 20 % mod
    R[0] = 4 % mod
    for k in range(1, N + 1):
        s0 = sum(r0[i] * R[k - i] for i in range(k)) % mod
        r0[k] = ((c0[k] - s0) * inv4) % mod
        s1 = (sum(p0[i] * R[k - i] for i in range(k)) - sum(r0[i] * P[k - i] for i in range(k + 1))) % mod
        p0[k] = ((c1[k] - s1) * inv4) % mod
        P[k] = (p0[k] - c3[k]) % mod
        s2 = sum(p0[i] * P[k - i] for i in range(k + 1)) % mod
        R[k] = (c2[k] - r0[k] + s2) % mod
    rho = [0] * (N + 1)
    rho[0] = 2
    for k in range(1, N + 1):
        conv = sum(rho[i] * rho[k - i] for i in range(1, k)) % mod
        rho[k] = ((R[k] - conv) * inv4) % mod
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


def poly_mul_dict(a, b, mod):
    out = {}
    for ia, va in a.items():
        if va == 0:
            continue
        for ib, vb in b.items():
            if vb == 0:
                continue
            idx = ia + ib
            if idx < N_SERIES:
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


def lift_block_polys(r_start, r_target, mod):
    """Exact division-free 3-adic polynomial shift-lifting for B_k = 3^k."""
    d = (80 // r_start) + 1
    Bk = 3 ** r_start
    P0 = 1
    F = [0] * (d + 1)
    F[0] = 1
    for j in range(1, Bk):
        if j % 3 == 0:
            continue
        P0 = (P0 * j) % mod
        ij = pow(j, -1, mod)
        for t in range(d, 0, -1):
            F[t] = (F[t] + ij * F[t - 1]) % mod

    def shift_poly(poly, c):
        res = [0] * (d + 1)
        for coef in reversed(poly):
            for t in range(d, 0, -1):
                res[t] = (res[t] * c + res[t - 1]) % mod
            res[0] = (res[0] * c + coef) % mod
        return res

    def pmul(a, b):
        res = [0] * (d + 1)
        for i in range(d + 1):
            ai = a[i]
            if ai == 0:
                continue
            for j in range(d + 1 - i):
                res[i + j] = (res[i + j] + ai * b[j]) % mod
        return res

    levels = {r_start: (Bk, P0, F[:])}
    for k in range(r_start, r_target):
        Bk = 3 ** k
        f1 = shift_poly(F, Bk)
        f2 = shift_poly(F, (2 * Bk) % mod)
        v1 = f1[0]
        v2 = f2[0]
        P0 = (pow(P0, 3, mod) * v1 * v2) % mod
        iv1 = pow(v1, -1, mod)
        iv2 = pow(v2, -1, mod)
        g1 = [(x * iv1) % mod for x in f1]
        g2 = [(x * iv2) % mod for x in f2]
        F = pmul(pmul(F, g1), g2)
        levels[k + 1] = (3 * Bk, P0, F[:])
    return levels


def eval_poly(poly, x, mod):
    res = 0
    for c in reversed(poly):
        res = (res * x + c) % mod
    return res


def main():
    mutate = 0
    args = sys.argv[1:]
    if args:
        if len(args) == 2 and args[0] == "--mutate" and args[1] in ("1", "2", "3"):
            mutate = int(args[1])
        else:
            sys.stderr.write(
                "Usage: verify_mod7509466514979724803946715958257547_tricosic.py [--mutate {1|2|3}]\n"
            )
            sys.exit(2)

    check("MOD_Y", MOD_Y, 7509466514979724803946715958257547)
    check("MOD_D", MOD_D, 278128389443693511257285776231761)
    check("MOD_PREV", MOD_PREV, 2503155504993241601315571986085849)
    check("MOD_CHK", MOD_CHK, 202755595904452569706561330872953769)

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
    check("T_div27_all_k", sum(T[k] % 27 != 0 for k in range(2, N_SERIES)), 0)

    expected_T = {
        64: 1033538829908046257882012575873581,
        65: 2437915512407683864107072853389510,
        66: 2801885997358690187480804856853296,
        67: 92709463147897837085761925410587,
        68: 2132317652401650252972524284443501,
        69: 2781283894436935112572857762317610,
        70: 3337540673324322135087429314781132,
        71: 0,
        72: 0,
        73: 0,
    }
    expected_q = {
        64: 158203802683106871515346824706132,
        65: 45146583563105256742723571359065,
        66: 51886777728864633101496386238024,
        67: 140781036631993011870971812660521,
        68: 178551558655210649202208152642612,
        69: 51505257304387687269867736339215,
        70: 61806308765265224723841283607058,
        71: 0,
        72: 0,
        73: 0,
    }
    for k, val in expected_T.items():
        check(f"T[{k}]", T[k], val)
        check(f"q[{k}]", q[k], expected_q[k])

    cm = {}
    for m in range(1, 27):
        Cj = catalan(m - 1)
        f_cat = Fraction((-1) ** (m - 1) * (3 ** (3 * m - 3)) * Cj, 2 ** (m - 1))
        cm[m] = (f_cat.numerator * pow(f_cat.denominator, -1, MOD_D)) % MOD_D

    check("c22_mod_D", cm[22], 240357867420475873926049436249670)
    check("c23_mod_D", cm[23], 92709463147897837085761925410587)
    check("v3_C22", v3(catalan(22)), 1)
    check("v3_C23", v3(catalan(23)), 2)
    check("v3_C24", v3(catalan(24)), 2)
    check("v3_C25", v3(catalan(25)), 2)
    check("c23_v3", v3(cm[23]), 67)
    check("c23_u3", (cm[23] // (3 ** 67)) % 3, 1)
    check("c24_mod_D", cm[24], 0)
    check("c25_mod_D", cm[25], 0)
    check("c26_mod_D", cm[26], 0)

    y = [0] * (N_SERIES + 1)
    y[0] = 1
    for k in range(1, N_SERIES + 1):
        conv = sum(y[i] * y[k - i] for i in range(1, k)) % MOD_Y
        y[k] = ((A[k] - conv) * INV2) % MOD_Y

    gamma = pow_gamma_series(1, N_SERIES, MOD_Y)
    check(
        "y_minus_gamma_div27_all_k",
        sum(((y[k] - gamma[k]) % MOD_Y) % 27 != 0 for k in range(N_SERIES)),
        0,
    )
    d_direct = [(((y[k] - gamma[k]) % MOD_Y) // 27) for k in range(N_SERIES)]

    d_doc = [0] * N_SERIES
    d_tri = [0] * N_SERIES
    q_pow = [0] * (N_SERIES + 1)
    q_pow[0] = 1
    for m in range(1, 24):
        q_pow = poly_mul(q_pow, q, N_SERIES, MOD_D)
        g_exp = pow_gamma_series(1 - 2 * m, N_SERIES, MOD_D)
        t_m = poly_mul(q_pow, g_exp, N_SERIES, MOD_D)
        for k in range(N_SERIES):
            add = (cm[m] * t_m[k]) % MOD_D
            if m <= 22:
                d_doc[k] = (d_doc[k] + add) % MOD_D
            d_tri[k] = (d_tri[k] + add) % MOD_D

    mm_tri = [k for k in range(N_SERIES) if d_tri[k] != d_direct[k]]
    mm_doc = [k for k in range(N_SERIES) if d_doc[k] != d_direct[k]]
    check("tricosic_mismatches", len(mm_tri), 0)
    check("doc_only_mismatches", len(mm_doc), 41 if mutate == 1 else 42)
    check("doc_only_first", mm_doc[0], 46)
    check("doc_only_last", mm_doc[-1], 110)
    check("mm_doc_split", (sum(k % 3 == 0 for k in mm_doc), sum(k % 3 == 1 for k in mm_doc), sum(k % 3 == 2 for k in mm_doc)), (18, 11, 13))

    # Mod-3 support of Q_3(sigma)^23
    Q3 = {k: q[k] % 3 for k in range(2, N_SERIES) if q[k] % 3 != 0}
    check("Q3_terms", sorted(Q3.items()), [(2, 1), (3, 2), (4, 2)])
    Q3_23 = poly_pow_dict(Q3, 23, 3)
    terms3 = sorted((k, v) for k, v in Q3_23.items() if k < N_SERIES)
    expected_Q3_23 = [
        (46, 1), (47, 1), (48, 2), (49, 1), (51, 1), (53, 1), (54, 1), (55, 2),
        (57, 2), (58, 1), (60, 1), (62, 1), (63, 1), (65, 1), (66, 1), (67, 2),
        (69, 2), (71, 2), (72, 2), (73, 1), (75, 1), (76, 2), (78, 2), (80, 2),
        (81, 2), (83, 2), (84, 2), (85, 1), (87, 1), (89, 1), (90, 1), (91, 1),
        (92, 2),
    ]
    check("Q3_23_terms", terms3, expected_Q3_23)
    check("Q3_23_count", len(terms3), 32 if mutate == 2 else 33)
    check("Q3_23_split", (sum(k % 3 == 0 for k, _ in terms3), sum(k % 3 == 1 for k, _ in terms3), sum(k % 3 == 2 for k, _ in terms3)), (15, 9, 9))

    # Block size B = 3^15 via exact division-free 3-adic polynomial shift-lifting
    levels = lift_block_polys(7, 15, MOD_75)
    B15, P0, F15 = levels[15]
    S1 = F15[1]
    e2 = F15[2]
    check("B15_P0_mod_3p71", P0 % MOD_Y, 3675350238948535606301329072012142)
    check("B15_BS1_mod_3p71", (B15 * S1) % MOD_Y, 3889776543157565634970168904403090)
    check("B15_B2e2_mod_3p71", (B15 * B15 * e2) % MOD_Y, 3889776543157565634970168904403090)
    check("B15_BS1_minus_B2e2_mod_3p74", (B15 * S1 - B15 * B15 * e2) % MOD_CHK, 0)
    check("B15_defect_v3", v3((B15 * S1 - B15 * B15 * e2) % MOD_75), 74)

    def u3_fact_fast(n, mod):
        res = 1
        p0_m = P0 % mod
        bs1_m = (B15 * S1) % mod
        b2e2_m = (B15 * B15 * e2) % mod
        while n > 0:
            qb, rem = divmod(n, B15)
            if qb > 0:
                s_r = (qb * (qb - 1) // 2) % mod
                s_r2 = (qb * (qb - 1) * (2 * qb - 1) // 6) % mod
                shift = (1 + s_r * bs1_m + s_r2 * b2e2_m) % mod
                res = (res * pow(p0_m, qb, mod) * shift) % mod
            offset = (qb * B15) % mod
            for r in range(14, 6, -1):
                Br, P0r, Fr = levels[r]
                cnt, rem = divmod(rem, Br)
                for _ in range(cnt):
                    res = (res * (P0r % mod) * eval_poly(Fr, offset, mod)) % mod
                    offset = (offset + Br) % mod
            for j in range(1, rem + 1):
                if j % 3 != 0:
                    res = (res * (offset + j)) % mod
            n //= 3
        return res

    def v3_fact(n):
        c = 0
        while n > 0:
            n //= 3
            c += n
        return c

    def comb_window_mod(lo, hi, mod_w):
        u_2lo = u3_fact_fast(2 * lo, mod_w)
        u_lo = u3_fact_fast(lo, mod_w)
        v_2lo = v3_fact(2 * lo)
        v_lo = v3_fact(lo)
        cw = {}
        for x in range(lo, hi + 1):
            if x > lo:
                for val in (2 * x - 1, 2 * x):
                    vv = v3(val)
                    v_2lo += vv
                    u_2lo = (u_2lo * (val // (3 ** vv))) % mod_w
                vv = v3(x)
                v_lo += vv
                u_lo = (u_lo * (x // (3 ** vv))) % mod_w
            vc = v_2lo - 2 * v_lo
            uc = (u_2lo * pow((u_lo * u_lo) % mod_w, -1, mod_w)) % mod_w
            cw[x] = (uc * pow(3, vc, mod_w)) % mod_w
        return cw

    q_polys = {}
    max_shift = 0
    for m in range(1, 24):
        vm = v3(cm[m])
        m_sub = MOD_D // (3 ** vm)
        qm = {k: q[k] % m_sub for k in range(2, N_SERIES) if q[k] % m_sub != 0}
        qp = poly_pow_dict(qm, m, m_sub)
        qp = {k: v for k, v in qp.items() if k < N_SERIES and v != 0}
        q_polys[m] = (m_sub, qp)
        if qp:
            ms = max(qp.keys())
            if ms > max_shift:
                max_shift = ms

    def eval_yk_fast(k):
        lo = max(0, k - max_shift)
        d0 = 2 * k - 1
        vd0 = v3(d0)
        mod_w = MOD_Y * (3 ** vd0)
        cw = comb_window_mod(lo, k, mod_w)
        du0 = d0 // (3 ** vd0)
        gk = ((cw[k] // (3 ** vd0)) * pow(du0, -1, MOD_Y)) % MOD_Y
        if (k - 1) % 2 == 1:
            gk = (-gk) % MOD_Y
        yk = (gk * pow(8, -k, MOD_Y)) % MOD_Y
        dk = 0
        for m in range(1, 24):
            m_sub, qp = q_polys[m]
            r = m - 1
            den = 1
            for j in range(1, r + 1):
                den *= 2 * j - 1
            vden = v3(den)
            inv_den_u = pow(den // (3 ** vden), -1, m_sub)
            m_hi = m_sub * (3 ** vden)
            tm = 0
            for idx, coeff in qp.items():
                x = k - idx
                if x < 0:
                    continue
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

    for kt in (70, 85, 119):
        check(f"sanity_k{kt}", eval_yk_fast(kt), y[kt])

    check("y_366", eval_yk_fast(366), 7069891641446113271890920708023368 if mutate == 3 else 7069891641446113271890920708023367)
    check("y_367", eval_yk_fast(367), 7056842851145862090091080625283658)
    check("y_368", eval_yk_fast(368), 4610071217461521845301617514072951)

    expected_tower = {
        56: (556256778887387022514571552463522, 3893797452211709157602000867244654),
        57: (5840696178317563736403001300866981, 3337540673324322135087429314781132),
        58: (5006311009986483202631143972171698, 5006311009986483202631143972171698),
        59: (0, 0),
    }
    for m, (e1, e2_val) in expected_tower.items():
        k1 = (3 ** (m + 11) + 1) // 2 + 12395
        k2 = (3 ** (m + 12) + 1) // 2 + 71444
        check(f"tower_m{m}_k1", eval_yk_fast(k1), e1)
        check(f"tower_m{m}_k2", eval_yk_fast(k2), e2_val)

    print(f"passed={PASSED} failed={FAILED}")
    sys.exit(0 if FAILED == 0 else 1)


if __name__ == "__main__":
    main()
