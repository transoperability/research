#!/usr/bin/env python3
"""
Strict 6-ZERO Pure Python 3.9+ Verifier for the anchor-clique families
(H_{3,28} = H_{111} and H_{4,36}).

Constructs the asymmetric Anchor-Clique H_{k,r}-saturated infinite family
G_t**(m) on n = s + (m + 1)*r + t vertices (m >= 4, 1 <= t <= r - 1):
  - Universal clique P = K_s (s = 4k - 2),
  - ONE anchor clique B = K_r with S_B subset B of size a_anc = 2k - 2 joined to R_0,
  - m bulk cliques Q_0, ..., Q_{m-1} = K_r with S_i subset Q_i of size a_bulk = k - 2 joined to R_0,
  - Residual block R_0 of size t:
      Regime 1 (1 <= t <= r - 4k + 5): R_0 = K_t,
      Regime 2 (r - 4k + 6 <= t <= r - 1): R_0 = K_{r - 4k + 3} vee bar{K}_{t - (r - 4k + 3)}.

Results proved:
  - H_{3,28} = H_{111}:
      * t = 1 (n == 11 mod 28): e/n = 47/2 + 1/28 + O(1/n) = 659/28 + O(1/n)
        (matches the Type-I lower bound 47/2 + 1/28).
      * All 1 <= t <= 27: limsup sat(n, H_{111})/n <= 47/2 + 27/28 = 685/28 (excess < 1).
  - H_{4,36}:
      * t = 1 (n == 15 mod 36): e/n = 63/2 + 2/36 + O(1/n) = 284/9 + O(1/n)
        (tightened from 1/12 to 1/18, within factor 2 of exact lower bound 1/36).
      * All 1 <= t <= 35: limsup sat(n, H_{4,36})/n <= 63/2 + 35/18 = 301/9 (excess < 2).

Compliance:
  - Pure Python stdlib ONLY (sys only).
  - 6-ZERO: zero float, zero assert, zero truediv (/), zero eval/exec,
    zero try/except, zero popcount builtins (bit_count).
  - Dual-mode identical output: -I -B == -I -B -O.
  - Negative controls: --negative 1, --negative 2, --negative 3 (all exit 1).
"""
import sys


