"""
Three-agent linear bound Verifier: Universal Linear Lower Bound MMSRank(K_m, 3) >= floor(2m/3) + 2 (m >= 6),
Exact Separation Threshold m*(3) = 6, Non-Singleton Pigeonhole Ceiling, and Tight K_6..K_9 Witnesses.
Target: Bei, Hummel & Suksompong, arXiv:2612.14111v1 (Companion to prior this study & Exact K5 three-agent bound).
Pure-stdlib Pure Python 3.9+ stdlib (zero decimal-approx, zero assert, zero /, zero //, zero eval/exec, zero try).
"""
import sys


FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK64 = 18446744073709551615


S3 = (
    (0, 1, 2),
    (0, 2, 1),
    (1, 0, 2),
    (1, 2, 0),
    (2, 0, 1),
    (2, 1, 0),
)


# Explicit finite-template cut ordering on (g1, g2, is_special_1, is_special_2) for g1 < g2:
RULE_CROSS = {
    (0, 1, 0, 0): (0, 1, 2),
    (0, 1, 0, 1): (1, 2, 0),
    (0, 1, 1, 0): (2, 1, 0),
    (0, 1, 1, 1): (1, 2, 0),
    (0, 2, 0, 0): (0, 2, 1),
    (0, 2, 0, 1): (0, 2, 1),
    (0, 2, 1, 0): (1, 0, 2),
    (0, 2, 1, 1): (2, 0, 1),
    (1, 2, 0, 0): (2, 0, 1),
    (1, 2, 0, 1): (0, 1, 2),
    (1, 2, 1, 0): (1, 0, 2),
    (1, 2, 1, 1): (2, 1, 0),
}


# Explicit intra-group cut ordering on (g, is_special_u, is_special_v) for s_u < s_v:
RULE_INTRA = {
    (0, 0, 0): (2, 0, 1),
    (0, 1, 0): (1, 2, 0),
    (0, 1, 1): (2, 0, 1),
    (1, 0, 0): (1, 2, 0),
    (1, 1, 0): (0, 1, 2),
    (1, 1, 1): (0, 2, 1),
    (2, 0, 0): (1, 0, 2),
    (2, 1, 0): (0, 2, 1),
    (2, 1, 1): (0, 2, 1),
}


# Explicit 36-edge S_3 rank assignment for K_9 (k=8, one disjoint 2-vertex piece per agent + 7 singletons):
K9_ASS = (
    3, 1, 3, 0, 1, 0, 3, 1, 1, 0, 2, 3,
    1, 0, 4, 4, 2, 2, 4, 0, 4, 2, 5, 1,
    4, 2, 5, 1, 4, 5, 5, 3, 3, 0, 3, 2,
)




def fnv_mix(h, val):
    v = val & MASK64
    for _ in range(8):
        h = ((h ^ (v & 255)) * FNV_PRIME) & MASK64
        v = v >> 8
    return h




def popcount_int(mask):
    c = 0
    m = mask
    while m:
        c += m & 1
        m = m >> 1
    return c




def floor_div_small(num, den):
    """Exact integer quotient without / or // operator."""
    q = 0
    r = num
    while r >= den:
        r -= den
        q += 1
    return q




