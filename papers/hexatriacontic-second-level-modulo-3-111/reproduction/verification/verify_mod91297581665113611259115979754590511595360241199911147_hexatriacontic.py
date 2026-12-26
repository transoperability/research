"""Standalone exact integer verifier for the HEXATRIACONTIC level modulo 3^111.

Strictly read-only, pure Python stdlib (math, sys): zero floats, zero asserts,
zero eval/exec, zero file writes.
"""
import math
import sys

MOD_Y = 3 ** 111
MOD_D = 3 ** 108
MOD_PREV = 3 ** 110
MOD_B23 = 3 ** 116
N_SERIES = 120
INV2 = pow(2, -1, MOD_Y)
INV2_D = pow(2, -1, MOD_D)

EXPECTED_MOD_Y = 91297581665113611259115979754590511595360241199911147
EXPECTED_MOD_D = 3381391913522726342930221472392241170198527451848561
EXPECTED_MOD_PREV = 30432527221704537086371993251530170531786747066637049

EXPECTED_T = {
    105: 69548134912702001078046283617351528266058601663946946,
    106: 44584278563484836225302179413764365058913917513262508,
    107: 90921871452499974998790399590991373687560404816372418,
    108: 65373576994772709296650948466249995957171530735738846,
    109: 57483662529886347829813765030668099893374966681425537,
    110: 40576702962272716115162657668706894042382329422182732,
    111: 60865054443409074172743986503060341063573494133274098,
    112: 0,
}

EXPECTED_Q = {
    105: 1287928424309296316260116363284287560482566697480499,
    106: 825634788212682152320410729884525278868776250245602,
    107: 1683738360231481018496118510944284697917785274377267,
    108: 1210621796199494616604647193819444369577250569180349,
    109: 2755208225833332575720921199727011323865466812617346,
    110: 751420425227272520651160327198275815599672767077458,
    111: 1127130637840908780976740490797413723399509150616187,
    112: 0,
}

EXPECTED_C_V3 = {
    28: 82, 29: 85, 30: 88, 31: 91, 32: 94,
    33: 98, 34: 101, 35: 104, 36: 106, 37: 999,  # 999 is sentinel for c_37 == 0 mod 3^108
}

EXPECTED_C36 = 751420425227272520651160327198275815599672767077458
EXPECTED_Q9_36 = [
    (72, 1), (75, 6), (81, 2), (87, 6), (90, 2),
    (99, 8), (102, 3), (108, 7), (114, 3), (117, 1),
]
EXPECTED_Q81_35_NEW = [(77, 27), (96, 54)]

EXPECTED_SUPP = {
    28: (64, 64, (21, 21, 22)),
    29: (62, 62, (20, 21, 21)),
    30: (60, 60, (20, 20, 20)),
    31: (58, 58, (19, 19, 20)),
    32: (56, 56, (18, 19, 19)),
    33: (54, 54, (18, 18, 18)),
    34: (52, 52, (17, 17, 18)),
    35: (50, 50, (16, 17, 17)),
    36: (10, 48, (10, 0, 0)),
}

EXPECTED_TRUNC = {
    28: (62, (58, 119), (20, 21, 21)),
    29: (60, (60, 119), (20, 20, 20)),
    30: (58, (62, 119), (19, 19, 20)),
    31: (56, (64, 119), (18, 19, 19)),
    32: (54, (66, 119), (18, 18, 18)),
    33: (52, (68, 119), (17, 17, 18)),
    34: (50, (70, 119), (16, 17, 17)),
    35: (48, (72, 119), (16, 16, 16)),  # signed d_direct truncation (with gamma^-71, v3(c_36)=105)
    36: (0, None, (0, 0, 0)),
}

EXPECTED_B23 = 94143178827
EXPECTED_P0_23 = 72059047069218214430029892748391261878811878257276948
EXPECTED_S1_23 = 66023134045570328524114800709528865285423703453715491
EXPECTED_V3_D23 = 114
EXPECTED_LEAD_D23 = 2


def v3(x):
    if x == 0:
        return 999
    c = 0
    while x % 3 == 0:
        x //= 3
        c += 1
    return c


