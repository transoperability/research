"""Read-only exact integer verifier for modulus 3^112 (hexatriacontic level 3).

Pure Python stdlib (math, sys only). Zero floating-point operations, zero asserts,
zero dynamic evaluation, and zero filesystem writes.
Supports --mutate {1,2,3}; invalid or out-of-range arguments exit with code 2.
"""

import math
import sys

MOD_Y = 3 ** 112
MOD_D = 3 ** 109
MOD_PREV = 3 ** 111
MOD_B23 = 3 ** 116
N_SERIES = 120
INV2 = pow(2, -1, MOD_Y)
INV2_D = pow(2, -1, MOD_D)

EXPECTED_MOD_Y = 273892744995340833777347939263771534786080723599733441
EXPECTED_MOD_D = 10144175740568179028790664417176723510595582355545683
EXPECTED_MOD_PREV = 91297581665113611259115979754590511595360241199911147

EXPECTED_Q27_36 = [
    (72, 1), (73, 18), (75, 6), (76, 18), (77, 18), (78, 18), (79, 9), (80, 18),
    (81, 2), (82, 9), (83, 9), (84, 18), (85, 18), (86, 9), (87, 6), (89, 18),
    (90, 11), (96, 9), (99, 8), (100, 9), (102, 3), (103, 9), (104, 9), (105, 9),
    (106, 18), (107, 9), (108, 25), (109, 18), (110, 18), (111, 18), (112, 9),
    (113, 18), (114, 3), (116, 9), (117, 19),
]
EXPECTED_NEW_V2 = [
    (73, 18), (76, 18), (77, 18), (78, 18), (79, 9), (80, 18), (82, 9), (83, 9),
    (84, 18), (85, 18), (86, 9), (89, 18), (96, 9), (100, 9), (103, 9), (104, 9),
    (105, 9), (106, 18), (107, 9), (109, 18), (110, 18), (111, 18), (112, 9),
    (113, 18), (116, 9),
]
EXPECTED_GAPS_27 = [74, 88, 91, 92, 93, 94, 95, 97, 98, 101, 115, 118, 119]

EXPECTED_Q81_36 = [
    (72, 1), (73, 72), (75, 6), (76, 72), (77, 18), (78, 18), (79, 9), (80, 72),
    (81, 56), (82, 36), (83, 63), (84, 45), (85, 18), (86, 9), (87, 33), (88, 54),
    (89, 18), (90, 65), (91, 27), (92, 54), (94, 27), (95, 54), (96, 36), (98, 27),
    (99, 8), (100, 36), (102, 57), (103, 36), (104, 9), (105, 36), (106, 45),
    (107, 36), (108, 52), (109, 45), (110, 72), (111, 45), (112, 36), (113, 72),
    (114, 30), (116, 36), (117, 19), (118, 54),
]
EXPECTED_GAPS_81 = [74, 93, 97, 101, 115, 119]

EXPECTED_Q3_37 = [
    (74, 1), (75, 2), (76, 2), (83, 2), (84, 1), (85, 1), (92, 2), (93, 1),
    (94, 1), (101, 2), (102, 1), (103, 1), (110, 1), (111, 2), (112, 2), (119, 1),
]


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


