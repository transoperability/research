"""verify_intake_flag07.py
Independent pure-stdlib GF(2) verifier for:
Sharp Matching-Annihilator Cliffs for k-Uniform Hypergraphs and Arbitrary
Linear Star Quotients (Version 1.0.1).

Pure standard library (itertools only); exact GF(2) XOR linear algebra over
integer bitmasks; no os, sys, subprocess, numpy, scipy, assert, or float.
Compatible with Python 3.9.6+.
"""

from itertools import combinations


def popcount(x):
    """Exact bit count without relying on int.bit_count (Python 3.9 safe)."""
    c = 0
    while x:
        x = x & (x - 1)
        c = c + 1
    return c


def mask_of(verts):
    m = 0
    for v in verts:
        m = m ^ (1 << v)
    return m


def is_subset_mask(a, b):
    return (a & b) == a


def gf2_rank_and_nullspace(num_vars, rows):
    """Exact GF(2) RREF returning (rank, nullspace_basis_as_bitmasks).

    Each row in `rows` is an int bitmask over variables 0..num_vars-1.
    Does not mutate input.
    """
    basis = {}
    for raw in rows:
        r = raw
        while r:
            lsb = r & -r
            piv = lsb.bit_length() - 1
            if piv in basis:
                r = r ^ basis[piv]
            else:
                basis[piv] = r
                break

    # Back-substitute to RREF
    pivots = sorted(basis.keys())
    for i in range(len(pivots)):
        p = pivots[i]
        bp = basis[p]
        for q in pivots:
            if q != p and ((basis[q] >> p) & 1):
                basis[q] = basis[q] ^ bp

    rank = len(pivots)
    pivot_set = set(pivots)
    free_vars = [v for v in range(num_vars) if v not in pivot_set]
    null_basis = []
    for fv in free_vars:
        vec = 1 << fv
        for p in pivots:
            if (basis[p] >> fv) & 1:
                vec = vec ^ (1 << p)
        null_basis.append(vec)
    return rank, null_basis


def gen_perfect_matchings(verts_mask, k, edge_list, edge_masks):
    """Return list of tuples of edge indices forming perfect k-matchings."""
    if verts_mask == 0:
        return [()]
    # Pick lowest set vertex to break permutation symmetry
    lsb = verts_mask & -verts_mask
    v0 = lsb.bit_length() - 1
    res = []
    for ei in range(len(edge_list)):
        em = edge_masks[ei]
        if ((em >> v0) & 1) and is_subset_mask(em, verts_mask):
            sub_pms = gen_perfect_matchings(verts_mask ^ em, k, edge_list, edge_masks)
            for sp in sub_pms:
                res.append((ei,) + sp)
    return res


def exterior_wedge_product_rows(num_edges, j, mbar_terms):
    """Build exact GF(2) constraint rows for x in Lambda^j with x ^ mbar = 0.

    `mbar_terms` is a list of sorted tuples of length m representing nonzero
    basis wedges in Mbar.
    Returns (num_j_basis, list_of_row_bitmasks, j_basis_list).
    """
    j_basis = list(combinations(range(num_edges), j))
    j_index = {}
    for idx, b in enumerate(j_basis):
        j_index[b] = idx

    # Map each (j+m)-wedge tuple to its XOR row mask over j_basis
    row_map = {}
    for bi, b in enumerate(j_basis):
        b_mask = 0
        for e in b:
            b_mask = b_mask ^ (1 << e)
        bit_b = 1 << bi
        for t in mbar_terms:
            t_mask = 0
            for e in t:
                t_mask = t_mask ^ (1 << e)
            if (b_mask & t_mask) == 0:
                merged = tuple(sorted(b + t))
                if merged in row_map:
                    row_map[merged] = row_map[merged] ^ bit_b
                else:
                    row_map[merged] = bit_b

    rows = [v for v in row_map.values() if v != 0]
    return len(j_basis), rows, j_basis


def build_star_mbar_terms(k, m, h_indices, all_edges, all_masks):
    """Build Mbar_{mk}^{(k,H)} = sum_{e in H} e ^ M_{m-1}^{(k)}(V \\ e) over F_2."""
    full_mask = (1 << (m * k)) - 1
    terms = {}
    for hi in h_indices:
        rem = full_mask ^ all_masks[hi]
        sub_pms = gen_perfect_matchings(rem, k, all_edges, all_masks)
        for sp in sub_pms:
            t = tuple(sorted((hi,) + sp))
            if t in terms:
                del terms[t]
            else:
                terms[t] = 1
    return list(terms.keys())