def catalan(n):
    return math.comb(2 * n, n) // (n + 1)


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
    for k in range(1, N + 1):
        conv = sum(rho[i] * rho[k - i] for i in range(1, k)) % mod
        rho[k] = ((R[k] - conv) * inv4) % mod
    return [((P[k] + 2 * rho[k]) * inv4) % mod for k in range(N + 1)]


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


def lift_block_polys(r_start, r_target, mod, d):
    Bk = 3 ** r_start
    P0 = 1
    F = [0] * (d + 1)
    F[0] = 1
    for j in range(1, Bk):
        if j % 3 == 0:
            continue
        inv_j = pow(j, -1, mod)
        P0 = (P0 * j) % mod
        for k in range(d, 0, -1):
            F[k] = (F[k] + F[k - 1] * inv_j) % mod
    for r in range(r_start, r_target):
        B = 3 ** r

        def shift_poly(poly, s):
            out = [0] * (d + 1)
            for i in range(d + 1):
                pi = poly[i]
                if pi == 0:
                    continue
                sp = 1
                for k in range(i + 1):
                    out[i - k] = (out[i - k] + pi * math.comb(i, k) * sp) % mod
                    sp = (sp * s) % mod
            return out

        def mul_poly(a, b):
            out = [0] * (d + 1)
            for i in range(d + 1):
                ai = a[i]
                if ai == 0:
                    continue
                for j in range(d + 1 - i):
                    out[i + j] = (out[i + j] + ai * b[j]) % mod
            return out

        F1 = shift_poly(F, B)
        F2 = shift_poly(F, 2 * B)
        c1, c2 = F1[0], F2[0]
        inv_c1, inv_c2 = pow(c1, -1, mod), pow(c2, -1, mod)
        F1n = [(x * inv_c1) % mod for x in F1]
        F2n = [(x * inv_c2) % mod for x in F2]
        P0 = (P0 * P0 % mod) * (P0 * c1 % mod * c2 % mod) % mod
        F = mul_poly(mul_poly(F, F1n), F2n)
    return 3 ** r_target, P0, F



def poly_inv_mod(a, mod):
    """Exact inverse of a power series with constant term 1 modulo mod."""
    out = [0] * N_SERIES
    out[0] = 1
    for k in range(1, N_SERIES):
        acc = 0
        for i in range(1, k + 1):
            ai = a.get(i, 0) if isinstance(a, dict) else a[i]
            if ai:
                acc = (acc + ai * out[k - i]) % mod
        out[k] = (-acc) % mod
    return out


def poly_sqrt_mod(a, mod):
    """Exact square root of a power series with constant term 1 modulo mod."""
    inv2 = pow(2, -1, mod)
    out = [0] * N_SERIES
    out[0] = 1
    for k in range(1, N_SERIES):
        ak = a.get(k, 0) if isinstance(a, dict) else a[k]
        conv = sum(out[i] * out[k - i] for i in range(1, k)) % mod
        out[k] = ((ak - conv) * inv2) % mod
    return out


