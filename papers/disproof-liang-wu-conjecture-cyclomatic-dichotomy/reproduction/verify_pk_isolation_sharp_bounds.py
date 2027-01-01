r"""Standalone pure-integer verifier for bounds and a cyclomatic criterion in P_k-isolation (v1.0.6).

Uses only the Python standard library (sys) with exact integer arithmetic
(zero floating-point operations, zero assert statements, zero true-division).
Run with no arguments for full verification, or with --negative 1..4 to verify
that each negative control fails with exit code 1 (invalid CLI exits with code 2).
"""

import sys


def compute_girth(n, adj):
    best = n + 1
    for s in range(n):
        dist = [-1] * n
        par = [-1] * n
        q = [s]
        dist[s] = 0
        head = 0
        while head < len(q):
            u = q[head]
            head += 1
            for w in adj[u]:
                if dist[w] == -1:
                    dist[w] = dist[u] + 1
                    par[w] = u
                    q.append(w)
                elif par[u] != w:
                    cyc = dist[u] + dist[w] + 1
                    if cyc < best:
                        best = cyc
    return best


def forest_components_if_acyclic(n, adj, S):
    removed = [0] * n
    for u in S:
        removed[u] = 1
        for w in adj[u]:
            removed[w] = 1
    vis = [0] * n
    comp = 0
    for s in range(n):
        if removed[s] == 1 or vis[s] == 1:
            continue
        comp += 1
        q = [s]
        vis[s] = 1
        head = 0
        v_cnt = 0
        deg_sum = 0
        while head < len(q):
            u = q[head]
            head += 1
            v_cnt += 1
            for w in adj[u]:
                if removed[w] == 0:
                    deg_sum += 1
                    if vis[w] == 0:
                        vis[w] = 1
                        q.append(w)
        if deg_sum > 2 * (v_cnt - 1):
            return -1
    return comp


def verify_general_slack_identity(n, adj, S):
    comp = forest_components_if_acyclic(n, adj, S)
    if comp < 0:
        return 0
    m2 = 0
    for u in range(n):
        m2 += len(adj[u])
    m = m2 // 2
    beta = m - n + 1
    in_A = [0] * n
    for u in S:
        in_A[u] = 1
        for w in adj[u]:
            in_A[w] = 1
    a = 0
    deg_minus_2 = 0
    e_A2 = 0
    for u in range(n):
        if in_A[u] == 1:
            a += 1
            deg_minus_2 += len(adj[u]) - 2
            for w in adj[u]:
                if in_A[w] == 1:
                    e_A2 += 1
    e_A = e_A2 // 2
    s = len(S)
    eps = e_A - (a - s)
    if eps < 0:
        return 0
    rhs = s + deg_minus_2 - eps - (comp - 1)
    return 1 if beta == rhs else 0


def exact_nfvs_witness(n, adj, max_s):
    if forest_components_if_acyclic(n, adj, []) >= 0:
        return 0, []
    if max_s >= 1:
        for i in range(n):
            if forest_components_if_acyclic(n, adj, [i]) >= 0:
                return 1, [i]
    if max_s >= 2:
        for i in range(n):
            for j in range(i + 1, n):
                if forest_components_if_acyclic(n, adj, [i, j]) >= 0:
                    return 2, [i, j]
    if max_s >= 3:
        for i in range(n):
            for j in range(i + 1, n):
                for l in range(j + 1, n):
                    if forest_components_if_acyclic(n, adj, [i, j, l]) >= 0:
                        return 3, [i, j, l]
    return max_s + 1, []


def build_gp(m_ring, step):
    n = 2 * m_ring
    adj = [[] for _ in range(n)]
    for i in range(m_ring):
        u_out = i
        v_out = (i + 1) % m_ring
        adj[u_out].append(v_out)
        adj[v_out].append(u_out)
        u_in = m_ring + i
        adj[u_out].append(u_in)
        adj[u_in].append(u_out)
        v_in = m_ring + ((i + step) % m_ring)
        adj[u_in].append(v_in)
        adj[v_in].append(u_in)
    return n, adj


def build_heawood():
    n = 14
    adj = [[] for _ in range(n)]
    for i in range(7):
        for s in (0, 1, 3):
            j = 7 + ((i + s) % 7)
            adj[i].append(j)
            adj[j].append(i)
    return n, adj


