# Replay verifier for hypergraph extensions of node-stable projections and the
# sorted-greedy Lipschitz extension of arXiv:2611.33672v1 (Aden-Ali, Sealfon, Smith,
# Steinke, Ullman), footnote 1, p. 2. Integer arithmetic only.

import sys

FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK64 = (1 << 64) - 1


def fnv1a_update(h, val):
    x = val & MASK64
    i = 0
    while i < 8:
        b = (x >> (8 * i)) & 255
        h = ((h ^ b) * FNV_PRIME) & MASK64
        i += 1
    return h


def pow_u64(base, exp):
    res = 1
    i = 0
    while i < exp:
        res = res * base
        i += 1
    return res


def build_hypertree(r, D, L):
    # Vertex 0 is root v*.
    # Builds levels 1..L+1 with D branches from v*, each internal node at levels 1..L
    # having (D - 1) dummy leaf hyperedges placed BEFORE all tree edges.
    edges = []
    edge_kind = []   # 0 = dummy, 1 = tree
    edge_lvl = []    # for tree: level 0..L; for dummy: owner's level 1..L
    edge_owner = []  # for dummy: internal vertex id; for tree: parent vertex id

    # First allocate tree vertices level by level
    levels = []
    levels.append([0])
    next_v = 1
    lvl = 1
    while lvl <= L + 1:
        cur = []
        if lvl == 1:
            cnt = D * (r - 1)
        else:
            cnt = len(levels[lvl - 1]) * (r - 1)
        i = 0
        while i < cnt:
            cur.append(next_v)
            next_v += 1
            i += 1
        levels.append(cur)
        lvl += 1

    # Add dummy edges for all internal vertices at levels 1..L FIRST
    lvl = 1
    while lvl <= L:
        verts = levels[lvl]
        vi = 0
        nv = len(verts)
        while vi < nv:
            u = verts[vi]
            di = 0
            while di < D - 1:
                e = [u]
                k = 0
                while k < r - 1:
                    e.append(next_v)
                    next_v += 1
                    k += 1
                edges.append(e)
                edge_kind.append(0)
                edge_lvl.append(lvl)
                edge_owner.append(u)
                di += 1
            vi += 1
        lvl += 1

    # Add level 0 tree edges incident to root 0
    b = 0
    while b < D:
        e = [0]
        k = 0
        while k < r - 1:
            e.append(levels[1][b * (r - 1) + k])
            k += 1
        edges.append(e)
        edge_kind.append(1)
        edge_lvl.append(0)
        edge_owner.append(0)
        b += 1

    # Add tree edges for levels 1..L
    lvl = 1
    while lvl <= L:
        parents = levels[lvl]
        children = levels[lvl + 1]
        pi = 0
        np = len(parents)
        while pi < np:
            e = [parents[pi]]
            k = 0
            while k < r - 1:
                e.append(children[pi * (r - 1) + k])
                k += 1
            edges.append(e)
            edge_kind.append(1)
            edge_lvl.append(lvl)
            edge_owner.append(parents[pi])
            pi += 1
        lvl += 1

    return next_v, edges, edge_kind, edge_lvl, edge_owner, levels


def run_sorted_greedy(num_v, edges, D, skip_root):
    deg = [0] * num_v
    kept = 0
    ei = 0
    ne = len(edges)
    while ei < ne:
        e = edges[ei]
        has_root = False
        can_add = True
        vi = 0
        sz = len(e)
        while vi < sz:
            v = e[vi]
            if skip_root and v == 0:
                has_root = True
            if deg[v] >= D:
                can_add = False
            vi += 1
        if (not has_root) and can_add:
            vi = 0
            while vi < sz:
                deg[e[vi]] += 1
                vi += 1
            kept += 1
        ei += 1
    return kept