def main():
    mutate = 0
    if len(sys.argv) == 1:
        pass
    elif len(sys.argv) == 3 and sys.argv[1] == "--mutate" and sys.argv[2] in ("1", "2", "3"):
        mutate = int(sys.argv[2])
    else:
        sys.stderr.write(f"Usage: {sys.argv[0]} [--mutate {{1|2|3}}]\n")
        sys.exit(2)

    passed = 0
    failed = 0

    def check(label, cond):
        nonlocal passed, failed
        if cond:
            passed += 1
            print(f"[PASS] {label}")
        else:
            failed += 1
            print(f"[FAIL] {label}")

    check("MOD_Y exact", MOD_Y == EXPECTED_MOD_Y)
    check("MOD_D exact", MOD_D == EXPECTED_MOD_D)
    check("MOD_PREV exact", MOD_PREV == EXPECTED_MOD_PREV)
    check("MOD_Y == 27 * MOD_D", MOD_Y == 27 * MOD_D)
    check("MOD_Y == 3 * MOD_PREV", MOD_Y == 3 * MOD_PREV)

    S = hensel_S_mod(N_SERIES, MOD_Y)
    T = [0] * (N_SERIES + 1)
    q = [0] * (N_SERIES + 1)
    for k in range(2, N_SERIES + 1):
        T[k] = (pow(3, k - 1, MOD_Y) * S[k] * INV2) % MOD_Y
        q[k] = ((T[k] // 27) * INV2_D) % MOD_D
    check("T_div27_all_k (0 <= k < 120)", all(T[k] % 27 == 0 for k in range(N_SERIES)))

    if mutate == 1:
        T[111] = (T[111] + 1) % MOD_Y

    for k, exp_t in EXPECTED_T.items():
        check(f"T[{k}] exact mod 3^111", T[k] == exp_t)
    for k, exp_q in EXPECTED_Q.items():
        check(f"q[{k}] exact mod 3^108", q[k] == exp_q)
    check("T[111] valuation 110", v3(T[111]) == 110)
    check("q[111] valuation 107", v3(q[111]) == 107)
    check("T[111] leading digit 2", (T[111] // (3 ** 110)) == 2)
    check("q[111] leading digit 1", (q[111] // (3 ** 107)) == 1)

    c = {}
    for m in range(1, 38):
        val = (catalan(m - 1) * pow(3, 3 * m - 2, MOD_D) * pow(2, -(m - 1), MOD_D)) % MOD_D
        c[m] = val
    for m, ev in EXPECTED_C_V3.items():
        check(f"v3(c_{m}) == {ev}", v3(c[m]) == ev)
    check("c_36 exact unsigned", c[36] == EXPECTED_C36)
    check("c_37 == 0 mod 3^108", c[37] == 0)

    q_dict = {k: q[k] for k in range(2, N_SERIES) if q[k] != 0}
    layer_terms = {}
    for m in range(1, 37):
        qp = poly_pow_dict(q_dict, m, MOD_D)
        sc = {k: (c[m] * v) % MOD_D for k, v in qp.items() if (c[m] * v) % MOD_D != 0}
        layer_terms[m] = (qp, sc)

    if mutate == 2:
        qp36, sc36 = layer_terms[36]
        qp36[75] = (qp36.get(75, 0) + 3) % MOD_D

    total_closed = 0
    for m in range(28, 37):
        qp, _ = layer_terms[m]
        exp_mod = 108 - v3(c[m])
        mod_l = 3 ** exp_mod
        supp = {k: v % mod_l for k, v in qp.items() if v % mod_l != 0}
        split = [0, 0, 0]
        for k in supp:
            split[k % 3] += 1
        e_cnt, e_tot, e_split = EXPECTED_SUPP[m]
        check(f"layer m={m} support {e_cnt}/{e_tot}", len(supp) == e_cnt and (N_SERIES - 2 * m) == e_tot)
        check(f"layer m={m} split {e_split}", tuple(split) == e_split)
        if m <= 35:
            total_closed += len(supp)
    check("octuple closure m=28..35 == 456", total_closed == 456)

    qp35, _ = layer_terms[35]
    new35 = [(77, qp35.get(77, 0) % 81), (96, qp35.get(96, 0) % 81)]
    check("Q_81^35 twin gap closure entries", new35 == EXPECTED_Q81_35_NEW)

    qp36, _ = layer_terms[36]
    entries36 = sorted((k, v % 9) for k, v in qp36.items() if v % 9 != 0)
    check("Q_9^36 exact 10 entries mod 9", entries36 == EXPECTED_Q9_36)
    check("Q_9^36 all k == 0 mod 3", all(k % 3 == 0 for k, _ in entries36))
    d36 = dict(entries36)
    check("Q_9^36 shift-27 negate: 72->99", d36.get(99) == (-d36.get(72, -1)) % 9)
    check("Q_9^36 shift-27 negate: 75->102", d36.get(102) == (-d36.get(75, -1)) % 9)
    check("Q_9^36 shift-27 negate: 81->108", d36.get(108) == (-d36.get(81, -1)) % 9)
    check("Q_9^36 shift-27 negate: 87->114", d36.get(114) == (-d36.get(87, -1)) % 9)
    check("Q_9^36 shift-27 break: 90->117 (2->1)", d36.get(90) == 2 and d36.get(117) == 1)
    check("Q_3^36 shift-27 doubling mod 3", all((d36.get(k + 27, 0) % 3) == (2 * d36[k]) % 3 for k in d36 if k + 27 < N_SERIES))

    # Direct Hensel branch y(sigma) = (1 + sigma/2 + 54 Q(sigma))^{1/2} mod M_Y
    # and gamma(sigma) = (1 + sigma/2)^{1/2} mod M_Y.
    gamma_arg = [0] * N_SERIES
    gamma_arg[0] = 1
    gamma_arg[1] = INV2
    gamma_y = poly_sqrt_mod(gamma_arg, MOD_Y)
    y_arg = list(gamma_arg)
    for k in range(2, N_SERIES):
        y_arg[k] = (y_arg[k] + 54 * q[k]) % MOD_Y
    y_full = poly_sqrt_mod(y_arg, MOD_Y)
    check("y_minus_gamma_div27_all_k (0 <= k < 120)",
          all(((y_full[k] - gamma_y[k]) % MOD_Y) % 27 == 0 for k in range(N_SERIES)))
    d_direct = {k: ((y_full[k] - gamma_y[k]) % MOD_Y) // 27 for k in range(N_SERIES)}

    gamma_d = [g % MOD_D for g in gamma_y]
    gamma_inv_d = poly_inv_mod(gamma_d, MOD_D)
    gamma_inv_sq_d = poly_mul_dict(
        {k: v for k, v in enumerate(gamma_inv_d) if v},
        {k: v for k, v in enumerate(gamma_inv_d) if v},
        MOD_D,
    )
    gpow = {k: v for k, v in enumerate(gamma_inv_d) if v}  # gamma^(1 - 2m) starting at m=1
    cum_signed = {}
    for m in range(1, 37):
        sign = 1 if (m - 1) % 2 == 0 else -1
        c_signed = (sign * catalan(m - 1) * pow(3, 3 * m - 3, MOD_D) * pow(2, -(m - 1), MOD_D)) % MOD_D
        qp, _ = layer_terms[m]
        term = poly_mul_dict(qp, gpow, MOD_D)
        for k, v in term.items():
            cum_signed[k] = (cum_signed.get(k, 0) + c_signed * v) % MOD_D
        if m >= 28:
            mm = {k: (d_direct.get(k, 0) - cum_signed.get(k, 0)) % MOD_D for k in range(N_SERIES)}
            mm = {k: v for k, v in mm.items() if v != 0}
            split = [0, 0, 0]
            for k in mm:
                split[k % 3] += 1
            rng = (min(mm), max(mm)) if mm else None
            e_cnt, e_rng, e_split = EXPECTED_TRUNC[m]
            check(f"direct_trunc m_max={m} count={e_cnt} range={e_rng} split={e_split}",
                  len(mm) == e_cnt and rng == e_rng and tuple(split) == e_split)
        gpow = poly_mul_dict(gpow, gamma_inv_sq_d, MOD_D)

    B23, P0_23, F23 = lift_block_polys(12, 23, MOD_B23, 10)
    s1_23 = (B23 * F23[1]) % MOD_B23
    d23 = (s1_23 - B23 * B23 * F23[2]) % MOD_B23
    vd23 = v3(d23)
    lead23 = (d23 // (3 ** vd23)) % 3 if d23 else 0
    if mutate == 3:
        vd23 += 1

    check("B_23 == 3^23", B23 == EXPECTED_B23)
    check("P0_23 exact mod 3^111", (P0_23 % MOD_Y) == EXPECTED_P0_23)
    check("s1_23 exact mod 3^111", (s1_23 % MOD_Y) == EXPECTED_S1_23)
    check("d23 == 0 mod 3^111", (d23 % MOD_Y) == 0)
    check("d23 == 0 mod 3^114", (d23 % (3 ** 114)) == 0)
    check("v3(d23) == 114", vd23 == EXPECTED_V3_D23)
    check("d23 leading digit mod 3 == 2", lead23 == EXPECTED_LEAD_D23)

    print(f"PASSED={passed} FAILED={failed}")
    if failed == 0:
        print("VERIFY_STATUS=PASS")
        sys.exit(0)
    else:
        print("VERIFY_STATUS=FAIL")
        sys.exit(1)


if __name__ == "__main__":
    main()