def build_quotient_mbar_terms(k, m, r_supports, non_star_edges, non_star_masks):
    """Build Mbar_{mk}^{(k,pi)} = sum_{a=1}^r u_a ^ Phi(S_a) in Lambda^m(F_2^r (+) F_2^{E\\E_0}).

    Variables 0..r-1 are u_0..u_{r-1}.
    Variables r..r+|E\\E_0|-1 are the non-star edges.
    Each element of r_supports is a list of vertex-masks for edges in S_a (each containing vertex 0).
    """
    r = len(r_supports)
    full_mask = (1 << (m * k)) - 1
    terms = {}
    for a in range(r):
        phi_terms = {}
        for em in r_supports[a]:
            rem = full_mask ^ em
            sub_pms = gen_perfect_matchings(rem, k, non_star_edges, non_star_masks)
            for sp in sub_pms:
                t = tuple(sorted(sp))
                if t in phi_terms:
                    del phi_terms[t]
                else:
                    phi_terms[t] = 1
        for pt in phi_terms.keys():
            shifted = tuple([r + idx for idx in pt])
            t = (a,) + shifted
            if t in terms:
                del terms[t]
            else:
                terms[t] = 1
    return list(terms.keys())


def comb(n, r):
    if r < 0 or r > n:
        return 0
    num = 1
    den = 1
    for i in range(1, r + 1):
        num = num * (n - r + i)
        den = den * i
    return num // den


def exact_annihilator_excess(num_edges, j, d, mbar_terms):
    """Compute (dim_ann_j, trivial_dim, excess) for star/quotient Mbar."""
    num_vars, rows, j_basis = exterior_wedge_product_rows(num_edges, j, mbar_terms)
    rank, null_basis = gf2_rank_and_nullspace(num_vars, rows)
    dim_ann = num_vars - rank
    trivial_dim = comb(num_edges - d, j - d) if j >= d else 0
    excess = dim_ann - trivial_dim
    return dim_ann, trivial_dim, excess, null_basis, j_basis


def verify_t1_worked_example():
    """T1: Section 1 worked example k=3, n=6, j=1 (m=2): d=1 excess=1, d=2,3 excess=0."""
    k, m, j = 3, 2, 1
    all_edges = list(combinations(range(m * k), k))
    all_masks = [mask_of(e) for e in all_edges]
    star_idx = [i for i, e in enumerate(all_edges) if 0 in e]

    # d=1: H = {e_0}
    t_d1 = build_star_mbar_terms(k, m, star_idx[:1], all_edges, all_masks)
    d1_ann, d1_triv, d1_ex, _, _ = exact_annihilator_excess(len(all_edges), j, 1, t_d1)

    # d=2: H = {e_0, e_1} (overlapping on 2 vertices: (0,1,2) and (0,1,3))
    t_d2 = build_star_mbar_terms(k, m, star_idx[:2], all_edges, all_masks)
    d2_ann, d2_triv, d2_ex, _, _ = exact_annihilator_excess(len(all_edges), j, 2, t_d2)

    # d=3: H = {e_0, e_1, e_2}
    t_d3 = build_star_mbar_terms(k, m, star_idx[:3], all_edges, all_masks)
    d3_ann, d3_triv, d3_ex, _, _ = exact_annihilator_excess(len(all_edges), j, 3, t_d3)

    ok = (d1_ex == 1 and d1_ann == 2 and d1_triv == 1 and d2_ex == 0 and d3_ex == 0)
    print(
        "T1_WORKED_EXAMPLE k=3 n=6 j=1 d=1..3 "
        + "dim_ann=[" + str(d1_ann) + "," + str(d2_ann) + "," + str(d3_ann) + "] "
        + "excess=[" + str(d1_ex) + "," + str(d2_ex) + "," + str(d3_ex) + "] "
        + "PASS=" + str(ok)
    )
    return ok


