#!/usr/bin/env python3
"""
Standalone read-only exact verifier for:
  The Hexatriacontic Layer Modulo 3^110: Promotion to the B_23 Engine
  (v_3 = 114), Modulo-9 Resolution of Q_9(sigma)^36 (10/48), and
  Twin-Gap Closure of Q_81(sigma)^35 (50/50)

Pure Python 3.9+ / 3.12+ standard library only (math, sys).
Zero floating-point operations, zero assertions, zero eval/exec, zero file writes.
Supports --mutate {1,2,3} for adversarial negative controls (exits 1).
Rejects unknown or out-of-range CLI arguments with exit code 2.
"""
import math
import sys

MOD_Y = 3 ** 110
MOD_D = 3 ** 107
MOD_PREV = 3 ** 109
MOD_B23 = 3 ** 116
N_SERIES = 120
INV2 = pow(2, -1, MOD_Y)
INV2_D = pow(2, -1, MOD_D)


def check(cond, label, counts):
    if cond:
        counts[0] += 1
    else:
        counts[1] += 1
        print("FAIL:", label)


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
    if len(sys.argv) == 3 and sys.argv[1] == "--mutate" and sys.argv[2] in ("1", "2", "3"):
        mutate = int(sys.argv[2])
    elif len(sys.argv) != 1:
        print(
            "usage: verify_mod30432527221704537086371993251530170531786747066637049_hexatriacontic.py [--mutate {1,2,3}]",
            file=sys.stderr,
        )
        sys.exit(2)

    counts = [0, 0]

    # 1. Exact moduli
    check(MOD_Y == 30432527221704537086371993251530170531786747066637049, "MOD_Y_exact", counts)
    check(MOD_D == 1127130637840908780976740490797413723399509150616187, "MOD_D_exact", counts)
    check(MOD_Y == 3 * MOD_PREV and MOD_Y == 27 * MOD_D, "MOD_relations", counts)

    # 2. Hensel boundary terms 100..111 and canonical representative division
    S = hensel_S_mod(N_SERIES, MOD_Y)
    check(S[0] == 6, "S_0_exact_6", counts)
    T = [0] * (N_SERIES + 1)
    q = [0] * (N_SERIES + 1)
    for k in range(2, N_SERIES + 1):
        T[k] = (pow(3, k - 1, MOD_Y) * S[k] * INV2) % MOD_Y
        q[k] = ((T[k] // 27) * INV2_D) % MOD_D
    check(all(T[k] % 27 == 0 for k in range(2, N_SERIES)), "T_div27_exact", counts)

    exp_T = {
        100: 20733465866541905177153152430094355260381551574259563,
        101: 25838452001899388081512978740799422506920160615520135,
        102: 13652350524190980159155855327491307513878828257806490,
        103: 27208840829525806210738928884846209471035064516520794,
        104: 3381391913522726342930221472392241170198527451848561,
        105: 8683080469292926905302297114291187202485107530672848,
        106: 14151751341780299138930186162234194527127170446625459,
        107: 30056817009090900826046413087931032623986910683098320,
        108: 4508522551363635123906961963189654893598036602464748,
        109: 27051135308181810743441771779137929361588219614788488,
        110: 10144175740568179028790664417176723510595582355545683,
        111: 0,
    }
    exp_q = {
        100: 947518390523082264139354549659713440595709234090678,
        101: 1042055170807480095701573555413510982198276068188096,
        102: 252821306003536669613997320879468657664422745514935,
        103: 503867422768996411309980164534189064278427120676311,
        104: 626183687689393767209300272665229846333060639231215,
        105: 160797786468387535283375872486873837083057546864312,
        106: 825634788212682152320410729884525278868776250245602,
        107: 556607722390572237519378020146870974518276123761080,
        108: 83491158358585835627906703022030646177741418564162,
        109: 500946950151515013767440218132183877066448511384972,
        110: 751420425227272520651160327198275815599672767077458,
        111: 0,
    }
    if mutate == 1:
        T[110] = (T[110] + 1) % MOD_Y
    for k in range(100, 112):
        check(T[k] == exp_T[k], f"T_{k}", counts)
        check(q[k] == exp_q[k], f"q_{k}", counts)

    # 3. Signed Catalan coefficients c_m = (-1)^(m-1) C_{m-1} 3^(3m-3) / 2^(m-1) mod 3^107
    exp_c = {
        28: 872525946775005429648695080932065558035586650252479,
        29: 911145076775963346807048293836170478095795105098484,
        30: 146892095574885597430826943376865367105291774081150,
        31: 668787609717826703014065487769966828695460384773752,
        32: 237604825943551894279587018359991780115429702623702,
        33: 48521839174102696425729044143118862044768789663946,
        34: 744205139937024362016649871381557117781843261769444,
        35: 598353301569865155333331371657886297607146833043161,
        36: 876657162765151274093020381731321784866284894923701,
        37: 0,
    }
    c = {}
    for m in range(1, 38):
        c[m] = (
            ((-1) ** (m - 1))
            * catalan(m - 1)
            * pow(3, 3 * m - 3, MOD_D)
            * pow(2, -(m - 1), MOD_D)
        ) % MOD_D
    for m in range(28, 38):
        check(c[m] == exp_c[m], f"c_{m}", counts)
    check(v3(c[36]) == 105 and (c[36] // (3 ** 105)) % 9 == 7, "c_36_val_105_u7", counts)
    check(v3(c[35]) == 103 and (c[35] // (3 ** 103)) % 81 == 43, "c_35_val_103_u43", counts)

    # 4. Active Hexatriacontic layer: Q_3^36 mod 3 (6/48) and Q_9^36 mod 9 (10/48)
    q_dict = {k: q[k] for k in range(2, N_SERIES) if q[k] != 0}
    qp36_3 = poly_pow_dict(q_dict, 36, 3)
    s36 = {k: v % 3 for k, v in qp36_3.items() if v % 3 != 0}
    exp_s36 = [(72, 1), (81, 2), (90, 2), (99, 2), (108, 1), (117, 1)]
    if mutate == 2:
        s36[72] = 2
    check(sorted(s36.items()) == exp_s36, "Q3_36_exact_entries", counts)
    check(len(s36) == 6, "Q3_36_count_6", counts)
    check(all(k % 9 == 0 for k in s36), "Q3_36_all_mod9_zero", counts)
    check(
        all((k + 27 in s36 and s36[k + 27] == (2 * s36[k]) % 3) for k in s36 if k + 27 < 120),
        "Q3_36_shift27_doubling",
        counts,
    )

    qp36_9 = poly_pow_dict(q_dict, 36, 9)
    s9_36 = {k: v % 9 for k, v in qp36_9.items() if v % 9 != 0}
    exp_s9_36 = [
        (72, 1), (75, 6), (81, 2), (87, 6), (90, 2),
        (99, 8), (102, 3), (108, 7), (114, 3), (117, 1),
    ]
    check(sorted(s9_36.items()) == exp_s9_36, "Q9_36_exact_entries", counts)
    check(len(s9_36) == 10, "Q9_36_count_10", counts)
    check(all(k % 3 == 0 for k in s9_36), "Q9_36_all_mod3_zero", counts)
    check(
        sum(1 for val in s9_36.values() if v3(val) == 0) == 6
        and sum(1 for val in s9_36.values() if v3(val) == 1) == 4,
        "Q9_36_v3_hist_6_4",
        counts,
    )

    # 5. Q_81^35 mod 81 twin-gap closure and frozen septuple m = 28..34 (shifted +1 modulus power)
    qp35 = poly_pow_dict(q_dict, 35, MOD_D)
    s27_35 = {k: v % 27 for k, v in qp35.items() if v % 27 != 0}
    s81_35 = {k: v % 81 for k, v in qp35.items() if v % 81 != 0}
    new81 = sorted((k, s81_35[k]) for k in s81_35 if k not in s27_35)
    check(len(s27_35) == 48 and len(s81_35) == 50, "Q81_35_lift_48_to_50", counts)
    check(new81 == [(77, 27), (96, 54)], "Q81_35_twin_gap_closed", counts)
    sp35 = tuple(sum(1 for k in s81_35 if k % 3 == r) for r in range(3))
    check(sp35 == (16, 17, 17), "Q81_35_split_16_17_17", counts)

    frozen_specs = [
        (28, 3 ** 26, 64, (21, 21, 22)),
        (29, 3 ** 23, 62, (20, 21, 21)),
        (30, 3 ** 20, 60, (20, 20, 20)),
        (31, 3 ** 17, 58, (19, 19, 20)),
        (32, 3 ** 14, 56, (18, 19, 19)),
        (33, 3 ** 10, 54, (18, 18, 18)),
        (34, 3 ** 7, 52, (17, 17, 18)),
    ]
    total_frozen = 0
    layer_scaled = {}
    for m in range(1, 37):
        if c[m] == 0:
            continue
        qp = poly_pow_dict(q_dict, m, MOD_D)
        layer_scaled[m] = {k: (c[m] * v) % MOD_D for k, v in qp.items() if (c[m] * v) % MOD_D != 0}
        if 28 <= m <= 34:
            spec = [x for x in frozen_specs if x[0] == m][0]
            _, mod_l, exp_len, exp_sp = spec
            sl = {k: v % mod_l for k, v in qp.items() if v % mod_l != 0}
            sp = tuple(sum(1 for k in sl if k % 3 == r) for r in range(3))
            check(len(sl) == exp_len, f"frozen_m{m}_len_{exp_len}", counts)
            check(sp == exp_sp, f"frozen_m{m}_split", counts)
            total_frozen += len(sl)
    check(total_frozen == 406, "frozen_septuple_406", counts)
    check(total_frozen + len(s81_35) == 456, "octuple_closure_456", counts)

    # 6. Truncation counts mod 3^107 (corrected signed formula)
    target = {}
    for m in range(1, 37):
        if m not in layer_scaled:
            continue
        for k, v in layer_scaled[m].items():
            target[k] = (target.get(k, 0) + v) % MOD_D

    cum = {}
    trunc_exp = {
        34: (50, (16, 17, 17), {103: 26, 104: 14, 105: 8, 106: 2}),
        35: (10, (10, 0, 0), {105: 6, 106: 4}),
        36: (0, (0, 0, 0), {}),
    }
    for m in range(1, 37):
        if m in layer_scaled:
            for k, v in layer_scaled[m].items():
                cum[k] = (cum.get(k, 0) + v) % MOD_D
        if m in trunc_exp:
            mm = {
                k: (target.get(k, 0) - cum.get(k, 0)) % MOD_D
                for k in range(N_SERIES)
                if (target.get(k, 0) - cum.get(k, 0)) % MOD_D != 0
            }
            sp = tuple(sum(1 for k in mm if k % 3 == r) for r in range(3))
            vc = {}
            for val in mm.values():
                vv = v3(val)
                vc[vv] = vc.get(vv, 0) + 1
            el, esp, evc = trunc_exp[m]
            check(len(mm) == el, f"trunc_m{m}_len_{el}", counts)
            check(sp == esp, f"trunc_m{m}_split", counts)
            check(vc == evc, f"trunc_m{m}_vcounts", counts)

    # 7. Promoted B_23 = 3^23 block-lifting engine
    B23, P0_23, F23 = lift_block_polys(12, 23, MOD_B23, 10)
    s1_23 = (B23 * F23[1]) % MOD_B23
    d23 = (s1_23 - B23 * B23 * F23[2]) % MOD_B23
    vd23 = v3(d23)
    lead23 = (d23 // (3 ** vd23)) % 3
    if mutate == 3:
        vd23 = 113
    check(B23 == 94143178827, "B23_exact", counts)
    check(P0_23 % MOD_Y == 11193992625809140257285906245330920815238384124002850, "P0_23_mod_3p110", counts)
    check(s1_23 % MOD_Y == 5158079602161254351370814206468524221850209320441393, "s1_23_mod_3p110", counts)
    check(d23 % (3 ** 114) == 0, "d23_mod_3p114_zero", counts)
    check(vd23 == 114 and lead23 == 2, "B23_defect_v3_114_lead2", counts)

    print(f"PASSED={counts[0]} FAILED={counts[1]}")
    if counts[1] == 0:
        print("VERIFY_STATUS=PASS")
        sys.exit(0)
    else:
        print("VERIFY_STATUS=FAIL")
        sys.exit(1)


if __name__ == "__main__":
    main()