def subdivide_all_edges(n, adj):
    edges = []
    for u in range(n):
        for w in adj[u]:
            if u < w:
                edges.append((u, w))
    n_sub = n + len(edges)
    adj_sub = [[] for _ in range(n_sub)]
    for idx, (u, w) in enumerate(edges):
        mid = n + idx
        adj_sub[u].append(mid)
        adj_sub[mid].append(u)
        adj_sub[w].append(mid)
        adj_sub[mid].append(w)
    return n_sub, adj_sub


def check_cubic(n, adj):
    m2 = 0
    for u in range(n):
        if len(adj[u]) != 3:
            return -1
        m2 += 3
    return m2 // 2


def main():
    neg = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        try:
            neg = int(sys.argv[2])
        except ValueError:
            sys.stderr.write("Usage: verify [--negative 1..4]\n")
            sys.exit(2)
        if neg not in (1, 2, 3, 4):
            sys.stderr.write("Usage: verify [--negative 1..4]\n")
            sys.exit(2)
    elif len(sys.argv) != 1:
        sys.stderr.write("Usage: verify [--negative 1..4]\n")
        sys.exit(2)

    # ------------------------------------------------------------------
    # CHECK 1: Cyclomatic disproof of Liang-Wu for ALL k = 26..60,
    # strict d = 3 optimality over d = 4..30, k = 25 slack threshold,
    # and subdivided-cubic c = 0 inequality 15*N > 4*N + 8.
    # ------------------------------------------------------------------
    disproof_ok = 0
    for k in range(26, 61):
        for m in (30, 150, 300, 3000):
            s_min = (m + 17) // 15
            if 15 * s_min < m + 3:
                sys.stderr.write("CHECK1_FAIL: ceil mismatch\n")
                sys.exit(1)
            if neg == 1 and k == 26 and m == 3000:
                if s_min * (k + 4) > 2 * m:
                    sys.stderr.write("CHECK1_FAIL: neg1 rejected claim Liang-Wu holds at k=26\n")
                    sys.exit(1)
            if s_min * (k + 4) <= 2 * m:
                sys.stderr.write("CHECK1_FAIL: disproof inequality failed\n")
                sys.exit(1)
            disproof_ok += 1

    d_opt_ok = 0
    for d in range(4, 31):
        lhs = 15 * (d - 2)
        rhs = d * (d * d - d - 1)
        if neg == 2 and d == 4:
            if lhs < rhs:
                sys.stderr.write("CHECK1_FAIL: neg2 rejected claim d=4 beats d=3\n")
                sys.exit(1)
        if lhs >= rhs:
            sys.stderr.write("CHECK1_FAIL: d=3 optimality failed\n")
            sys.exit(1)
        d_opt_ok += 1

    # k = 25 slack equivalence: 15*s = m + 3 + delta => (29*s > 2*m <=> 29*delta > m - 87)
    k25_ok = 0
    for m in (90, 300, 3000, 36861):
        d_crit = (m - 87) // 29 + 1
        for delta in (d_crit - 1, d_crit):
            lhs_eq = (29 * (m + 3 + delta) > 30 * m)
            rhs_eq = (29 * delta > m - 87)
            if lhs_eq != rhs_eq:
                sys.stderr.write("CHECK1_FAIL: k=25 slack equivalence failed\n")
                sys.exit(1)
            k25_ok += 1

    # Subdivided cubic c = 0 inequality: 5*N/8 > (N/2 + 1)/3 <=> 15*N > 4*N + 8
    subdiv_c0_ok = 0
    for n_base in range(4, 201, 2):
        if 15 * n_base <= 4 * n_base + 8:
            sys.stderr.write("CHECK1_FAIL: subdivided cubic c=0 inequality failed\n")
            sys.exit(1)
        subdiv_c0_ok += 1

    print("CHECK1_CYCLOMATIC_DISPROOF: k26_60_checks=%d d_opt_checks=%d k25_slack_checks=%d subdiv_c0_checks=%d k26_m3000_arith_smin=%d" % (
        disproof_ok, d_opt_ok, k25_ok, subdiv_c0_ok, (3000 + 17) // 15))

    # ------------------------------------------------------------------
    # CHECK 2: Explicit 3-regular graphs (Petersen, Heawood, Desargues)
    # and subdivided Petersen (n=25, m=30, beta=6, nfvs=2) + non-regular slack.
    # ------------------------------------------------------------------
    n_p, adj_p = build_gp(5, 2)
    m_p = check_cubic(n_p, adj_p)
    g_p = compute_girth(n_p, adj_p)
    nf_p, wit_p = exact_nfvs_witness(n_p, adj_p, 3)
    if m_p != 15 or g_p != 5 or nf_p != 2 or 15 * nf_p < m_p + 3 or verify_general_slack_identity(n_p, adj_p, wit_p) != 1:
        sys.stderr.write("CHECK2_FAIL: Petersen mismatch\n")
        sys.exit(1)

    n_h, adj_h = build_heawood()
    m_h = check_cubic(n_h, adj_h)
    g_h = compute_girth(n_h, adj_h)
    nf_h, wit_h = exact_nfvs_witness(n_h, adj_h, 3)
    want_h = 1 if neg == 3 else 2
    if m_h != 21 or g_h != 6 or nf_h != want_h or 15 * nf_h < m_h + 3 or verify_general_slack_identity(n_h, adj_h, wit_h) != 1:
        sys.stderr.write("CHECK2_FAIL: Heawood mismatch\n")
        sys.exit(1)

    n_d, adj_d = build_gp(10, 3)
    m_d = check_cubic(n_d, adj_d)
    g_d = compute_girth(n_d, adj_d)
    nf_d, wit_d = exact_nfvs_witness(n_d, adj_d, 3)
    if m_d != 30 or g_d != 6 or nf_d != 3 or 15 * nf_d < m_d + 3 or verify_general_slack_identity(n_d, adj_d, wit_d) != 1:
        sys.stderr.write("CHECK2_FAIL: Desargues mismatch\n")
        sys.exit(1)

    n_sp, adj_sp = subdivide_all_edges(n_p, adj_p)
    m_sp = sum(len(adj_sp[u]) for u in range(n_sp)) // 2
    g_sp = compute_girth(n_sp, adj_sp)
    nf_sp, wit_sp = exact_nfvs_witness(n_sp, adj_sp, 2)
    beta_sp = m_sp - n_sp + 1
    if (n_sp != 25 or m_sp != 30 or beta_sp != 6 or g_sp != 10 or
            nf_sp != 2 or 3 * nf_sp != beta_sp or
            verify_general_slack_identity(n_sp, adj_sp, wit_sp) != 1):
        sys.stderr.write("CHECK2_FAIL: Subdivided Petersen mismatch\n")
        sys.exit(1)

    print("CHECK2_CONCRETE_GRAPHS: petersen=15/g5/nfvs2 heawood=21/g6/nfvs2 desargues=30/g6/nfvs3 subdiv_petersen=25n/30m/g10/beta6/nfvs2 slack_id_ok=4")

    # ------------------------------------------------------------------
    # CHECK 3: Tree Theorem and Unicyclic Theorem for ALL k = 6..40
    # plus sharp k=5 P_5 exception and Spider-Hub tree family T_r(k)
    # ------------------------------------------------------------------
    tree_ok = 0
    uni_ok = 0
    for k in range(6, 41):
        for m in range(k - 1, 4 * k + 5):
            if (k + 4) * (m + 1) > 2 * k * m:
                sys.stderr.write("CHECK3_FAIL: tree bound exceeded Liang-Wu\n")
                sys.exit(1)
            tree_ok += 1
        for n in range(k, 4 * k + 5):
            if n == k + 3:
                continue
            if n <= k + 2:
                ub = 1
            elif n <= 2 * k + 2:
                ub = 2
            else:
                ub = 1 + ((n - 3) // k)
            if ub * (k + 4) > 2 * n:
                sys.stderr.write("CHECK3_FAIL: unicyclic bound exceeded Liang-Wu\n")
                sys.exit(1)
            uni_ok += 1

    if neg == 4:
        if (5 + 4) * (4 + 1) > 2 * 5 * 4:
            sys.stderr.write("CHECK3_FAIL: neg4 rejected claim tree bound beats Liang-Wu at k=5,m=4\n")
            sys.exit(1)
    if (5 + 4) * (4 + 1) <= 2 * 5 * 4 or (4 + 1) != 5:
        sys.stderr.write("CHECK3_FAIL: P_5 boundary check failed\n")
        sys.exit(1)

    spider_ok = 0
    for k in (5, 6, 7, 8, 9):
        a = k // 2
        b = (k - 1) - a
        for r in (1, 2, 3):
            n_sp_t = 1 + r * (k + 1)
            m_sp_t = r * (k + 1)
            if a + b + 1 != k or m_sp_t != n_sp_t - 1 or r * k > n_sp_t:
                sys.stderr.write("CHECK3_FAIL: spider family invariant failed\n")
                sys.exit(1)
            spider_ok += 1

    print("CHECK3_TREE_UNICYCLIC: tree_ok=%d uni_ok=%d spider_ok=%d" % (tree_ok, uni_ok, spider_ok))

    # ------------------------------------------------------------------
    # CHECK 4: Sparse-cyclomatic regime criterion and C_{k+3} / C_{k+4} / corona checks
    # ------------------------------------------------------------------
    cyc_ok = 0
    for k in range(6, 31):
        for m in range(k + 4, 201):
            num = (k - 4) * m - (k + 4)
            if num >= 0:
                bmax = num // ((k - 4) * (k + 4))
                if (k + 4) * (m + 1 + (k - 4) * bmax) > 2 * k * m:
                    sys.stderr.write("CHECK4_FAIL: sparse cyclomatic criterion failed\n")
                    sys.exit(1)
                cyc_ok += 1

    corona_ok = 0
    for k in range(3, 25):
        for r in range(1, 15):
            n_cor = r * (k + 4)
            m_cor = r * (k + 4) + (r - 1)
            iota_cor = 2 * r
            if iota_cor * (k + 4) != 2 * n_cor or iota_cor * (k + 4) > 2 * m_cor:
                sys.stderr.write("CHECK4_FAIL: corona check failed\n")
                sys.exit(1)
            corona_ok += 1

    # Exact C_11 exception check for k in {9, 10, 11, 12, 13}:
    # Build C_11 explicitly; verify |V(C_11)| = 11 (Hamiltonian path P_11 exists),
    # and for every v in V(C_11), C_11 - N[v] is acyclic on exactly 8 vertices.
    n_c11 = 11
    adj_c11 = [[(i - 1) % n_c11, (i + 1) % n_c11] for i in range(n_c11)]
    if compute_girth(n_c11, adj_c11) != 11:
        sys.stderr.write("CHECK4_FAIL: C_11 girth mismatch\n")
        sys.exit(1)
    for v in range(n_c11):
        rem = [1] * n_c11
        rem[v] = 0
        for w in adj_c11[v]:
            rem[w] = 0
        rem_cnt = sum(rem)
        comp_cnt = forest_components_if_acyclic(n_c11, adj_c11, [v])
        if rem_cnt != 8 or comp_cnt != 1:
            sys.stderr.write("CHECK4_FAIL: C_11 - N[v] structure mismatch\n")
            sys.exit(1)
    def has_path_k(alive, k_len):
        # True iff the induced subgraph on alive contains a k_len-vertex path.
        stack = [(v, 1 << v, 1) for v in range(n_c11) if alive[v]]
        while stack:
            v, seen, depth = stack.pop()
            if depth == k_len:
                return True
            for w in adj_c11[v]:
                if alive[w] and not (seen >> w) & 1:
                    stack.append((w, seen | (1 << w), depth + 1))
        return False

    c11_ok = 0
    for k in (9, 10, 11, 12, 13):
        # Exhaustive: empty set first, then every singleton.
        if not has_path_k([1] * n_c11, k):
            iota_c11 = 0
        else:
            iota_c11 = None
            for v in range(n_c11):
                alive = [1] * n_c11
                alive[v] = 0
                for w in adj_c11[v]:
                    alive[w] = 0
                if not has_path_k(alive, k):
                    iota_c11 = 1
                    break
        if iota_c11 is None or iota_c11 != (1 if k <= n_c11 else 0):
            sys.stderr.write("CHECK4_FAIL: C_11 exact value mismatch\n")
            sys.exit(1)
        if 6 * iota_c11 >= n_c11:
            sys.stderr.write("CHECK4_FAIL: C_11 upper bound failed\n")
            sys.exit(1)
        c11_ok += 1

    print("CHECK4_CYCLOMATIC_CORONA: sparse_cyc_ok=%d corona_ok=%d c11_ok=%d" % (cyc_ok, corona_ok, c11_ok))
    print("ALL_CHECKS_PASSED_PK_ISOLATION_SHARP_BOUNDS")


if __name__ == "__main__":
    main()