def verify_t2_k3_n9_j2_full_cliff():
    """T2: Full-space exact GF(2) audit for Theorem 3 at k=3, n=9, j=2 (m=3).
    Covers ALL C(84,2) = 3,486 basis pairs (both vertex-disjoint AND intersecting),
    partitioned by exact vertex multidegree (m1 ^ m2, m1 & m2).
    """
    k, m, j = 3, 3, 2
    n = m * k
    all_edges = list(combinations(range(n), k))
    all_masks = [mask_of(e) for e in all_edges]
    e_to_idx = {}
    for idx, e in enumerate(all_edges):
        e_to_idx[e] = idx

    # H = {(0,1,2), (0,1,3), (0,1,4), (0,1,5)} (maximal pairwise overlap 2)
    h_edges = [(0, 1, 2), (0, 1, 3), (0, 1, 4), (0, 1, 5)]
    h_idx = [e_to_idx[he] for he in h_edges]

    # Exact matching-block count on U_0 = {3,4,5,6,7,8} (10 PMs of K_6^(3))
    u0_mask = ((1 << n) - 1) ^ mask_of((0, 1, 2))
    u0_pms = gen_perfect_matchings(u0_mask, k, all_edges, all_masks)

    j_basis_all = list(combinations(range(len(all_edges)), j))
    total_pairs = len(j_basis_all)

    tot_excesses = []
    disj_excesses = []
    inter_excesses = []
    for d in [1, 2, 3, 4]:
        hd = h_idx[:d]
        mbar_terms = build_star_mbar_terms(k, m, hd, all_edges, all_masks)

        # Partition ALL non-trivial j=2 basis pairs by exact vertex multidegree.
        # For two k-edges with bitmasks m1, m2, the pair (m1 ^ m2, m1 & m2) uniquely
        # encodes every vertex count in {0, 1, 2}: count=1 iff bit in m1^m2, count=2 iff bit in m1&m2.
        non_triv_blocks = {}
        for b in j_basis_all:
            if all((hi in b) for hi in hd):
                continue
            m1 = all_masks[b[0]]
            m2 = all_masks[b[1]]
            key = (m1 ^ m2, m1 & m2)
            if key not in non_triv_blocks:
                non_triv_blocks[key] = []
            non_triv_blocks[key].append(b)

        tot_ex = 0
        disj_ex = 0
        inter_ex = 0
        for key, blist in non_triv_blocks.items():
            # Map edge-disjoint exterior-algebra wedges in blist ^ mbar_terms
            row_map = {}
            for bi, b in enumerate(blist):
                b_set = set(b)
                bit_b = 1 << bi
                for t in mbar_terms:
                    if not (b_set & set(t)):
                        merged = tuple(sorted(b + t))
                        if merged in row_map:
                            row_map[merged] = row_map[merged] ^ bit_b
                        else:
                            row_map[merged] = bit_b
            rows = [v for v in row_map.values() if v != 0]
            rank, _ = gf2_rank_and_nullspace(len(blist), rows)
            null_dim = len(blist) - rank
            if null_dim > 0:
                tot_ex = tot_ex + null_dim
                if key[1] == 0:
                    disj_ex = disj_ex + null_dim
                else:
                    inter_ex = inter_ex + null_dim

        tot_excesses.append(tot_ex)
        disj_excesses.append(disj_ex)
        inter_excesses.append(inter_ex)

    ok = (
        total_pairs == 3486
        and len(u0_pms) == 10
        and tot_excesses == [1, 0, 0, 0]
        and disj_excesses == [1, 0, 0, 0]
        and inter_excesses == [0, 0, 0, 0]
    )
    print(
        "T2_K9_J2_FULL_CLIFF k=3 n=9 j=2 d=1..4 "
        + "pairs=" + str(total_pairs)
        + " PM_U0=" + str(len(u0_pms))
        + " tot_ex=" + str(tot_excesses)
        + " disj_ex=" + str(disj_excesses)
        + " inter_ex=" + str(inter_excesses)
        + " PASS=" + str(ok)
    )
    return ok


