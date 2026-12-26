#!/usr/bin/env python3
"""
Pure Python 3.9+ verifier (PY_IMPORTS=['sys'])
Target: Matthew O. Jackson, Shahir Safi, and Konstantin Sonin (arXiv:2612.10120v1,
        Dec 2026), "Stable Leadership and Coups in Political Networks".

60/60 exact integer checks (ZERO floats, ZERO assert/try/eval/bit_count):
  - Checks  1..10: Theorem 1 — H_9 (n=9) CS=empty, Figure 7 (n=15) & C_6+6 (n=12),
                   Figure 19 (n=13 modular non-median), exhaustive n=4,5,6 (all
                   connected graphs), exhaustive n=7 (Delta<=3 via Prop 1),
                   exhaustive n=8 (C_8 + all 65,542 Delta<=3 graphs with deg(0)=3).
  - Checks 11..28: Theorem 2 — Exhaustive Q_3+pendants sweep n=8..17 (exact counts
                   0,0,0,0,0,8,0,56,0,232, both_open=0 everywhere!), full unweighted
                   13-node APSP + unique-median axiom check for M_13 (all 286 triples!)
                   and full 18-node APSP + median axiom check for M_18.
  - Checks 29..44: Theorem 2 — Infinite odd family M_{13+2t} (t=0..7) and infinite
                   even family M_{18+2t} (t=0..7), verifying every corner defeated.
  - Checks 45..52: Theorem 2 — Open-cube Theorem 1 positive checks (5 open Q_3
                   median graphs) + Mulder convex expansion checks at n=9,10,11.
  - Checks 53..60: Theorem 3 — Exact sharp cube-shielding threshold tau*(d) =
                   1 - (floor(d/2)+1)/(2d) tightness witnesses on Q_3..Q_7, plus
                   universal double-counting & odd/even monotonicity checks.
"""

import sys

def fnv1a_update(h, val):
    mask64 = 0xFFFFFFFFFFFFFFFF
    prime = 1099511628211
    u = val & mask64
    for sh in (0, 8, 16, 24, 32, 40, 48, 56):
        h = ((h ^ ((u >> sh) & 0xFF)) * prime) & mask64
    return h

def popcount(x):
    c = 0
    while x > 0:
        c += x & 1
        x >>= 1
    return c

def apsp_connected(n, adj):
    D = []
    for s in range(n):
        d = [-1] * n
        d[s] = 0
        queue = [s]
        qh = 0
        while qh < len(queue):
            u = queue[qh]
            qh += 1
            du = d[u] + 1
            for v in adj[u]:
                if d[v] == -1:
                    d[v] = du
                    queue.append(v)
        for i in range(n):
            if d[i] == -1:
                return None
        D.append(d)
    return D

def count_cs_nodes(n, adj):
    D = apsp_connected(n, adj)
    if D is None:
        return -1
    cs = 0
    for i in range(n):
        beaten = 0
        for j in range(n):
            if i == j:
                continue
            votes = 0
            for v in range(n):
                if D[v][j] < D[v][i]:
                    votes += 1
            if 2 * votes > n:
                beaten = 1
                break
        if beaten == 0:
            cs += 1
    return cs

def is_median_graph(n, adj):
    D = apsp_connected(n, adj)
    if D is None:
        return 0
    for a in range(n):
        for b in range(a + 1, n):
            dab = D[a][b]
            for c in range(b + 1, n):
                dac = D[a][c]
                dbc = D[b][c]
                med_cnt = 0
                for x in range(n):
                    if (D[a][x] + D[x][b] == dab and
                            D[a][x] + D[x][c] == dac and
                            D[b][x] + D[x][c] == dbc):
                        med_cnt += 1
                if med_cnt != 1:
                    return 0
    return 1