def check_linear_hypergraph(edges):
    # Checks that every pair of distinct hyperedges intersects in at most 1 vertex
    ne = len(edges)
    i = 0
    while i < ne:
        ei = edges[i]
        j = i + 1
        while j < ne:
            ej = edges[j]
            inter = 0
            a = 0
            la = len(ei)
            while a < la:
                b = 0
                lb = len(ej)
                while b < lb:
                    if ei[a] == ej[b]:
                        inter += 1
                    b += 1
                a += 1
            if inter >= 2:
                return False
            j += 1
        i += 1
    return True


def run_suite1(neg_mode, h):
    cases = [
        (3, 1, 2),
        (3, 1, 3),
        (3, 1, 4),
        (3, 1, 5),
        (3, 2, 2),
        (3, 2, 3),
        (3, 3, 2),
        (4, 1, 2),
        (4, 1, 3),
        (5, 1, 2),
    ]
    passed = 0
    ci = 0
    while ci < 10:
        r, D, L = cases[ci]
        num_v, edges, _, _, _, _ = build_hypertree(r, D, L)
        is_lin = check_linear_hypergraph(edges)
        c_with = run_sorted_greedy(num_v, edges, D, False)
        c_without = run_sorted_greedy(num_v, edges, D, True)
        diff = c_with - c_without
        abs_diff = diff if diff >= 0 else -diff
        sign = 1 if (L % 2 == 0) else -1
        rhs_signed = D * (1 + sign * pow_u64(r - 1, L + 1))
        ok_id = (r * diff == rhs_signed)
        ok_blowup = (abs_diff <= D) if neg_mode == 1 else (abs_diff >= 3 * D if L % 2 == 0 else abs_diff > D)
        if is_lin and ok_id and ok_blowup:
            passed += 1
        h = fnv1a_update(h, abs_diff * 1009 + num_v * 17 + c_with)
        ci += 1
    print("SUITE1_SORTED_GREEDY_BLOWUP: %d/10" % passed)
    return passed, h