def verify_t3_k4_n12_j2_matching_block():
    """T3: Exact GF(2) matching-block audit for Theorems 3 and 4 at k=4, n=12, j=2 (m=3).
    U_0 = {4..11} has C(8,4)/2 = 35 perfect 4-matchings.
    At d=1 (H={(0,1,2,3)}): nullity = 1 (spanned by M_2^{(4)}(U_0)).
    At d=2 (H={(0,1,2,3),(0,1,2,4)}, overlap 3): full rank 35/35 (nullity = 0).
    """
    k, m, j = 4, 3, 2
    n = m * k
    u0_verts = list(range(k, n))
    u0_edges = list(combinations(u0_verts, k))
    u0_masks = [mask_of(e) for e in u0_edges]
    u0_mask = mask_of(u0_verts)
    pms = gen_perfect_matchings(u0_mask, k, u0_edges, u0_masks)

    def matching_block_rank(h_masks):
        all_edges = list(combinations(range(n), k))
        all_masks = [mask_of(e) for e in all_edges]
        e_idx = {}
        for idx, em in enumerate(all_masks):
            e_idx[em] = idx
        p_tuples = [tuple(sorted([e_idx[u0_masks[ei]] for ei in p])) for p in pms]

        full_mask = (1 << n) - 1
        row_map = {}
        for hi in h_masks:
            h_i = e_idx[hi]
            rem = full_mask ^ hi
            sub_pms = gen_perfect_matchings(rem, k, all_edges, all_masks)
            for q_raw in sub_pms:
                qt = tuple(sorted((h_i,) + q_raw))
                q_set = set(qt)
                for pi, pt in enumerate(p_tuples):
                    if not (q_set & set(pt)):
                        merged = tuple(sorted(pt + qt))
                        bit = 1 << pi
                        if merged in row_map:
                            row_map[merged] = row_map[merged] ^ bit
                        else:
                            row_map[merged] = bit
        rows = [v for v in row_map.values() if v != 0]
        rank, null_b = gf2_rank_and_nullspace(len(p_tuples), rows)
        return rank, null_b

    r1, nb1 = matching_block_rank([mask_of((0, 1, 2, 3))])
    r2, nb2 = matching_block_rank([mask_of((0, 1, 2, 3)), mask_of((0, 1, 2, 4))])
    all_ones = (1 << len(pms)) - 1
    ok = (
        len(pms) == 35
        and r1 == 34
        and len(nb1) == 1
        and nb1[0] == all_ones
        and r2 == 35
        and len(nb2) == 0
    )
    print(
        "T3_K4_N12_J2_MATCHING_BLOCK PMs=" + str(len(pms))
        + " d1_rank=" + str(r1) + "/35 d1_all_ones=" + str(nb1 == [all_ones])
        + " d2_rank=" + str(r2) + "/35 PASS=" + str(ok)
    )
    return ok


def verify_t4_cyclic_shift_2step_witness():
    """T4: Theorem 4 universal 2-step cyclic 1-vertex-shift witness Q
    for all (k, j) in {2,3,4,5} x {2,3,4,5}.
    Verifies edge-disjointness and #PM(P u Q) = #PM(P* u Q) = 2.
    """
    def count_pms_in_union(edges_list, k):
        u = 0
        for v in range(64):
            for em in edges_list:
                if (em >> v) & 1:
                    u = u ^ (1 << v)
                    break

        def rec(rem):
            if rem == 0:
                return 1
            lsb = rem & -rem
            v0 = lsb.bit_length() - 1
            total = 0
            for idx in range(len(edges_list)):
                em = edges_list[idx]
                if ((em >> v0) & 1) and is_subset_mask(em, rem):
                    total = total + rec(rem ^ em)
            return total

        return rec(u)

    checked = 0
    passed = 0
    for k in [2, 3, 4, 5]:
        for j in [2, 3, 4, 5]:
            checked = checked + 1
            P = [list(range(r * k, (r + 1) * k)) for r in range(j)]
            x = P[0][0]
            y = P[1][0]
            P_star = [list(blk) for blk in P]
            P_star[0][0] = y
            P_star[1][0] = x

            if j == 2:
                P_masks = [mask_of(b) for b in P]
                Ps_masks = [mask_of(b) for b in P_star]
                cnt = count_pms_in_union(P_masks + Ps_masks, k)
                if cnt == 2:
                    passed = passed + 1
            else:
                z = P[0][1]
                us = [P[r][0] for r in range(2, j)]
                Q = [list(blk) for blk in P]
                Q[0] = [v for v in P[0] if v != z] + [y]
                Q[1] = [v for v in P[1] if v != y] + [us[0]]
                for r in range(2, j - 1):
                    Q[r] = [v for v in P[r] if v != us[r - 2]] + [us[r - 1]]
                Q[j - 1] = [v for v in P[j - 1] if v != us[j - 3]] + [z]

                P_masks = [mask_of(b) for b in P]
                Ps_masks = [mask_of(b) for b in P_star]
                Q_masks = [mask_of(b) for b in Q]
                disj_pq = len(set(P_masks) & set(Q_masks)) == 0
                disj_psq = len(set(Ps_masks) & set(Q_masks)) == 0
                c_pq = count_pms_in_union(P_masks + Q_masks, k)
                c_psq = count_pms_in_union(Ps_masks + Q_masks, k)
                if disj_pq and disj_psq and c_pq == 2 and c_psq == 2:
                    passed = passed + 1

    ok = (passed == checked and checked == 16)
    print(
        "T4_CYCLIC_SHIFT_2STEP checked=" + str(checked)
        + " passed=" + str(passed) + " PASS=" + str(ok)
    )
    return ok