def gcd_int(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        a, b = b, a % b
    return a


def popcount11(x):
    c = 0
    for i in range(11):
        if (x >> i) & 1:
            c += 1
    return c


def build_H_classes(k, r):
    u = 2 * k - 1
    v = 2 * k - 2
    s = 4 * k - 2
    c = r - u
    d = r - v - 2
    sizes = [1, k - 1, r - k, 1, k - 1, r - k, c, d, u, v, 1]
    adj = [[0] * 11 for _ in range(11)]

    def clique_grp(grp):
        for i in grp:
            for j in grp:
                adj[i][j] = 1

    def join_grp(g1, g2):
        for i in g1:
            for j in g2:
                adj[i][j] = 1
                adj[j][i] = 1

    clique_grp([0, 1, 2])
    clique_grp([3, 4, 5])
    clique_grp([6])
    clique_grp([7])
    clique_grp([8, 9, 10])
    join_grp([0], [3])
    join_grp([8, 9, 10], [0, 1, 3, 4])
    join_grp([8], [6])
    join_grp([9], [7])
    return s, u, v, c, d, sizes, adj


def build_H_adj(k, r):
    u = 2 * k - 1
    v = 2 * k - 2
    s = 4 * k - 2
    c = r - u
    d = r - v - 2
    n = 2 * r + c + d + s
    oA = 0
    oB = oA + r
    oC = oB + r
    oD = oC + c
    oU = oD + d
    oV = oU + u
    oz = oV + v
    adj = [[0] * n for _ in range(n)]

    def add_e(i, j):
        if i != j:
            adj[i][j] = 1
            adj[j][i] = 1

    def add_clique(st, ln):
        for i in range(st, st + ln):
            for j in range(i + 1, st + ln):
                add_e(i, j)

    def add_join(s1, l1, s2, l2):
        for i in range(s1, s1 + l1):
            for j in range(s2, s2 + l2):
                add_e(i, j)

    add_clique(oA, r)
    add_clique(oB, r)
    add_clique(oC, c)
    add_clique(oD, d)
    add_clique(oU, s)
    add_e(oA, oB)
    add_join(oU, s, oA, k)
    add_join(oU, s, oB, k)
    add_join(oU, u, oC, c)
    add_join(oV, v, oD, d)
    offsets = [oA, oA + 1, oA + k, oB, oB + 1, oB + k, oC, oD, oU, oV, oz]
    sizes = [1, k - 1, r - k, 1, k - 1, r - k, c, d, u, v, 1]
    return n, s, u, v, c, d, oA, oB, oC, oD, oU, oV, oz, offsets, sizes, adj


def verify_equitable_partition(offsets, sizes, adjH, adjC):
    for ci in range(11):
        si = offsets[ci]
        li = sizes[ci]
        for cj in range(11):
            sj = offsets[cj]
            lj = sizes[cj]
            exp = adjC[ci][cj]
            for x in range(si, si + li):
                row = adjH[x]
                for y in range(sj, sj + lj):
                    if x != y and row[y] != exp:
                        return False
    return True


def max_indep_in_classes(w_mask, adjC):
    nodes = [i for i in range(11) if (w_mask >> i) & 1]
    m = len(nodes)
    best = 0
    for sub in range(1 << m):
        ok = True
        cnt = 0
        for p in range(m):
            if (sub >> p) & 1:
                cnt += 1
                for q in range(p + 1, m):
                    if (sub >> q) & 1 and adjC[nodes[p]][nodes[q]] == 1:
                        ok = False
                        break
                if not ok:
                    break
        if ok and cnt > best:
            best = cnt
    return best


def count_anchor_embeddings(k, r, t, a_anc, a_bulk, is_split, k_core):
    """
    Exact exhaustive 11-class certification for Anchor-Clique G_t**(m):
    Tests all (mask, w_mask, anchor_subset) combinations, accounting for
    arbitrary vertex-level splits across P, R_0, anchor B, and bulk Q_i.
    Returns 0 iff G_t**(m) is strictly H_{k,r}-free for ALL m >= 1.
    """
    s, u, v, c, d, sizes, adjC = build_H_classes(k, r)
    adj_mask = [0] * 11
    for i in range(11):
        mval = 0
        for j in range(11):
            if adjC[i][j] == 1:
                mval |= (1 << j)
        adj_mask[i] = mval

    hits = 0
    for mask in range(1 << 11):
        must_del = 0
        for i in range(11):
            if not ((mask >> i) & 1):
                must_del += sizes[i]
        if must_del > s + t:
            continue
        active = [i for i in range(11) if (mask >> i) & 1]
        vis = 0
        comps = []
        for st in active:
            if (vis >> st) & 1:
                continue
            comp = []
            stack = [st]
            vis |= (1 << st)
            while stack:
                cur = stack.pop()
                comp.append(cur)
                for nxt in active:
                    if not ((vis >> nxt) & 1) and adjC[cur][nxt] == 1:
                        vis |= (1 << nxt)
                        stack.append(nxt)
            comps.append(comp)
        min_del_r = must_del
        for comp in comps:
            sc = 0
            for i in comp:
                sc += sizes[i]
            if sc > r:
                min_del_r += sc - r
        if min_del_r > s + t:
            continue

        nc = len(comps)
        for w_mask in range(1 << 11):
            w_cnt = popcount11(w_mask)
            if w_cnt > t:
                continue
            outside_w_must = 0
            for i in range(11):
                if (not ((mask >> i) & 1)) and (not ((w_mask >> i) & 1)):
                    outside_w_must += sizes[i]
            if outside_w_must > s:
                continue

            bad = False
            avail = list(sizes)
            extra_w_del = 0
            for i in range(11):
                if ((w_mask >> i) & 1) and ((mask >> i) & 1):
                    if sizes[i] <= 1:
                        bad = True
                        break
                    avail[i] = sizes[i] - 1
                    extra_w_del += 1
            if bad:
                continue

            base_del = must_del + extra_w_del
            if is_split:
                alp = max_indep_in_classes(w_mask, adjC)
                cap_w = k_core + alp
                max_W = t if t < cap_w else cap_w
            else:
                max_W = t
            if base_del > s + max_W:
                continue

            nw_mask = 0
            for i in range(11):
                if (w_mask >> i) & 1:
                    nw_mask |= adj_mask[i]

            found_valid = False
            for anc_sub in range(1 << nc):
                ok = True
                tot_add_del = 0
                min_out_del = 0

                U_B = []
                for ci in range(nc):
                    if (anc_sub >> ci) & 1:
                        for x in comps[ci]:
                            U_B.append(x)
                if len(U_B) > 0:
                    A_B = [i for i in U_B if (nw_mask >> i) & 1]
                    if len(A_B) > a_anc or len(U_B) > r:
                        ok = False
                    else:
                        sum_A = 0
                        for i in A_B:
                            sum_A += avail[i]
                        sum_C = 0
                        for i in U_B:
                            sum_C += avail[i]
                        d_A = (sum_A - a_anc) if sum_A > a_anc else 0
                        d_C = (sum_C - r) if sum_C > r else 0
                        tot_add_del += d_A if d_A >= d_C else d_C
                        cap_A_w = 0
                        for i in A_B:
                            if (w_mask >> i) & 1:
                                cap_A_w += avail[i] - 1
                        cap_C_w = 0
                        for i in U_B:
                            if (w_mask >> i) & 1:
                                cap_C_w += avail[i] - 1
                        out_A = (d_A - cap_A_w) if d_A > cap_A_w else 0
                        out_C = (d_C - cap_C_w) if d_C > cap_C_w else 0
                        min_out_del += out_A if out_A >= out_C else out_C

                if not ok:
                    continue

                for ci in range(nc):
                    if (anc_sub >> ci) & 1:
                        continue
                    comp = comps[ci]
                    A_C = [i for i in comp if (nw_mask >> i) & 1]
                    if len(A_C) > a_bulk or len(comp) > r:
                        ok = False
                        break
                    sum_A = 0
                    for i in A_C:
                        sum_A += avail[i]
                    sum_C = 0
                    for i in comp:
                        sum_C += avail[i]
                    d_A = (sum_A - a_bulk) if sum_A > a_bulk else 0
                    d_C = (sum_C - r) if sum_C > r else 0
                    tot_add_del += d_A if d_A >= d_C else d_C
                    cap_A_w = 0
                    for i in A_C:
                        if (w_mask >> i) & 1:
                            cap_A_w += avail[i] - 1
                    cap_C_w = 0
                    for i in comp:
                        if (w_mask >> i) & 1:
                            cap_C_w += avail[i] - 1
                    out_A = (d_A - cap_A_w) if d_A > cap_A_w else 0
                    out_C = (d_C - cap_C_w) if d_C > cap_C_w else 0
                    min_out_del += out_A if out_A >= out_C else out_C

                if ok and (base_del + tot_add_del <= s + max_W) and (outside_w_must + min_out_del <= s):
                    found_valid = True
                    break

            if found_valid:
                hits += 1
    return hits


def build_G_anchor(k, r, m, t, k_core, a_anc, a_bulk):
    s = 4 * k - 2
    N = s + (m + 1) * r + t
    oP = 0
    oB = s
    oQ = [s + (i + 1) * r for i in range(m)]
    oR = s + (m + 1) * r
    adj = [[0] * N for _ in range(N)]

    def add_e(i, j):
        if i != j:
            adj[i][j] = 1
            adj[j][i] = 1

    def add_clique(st, ln):
        for i in range(st, st + ln):
            for j in range(i + 1, st + ln):
                add_e(i, j)

    def add_join(s1, l1, s2, l2):
        for i in range(s1, s1 + l1):
            for j in range(s2, s2 + l2):
                add_e(i, j)

    add_clique(oP, s)
    add_join(oP, s, s, (m + 1) * r + t)
    add_clique(oB, r)
    add_join(oB, a_anc, oR, t)
    for i in range(m):
        add_clique(oQ[i], r)
        add_join(oQ[i], a_bulk, oR, t)
    add_clique(oR, k_core)
    add_join(oR, k_core, oR + k_core, t - k_core)
    return N, oP, oB, oQ, oR, adj


def count_edges(adj):
    n = len(adj)
    tot = 0
    for i in range(n):
        row = adj[i]
        for j in range(i + 1, n):
            tot += row[j]
    return tot


def check_subgraph_iso(adjH, adjG, phi, add_u, add_v):
    n = len(adjH)
    if len(phi) != n:
        return False
    seen = {}
    for x in phi:
        if x in seen:
            return False
        seen[x] = 1
    for i in range(n):
        gi = phi[i]
        rowH = adjH[i]
        rowG = adjG[gi]
        for j in range(i + 1, n):
            if rowH[j] == 1:
                gj = phi[j]
                if rowG[gj] == 0:
                    if not ((gi == add_u and gj == add_v) or (gi == add_v and gj == add_u)):
                        return False
    return True


def verify_all_nonedge_types(k, r, m, t, k_core, a_anc, a_bulk):
    nH, s, u, v, c, d, oA, oB, oC, oD, oU, oV, oz, offsets, sizes, adjH = build_H_adj(k, r)
    N, oP, oBg, oQ, oR, adjG = build_G_anchor(k, r, m, t, k_core, a_anc, a_bulk)

    # Type 1a: anchor B (oBg) to bulk Q_0 (oQ[0])
    phi = [0] * nH
    for i in range(s):
        phi[oU + i] = oP + i
    for i in range(r):
        phi[oA + i] = oBg + i
        phi[oB + i] = oQ[0] + i
    for i in range(c):
        phi[oC + i] = oQ[1] + i
    for i in range(d):
        phi[oD + i] = oQ[2] + i
    if not check_subgraph_iso(adjH, adjG, phi, oBg, oQ[0]):
        return False, "Type1a"

    # Type 1b: bulk Q_0 to bulk Q_1
    phi = [0] * nH
    for i in range(s):
        phi[oU + i] = oP + i
    for i in range(r):
        phi[oA + i] = oQ[0] + i
        phi[oB + i] = oQ[1] + i
    for i in range(c):
        phi[oC + i] = oQ[2] + i
    for i in range(d):
        phi[oD + i] = oQ[3] + i
    if not check_subgraph_iso(adjH, adjG, phi, oQ[0], oQ[1]):
        return False, "Type1b"

    # Type 2a: y in R_0 to w in B \ S_B
    y = oR + t - 1
    wB = oBg + a_anc
    phi = [0] * nH
    idxP = 0
    for i in range(k):
        phi[oA + i] = oP + idxP
        idxP += 1
    for i in range(k):
        phi[oB + i] = oP + idxP
        idxP += 1
    for i in range(v):
        phi[oV + i] = oP + idxP
        idxP += 1
    phi[oz] = y
    for i in range(u - 1):
        phi[oU + i] = oBg + i
    phi[oU + u - 1] = wB
    for i in range(c):
        phi[oC + i] = oBg + u + i
    for i in range(r - k):
        phi[oA + k + i] = oQ[0] + i
        phi[oB + k + i] = oQ[1] + i
    for i in range(d):
        phi[oD + i] = oQ[2] + i
    if not check_subgraph_iso(adjH, adjG, phi, y, wB):
        return False, "Type2a"

    # Type 2b: y in R_0 to w in Q_0 \ S_0
    wQ = oQ[0] + a_bulk
    phi = [0] * nH
    idxP = 0
    for i in range(u):
        phi[oU + i] = oP + idxP
        idxP += 1
    for i in range(v):
        phi[oV + i] = oP + idxP
        idxP += 1
    phi[oB] = oP + idxP
    phi[oz] = y
    for i in range(r):
        phi[oA + i] = oBg + i
    for i in range(k - 1):
        phi[oB + 1 + i] = oQ[0] + i
    for i in range(r - k):
        phi[oB + k + i] = oQ[0] + (k - 1) + i
    for i in range(c):
        phi[oC + i] = oQ[1] + i
    for i in range(d):
        phi[oD + i] = oQ[2] + i
    if not check_subgraph_iso(adjH, adjG, phi, y, wQ):
        return False, "Type2b"

    # Type 3 (Regime 2 only): uv inside independent set I = R_0[k_core .. t-1]
    if t > k_core:
        u_e = oR + k_core
        v_e = oR + k_core + 1
        w_z = oR + k_core + 2
        phi = [0] * nH
        idxP = 0
        for i in range(u):
            phi[oU + i] = oP + idxP
            idxP += 1
        phi[oA] = oP + idxP
        idxP += 1
        phi[oA + 1] = oP + idxP
        idxP += 1
        phi[oB] = oP + idxP
        idxP += 1
        phi[oB + 1] = oP + idxP
        idxP += 1
        v_in_P = 2 * k - 5
        for i in range(v_in_P):
            phi[oV + i] = oP + idxP
            idxP += 1
        idxK = 0
        for i in range(v_in_P, v):
            phi[oV + i] = oR + idxK
            idxK += 1
        d_in_K = d - a_anc - 2
        for i in range(d_in_K):
            phi[oD + i] = oR + idxK
            idxK += 1
        phi[oD + d_in_K] = u_e
        phi[oD + d_in_K + 1] = v_e
        for i in range(a_anc):
            phi[oD + d_in_K + 2 + i] = oBg + i
        phi[oz] = w_z
        for i in range(k - 2):
            phi[oA + 2 + i] = oQ[0] + i
            phi[oB + 2 + i] = oQ[1] + i
        for i in range(r - k):
            phi[oA + k + i] = oQ[0] + (k - 2) + i
            phi[oB + k + i] = oQ[1] + (k - 2) + i
        for i in range(c):
            phi[oC + i] = oQ[2] + i
        if not check_subgraph_iso(adjH, adjG, phi, u_e, v_e):
            return False, "Type3"

    # Exact closed-form edge count check
    e_act = count_edges(adjG)
    e_ind = ((t - k_core) * (t - k_core - 1)) // 2
    e_r0 = (t * (t - 1)) // 2 - e_ind
    e_exp = (
        (s * (s - 1)) // 2
        + s * ((m + 1) * r + t)
        + (m + 1) * ((r * (r - 1)) // 2)
        + t * a_anc
        + m * t * a_bulk
        + e_r0
    )
    if e_act != e_exp:
        return False, "EdgeCount"
    return True, "OK"


def main():
    neg = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        if sys.argv[2] == "1":
            neg = 1
        elif sys.argv[2] == "2":
            neg = 2
        elif sys.argv[2] == "3":
            neg = 3
        else:
            print("ERROR: invalid --negative mode")
            sys.exit(1)
    elif len(sys.argv) != 1:
        print("USAGE: verify_anchor_clique_families.py [--negative 1|2|3]")
        sys.exit(1)

    if neg == 1:
        # Negative control 1: Regime 1 at t = r - 4k + 6 = 22 on H_{3,28} MUST NOT be H-free
        hits = count_anchor_embeddings(3, 28, 22, 4, 1, False, 22)
        print("NEG1_H3_28_REGIME1_T22_HITS=" + str(hits))
        if hits == 0:
            print("FAIL: negative control 1 unexpectedly passed")
            sys.exit(0)
        print("NEG1_EXPECTED_FAILURE_DETECTED")
        sys.exit(1)

    if neg == 2:
        # Negative control 2: Regime 2 at k_core = 20 (too large by 1) on H_{3,28} MUST NOT be H-free
        hits = count_anchor_embeddings(3, 28, 27, 4, 1, True, 20)
        print("NEG2_H3_28_REGIME2_KC20_HITS=" + str(hits))
        if hits == 0:
            print("FAIL: negative control 2 unexpectedly passed")
            sys.exit(0)
        print("NEG2_EXPECTED_FAILURE_DETECTED")
        sys.exit(1)

    if neg == 3:
        # Negative control 3: Anchor subset too small (a_anc = 2k - 3 = 3) MUST fail Type 2a saturation
        ok, tag = verify_all_nonedge_types(3, 28, 4, 1, 1, 3, 1)
        print("NEG3_H3_28_AANC3_SAT_OK=" + str(ok) + " TAG=" + tag)
        if ok:
            print("FAIL: negative control 3 unexpectedly passed")
            sys.exit(0)
        print("NEG3_EXPECTED_FAILURE_DETECTED")
        sys.exit(1)

    targets = [
        ("H_{3,28}=H_{111}", 3, 28),
        ("H_{4,36}", 4, 36),
    ]

    for name, k, r in targets:
        s, u, v, c, d, sizesC, adjC = build_H_classes(k, r)
        nH, s2, u2, v2, c2, d2, oA, oB, oC, oD, oU, oV, oz, offsets, sizesH, adjH = build_H_adj(k, r)
        if not verify_equitable_partition(offsets, sizesH, adjH, adjC):
            print("FAIL: equitable partition mismatch for " + name)
            sys.exit(1)

        a_anc = 2 * k - 2
        a_bulk = k - 2
        t_crit = r - 4 * k + 5
        k_core = r - 4 * k + 3

        # 1. Exact H-freeness certification for ALL 1 <= t <= r - 1
        #    (Regime 1 at t_crit certifies all 1 <= t <= t_crit by induced-subgraph monotonicity;
        #     Regime 2 at r - 1 certifies all t_crit + 1 <= t <= r - 1 by induced-subgraph monotonicity.)
        h_r1 = count_anchor_embeddings(k, r, t_crit, a_anc, a_bulk, False, t_crit)
        h_r2 = count_anchor_embeddings(k, r, r - 1, a_anc, a_bulk, True, k_core)
        if h_r1 != 0 or h_r2 != 0:
            print("FAIL: H-freeness failed for " + name + " r1=" + str(h_r1) + " r2=" + str(h_r2))
            sys.exit(1)

        # 2. Exact vertex-level saturation isomorphism for ALL non-edge types
        for lbl, t_val, kc_val in [
            ("R1_t1", 1, 1),
            ("R1_tcrit", t_crit, t_crit),
            ("R2_tmin", t_crit + 1, k_core),
            ("R2_tmax", r - 1, k_core),
        ]:
            ok, tag = verify_all_nonedge_types(k, r, 4, t_val, kc_val, a_anc, a_bulk)
            if not ok:
                print("FAIL: saturation " + name + " " + lbl + " failed at " + tag)
                sys.exit(1)

        # 3. Exact rational asymptotic slopes (pure integer arithmetic)
        #    liminf = (r + 2s - 1)/2
        #    slope(t) = (r + 2s - 1)/2 + t*(k - 2)/r
        base_num = r + 2 * s - 1
        base_den = 2
        # t = 1 excess = (k - 2)/r
        g1 = gcd_int(a_bulk, r)
        ex1_num = a_bulk // g1
        ex1_den = r // g1
        # t = 1 total slope
        tot1_num = base_num * r + 2 * a_bulk
        tot1_den = 2 * r
        gt1 = gcd_int(tot1_num, tot1_den)
        tot1_num //= gt1
        tot1_den //= gt1
        # t = r - 1 max excess = (r - 1)*(k - 2)/r
        exm_num = (r - 1) * a_bulk
        exm_den = r
        gm = gcd_int(exm_num, exm_den)
        exm_num //= gm
        exm_den //= gm
        # t = r - 1 total limsup
        totm_num = base_num * r + 2 * (r - 1) * a_bulk
        totm_den = 2 * r
        gtm = gcd_int(totm_num, totm_den)
        totm_num //= gtm
        totm_den //= gtm

        print(
            "PASS "
            + name
            + " |V(H)|="
            + str(nH)
            + " a_anc="
            + str(a_anc)
            + " a_bulk="
            + str(a_bulk)
            + " R1=[1.."
            + str(t_crit)
            + "] R2=["
            + str(t_crit + 1)
            + ".."
            + str(r - 1)
            + "] k_core="
            + str(k_core)
            + " H_FREE=(0,0) SAT=ALL_5_TYPES"
            + " t1_excess="
            + str(ex1_num)
            + "/"
            + str(ex1_den)
            + " t1_slope="
            + str(tot1_num)
            + "/"
            + str(tot1_den)
            + " max_excess="
            + str(exm_num)
            + "/"
            + str(exm_den)
            + " limsup="
            + str(totm_num)
            + "/"
            + str(totm_den)
        )

    print("ALL_CHECKS_PASSED_6ZERO")


if __name__ == "__main__":
    main()