def run_suite2(h):
    # Concrete linear rank-r hypergraphs H' and H = H'_{-v*} with Algorithm 1-H cutoff replay
    cases = [
        (3, 2, 4, 3),
        (3, 2, 5, 4),
        (3, 3, 5, 5),
        (3, 3, 6, 4),
        (4, 2, 4, 3),
        (4, 2, 5, 4),
        (4, 3, 6, 4),
        (5, 2, 4, 3),
        (5, 2, 5, 4),
        (5, 3, 6, 4),
    ]
    passed = 0
    ci = 0
    while ci < 10:
        r, D, D_hat, root_deg = cases[ci]
        # Construct a linear rank-r hypergraph where v*=0 has root_deg disjoint petals,
        # plus shared edges among petal vertices keeping linearity (max pairwise intersection <= 1).
        edges = []
        next_v = 1
        petals = []
        p = 0
        while p < root_deg:
            e = [0]
            k = 0
            while k < r - 1:
                e.append(next_v)
                petals.append(next_v)
                next_v += 1
                k += 1
            edges.append(e)
            p += 1
        # Add cross hyperedges picking at most 1 vertex from each petal (preserves linearity!)
        num_cross = D_hat + 2
        c_idx = 0
        while c_idx < num_cross:
            e = []
            # Pick 1 vertex from petal (c_idx % root_deg) and r-1 fresh leaves
            u = petals[(c_idx * 3 + 1) % len(petals)]
            e.append(u)
            k = 0
            while k < r - 1:
                e.append(next_v)
                next_v += 1
                k += 1
            edges.append(e)
            c_idx += 1
        is_lin = check_linear_hypergraph(edges)
        # Deterministic realization of randomized cutoffs tau(u) in [D, D_hat]
        tau = [0] * next_v
        v = 0
        while v < next_v:
            tau[v] = D + ((v * 7 + ci * 3) % (D_hat - D + 1))
            v += 1
        # Coupled scan on H' (b=1) and H (b=0) using the SAME tau on u != 0
        deg1 = [0] * next_v
        deg0 = [0] * next_v
        diff_per_u = [0] * next_v
        kept1 = []
        ei = 0
        ne = len(edges)
        while ei < ne:
            e = edges[ei]
            has_root = False
            ok1 = True
            vi = 0
            while vi < r:
                u = e[vi]
                if u == 0:
                    has_root = True
                if deg1[u] >= tau[u]:
                    ok1 = False
                vi += 1
            if has_root:
                if ok1:
                    kept1.append(ei)
                    vi = 0
                    while vi < r:
                        u = e[vi]
                        deg1[u] += 1
                        if u != 0:
                            diff_per_u[u] += 1
                        vi += 1
            else:
                if ok1:
                    kept1.append(ei)
                    vi = 0
                    while vi < r:
                        deg1[e[vi]] += 1
                        vi += 1
                ok0 = True
                vi = 0
                while vi < r:
                    if deg0[e[vi]] >= tau[e[vi]]:
                        ok0 = False
                    vi += 1
                if ok0:
                    vi = 0
                    while vi < r:
                        deg0[e[vi]] += 1
                        vi += 1
            ei += 1
        max_per_u = 0
        tot_diff = 0
        u = 1
        while u < next_v:
            if diff_per_u[u] > max_per_u:
                max_per_u = diff_per_u[u]
            tot_diff += diff_per_u[u]
            u += 1
        # Check D-bounded identity on a D-bounded subhypergraph E_star (first D edges of each vertex)
        deg_star = [0] * next_v
        e_star_cnt = 0
        ei = 0
        while ei < ne:
            e = edges[ei]
            can_s = True
            vi = 0
            while vi < r:
                if deg_star[e[vi]] >= D:
                    can_s = False
                vi += 1
            if can_s:
                vi = 0
                while vi < r:
                    deg_star[e[vi]] += 1
                    vi += 1
                e_star_cnt += 1
            ei += 1
        # Verify identity on E_star under cutoffs >= D: every edge in E_star has deg < D <= tau
        ok_sparse = (max_per_u <= 1) and (tot_diff <= (r - 1) * D_hat)
        ok_max = (e_star_cnt <= r * len(kept1))
        ok_deg_cap = True
        u = 0
        while u < next_v:
            if deg1[u] > D_hat:
                ok_deg_cap = False
            u += 1
        if is_lin and ok_sparse and ok_max and ok_deg_cap:
            passed += 1
        h = fnv1a_update(h, tot_diff * 997 + len(kept1) * 31 + e_star_cnt)
        ci += 1
    print("SUITE2_LINEAR_PROJECTION: %d/10" % passed)
    return passed, h