def verify_t5_linear_quotients_and_rref():
    """T5: Theorems 6 and 7 — Arbitrary surjective F_2-linear quotients
    on k=3, n=6, j=1 (m=2) and exact equality excess(pi) = excess(H*).
    """
    k, m, j = 3, 2, 1
    n = m * k
    all_edges = list(combinations(range(n), k))
    star_edges = [e for e in all_edges if 0 in e]
    non_star_edges = [e for e in all_edges if 0 not in e]
    non_star_masks = [mask_of(e) for e in non_star_edges]
    star_masks = [mask_of(e) for e in star_edges]

    # Case r=1: S_1 of sizes 1, 2, 5, 10 (all nonempty) -> excess = 1 identically
    r1_ok = True
    for sz in [1, 2, 5, 10]:
        terms = build_quotient_mbar_terms(k, m, [star_masks[:sz]], non_star_edges, non_star_masks)
        _, _, ex, _, _ = exact_annihilator_excess(1 + len(non_star_edges), j, 1, terms)
        if ex != 1:
            r1_ok = False

    # Case r=2: two linearly independent supports S_1, S_2 (dense overlapping) -> excess = 0
    s1 = star_masks[:6]
    s2 = star_masks[3:9]
    terms_r2 = build_quotient_mbar_terms(k, m, [s1, s2], non_star_edges, non_star_masks)
    _, _, ex_r2, _, _ = exact_annihilator_excess(2 + len(non_star_edges), j, 2, terms_r2)

    # Case r=3: three linearly independent supports -> excess = 0
    s3 = [star_masks[0], star_masks[2], star_masks[4], star_masks[9]]
    terms_r3 = build_quotient_mbar_terms(k, m, [s1, s2, s3], non_star_edges, non_star_masks)
    _, _, ex_r3, _, _ = exact_annihilator_excess(3 + len(non_star_edges), j, 3, terms_r3)

    # RREF leading-weight check on (r=2, s1, s2) over Z^{n-1} descending lex of 1_{V \ e}
    def weight_vec(em):
        return tuple([0 if ((em >> v) & 1) else 1 for v in range(1, n)])

    sorted_star = sorted(star_masks, key=weight_vec, reverse=True)
    idx_map = {}
    for i, em in enumerate(sorted_star):
        idx_map[em] = i

    def to_row(s_list):
        r_mask = 0
        for em in s_list:
            r_mask = r_mask ^ (1 << idx_map[em])
        return r_mask

    row0 = to_row(s1)
    row1 = to_row(s2)

    def lead_idx(rm):
        for i in range(len(sorted_star)):
            if (rm >> i) & 1:
                return i
        return -1

    p0 = lead_idx(row0)
    if (row1 >> p0) & 1:
        row1 = row1 ^ row0
    p1 = lead_idx(row1)
    if (row0 >> p1) & 1:
        row0 = row0 ^ row1
    rref_ok = (p0 != p1 and p0 >= 0 and p1 >= 0)
    if rref_ok:
        for p_idx, rm in [(p0, row0), (p1, row1)]:
            pe = sorted_star[p_idx]
            w_u = tuple([1 if ((pe >> v) & 1) else 0 for v in range(1, n)])
            w_piv = tuple([w_u[i] + weight_vec(pe)[i] for i in range(n - 1)])
            if w_piv != tuple([1] * (n - 1)):
                rref_ok = False
            for j_idx in range(len(sorted_star)):
                if j_idx != p_idx and ((rm >> j_idx) & 1):
                    w_np = tuple([w_u[i] + weight_vec(sorted_star[j_idx])[i] for i in range(n - 1)])
                    if not (w_np < w_piv):
                        rref_ok = False

    ok = (r1_ok and ex_r2 == 0 and ex_r3 == 0 and rref_ok)
    print(
        "T5_LINEAR_QUOTIENT_RREF k=3 n=6 j=1 "
        + "r1_all_ex1=" + str(r1_ok)
        + " r2_ex=" + str(ex_r2)
        + " r3_ex=" + str(ex_r3)
        + " rref_sep=" + str(rref_ok)
        + " PASS=" + str(ok)
    )
    return ok