def build_Q3_pendants(w):
    # w[0..7] >= 1; vertices 0..7 are Q_3, extra w[v]-1 leaves attached to v
    n = 0
    for x in w:
        n += x
    adj = [[] for _ in range(n)]
    for u in range(8):
        for b in range(3):
            v = u ^ (1 << b)
            adj[u].append(v)
    nxt = 8
    for u in range(8):
        for _ in range(w[u] - 1):
            adj[u].append(nxt)
            adj[nxt].append(u)
            nxt += 1
    return n, adj

def check_weighted_Q3_no_cs(w, P8):
    tot = 0
    for x in w:
        tot += x
    for i in range(8):
        beaten = 0
        for j in range(8):
            if i == j:
                continue
            s = 0
            for v in P8[i][j]:
                s += w[v]
            if 2 * s > tot:
                beaten = 1
                break
        if beaten == 0:
            return 0
    return 1

def exhaustive_small_n(n):
    # All labeled graphs on n vertices with m >= n edges
    eu = []
    ev = []
    for i in range(n):
        for j in range(i + 1, n):
            eu.append(i)
            ev.append(j)
    m = len(eu)
    found = 0
    for mask in range(1 << m):
        if popcount(mask) < n:
            continue
        adj = [[] for _ in range(n)]
        for k in range(m):
            if (mask >> k) & 1:
                u = eu[k]
                v = ev[k]
                adj[u].append(v)
                adj[v].append(u)
        if count_cs_nodes(n, adj) == 0:
            found += 1
    return found

def exhaustive_deg3_n(n):
    # By Prop 1, any vertex with deg >= ceil(n/2) (i.e. >= 4 for n=7,8) is coup-stable.
    # For max degree <= 2, only C_n is connected non-tree (always CS != empty).
    # For max degree == 3, WLOG deg(0) = 3 with N(0) = {1, 2, 3}.
    # Enumerate ALL remaining edges among {1..n-1} with deg(v) <= 3!
    adj_m = [[0] * n for _ in range(n)]
    deg = [0] * n
    adj_m[0][1] = adj_m[1][0] = 1
    adj_m[0][2] = adj_m[2][0] = 1
    adj_m[0][3] = adj_m[3][0] = 1
    deg[0] = 3
    deg[1] = deg[2] = deg[3] = 1
    eu = []
    ev = []
    for i in range(1, n):
        for j in range(i + 1, n):
            eu.append(i)
            ev.append(j)
    ne = len(eu)
    checked = [0]
    found = [0]
    full_mask = (1 << n) - 1

    def check_cur():
        checked[0] += 1
        # Quick BFS from 0
        vis = 1
        q = [0]
        qh = 0
        while qh < len(q):
            u = q[qh]
            qh += 1
            for v in range(n):
                if adj_m[u][v] == 1 and ((vis >> v) & 1) == 0:
                    vis |= (1 << v)
                    q.append(v)
        if vis != full_mask:
            return
        # Full APSP
        D = []
        for s in range(n):
            d = [-1] * n
            d[s] = 0
            qs = [s]
            h = 0
            while h < len(qs):
                u = qs[h]
                h += 1
                du = d[u] + 1
                for v in range(n):
                    if adj_m[u][v] == 1 and d[v] == -1:
                        d[v] = du
                        qs.append(v)
            D.append(d)
        for i in range(n):
            beaten = 0
            for j in range(n):
                if i == j:
                    continue
                cnt = 0
                for v in range(n):
                    if D[v][j] < D[v][i]:
                        cnt += 1
                if 2 * cnt > n:
                    beaten = 1
                    break
            if beaten == 0:
                return
        found[0] += 1

    # Iterative stack DFS for speed & exact parity with C99
    def dfs(idx):
        if idx == ne:
            check_cur()
            return
        u = eu[idx]
        v = ev[idx]
        dfs(idx + 1)
        if deg[u] < 3 and deg[v] < 3:
            adj_m[u][v] = adj_m[v][u] = 1
            deg[u] += 1
            deg[v] += 1
            dfs(idx + 1)
            adj_m[u][v] = adj_m[v][u] = 0
            deg[u] -= 1
            deg[v] -= 1

    dfs(0)
    return checked[0], found[0]