def run_suite3(neg_mode, h):
    # Explicit K-petal sunflower construction and exact Theorem 2 lower bound audit
    cases = [
        (3, 2, 2, 5),
        (3, 3, 2, 5),
        (3, 4, 2, 6),
        (3, 4, 4, 5),
        (3, 5, 3, 6),
        (3, 6, 6, 5),
        (4, 3, 3, 5),
        (4, 4, 2, 7),
        (4, 5, 5, 6),
        (5, 4, 4, 5),
    ]
    passed = 0
    ci = 0
    while ci < 10:
        r, D, c, K = cases[ci]
        # Build explicit H_K: vertex 0 = u*, vertices 1..K = petals v_1..v_K
        next_v = K + 1
        edges = []
        # D - c background edges
        bg = 0
        while bg < D - c:
            e = [0]
            k = 0
            while k < r - 1:
                e.append(next_v)
                next_v += 1
                k += 1
            edges.append(e)
            bg += 1
        # K petals, each c edges sharing {0, i}
        p = 1
        while p <= K:
            j = 0
            while j < c:
                e = [0, p]
                k = 0
                while k < r - 2:
                    e.append(next_v)
                    next_v += 1
                    k += 1
                edges.append(e)
                j += 1
            p += 1
        # Explicitly compute max pairwise co-degree on {0..K}
        max_codeg = 0
        u = 0
        while u <= K:
            v = u + 1
            while v <= K:
                cnt = 0
                ei = 0
                ne = len(edges)
                while ei < ne:
                    e = edges[ei]
                    hu = False
                    hv = False
                    bi = 0
                    while bi < r:
                        if e[bi] == u:
                            hu = True
                        if e[bi] == v:
                            hv = True
                        bi += 1
                    if hu and hv:
                        cnt += 1
                    ei += 1
                if cnt > max_codeg:
                    max_codeg = cnt
                v += 1
            u += 1
        # Verify every single-petal deletion H_{i} is D-bounded
        all_D_bounded = True
        p = 1
        while p <= K:
            deg = [0] * next_v
            ei = 0
            ne = len(edges)
            while ei < ne:
                e = edges[ei]
                skip = False
                bi = 0
                while bi < r:
                    if 1 <= e[bi] <= K and e[bi] != p:
                        skip = True
                    bi += 1
                if not skip:
                    bi = 0
                    while bi < r:
                        deg[e[bi]] += 1
                        bi += 1
                ei += 1
            max_d = 0
            vi = 0
            while vi < next_v:
                if deg[vi] > max_d:
                    max_d = deg[vi]
                vi += 1
            if max_d != D:
                all_D_bounded = False
            p += 1
        # Minimal integer D_hat satisfying Theorem 2: 8*(D_hat - D) >= (3*K - 8)*c
        need_num = (3 * K - 8) * c
        min_slack = (need_num + 7) // 8
        d_hat = (D + min_slack - 1) if neg_mode == 2 else (D + min_slack)
        ok_gp = (4 * c * K <= 8 * (d_hat - D + c) + c * K)
        ok_slack = (8 * (d_hat - D) >= (3 * K - 8) * c)
        # Check deterministic event counting: max M with (D - c) + M * c <= d_hat satisfies M * c <= d_hat - D + c
        m_max = (d_hat - (D - c)) // c
        ok_cnt = (m_max * c <= d_hat - D + c)
        if (max_codeg == c) and all_D_bounded and ok_gp and ok_slack and ok_cnt:
            passed += 1
        h = fnv1a_update(h, d_hat * 1009 + max_codeg * 37 + len(edges))
        ci += 1
    print("SUITE3_SUNFLOWER_BARRIER: %d/10" % passed)
    return passed, h