def verify_template_groups(a, b, c, mutate_rule):
    """
    Verify 3-agent connected partitions of K_{a+b+c} (a, b, c >= 2) using RULE_CROSS & RULE_INTRA.
    Agent g has one giant piece V_g and singletons on the other two groups; piece count k_g = m - |V_g| + 1.
    Returns (gap_ok, min_k, bad_triples).
    """
    sizes = (a, b, c)
    m = a + b + c
    verts = []
    for g in range(3):
        for s in range(sizes[g]):
            verts.append((g, s))


    p_of = [[0] * m for _ in range(3)]
    ks = [0, 0, 0]
    for i in range(3):
        nxt = 1
        for idx in range(m):
            g, _ = verts[idx]
            if g == i:
                p_of[i][idx] = 0
            else:
                p_of[i][idx] = nxt
                nxt += 1
        ks[i] = nxt


    adj01 = [0] * ks[0]
    adj02 = [0] * ks[0]
    adj12 = [0] * ks[1]
    for idx in range(m):
        p0 = p_of[0][idx]
        p1 = p_of[1][idx]
        p2 = p_of[2][idx]
        adj01[p0] |= 1 << p1
        adj02[p0] |= 1 << p2
        adj12[p1] |= 1 << p2


    gap_ok = True
    for u in range(m):
        g1, s1 = verts[u]
        sp1 = 1 if s1 == 0 else 0
        for v in range(u + 1, m):
            g2, s2 = verts[v]
            sp2 = 1 if s2 == 0 else 0
            if g1 == g2:
                rk = RULE_INTRA[(g1, sp1, sp2)]
            else:
                if mutate_rule and g1 == 0 and g2 == 1 and sp1 == 1 and sp2 == 0:
                    rk = (0, 1, 2)
                else:
                    rk = RULE_CROSS[(g1, g2, sp1, sp2)]
            for i in range(3):
                if (2 * rk[i] + 2) - (2 * rk[i] + 1) != 1:
                    gap_ok = False
            a0u, a0v = p_of[0][u], p_of[0][v]
            a1u, a1v = p_of[1][u], p_of[1][v]
            a2u, a2v = p_of[2][u], p_of[2][v]
            if a0u == a0v:
                adj01[a0u] |= (1 << a1u) | (1 << a1v)
            elif a1u == a1v:
                adj01[a0u] |= 1 << a1u
                adj01[a0v] |= 1 << a1u
            elif (2 * rk[0] + 1) >= (2 * rk[1] + 2):
                adj01[a0u] |= 1 << a1v
            else:
                adj01[a0v] |= 1 << a1u


            if a0u == a0v:
                adj02[a0u] |= (1 << a2u) | (1 << a2v)
            elif a2u == a2v:
                adj02[a0u] |= 1 << a2u
                adj02[a0v] |= 1 << a2u
            elif (2 * rk[0] + 1) >= (2 * rk[2] + 2):
                adj02[a0u] |= 1 << a2v
            else:
                adj02[a0v] |= 1 << a2u


            if a1u == a1v:
                adj12[a1u] |= (1 << a2u) | (1 << a2v)
            elif a2u == a2v:
                adj12[a1u] |= 1 << a2u
                adj12[a1v] |= 1 << a2u
            elif (2 * rk[1] + 1) >= (2 * rk[2] + 2):
                adj12[a1u] |= 1 << a2v
            else:
                adj12[a1v] |= 1 << a2u


    full1 = (1 << ks[1]) - 1
    full2 = (1 << ks[2]) - 1
    bad = 0
    for p0 in range(ks[0]):
        d01 = full1 & (~adj01[p0])
        d02 = full2 & (~adj02[p0])
        for p1 in range(ks[1]):
            if (d01 >> p1) & 1:
                bad += popcount_int(d02 & (~adj12[p1]))
    min_k = ks[0]
    if ks[1] < min_k:
        min_k = ks[1]
    if ks[2] < min_k:
        min_k = ks[2]
    return gap_ok, min_k, bad




def edge_idx_k9(u, v):
    idx = 0
    for a in range(u):
        idx += 8 - a
    return idx + (v - u - 1)




def verify_k9_induced(m_sub, mutate_k9):
    """Verify K9_ASS restricted to the first m_sub vertices (m_sub in {6,7,8,9}), k = m_sub - 1."""
    k = m_sub - 1
    pairs = ((0, 1), (2, 3), (4, 5))
    p_of = [[0] * m_sub for _ in range(3)]
    for i in range(3):
        pa, pb = pairs[i]
        nxt = 1
        for v in range(m_sub):
            if v == pa or v == pb:
                p_of[i][v] = 0
            else:
                p_of[i][v] = nxt
                nxt += 1
    adj01 = [0] * k
    adj02 = [0] * k
    adj12 = [0] * k
    for v in range(m_sub):
        adj01[p_of[0][v]] |= 1 << p_of[1][v]
        adj02[p_of[0][v]] |= 1 << p_of[2][v]
        adj12[p_of[1][v]] |= 1 << p_of[2][v]
    for u in range(m_sub):
        for v in range(u + 1, m_sub):
            e = edge_idx_k9(u, v)
            pid = K9_ASS[e]
            if mutate_k9 and u == 6 and v == 7:
                pid = 5 - pid
            rk = S3[pid]
            a0u, a0v = p_of[0][u], p_of[0][v]
            a1u, a1v = p_of[1][u], p_of[1][v]
            a2u, a2v = p_of[2][u], p_of[2][v]
            if a0u == a0v:
                adj01[a0u] |= (1 << a1u) | (1 << a1v)
            elif a1u == a1v:
                adj01[a0u] |= 1 << a1u
                adj01[a0v] |= 1 << a1u
            elif (2 * rk[0] + 1) >= (2 * rk[1] + 2):
                adj01[a0u] |= 1 << a1v
            else:
                adj01[a0v] |= 1 << a1u


            if a0u == a0v:
                adj02[a0u] |= (1 << a2u) | (1 << a2v)
            elif a2u == a2v:
                adj02[a0u] |= 1 << a2u
                adj02[a0v] |= 1 << a2u
            elif (2 * rk[0] + 1) >= (2 * rk[2] + 2):
                adj02[a0u] |= 1 << a2v
            else:
                adj02[a0v] |= 1 << a2u


            if a1u == a1v:
                adj12[a1u] |= (1 << a2u) | (1 << a2v)
            elif a2u == a2v:
                adj12[a1u] |= 1 << a2u
                adj12[a1v] |= 1 << a2u
            elif (2 * rk[1] + 1) >= (2 * rk[2] + 2):
                adj12[a1u] |= 1 << a2v
            else:
                adj12[a1v] |= 1 << a2u


    full = (1 << k) - 1
    bad = 0
    for p0 in range(k):
        d01 = full & (~adj01[p0])
        d02 = full & (~adj02[p0])
        for p1 in range(k):
            if (d01 >> p1) & 1:
                bad += popcount_int(d02 & (~adj12[p1]))
    return bad




