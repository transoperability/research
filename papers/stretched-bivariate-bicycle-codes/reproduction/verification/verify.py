#!/usr/bin/env python3
"""Exact polynomial identities, CSS ranks, cycle tests, and finite valuations for bivariate bicycle codes."""


def popcount(x: int) -> int:
    c = 0
    while x > 0:
        c += x & 1
        x >>= 1
    return c


def f2_rank_pivots(rows: list) -> tuple:
    piv = {}
    for row in rows:
        r = row
        while r:
            b = r.bit_length() - 1
            if b in piv:
                r ^= piv[b]
            else:
                piv[b] = r
                break
    return len(piv), piv


def in_span(vec: int, piv: dict) -> bool:
    r = vec
    while r:
        b = r.bit_length() - 1
        if b in piv:
            r ^= piv[b]
        else:
            return False
    return True


def build_bb_hx_hz(ell: int, m: int, terms_a: list, terms_b: list) -> tuple:
    n0 = ell * m
    hx = []
    hz = []
    for i in range(ell):
        for j in range(m):
            ra = 0
            for a, b in terms_a:
                ra ^= 1 << (((i - a) % ell) * m + ((j - b) % m))
            rb = 0
            for a, b in terms_b:
                rb ^= 1 << (((i - a) % ell) * m + ((j - b) % m))
            hx.append(ra | (rb << n0))

            rbt = 0
            for a, b in terms_b:
                rbt ^= 1 << (((i + a) % ell) * m + ((j + b) % m))
            rat = 0
            for a, b in terms_a:
                rat ^= 1 << (((i + a) % ell) * m + ((j + b) % m))
            hz.append(rbt | (rat << n0))
    return hx, hz


def poly2_mul(p: list, q: list) -> list:
    acc = {}
    for a, b in p:
        for c, d in q:
            k = (a + c, b + d)
            acc[k] = acc.get(k, 0) ^ 1
    return sorted(k for k, v in acc.items() if v)


def poly2_add(p: list, q: list) -> list:
    acc = {}
    for k in p:
        acc[k] = acc.get(k, 0) ^ 1
    for k in q:
        acc[k] = acc.get(k, 0) ^ 1
    return sorted(k for k, v in acc.items() if v)


def poly_to_mask(ell: int, m: int, p: list) -> int:
    mask = 0
    for a, b in p:
        mask ^= 1 << ((a % ell) * m + (b % m))
    return mask


# Exact F_4 arithmetic (0=0, 1=1, 2=w, 3=w^2)
F4_MUL = (
    (0, 0, 0, 0),
    (0, 1, 2, 3),
    (0, 2, 3, 1),
    (0, 3, 1, 2),
)


def f4_poly_add(p: list, q: list, cap: int) -> list:
    return [p[i] ^ q[i] for i in range(cap)]


def f4_poly_mul(p: list, q: list, cap: int) -> list:
    res = [0] * cap
    for i in range(cap):
        pi = p[i]
        if not pi:
            continue
        for j in range(cap - i):
            qj = q[j]
            if qj:
                res[i + j] ^= F4_MUL[pi][qj]
    return res


def f4_poly_pow(p: list, e: int, cap: int) -> list:
    res = [0] * cap
    res[0] = 1
    base = list(p[:cap])
    while e > 0:
        if e & 1:
            res = f4_poly_mul(res, base, cap)
        base = f4_poly_mul(base, base, cap)
        e >>= 1
    return res


def t_valuation(p: list) -> int:
    for idx, val in enumerate(p):
        if val != 0:
            return idx
    return len(p)