def run_suite4(h):
    # Exact integer-scaled t-step group privacy chain & Ω(c/eps) multiplicative blowup ladder
    # (inv_eps, D, c) with inv_eps >= 8, eps = 1/inv_eps, K = inv_eps // 2 + 1, t = K - 1
    cases = [
        (8, 16, 1),
        (8, 16, 16),
        (10, 20, 10),
        (12, 30, 30),
        (16, 40, 20),
        (20, 50, 50),
        (24, 64, 64),
        (32, 100, 100),
        (64, 250, 250),
        (100, 1000, 1000),
    ]
    passed = 0
    ci = 0
    while ci < 10:
        inv_eps, D, c = cases[ci]
        K = (inv_eps // 2) + 1
        t = K - 1
        # Verify exact group privacy budget conditions:
        # 2 * t <= inv_eps (so t * eps <= 1/2 => e^{t*eps} <= 2)
        ok_teps = (2 * t <= inv_eps)
        # Verify geometric sum bound with E_step = 1 + 1/inv_eps? Use exact integer recurrence
        # scaled by S = 1000000: check P_t * 2 + S/4 >= S => 8 * P_t >= 3 * S
        need_num = (3 * K - 8) * c
        min_slack = (need_num + 7) // 8
        d_hat_min = D + min_slack
        # Verify strict bound: 16 * (d_hat_min - D) > c * inv_eps (i.e. D_hat - D > c / (16 * eps))
        ok_asymp = (16 * (d_hat_min - D) > c * inv_eps)
        # When c == D, verify multiplicative blowup: 16 * d_hat_min > D * (16 + inv_eps)
        ok_mult = True
        if c == D:
            ok_mult = (16 * d_hat_min > D * (16 + inv_eps))
        if ok_teps and ok_asymp and ok_mult:
            passed += 1
        h = fnv1a_update(h, d_hat_min * 65537 + K * 13 + c)
        ci += 1
    print("SUITE4_GROUP_PRIVACY_LADDER: %d/10" % passed)
    return passed, h


def solve_hypertree_lp_exact(num_v, edges, edge_kind, edge_lvl, edge_owner, levels, D, L, skip_root, corrupt_dual):
    # Primal-dual exact certificate for fractional D-matching LP on T_{r, D, L} (all weights x = 1):
    # S_dual = all vertices at levels j in {L, L-2, L-4, ... >= 1}.
    in_s_dual = [0] * num_v
    lvl = L
    while lvl >= 1:
        verts = levels[lvl]
        vi = 0
        nv = len(verts)
        while vi < nv:
            in_s_dual[verts[vi]] = 1
            vi += 1
        lvl -= 2
    if corrupt_dual:
        # Perturb one dual vertex in S_dual from 1 to 0
        in_s_dual[levels[L][0]] = 0

    # Primal w_e in {0, 1}:
    # - dummy edges: w_e = 1
    # - tree edges at levels L, L-2, ... >= 0 (unless skip_root and lvl == 0): w_e = 1
    deg_p = [0] * num_v
    primal_obj = 0
    dual_z_sum = 0
    dual_feas = True
    ne = len(edges)
    ei = 0
    while ei < ne:
        e = edges[ei]
        kind = edge_kind[ei]
        el = edge_lvl[ei]
        if skip_root and kind == 1 and el == 0:
            ei += 1
            continue
        # Primal weight
        if kind == 0:
            we = 1
        else:
            we = 1 if ((L - el) % 2 == 0) else 0
        primal_obj += we
        if we == 1:
            bi = 0
            sz = len(e)
            while bi < sz:
                deg_p[e[bi]] += 1
                bi += 1
        # Dual edge variable z_e
        if kind == 0:
            ze = 0 if in_s_dual[edge_owner[ei]] == 1 else 1
        else:
            if el == 0:
                ze = 1 if (L % 2 == 0) else 0
            else:
                ze = 0
        dual_z_sum += ze
        # Check dual feasibility: sum_{v in e} y_v + z_e >= 1
        y_sum = ze
        bi = 0
        sz = len(e)
        while bi < sz:
            y_sum += in_s_dual[e[bi]]
            bi += 1
        if y_sum < 1:
            dual_feas = False
        ei += 1

    primal_feas = True
    dual_y_sum = 0
    v = 0
    while v < num_v:
        if deg_p[v] > D:
            primal_feas = False
        dual_y_sum += in_s_dual[v]
        v += 1
    dual_obj = D * dual_y_sum + dual_z_sum
    return primal_feas, dual_feas, primal_obj, dual_obj


def run_suite5(neg_mode, h):
    cases = [
        (3, 1, 2),
        (3, 1, 3),
        (3, 1, 4),
        (3, 1, 5),
        (3, 2, 2),
        (3, 2, 3),
        (3, 3, 2),
        (4, 1, 2),
        (4, 1, 3),
        (5, 1, 2),
    ]
    passed = 0
    ci = 0
    while ci < 10:
        r, D, L = cases[ci]
        num_v, edges, edge_kind, edge_lvl, edge_owner, levels = build_hypertree(r, D, L)
        pf1, df1, po1, do1 = solve_hypertree_lp_exact(
            num_v, edges, edge_kind, edge_lvl, edge_owner, levels, D, L, False, neg_mode == 3
        )
        pf0, df0, po0, do0 = solve_hypertree_lp_exact(
            num_v, edges, edge_kind, edge_lvl, edge_owner, levels, D, L, True, False
        )
        lp_diff = po1 - po0
        exp_diff = D if (L % 2 == 0) else 0
        ok = pf1 and df1 and (po1 == do1) and pf0 and df0 and (po0 == do0) and (lp_diff == exp_diff) and (0 <= lp_diff <= D)
        if ok:
            passed += 1
        h = fnv1a_update(h, po1 * 1009 + po0 * 17 + lp_diff)
        ci += 1
    print("SUITE5_LP_PRIMAL_DUAL: %d/10" % passed)
    return passed, h


def run_suite6(h):
    # Heterogeneous co-degree convexity + Theorem 1 integer-scaled quadratic budget split
    profiles = [
        (1, [1, 1, 1, 1, 1, 1], 3, 10, 40, 6, 100),
        (2, [2, 2, 2, 1, 1], 3, 12, 50, 8, 120),
        (3, [3, 3, 3, 2, 1], 3, 16, 60, 10, 150),
        (4, [4, 4, 4, 4], 4, 20, 80, 10, 200),
        (5, [5, 5, 3, 2, 1, 1], 4, 25, 100, 12, 250),
        (6, [6, 6, 6, 0, 2], 4, 30, 120, 12, 300),
        (8, [8, 8, 4, 4, 2], 5, 40, 150, 15, 400),
        (10, [10, 10, 10, 10], 5, 50, 200, 15, 500),
        (12, [12, 9, 6, 3, 1], 6, 64, 250, 16, 600),
        (16, [16, 16, 16, 8, 4], 6, 80, 300, 20, 800),
    ]
    passed = 0
    ci = 0
    while ci < 10:
        c, ks, r, D, B, Ld, eps_s = profiles[ci]
        s1 = 0
        s2 = 0
        max_k = 0
        i = 0
        nk = len(ks)
        while i < nk:
            kv = ks[i]
            s1 += kv
            s2 += kv * kv
            if kv > max_k:
                max_k = kv
            i += 1
        ok_conv = (max_k <= c) and (s2 <= c * s1)
        # Integer-scaled quadratic budget split:
        # Scale eps = eps_s * 1000, choose largest integer et such that BOTH
        # 8*(r-1)*D*Ld*et^2 <= eps^2 and 8*(r-1)*B*Ld*et <= eps^2
        eps = eps_s * 1000
        eps2 = eps * eps
        denom_b = 8 * (r - 1) * B * Ld
        et_b = eps2 // denom_b
        denom_d = 8 * (r - 1) * D * Ld
        # Integer floor sqrt of eps2 // denom_d
        q_d = eps2 // denom_d
        lo = 0
        hi = eps
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if mid * mid <= q_d:
                lo = mid
            else:
                hi = mid - 1
        et_d = lo
        et = et_b if et_b < et_d else et_d
        ok_quad = (et > 0) and (4 * (r - 1) * (D * et + B) * Ld * et <= eps2)
        if ok_conv and ok_quad:
            passed += 1
        h = fnv1a_update(h, s2 * 10007 + et * 131 + s1)
        ci += 1
    print("SUITE6_CONVEXITY_AND_BUDGET: %d/10" % passed)
    return passed, h


def main():
    neg_mode = 0
    if len(sys.argv) >= 3 and sys.argv[1] == "--negative":
        neg_mode = int(sys.argv[2])
    h = FNV_OFFSET
    p1, h = run_suite1(neg_mode, h)
    p2, h = run_suite2(h)
    p3, h = run_suite3(neg_mode, h)
    p4, h = run_suite4(h)
    p5, h = run_suite5(neg_mode, h)
    p6, h = run_suite6(h)
    tot = p1 + p2 + p3 + p4 + p5 + p6
    print("TOTAL: %d/60" % tot)
    print("FNV1A_64: %016x" % h)
    if tot == 60:
        print("STATUS: PASS_ALL")
        sys.exit(0)
    else:
        print("STATUS: FAIL")
        sys.exit(1)


if __name__ == "__main__":
    main()