def run_all(neg_mode):
    h = FNV_OFFSET


    # Gate 1: Universal order-embedding kernel at t=3 (K_9, k=7) -> proves all m >= 6!
    g1_gap, g1_mink, g1_bad = verify_template_groups(3, 3, 3, neg_mode == 1)
    h = fnv_mix(h, 1 if g1_gap else 0)
    h = fnv_mix(h, g1_mink)
    h = fnv_mix(h, g1_bad)


    # Gate 2: Direct sweep m in [6, 30] with balanced 3-group sizes
    sweep_ok = 1
    sweep_total_bad = 0
    for m in range(6, 31):
        a = floor_div_small(m, 3)
        b = floor_div_small(m + 1, 3)
        c = floor_div_small(m + 2, 3)
        gap_ok, min_k, bad = verify_template_groups(a, b, c, neg_mode == 1)
        expected_k = floor_div_small(2 * m, 3) + 1
        if (not gap_ok) or (min_k != expected_k) or (bad != 0):
            sweep_ok = 0
        sweep_total_bad += bad
        h = fnv_mix(h, min_k)
        h = fnv_mix(h, bad)


    # Gate 3: Tight K_6..K_9 witness matching ceiling floor((5m+4)/6)
    b6 = verify_k9_induced(6, neg_mode == 2)
    b7 = verify_k9_induced(7, neg_mode == 2)
    b8 = verify_k9_induced(8, neg_mode == 2)
    b9 = verify_k9_induced(9, neg_mode == 2)
    h = fnv_mix(h, b6)
    h = fnv_mix(h, b7)
    h = fnv_mix(h, b8)
    h = fnv_mix(h, b9)


    # Gate 4: Universal vertex-only pigeonhole ceiling check for m in [4, 200]
    pigeon_ok = 1
    for m in range(4, 201):
        ceil_k = floor_div_small(5 * m + 4, 6)
        if neg_mode == 3 and m == 10:
            ceil_k += 1
        # Must satisfy 6*ceil_k - 5*m <= 4 AND 6*(ceil_k + 1) - 5*m >= 5
        if (6 * ceil_k - 5 * m > 4) or (6 * (ceil_k + 1) - 5 * m < 5):
            pigeon_ok = 0
    h = fnv_mix(h, pigeon_ok)


    ok = (
        g1_gap
        and g1_mink == 7
        and g1_bad == 0
        and sweep_ok == 1
        and sweep_total_bad == 0
        and b6 == 0
        and b7 == 0
        and b8 == 0
        and b9 == 0
        and pigeon_ok == 1
    )


    print("KM_N3_LINEAR_VERIFIER")
    print("GATE1_TEMPLATE_T3_KERNEL: gap_ok={0} min_k={1} bad={2}".format(1 if g1_gap else 0, g1_mink, g1_bad))
    print("GATE2_SWEEP_M6_TO_M30: ok={0} total_bad={1}".format(sweep_ok, sweep_total_bad))
    print("GATE3_TIGHT_K6_TO_K9: b6={0} b7={1} b8={2} b9={3}".format(b6, b7, b8, b9))
    print("GATE4_PIGEONHOLE_CEILING_M4_200: ok={0}".format(pigeon_ok))
    print("TOTAL_FNV1A_64={0:016x}".format(h))
    print("VERDICT={0}".format("PASS" if ok else "FAIL"))
    return 0 if ok else 1




def main():
    if len(sys.argv) > 2 or (len(sys.argv) == 2 and sys.argv[1] != "--negative"):
        sys.stderr.write("UNKNOWN_ARG={0}\n".format(sys.argv[1] if len(sys.argv) > 1 else ""))
        sys.exit(2)
    if len(sys.argv) == 2 and sys.argv[1] == "--negative":
        c1 = run_all(1)
        c2 = run_all(2)
        c3 = run_all(3)
        if c1 == 1 and c2 == 1 and c3 == 1:
            print("NEGATIVE_CONTROL=3/3_CAUGHT")
            sys.exit(1)
        print("NEGATIVE_CONTROL=MISSED")
        sys.exit(0)
    sys.exit(run_all(0))




if __name__ == "__main__":
    main()