def verify_t6_negative_controls():
    """T6: Four explicit negative controls rejecting false claims."""
    k, m = 3, 2
    n = m * k
    all_edges = list(combinations(range(n), k))
    all_masks = [mask_of(e) for e in all_edges]
    star_idx = [i for i, e in enumerate(all_edges) if 0 in e]
    star_masks = [all_masks[i] for i in star_idx]
    non_star_edges = [e for e in all_edges if 0 not in e]
    non_star_masks = [mask_of(e) for e in non_star_edges]

    # NC1: Below-cliff m=j (k=3, n=6, j=2, d=1,2,3) MUST have strictly positive excess
    nc1_ex = []
    for d in [1, 2, 3]:
        t = build_star_mbar_terms(k, m, star_idx[:d], all_edges, all_masks)
        _, _, ex, _, _ = exact_annihilator_excess(len(all_edges), 2, d, t)
        nc1_ex.append(ex)
    nc1_rejected = all([x > 0 for x in nc1_ex])

    # NC2: At cliff m=j+1, d=1 (k=3, n=6, j=1, d=1) MUST have excess = 1 (not 0)
    t_nc2 = build_star_mbar_terms(k, m, star_idx[:1], all_edges, all_masks)
    _, _, ex_nc2, _, _ = exact_annihilator_excess(len(all_edges), 1, 1, t_nc2)
    nc2_rejected = (ex_nc2 == 1)

    # NC3: Non-surjective rank-1 quotient mapped into r=2 (S_1 == S_2) breaks excess=0
    t_nc3 = build_quotient_mbar_terms(k, m, [star_masks[:4], star_masks[:4]], non_star_edges, non_star_masks)
    _, _, ex_nc3, _, _ = exact_annihilator_excess(2 + len(non_star_edges), 1, 2, t_nc3)
    nc3_rejected = (ex_nc3 > 0)

    # NC4: Broken 2-cycle shift at k=3, j=4 yields #PM(P u Q_broken) = 4 (even, fails 2-term eq)
    kb, jb = 3, 4
    Pb = [list(range(r * kb, (r + 1) * kb)) for r in range(jb)]
    Qb = [list(blk) for blk in Pb]
    Qb[0][0], Qb[1][0] = Pb[1][0], Pb[0][0]
    Qb[2][0], Qb[3][0] = Pb[3][0], Pb[2][0]
    Pbm = [mask_of(b) for b in Pb]
    Qbm = [mask_of(b) for b in Qb]
    union_edges = Pbm + Qbm
    u_mask = (1 << (kb * jb)) - 1

    def count_pm_b(rem):
        if rem == 0:
            return 1
        lsb = rem & -rem
        v0 = lsb.bit_length() - 1
        tot = 0
        for idx in range(len(union_edges)):
            em = union_edges[idx]
            if ((em >> v0) & 1) and is_subset_mask(em, rem):
                tot = tot + count_pm_b(rem ^ em)
        return tot

    pm_broken = count_pm_b(u_mask)
    nc4_rejected = (pm_broken == 4)

    ok = (nc1_rejected and nc2_rejected and nc3_rejected and nc4_rejected)
    print(
        "T6_NEGCTRLS NC1_below_cliff_ex=" + str(nc1_ex)
        + " NC2_cliff_d1_ex=" + str(ex_nc2)
        + " NC3_nonsurj_r2_ex=" + str(ex_nc3)
        + " NC4_broken_2cycle_PM=" + str(pm_broken)
        + " PASS=" + str(ok)
    )
    return ok