def main():
    mutate = 0
    args = sys.argv[1:]
    if len(args) == 2 and args[0] == "--mutate" and args[1] in ("1", "2", "3"):
        mutate = int(args[1])
    elif len(args) == 2 and args[0] == "--mutate":
        sys.stderr.write("USAGE: script.py [--mutate {1,2,3}]\n")
        sys.exit(2)
    elif len(args) != 0:
        sys.stderr.write("USAGE: script.py [--mutate {1,2,3}]\n")
        sys.exit(2)

    passed = 0
    failed = 0

    def check(label, cond):
        nonlocal passed, failed
        if cond:
            passed += 1
        else:
            failed += 1
            print(f"FAIL: {label}")

    # 1. Moduli (5 checks)
    check("mod_y_exact", MOD_Y == EXPECTED_MOD_Y)
    check("mod_d_exact", MOD_D == EXPECTED_MOD_D)
    check("mod_prev_exact", MOD_PREV == EXPECTED_MOD_PREV)
    check("mod_ratio_27", MOD_Y == 27 * MOD_D)
    check("mod_ratio_3", MOD_Y == 3 * MOD_PREV)

    # 2. Hensel series, S_0, div27 guard, & boundary terms (20 checks)
    S = hensel_S_mod(N_SERIES, MOD_Y)
    check("S_0_exact_6", S[0] == 6)
    T = [0] * (N_SERIES + 1)
    q = [0] * (N_SERIES + 1)
    t_rem27_nonzero = 0
    for k in range(2, N_SERIES + 1):
        T[k] = (pow(3, k - 1, MOD_Y) * S[k] * INV2) % MOD_Y
        if T[k] % 27 != 0:
            t_rem27_nonzero += 1
        q[k] = ((T[k] // 27) * INV2_D) % MOD_D
    check("T_div27_exact", t_rem27_nonzero == 0)

    if mutate == 1:
        T[112] = (T[112] + 1) % MOD_Y

    check("T_112_exact", T[112] == 2 * (3 ** 111))
    check("q_112_exact", q[112] == 1 * (3 ** 108))
    check("T_113_zero", T[113] == 0)
    check("q_113_zero", q[113] == 0)
    check("T_114_zero", T[114] == 0)
    check("q_114_zero", q[114] == 0)

    expected_tq = {
        106: (105, 5, 102, 7),
        107: (106, 8, 103, 4),
        108: (107, 4, 104, 2),
        109: (108, 8, 105, 4),
        110: (109, 4, 106, 2),
        111: (110, 5, 107, 7),
    }
    for k, (vt_e, ut_e, vq_e, uq_e) in expected_tq.items():
        vt = v3(T[k])
        vq = v3(q[k])
        check(f"T_{k}_v3_u9", vt == vt_e and (T[k] // (3 ** vt)) % 9 == ut_e)
        check(f"q_{k}_v3_u9", vq == vq_e and (q[k] // (3 ** vq)) % 9 == uq_e)

    # 3. Signed Catalan coefficients c_m = (-1)^(m-1) C_{m-1} 3^(3m-3) / 2^(m-1) mod 3^109 (11 checks)
    c = {}
    for m in range(1, 39):
        c[m] = (
            ((-1) ** (m - 1))
            * catalan(m - 1)
            * pow(3, 3 * m - 3, MOD_D)
            * pow(2, -(m - 1), MOD_D)
        ) % MOD_D

    expected_c = {
        28: (81, 47), 29: (84, 17), 30: (87, 73), 31: (90, 10),
        32: (93, 67), 33: (97, 31), 34: (100, 67), 35: (103, 43),
        36: (105, 16), 37: (108, 1),
    }
    for m, (vm_e, um_e) in expected_c.items():
        vm = v3(c[m])
        um = (c[m] // (3 ** vm)) % 81 if c[m] else 0
        check(f"c_{m}_v3_u81", vm == vm_e and um == um_e)
    check("c_38_zero", c[38] == 0)

    # 4. Layer supports m=28..37 (25 checks)
    q_dict = {k: q[k] for k in range(2, N_SERIES) if q[k] != 0}
    layer_terms = {}
    for m in range(1, 38):
        if c[m] == 0:
            continue
        qp = poly_pow_dict(q_dict, m, MOD_D)
        sc = {k: (c[m] * v) % MOD_D for k, v in qp.items() if (c[m] * v) % MOD_D != 0}
        layer_terms[m] = (qp, sc)

    closed_total = 0
    for m in range(28, 36):
        qp, _ = layer_terms[m]
        vm = v3(c[m])
        mod_l = 3 ** (109 - vm)
        supp = {k: v % mod_l for k, v in qp.items() if v % mod_l != 0}
        full = N_SERIES - 2 * m
        check(f"layer_{m}_full", len(supp) == full)
        closed_total += len(supp)
    check("octuple_closure_456", closed_total == 456)

    # Mod-27 breakout list & shift-27 classification (carried over from Q_27^36)
    qp36, _ = layer_terms[36]
    entries36_27 = sorted((k, v % 27) for k, v in qp36.items() if v % 27 != 0)
    if mutate == 2:
        entries36_27 = [(k, (v + 9) % 27) if k == 73 else (k, v) for k, v in entries36_27]

    check("q27_36_exact_list", entries36_27 == EXPECTED_Q27_36)
    check("q27_36_count_35", len(entries36_27) == 35)
    map36 = dict(entries36_27)
    map36_mod9 = {k: v % 9 for k, v in map36.items() if v % 9 != 0}
    new_v2 = sorted((k, v) for k, v in entries36_27 if k not in map36_mod9)
    check("q27_36_new_v2_exact", new_v2 == EXPECTED_NEW_V2)
    gaps27 = [k for k in range(72, N_SERIES) if k not in map36]
    check("q27_36_gaps_exact", gaps27 == EXPECTED_GAPS_27)

    split27 = [0, 0, 0]
    vcounts27 = {}
    for k, v in entries36_27:
        split27[k % 3] += 1
        vv = v3(v)
        vcounts27[vv] = vcounts27.get(vv, 0) + 1
    check("q27_36_split", tuple(split27) == (15, 10, 10))
    check("q27_36_vcounts", vcounts27 == {0: 6, 1: 4, 2: 25})

    pairs27 = [(k, k + 27) for k, _ in entries36_27 if k + 27 < N_SERIES]
    exact_neg27 = [p for p in pairs27 if (map36[p[0]] + map36[p[1]]) % 27 == 0]
    carry9 = [p for p in pairs27 if (map36[p[0]] + map36[p[1]]) % 27 == 9]
    break9 = [p for p in pairs27 if (map36[p[0]] + map36[p[1]]) % 9 != 0]
    mod3_double = [p for p in pairs27 if (map36[p[1]] - 2 * map36[p[0]]) % 3 == 0]
    check("shift27_pair_count_17", len(pairs27) == 17)
    check("shift27_exact_neg27_12", len(exact_neg27) == 12)
    check("shift27_carry9_4", carry9 == [(72, 99), (75, 102), (84, 111), (87, 114)])
    check("shift27_break9_single", break9 == [(90, 117)])
    check("shift27_mod3_double_all17", len(mod3_double) == 17)

    # Full exposed mod-81 layer Q_81^36 and debut mod-3 layer Q_3^37
    entries36_81 = sorted((k, v % 81) for k, v in qp36.items() if v % 81 != 0)
    check("q81_36_exact_list", entries36_81 == EXPECTED_Q81_36)
    check("q81_36_count_42", len(entries36_81) == 42)
    map81 = dict(entries36_81)
    gaps81 = [k for k in range(72, N_SERIES) if k not in map81]
    check("q81_36_gaps_exact", gaps81 == EXPECTED_GAPS_81)
    split81 = (
        sum(k % 3 == 0 for k, _ in entries36_81),
        sum(k % 3 == 1 for k, _ in entries36_81),
        sum(k % 3 == 2 for k, _ in entries36_81),
    )
    vcounts81 = {}
    for _, v in entries36_81:
        vv = v3(v)
        vcounts81[vv] = vcounts81.get(vv, 0) + 1
    check("q81_36_split", split81 == (15, 14, 13))
    check("q81_36_vcounts", vcounts81 == {0: 6, 1: 4, 2: 25, 3: 7})

    qp37, _ = layer_terms[37]
    entries37_3 = sorted((k, v % 3) for k, v in qp37.items() if v % 3 != 0)
    check("q3_37_exact_list", entries37_3 == EXPECTED_Q3_37)
    check("q3_37_count_16", len(entries37_3) == 16)

    # 5. Truncations m_max = 28..37 mod 3^109 (10 checks)
    target = {}
    for m in range(1, 38):
        _, sc = layer_terms[m]
        for k, v in sc.items():
            target[k] = (target.get(k, 0) + v) % MOD_D

    cum = {}
    expected_mm = {
        28: 62, 29: 60, 30: 58, 31: 56, 32: 54, 33: 52, 34: 50, 35: 46, 36: 16, 37: 0
    }
    for m in range(1, 38):
        _, sc = layer_terms[m]
        for k, v in sc.items():
            cum[k] = (cum.get(k, 0) + v) % MOD_D
        if m >= 28:
            mm = {k: (target.get(k, 0) - cum.get(k, 0)) % MOD_D for k in range(N_SERIES)}
            nz = sum(1 for v in mm.values() if v != 0)
            check(f"trunc_{m}_nz", nz == expected_mm[m])

    # 6. Extra truncation detail checks for m_max=35,36 (4 checks)
    def trunc_diff(m_max):
        acc = {}
        for m in range(1, m_max + 1):
            _, sc = layer_terms[m]
            for k, v in sc.items():
                acc[k] = (acc.get(k, 0) + v) % MOD_D
        return {
            k: (target.get(k, 0) - acc.get(k, 0)) % MOD_D
            for k in range(N_SERIES)
            if (target.get(k, 0) - acc.get(k, 0)) % MOD_D != 0
        }

    mm35 = trunc_diff(35)
    vc35 = {}
    for v in mm35.values():
        vv = v3(v)
        vc35[vv] = vc35.get(vv, 0) + 1
    check("trunc_35_range", (min(mm35), max(mm35)) == (72, 119))
    check("trunc_35_vcounts", vc35 == {105: 6, 106: 4, 107: 25, 108: 11})

    mm36 = trunc_diff(36)
    vc36 = {}
    for v in mm36.values():
        vv = v3(v)
        vc36[vv] = vc36.get(vv, 0) + 1
    check("trunc_36_range", (min(mm36), max(mm36)) == (74, 119))
    check("trunc_36_vcounts", vc36 == {108: 16})

    # 7. Carried-over B_23 = 3^23 block-lifting engine (7 checks)
    B23, P0_23, F23 = lift_block_polys(12, 23, MOD_B23, 10)
    s1_23 = (B23 * F23[1]) % MOD_B23
    d23 = (s1_23 - B23 * B23 * F23[2]) % MOD_B23
    vd23 = v3(d23)
    if mutate == 3:
        vd23 = 113
    lead23 = (d23 // (3 ** v3(d23))) % 3
    check("B23_exact", B23 == 94143178827)
    check("P0_23_mod_3p112", P0_23 % MOD_Y == 254654210399445436948261852257572285069532360657099242)
    check("s1_23_mod_3p112", s1_23 % MOD_Y == 157320715710683939783230780464119376880783944653626638)
    check("d23_mod_3p112_zero", d23 % MOD_Y == 0)
    check("d23_mod_3p114_zero", d23 % (3 ** 114) == 0)
    check("d23_v3_114", vd23 == 114)
    check("d23_lead_2", lead23 == 2)

    status = "PASS" if failed == 0 else "FAIL"
    print(f"MOD=3^112 ({MOD_Y})")
    print(f"PASSED={passed} FAILED={failed}")
    print(f"VERIFY_STATUS={status}")
    sys.exit(0 if failed == 0 else 1)


if __name__ == "__main__":
    main()