def count_4_cycles_alg(ell: int, m: int, ta: list, tb: list) -> int:
    counts = {}
    for terms in (ta, tb):
        for a1, b1 in terms:
            for a2, b2 in terms:
                if (a1, b1) == (a2, b2):
                    continue
                d = ((a1 - a2) % ell, (b1 - b2) % m)
                if d != (0, 0):
                    counts[d] = counts.get(d, 0) + 1
    factor = sum(c * (c - 1) // 2 for c in counts.values())
    return (ell * m * factor) // 2


def has_4_cycle_direct(hx: list) -> bool:
    for i in range(len(hx)):
        ri = hx[i]
        for j in range(i + 1, len(hx)):
            if popcount(ri & hx[j]) >= 2:
                return True
    return False


def verify_8_cycle(ell: int, m: int, ta: list, tb: list, hx: list) -> bool:
    n0 = ell * m
    a0, a1 = ta[0], ta[1]
    b0, b1 = tb[0], tb[1]
    h1 = ((a0[0] - a1[0]) % ell, (a0[1] - a1[1]) % m)
    h2 = ((b0[0] - b1[0]) % ell, (b0[1] - b1[1]) % m)
    checks = [(0, 0), h1, ((h1[0] + h2[0]) % ell, (h1[1] + h2[1]) % m), h2]
    if len(set(checks)) != 4:
        return False
    q0 = ((-a1[0]) % ell) * m + ((-a1[1]) % m)
    q1 = n0 + ((h1[0] - b1[0]) % ell) * m + ((h1[1] - b1[1]) % m)
    q2 = ((checks[2][0] - a0[0]) % ell) * m + ((checks[2][1] - a0[1]) % m)
    q3 = n0 + ((checks[3][0] - b0[0]) % ell) * m + ((checks[3][1] - b0[1]) % m)
    if len({q0, q1, q2, q3}) != 4:
        return False
    ci = [g[0] * m + g[1] for g in checks]
    qs = [q0, q1, q2, q3]
    for step in range(4):
        c_a = ci[step]
        c_b = ci[(step + 1) % 4]
        qb = qs[step]
        if ((hx[c_a] >> qb) & 1) != 1 or ((hx[c_b] >> qb) & 1) != 1:
            return False
    return True


def main() -> int:
    errors = []
    gross_a = [(3, 0), (0, 1), (0, 2)]
    gross_b = [(0, 3), (1, 0), (2, 0)]

    # 1. Bezout x^6 + 1 in (A, B, y^6 + 1)
    p_bez = [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (3, 0)]
    q_bez = [(0, 1), (0, 3), (0, 4), (1, 1), (2, 0), (2, 1)]
    r_bez = [(0, 0), (0, 1)]
    y6_1 = [(0, 0), (0, 6)]
    x6_1 = [(0, 0), (6, 0)]
    lhs_bez = poly2_add(poly2_add(poly2_mul(p_bez, gross_a), poly2_mul(q_bez, gross_b)), poly2_mul(r_bez, y6_1))
    if lhs_bez != x6_1:
        errors.append(f"Bezout x^6+1 mismatch: {lhs_bez}")

    # 2. Constant k = 12 across BB(6t, 6) for t = 1..8 (n = 72..576)
    dim_6t_vals = []
    for t in range(1, 9):
        ell = 6 * t
        hx, hz = build_bb_hx_hz(ell, 6, gross_a, gross_b)
        for rx in hx:
            for rz in hz:
                if popcount(rx & rz) & 1:
                    errors.append(f"CSS orthogonality failed at t={t}")
                    break
        rk_x, _ = f2_rank_pivots(hx)
        rk_z, _ = f2_rank_pivots(hz)
        k_val = 2 * ell * 6 - rk_x - rk_z
        dim_6t_vals.append((ell, k_val))
        if k_val != 12:
            errors.append(f"BB({ell},6) k={k_val} != 12")

    # 3. IBM Table 4 full audit (7/7 codes)
    ibm_table4 = [
        ("72_12_6",   6,  6, gross_a, gross_b, 12),
        ("90_8_10",  15,  3, [(9, 0), (0, 1), (0, 2)], [(0, 0), (2, 0), (7, 0)], 8),
        ("108_8_10",  9,  6, gross_a, gross_b, 8),
        ("144_12_12",12,  6, gross_a, gross_b, 12),
        ("288_12_18",12, 12, [(3, 0), (0, 2), (0, 7)], gross_b, 12),
        ("360_12_24",30,  6, [(9, 0), (0, 1), (0, 2)], [(0, 3), (25, 0), (26, 0)], 12),
        ("756_16_34",21, 18, [(3, 0), (0, 10), (0, 17)], [(0, 5), (3, 0), (19, 0)], 16),
    ]
    ibm_summary = []
    cached_hx = {}
    for name, ell, m, ta, tb, exp_k in ibm_table4:
        hx, hz = build_bb_hx_hz(ell, m, ta, tb)
        cached_hx[name] = (hx, hz)
        rk_x, _ = f2_rank_pivots(hx)
        rk_z, _ = f2_rank_pivots(hz)
        k_val = 2 * ell * m - rk_x - rk_z
        n4_alg = count_4_cycles_alg(ell, m, ta, tb)
        has4 = has_4_cycle_direct(hx)
        has8 = verify_8_cycle(ell, m, ta, tb, hx)
        if k_val != exp_k or rk_x != rk_z or n4_alg != 0 or has4 or (not has8):
            errors.append(f"Table4 audit failed on {name}: k={k_val}, n4={n4_alg}, has4={has4}, has8={has8}")
        ibm_summary.append(f"{name}:k={k_val}")

    # 4. All-r 2^r-cover logical tower (r = 0..3 full H_X/H_Z + r = 0..5 local ring F_4[t]/(t^{2^{r+1}}))
    u_base = [(0, 0), (0, 2), (3, 1), (3, 2), (3, 3), (3, 4)]
    tower_res = []
    for r in range(4):
        ell = 6 << r
        geo = [(6 * s, 0) for s in range(1 << r)]
        ur = poly2_mul(geo, u_base)
        wt = len(ur)
        if wt != 6 << r:
            errors.append(f"r={r} weight={wt} != {6 << r}")
        u_mask = poly_to_mask(ell, 6, ur)
        hx, hz = build_bb_hx_hz(ell, 6, gross_a, gross_b)
        _, piv_hz = f2_rank_pivots(hz)
        syn_bad = any((popcount(row & u_mask) & 1) != 0 for row in hx)
        is_stab = in_span(u_mask, piv_hz)
        if syn_bad or is_stab:
            errors.append(f"r={r} logical failure syn_bad={syn_bad} is_stab={is_stab}")
        tower_res.append((r, wt))

    val_res = []
    for r in range(6):
        cap = 1 << (r + 1)
        # x = t + w in F_4[t]/(t^cap)
        xp = [0] * cap
        xp[0] = 2
        if cap > 1:
            xp[1] = 1
        x2 = f4_poly_mul(xp, xp, cap)
        x3 = f4_poly_mul(x2, xp, cap)
        one = [0] * cap
        one[0] = 1
        w_p = [0] * cap
        w_p[0] = 2
        a_loc = f4_poly_add(x3, one, cap)
        u0_loc = f4_poly_mul(w_p, a_loc, cap)
        lift = [0] * cap
        for s in range(1 << r):
            lift = f4_poly_add(lift, f4_poly_pow(xp, 6 * s, cap), cap)
        ur_loc = f4_poly_mul(u0_loc, lift, cap)
        vt_u = t_valuation(ur_loc)
        if vt_u != cap - 1:
            errors.append(f"local ring r={r} vt={vt_u} != {cap - 1}")
        val_res.append(vt_u)

    # 5. POSCTRL (4/4) & NEGCTRL (4/4)
    pos_pass = 0
    if lhs_bez == x6_1 and all(k == 12 for _, k in dim_6t_vals):
        pos_pass += 1
    if len(ibm_summary) == 7 and not errors:
        pos_pass += 1
    if tower_res == [(0, 6), (1, 12), (2, 24), (3, 48)]:
        pos_pass += 1
    if val_res == [1, 3, 7, 15, 31, 63]:
        pos_pass += 1

    neg_pass = 0
    # NEGCTRL 1: Break Bezout cofactor P
    if poly2_add(poly2_add(poly2_mul(p_bez[:-1], gross_a), poly2_mul(q_bez, gross_b)), poly2_mul(r_bez, y6_1)) != x6_1:
        neg_pass += 1
    # NEGCTRL 2: ell = 2 breaks k = 12 (drops to k = 0)
    hx2, hz2 = build_bb_hx_hz(2, 6, gross_a, gross_b)
    r2x, _ = f2_rank_pivots(hx2)
    r2z, _ = f2_rank_pivots(hz2)
    if (2 * 2 * 6 - r2x - r2z) == 0:
        neg_pass += 1
    # NEGCTRL 3: Mutated Gross polynomial B_bad = y^3 + y + y^2 shares diffs with A (N4 > 0)
    if count_4_cycles_alg(6, 6, gross_a, [(0, 3), (0, 1), (0, 2)]) > 0:
        neg_pass += 1
    # NEGCTRL 4: Truncating u^(1) cover back to u^(0) (missing s=1 block) fails syndrome in [[144,12,12]]
    u0_on_144 = poly_to_mask(12, 6, u_base)
    if any((popcount(row & u0_on_144) & 1) != 0 for row in cached_hx["144_12_12"][0]):
        neg_pass += 1

    if pos_pass != 4 or neg_pass != 4 or errors:
        print(f"FAIL errors={errors} POSCTRL={pos_pass}/4 NEGCTRL={neg_pass}/4")
        return 1

    print(
        "BICYCLE_CODE_REPLAY_PASS\n"
        f"  Bezout x^6+1 in (A,B,y^6+1): EXACT | BB(6t,6) t=1..8 k: {dim_6t_vals}\n"
        f"  IBM Table 4 (7/7) exact k & N4=0 & 8-cycle: {ibm_summary}\n"
        f"  2^r-cover tower r=0..3 weights: {tower_res}\n"
        f"  F_4[t]/(t^2^(r+1)) t-valuations r=0..5: {val_res}\n"
        f"  POSCTRL={pos_pass}/4 NEGCTRL={neg_pass}/4"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