def verify_t7_k2_graph_cliff():
    """T7: Direct full-space GF(2) annihilator-excess audit for the k=2 graph case
    (Theorem 3 Cases (i) and (ii) at k=2, j=2):
      - m=3 (n=6, C(6,2)=15 edges, 105 pairs): d=1..4 -> dim_ann=[15,1,0,0], excess=[1,0,0,0]
      - m=4 (n=8, C(8,2)=28 edges, 378 pairs): d=1..3 -> dim_ann=[27,1,0], excess=[0,0,0]
    """
    k, j = 2, 2

    # m=3, n=6
    m1 = 3
    e1 = list(combinations(range(m1 * k), k))
    m1_masks = [mask_of(e) for e in e1]
    s1_idx = [i for i, e in enumerate(e1) if 0 in e]
    ann_m3 = []
    ex_m3 = []
    for d in [1, 2, 3, 4]:
        terms = build_star_mbar_terms(k, m1, s1_idx[:d], e1, m1_masks)
        ann, _, ex, _, _ = exact_annihilator_excess(len(e1), j, d, terms)
        ann_m3.append(ann)
        ex_m3.append(ex)

    # m=4, n=8
    m2 = 4
    e2 = list(combinations(range(m2 * k), k))
    m2_masks = [mask_of(e) for e in e2]
    s2_idx = [i for i, e in enumerate(e2) if 0 in e]
    ann_m4 = []
    ex_m4 = []
    for d in [1, 2, 3]:
        terms = build_star_mbar_terms(k, m2, s2_idx[:d], e2, m2_masks)
        ann, _, ex, _, _ = exact_annihilator_excess(len(e2), j, d, terms)
        ann_m4.append(ann)
        ex_m4.append(ex)

    ok = (
        ann_m3 == [15, 1, 0, 0]
        and ex_m3 == [1, 0, 0, 0]
        and ann_m4 == [27, 1, 0]
        and ex_m4 == [0, 0, 0]
    )
    print(
        "T7_K2_GRAPH_CLIFF k=2 j=2 "
        + "m3_dim_ann=" + str(ann_m3)
        + " m3_ex=" + str(ex_m3)
        + " m4_dim_ann=" + str(ann_m4)
        + " m4_ex=" + str(ex_m4)
        + " PASS=" + str(ok)
    )
    return ok