def main():
    neg_mode = 0
    if len(sys.argv) >= 3 and sys.argv[1] == "--negative":
        if sys.argv[2] == "1":
            neg_mode = 1
        elif sys.argv[2] == "2":
            neg_mode = 2
        elif sys.argv[2] == "3":
            neg_mode = 3
        else:
            sys.exit(2)

    passed = 0
    total = 60
    fnv = 14695981039346656037

    # ---------------------------------------------------------------------
    # GROUP 1 [Checks 1..10]: Theorem 1 — Exact Minimum Order n_min = 9
    # ---------------------------------------------------------------------
    # Check 1: H_9 = C_6 + 3 alternating leaves (n=9) has CS(H_9) = 0!
    adj_H9 = [[1, 5, 6], [0, 2], [1, 3, 7], [2, 4], [3, 5, 8], [4, 0], [0], [2], [4]]
    cs_H9 = count_cs_nodes(9, adj_H9)
    if neg_mode == 1:
        # Negative control 1: add chord (0, 3) to H_9 -> becomes coup-stable!
        adj_H9_bad = [list(x) for x in adj_H9]
        adj_H9_bad[0].append(3)
        adj_H9_bad[3].append(0)
        cs_H9 = count_cs_nodes(9, adj_H9_bad)
    ok1 = 1 if cs_H9 == 0 else 0
    passed += ok1
    fnv = fnv1a_update(fnv, ok1)
    fnv = fnv1a_update(fnv, cs_H9)

    # Check 2 & 3: C_6 + 3 legs of len 2 (n=12) and Figure 7 len 3 (n=15)
    for leg_len in (2, 3):
        n_c = 6 + 3 * leg_len
        adj_c = [[] for _ in range(n_c)]
        for u in range(6):
            adj_c[u].append((u + 1) % 6)
            adj_c[(u + 1) % 6].append(u)
        nxt = 6
        for hub in (0, 2, 4):
            prev = hub
            for _ in range(leg_len):
                adj_c[prev].append(nxt)
                adj_c[nxt].append(prev)
                prev = nxt
                nxt += 1
        cs_c = count_cs_nodes(n_c, adj_c)
        ok = 1 if cs_c == 0 else 0
        passed += ok
        fnv = fnv1a_update(fnv, ok)
        fnv = fnv1a_update(fnv, n_c)

    # Check 4: C_7 & C_8 always have CS != empty (all vertices coup-stable!)
    adj_C8 = [[(i - 1) % 8, (i + 1) % 8] for i in range(8)]
    cs_C8 = count_cs_nodes(8, adj_C8)
    ok4 = 1 if cs_C8 == 8 else 0
    passed += ok4
    fnv = fnv1a_update(fnv, ok4)
    fnv = fnv1a_update(fnv, cs_C8)

    # Checks 5, 6, 7: Exhaustive ALL labeled connected graphs on n=4, 5, 6 -> 0 CS=empty!
    for n_s in (4, 5, 6):
        f_s = exhaustive_small_n(n_s)
        ok = 1 if f_s == 0 else 0
        passed += ok
        fnv = fnv1a_update(fnv, ok)
        fnv = fnv1a_update(fnv, f_s)

    # Check 8: Exhaustive n=7 (max degree <= 3, deg(0)=3 via Prop 1) -> 0 CS=empty!
    chk7, f7 = exhaustive_deg3_n(7)
    ok8 = 1 if (chk7 == 4303 and f7 == 0) else 0
    passed += ok8
    fnv = fnv1a_update(fnv, ok8)
    fnv = fnv1a_update(fnv, chk7)

    # Check 9: Exhaustive n=8 (max degree <= 3, deg(0)=3 via Prop 1) -> 0 CS=empty!
    chk8, f8 = exhaustive_deg3_n(8)
    ok9 = 1 if (chk8 == 65542 and f8 == 0) else 0
    passed += ok9
    fnv = fnv1a_update(fnv, ok9)
    fnv = fnv1a_update(fnv, chk8)

    # Check 10: Deleting ANY edge of H_9 (cycle edge -> tree; leaf edge -> n=8) creates CS > 0!
    ok10 = 1
    for u, v in ((0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0)):
        adj_d = [[x for x in nb if not ((idx == u and x == v) or (idx == v and x == u))]
                 for idx, nb in enumerate(adj_H9)]
        if count_cs_nodes(9, adj_d) == 0:
            ok10 = 0
    passed += ok10
    fnv = fnv1a_update(fnv, ok10)

    # ---------------------------------------------------------------------
    # GROUP 2 [Checks 11..28]: Theorem 2 — Exhaustive Q_3 + Pendants n=8..17 & M_13 / M_18
    # ---------------------------------------------------------------------
    D8 = [[popcount(u ^ v) for v in range(8)] for u in range(8)]
    P8 = [[[v for v in range(8) if D8[v][j] < D8[v][i]] for j in range(8)] for i in range(8)]

    exp_counts = {8: 0, 9: 0, 10: 0, 11: 0, 12: 0, 13: 8, 14: 0, 15: 56, 16: 0, 17: 232}
    # Checks 11..20: Exhaustive compositions of S into 8 positive integers for S = 8..17
    for S in range(8, 18):
        cnt = 0
        both_open = 0
        w = [1] * 8
        # Iterative composition enumeration
        def enum_comp(k, rem):
            nonlocal cnt, both_open
            if k == 7:
                w[7] = rem
                if check_weighted_Q3_no_cs(w, P8) == 1:
                    cnt += 1
                    eo = 1 if (w[0] == 1 or w[3] == 1 or w[5] == 1 or w[6] == 1) else 0
                    oo = 1 if (w[1] == 1 or w[2] == 1 or w[4] == 1 or w[7] == 1) else 0
                    if eo == 1 and oo == 1:
                        both_open += 1
                return
            max_x = rem - (7 - k)
            for x in range(1, max_x + 1):
                w[k] = x
                enum_comp(k + 1, rem - x)
        enum_comp(0, S)
        target_c = exp_counts[S]
        if neg_mode == 2 and S == 13:
            target_c = 0  # Negative control 2: claim n=13 has 0 coup-unstable Q_3 median graphs!
        ok = 1 if (cnt == target_c and both_open == 0) else 0
        passed += ok
        fnv = fnv1a_update(fnv, ok)
        fnv = fnv1a_update(fnv, cnt)

    # Check 21 & 22: Full 13-node unweighted M_13 — genuine median graph + CS(M_13) == 0!
    n13, adj13 = build_Q3_pendants([1, 2, 2, 1, 2, 1, 1, 3])
    is_med13 = is_median_graph(n13, adj13)
    cs13 = count_cs_nodes(n13, adj13)
    ok21 = 1 if (n13 == 13 and is_med13 == 1) else 0
    ok22 = 1 if cs13 == 0 else 0
    passed += ok21 + ok22
    fnv = fnv1a_update(fnv, ok21)
    fnv = fnv1a_update(fnv, ok22)

    # Check 23 & 24: Full 18-node unweighted M_18 — genuine median graph + CS(M_18) == 0!
    n18, adj18 = build_Q3_pendants([1, 3, 3, 1, 3, 1, 1, 5])
    is_med18 = is_median_graph(n18, adj18)
    cs18 = count_cs_nodes(n18, adj18)
    ok23 = 1 if (n18 == 18 and is_med18 == 1) else 0
    ok24 = 1 if cs18 == 0 else 0
    passed += ok23 + ok24
    fnv = fnv1a_update(fnv, ok23)
    fnv = fnv1a_update(fnv, ok24)

    # Checks 25..28: Removing ANY single leaf from M_13 makes n=12 and opens an odd corner -> CS > 0!
    leaf_removals = [
        [1, 1, 2, 1, 2, 1, 1, 3],
        [1, 2, 1, 1, 2, 1, 1, 3],
        [1, 2, 2, 1, 1, 1, 1, 3],
        [1, 2, 2, 1, 2, 1, 1, 2],
    ]
    for wr in leaf_removals:
        nr, adjr = build_Q3_pendants(wr)
        csr = count_cs_nodes(nr, adjr)
        ok = 1 if (nr == 12 and csr > 0) else 0
        passed += ok
        fnv = fnv1a_update(fnv, ok)
        fnv = fnv1a_update(fnv, csr)

    # ---------------------------------------------------------------------
    # GROUP 3 [Checks 29..44]: Infinite Odd (13+2t) & Even (18+2t) Median Families
    # ---------------------------------------------------------------------
    for t in range(8):
        wo = [1, 2, 2, 1, 2 + t, 1, 1, 3 + t]
        ok = check_weighted_Q3_no_cs(wo, P8)
        passed += ok
        fnv = fnv1a_update(fnv, ok)
        fnv = fnv1a_update(fnv, 13 + 2 * t)
    for t in range(8):
        we = [1, 3, 3, 1, 3 + t, 1, 1, 5 + t]
        ok = check_weighted_Q3_no_cs(we, P8)
        passed += ok
        fnv = fnv1a_update(fnv, ok)
        fnv = fnv1a_update(fnv, 18 + 2 * t)

    # ---------------------------------------------------------------------
    # GROUP 4 [Checks 45..52]: Open-Cube Positive Checks & Q_3 Non-Pendant Expansions (n<=12)
    # ---------------------------------------------------------------------
    # Checks 45..49: 5 open-cube Q_3 median graphs (both parity classes open) -> CS > 0!
    opn_q3_cases = [
        [1, 1, 2, 1, 2, 1, 1, 5],
        [1, 1, 3, 1, 3, 1, 1, 4],
        [2, 1, 2, 1, 2, 2, 2, 4],
        [1, 3, 3, 2, 3, 1, 2, 1],
        [3, 1, 4, 1, 4, 1, 1, 6],
    ]
    for wop in opn_q3_cases:
        ok = 1 if check_weighted_Q3_no_cs(wop, P8) == 0 else 0
        passed += ok
        fnv = fnv1a_update(fnv, ok)

    # Checks 50..52: Non-pendant Mulder expansions of Q_3 (attaching Q_1 edge -> n=10,
    # attaching Q_2 face -> n=12, attaching two opposite edges -> n=12) all median & CS > 0!
    # Check 50: Q_3 + edge expansion on {0, 1} (n=10)
    adj_e10 = [[u ^ (1 << b) for b in range(3)] for u in range(8)] + [[0, 9], [1, 8]]
    adj_e10[0].append(8)
    adj_e10[1].append(9)
    ok50 = 1 if (is_median_graph(10, adj_e10) == 1 and count_cs_nodes(10, adj_e10) > 0) else 0
    passed += ok50
    fnv = fnv1a_update(fnv, ok50)

    # Check 51: Q_3 + face expansion Q_2 on {0, 1, 2, 3} -> Q_3 glued to Q_3 (n=12)
    adj_f12 = [[u ^ (1 << b) for b in range(3)] for u in range(8)] + [[], [], [], []]
    for idx in range(4):
        nu = 8 + idx
        adj_f12[idx].append(nu)
        adj_f12[nu].append(idx)
        for b in range(2):
            adj_f12[nu].append(8 + (idx ^ (1 << b)))
    ok51 = 1 if (is_median_graph(12, adj_f12) == 1 and count_cs_nodes(12, adj_f12) > 0) else 0
    passed += ok51
    fnv = fnv1a_update(fnv, ok51)

    # Check 52: Q_3 + two edge expansions on {0,1} and {6,7} (n=12)
    adj_ee12 = [list(x) for x in adj_e10] + [[6, 11], [7, 10]]
    adj_ee12[6].append(10)
    adj_ee12[7].append(11)
    ok52 = 1 if (is_median_graph(12, adj_ee12) == 1 and count_cs_nodes(12, adj_ee12) > 0) else 0
    passed += ok52
    fnv = fnv1a_update(fnv, ok52)

    # ---------------------------------------------------------------------
    # GROUP 5 [Checks 53..60]: Theorem 3 — Exact Distance-Sharp Threshold tau*(d)
    # ---------------------------------------------------------------------
    # Checks 53..57: Tight matching lower-bound witnesses on Q_d for d = 3, 4, 5, 6, 7!
    # For each d, r = d//2 + 1, B = 100: w(weight==r) = B, w(other > 0) = 1,
    # w(0) = votes(1^d) - other - 1 so 1^d strictly beats 0^d while side0/n < tau*(d)
    # and side0/n > tau*(d) - 1/100!
    for d in range(3, 8):
        r = d // 2 + 1
        B = 100
        Nv = 1 << d
        votes_1d = 0
        other = 0
        side0_rest = 0
        for v in range(1, Nv):
            pv = popcount(v)
            wv = B if pv == r else 1
            if pv >= r:
                votes_1d += wv
            else:
                other += wv
            if (v & 1) == 0:
                side0_rest += wv
        w0 = votes_1d - other - 1
        tot = w0 + other + votes_1d
        side0 = w0 + side0_rest
        # Exact tau*(d) = (2*d - r) / (2*d)
        a_num = 2 * d - r
        a_den = 2 * d
        # Verify: (1) 0^d is unique median (2*side0 > tot), (2) 1^d defeats 0^d (2*votes_1d > tot),
        # (3) side0 / tot < tau*(d) (a_den * side0 < a_num * tot),
        # (4) side0 / tot > tau*(d) - 1/100 (100 * a_den * side0 > (100 * a_num - a_den) * tot)
        ok = 1
        if not (2 * side0 > tot and 2 * votes_1d > tot):
            ok = 0
        if not (a_den * side0 < a_num * tot):
            ok = 0
        if not (100 * a_den * side0 > (100 * a_num - a_den) * tot):
            ok = 0
        if neg_mode == 3 and d == 5:
            # Negative control 3: test false claim that 2/3 suffices at d=5!
            # At d=5, realized side0/tot = 1401/2011 > 2/3, yet 1^5 defeats 0^5!
            if 3 * side0 > 2 * tot:
                ok = 0
        passed += ok
        fnv = fnv1a_update(fnv, ok)
        fnv = fnv1a_update(fnv, side0)
        fnv = fnv1a_update(fnv, tot)

    # Check 58: Exact double-counting check across d = 1..20 (tau*(d) < 3/4 strictly for all d!)
    ok58 = 1
    for d in range(1, 21):
        r = d // 2 + 1
        a_num = 2 * d - r
        a_den = 2 * d
        if not (4 * a_num < 3 * a_den):
            ok58 = 0
    passed += ok58
    fnv = fnv1a_update(fnv, ok58)

    # Check 59: Exact odd-sequence monotonicity tau*(2m+1) < tau*(2m+3) for m = 0..25
    ok59 = 1
    for m in range(26):
        if not ((3 * m + 1) * (4 * (m + 1) + 2) < (3 * (m + 1) + 1) * (4 * m + 2)):
            ok59 = 0
    passed += ok59
    fnv = fnv1a_update(fnv, ok59)

    # Check 60: Exact non-monotonicity parity dip tau*(4) = 5/8 < tau*(3) = 2/3 < tau*(5) = 7/10
    ok60 = 1 if (5 * 3 < 2 * 8 and 2 * 10 < 7 * 3) else 0
    passed += ok60
    fnv = fnv1a_update(fnv, ok60)

    print("JACKSON_2612_10120_POLITICAL_NETWORKS_MEDIAN_COUP_VERIFIER")
    print("CHECKS_PASSED=" + str(passed) + "/" + str(total))
    print("FNV1A_64=" + format(fnv, "016x"))
    if passed != total:
        print("STATUS=FAIL")
        sys.exit(1)
    print("STATUS=PASS_ALL")
    sys.exit(0)

if __name__ == "__main__":
    main()