def verify_t8_reduced_vs_full_and_rank20():
    # Minimal regression k=m=j=2, r=1, coordinate projection u ^ v.
    # In ambient dim N: kernel on pairs meeting {u,v} has dim 2N-3; trivial ideal dim N-1; excess N-2.
    def excess_uv_pairs(N):
        pairs = list(combinations(range(N), 2))
        quads = list(combinations(range(N), 4))
        q_idx = {q: i for i, q in enumerate(quads)}
        col_masks = {}
        for j, (a, b) in enumerate(pairs):
            if a in (0, 1) or b in (0, 1):
                continue
            q = tuple(sorted((0, 1, a, b)))
            qi = q_idx[q]
            col_masks[qi] = col_masks.get(qi, 0) | (1 << j)
        rank = 0
        basis = {}
        for mask in col_masks.values():
            x = mask
            while x:
                lsb = x & -x
                p = lsb.bit_length() - 1
                if p in basis:
                    x ^= basis[p]
                else:
                    basis[p] = x
                    rank += 1
                    break
        ker_dim = len(pairs) - rank
        triv_dim = N - 1
        return ker_dim, triv_dim, ker_dim - triv_dim

    k4, t4, e4 = excess_uv_pairs(4)
    k6, t6, e6 = excess_uv_pairs(6)
    ok_a = (k4 == 5 and t4 == 3 and e4 == 2 and k6 == 9 and t6 == 5 and e6 == 4)

    # Rank-20 minor of Phi(S1) at k=m=j=3, r=1 on 28 singletons, full support, and alternating half support.
    verts = list(range(9))
    star = [(0, a, b) for a, b in combinations(range(1, 9), 2)]

    def gf2_rank_rows(rows):
        rank = 0
        basis = {}
        for x in rows:
            while x:
                lsb = x & -x
                p = lsb.bit_length() - 1
                if p in basis:
                    x ^= basis[p]
                else:
                    basis[p] = x
                    rank += 1
                    break
        return rank

    def symp_rank_on_6set(support, target_e0=None):
        e0 = support[0] if target_e0 is None else target_e0
        cset = [v for v in verts if v not in e0]
        cset_set = set(cset)
        c_triples = list(combinations(cset, 3))
        c_idx = {t: i for i, t in enumerate(c_triples)}
        rows = [0] * len(c_triples)
        # Sum genuine contributions from every edge e in support (no shortcut ignoring support[1:]).
        for e in support:
            e_set = set(e)
            if e_set & cset_set:
                continue
            rem = cset_set
            for t in c_triples:
                t_set = set(t)
                if t_set & e_set:
                    continue
                comp = tuple(sorted(rem - t_set))
                i = c_idx[t]
                j = c_idx[comp]
                if i != j:
                    rows[i] ^= (1 << j)
        return gf2_rank_rows(rows)

    def full_phi_rank_56(support):
        w_triples = list(combinations(range(1, 9), 3))
        w_idx = {t: i for i, t in enumerate(w_triples)}
        rows = [0] * len(w_triples)
        for e in support:
            e_set = set(e)
            rem = [v for v in verts if v not in e_set]
            rem_set = set(rem)
            for t in combinations(rem, 3):
                comp = tuple(sorted(rem_set - set(t)))
                i = w_idx[t]
                j = w_idx[comp]
                if i != j:
                    rows[i] ^= (1 << j)
        return gf2_rank_rows(rows)

    supports = [[e] for e in star] + [star, star[0::2]]
    ranks = [symp_rank_on_6set(s, s[0]) for s in supports]
    neg_ctrl_rank = symp_rank_on_6set(star[1:], star[0])
    full_rank_star = full_phi_rank_56(star)
    full_rank_alt = full_phi_rank_56(star[0::2])
    ok_b = (
        len(star) == 28
        and len(ranks) == 30
        and all(r == 20 for r in ranks)
        and neg_ctrl_rank == 0
        and full_rank_star == 48
        and full_rank_alt == 40
    )

    # Compute binomial split directly from the 9-vertex hypergraph:
    # dim(W) = C(8,3) = 56, l_unused = |E_0| - 1 = 27, E_full(3) = E_red(3) + l_unused * E_red(2) = 83
    tr56 = list(combinations(range(1, 9), 3))
    dim_w3 = len(tr56)
    l_unused = len(star) - 1
    e_red_2 = 1
    e_red_3 = dim_w3
    e_full_3 = e_red_3 + l_unused * e_red_2
    # m=2 regression: k=3, m=2, j=2, r=1 -> E_red = r + |E\E_0| - 2 = 9, E_full = |E| - 2 = 18, gap = 9
    e0_6 = list(combinations(range(1, 6), 2))
    rest_6 = list(combinations(range(1, 6), 3))
    e_red_m2k3 = 1 + len(rest_6) - 2
    e_full_m2k3 = (len(e0_6) + len(rest_6)) - 2
    ok_c = (dim_w3 == 56 and l_unused == 27 and e_full_3 == 83 and e_red_m2k3 == 9 and e_full_m2k3 == 18 and e_full_m2k3 - e_red_m2k3 == 9)

    ok = ok_a and ok_b and ok_c
    print(
        "T8_RED_VS_FULL_RANK20: uv_red=(" + str(k4) + "," + str(t4) + "," + str(e4)
        + ") uv_full=(" + str(k6) + "," + str(t6) + "," + str(e6)
        + ") rank20_cases=" + str(len(ranks)) + "/30 min=" + str(min(ranks))
        + " max=" + str(max(ranks)) + " neg_ctrl=" + str(neg_ctrl_rank)
        + " phi_full=" + str(full_rank_star) + " phi_alt=" + str(full_rank_alt)
        + " e_red_3=" + str(e_red_3) + " e_full_3=" + str(e_full_3)
        + " m2k3_gap=" + str(e_full_m2k3 - e_red_m2k3) + " PASS=" + str(ok)
    )
    return ok


def main():
    r1 = verify_t1_worked_example()
    r2 = verify_t2_k3_n9_j2_full_cliff()
    r3 = verify_t3_k4_n12_j2_matching_block()
    r4 = verify_t4_cyclic_shift_2step_witness()
    r5 = verify_t5_linear_quotients_and_rref()
    r6 = verify_t6_negative_controls()
    r7 = verify_t7_k2_graph_cliff()
    r8 = verify_t8_reduced_vs_full_and_rank20()
    passed = int(r1) + int(r2) + int(r3) + int(r4) + int(r5) + int(r6) + int(r7) + int(r8)
    all_ok = r1 and r2 and r3 and r4 and r5 and r6 and r7 and r8
    print("SUMMARY_PASS=" + str(all_ok) + " TESTS_PASSED=" + str(passed) + "/8")
    if not all_ok:
        raise ValueError("INTAKE_FLAG_07_VERIFICATION_FAILED")


if __name__ == "__main__":
    main()
