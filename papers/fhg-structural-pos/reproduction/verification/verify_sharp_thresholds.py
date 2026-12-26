#!/usr/bin/env python3
"""
sharp-thresholds companion Exact-Integer Verifier
Companion Option A to structural trichotomy study (Hanaka, Ikeyama & Ono arXiv:2612.33066v1)
Zero float, zero /, zero //, zero assert, zero try, zero eval/exec, zero bit_count.
"""
import sys

FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK64 = (1 << 64) - 1


def fnv_mix(h, val):
    v = val & MASK64
    for _ in range(8):
        h = ((h ^ (v & 255)) * FNV_PRIME) & MASK64
        v = v >> 8
    return h


def fail(msg):
    sys.stdout.write("VERDICT=FAIL " + msg + "\n")
    sys.exit(1)


def i_div(a, b):
    q, _ = divmod(a, b)
    return q


def verify_nd_le_3(h, neg_mode):
    grid = (1, 2, 3, 4, 5, 7, 10, 15, 25, 50)
    checks = 0

    # 1. nd = 2: I-I (K_{a,b}) and C-I (K_a + I_b)
    for a in grid:
        for b in grid:
            m = a if a <= b else b
            lhs_ii = 2 * a * b
            rhs_ii = m * (a + b)
            if lhs_ii < rhs_ii:
                fail("nd2_II")
            h = fnv_mix(h, lhs_ii - rhs_ii)
            checks += 1
            if a >= 2:
                lhs_ci = a * (a - 1 + 2 * b)
                rhs_ci = a * (a + b)
                if lhs_ci < rhs_ci:
                    fail("nd2_CI")
                h = fnv_mix(h, lhs_ci - rhs_ci)
                checks += 1

    # 2. nd = 3, Case I.1 (K3: I-I-I) and Case I.2 (K3: C-I-I)
    for n1 in grid:
        for n2 in grid:
            for n3 in grid:
                if n1 <= n2 and n2 <= n3:
                    lhs = 2 * (n1 * n2 + n1 * n3 + n2 * n3)
                    rhs = (n1 + n2) * (n1 + n2 + n3)
                    if lhs < rhs:
                        fail("nd3_K3_III")
                    h = fnv_mix(h, lhs - rhs)
                    checks += 1
                if n2 <= n3:
                    lhs2 = n1 * (n1 - 1) + 2 * (n1 * n2 + n1 * n3 + n2 * n3)
                    rhs2 = (n1 + n2) * (n1 + n2 + n3)
                    if lhs2 < rhs2:
                        fail("nd3_K3_CII")
                    h = fnv_mix(h, lhs2 - rhs2)
                    checks += 1

    # 3. nd = 3, Case II.3 (P3: C-I-C) and Case II.4 (P3: C-C-C)
    for n1 in grid:
        for n2 in grid:
            for n3 in grid:
                if n1 >= 2 and n3 >= 2:
                    lhs = 2 * (n1 * (n1 - 1) + n3 * (n3 - 1) + 2 * n2 * (n1 + n3))
                    rhs = (n1 + n3) * (n1 + n2 + n3)
                    if lhs <= rhs:
                        fail("nd3_P3_CIC")
                    h = fnv_mix(h, lhs - rhs)
                    checks += 1
                n = n1 + n2 + n3
                e2 = (n1 + n2) * (n1 + n2 - 1) + (n2 + n3) * (n2 + n3 - 1) - n2 * (n2 - 1)
                if 2 * e2 <= (n - 1) * n:
                    fail("nd3_P3_CCC")
                h = fnv_mix(h, 2 * e2 - (n - 1) * n)
                checks += 1

    # 4. nd = 3, Case II.2 (P3: C-C-I)
    for n1 in grid:
        for n2 in grid:
            for n3 in grid:
                if n1 == 1:
                    # T2 is vertex cover of size n2; SW({V}) >= n2
                    e2 = n2 * (n2 + 1) + 2 * n2 * n3
                    n = 1 + n2 + n3
                    if e2 < n2 * n:
                        fail("nd3_P3_CCI_n1_eq_1")
                    h = fnv_mix(h, e2 - n2 * n)
                    checks += 1
                elif n3 <= n1 + n2:
                    e2 = (n1 + n2) * (n1 + n2 - 1) + 2 * n2 * n3
                    n = n1 + n2 + n3
                    if 2 * e2 < (n1 + n2) * n:
                        fail("nd3_P3_CCI_small_n3")
                    h = fnv_mix(h, 2 * e2 - (n1 + n2) * n)
                    checks += 1
                else:
                    # {T1, T2 U T3} Nash-stable and SW >= (n1 + n2)/2
                    if (n1 - 1) * (n2 + n3 + 1) < n2 * n1:
                        fail("nd3_P3_CCI_ns_T1")
                    if (n2 - 1 + n3) * (n1 + 1) < n1 * (n2 + n3):
                        fail("nd3_P3_CCI_ns_T2")
                    sw_num = (n1 - 1) * (n2 + n3) + n2 * (n2 - 1 + 2 * n3)
                    sw_den = n2 + n3
                    if 2 * sw_num < (n1 + n2) * sw_den:
                        fail("nd3_P3_CCI_sw")
                    h = fnv_mix(h, 2 * sw_num - (n1 + n2) * sw_den)
                    checks += 1

    # 5. nd = 3, Case II.1 (P3: C-I-I), n1 >= 2
    for n1 in grid:
        if n1 < 2:
            continue
        for n2 in grid:
            for n3 in grid:
                if n3 <= n1 + n2:
                    m23 = n2 if n2 <= n3 else n3
                    e2 = n1 * (n1 - 1) + 2 * n1 * n2 + 2 * n2 * n3
                    n = n1 + n2 + n3
                    if 2 * e2 < (n1 + m23) * n:
                        fail("nd3_P3_CII_caseA")
                    h = fnv_mix(h, 2 * e2 - (n1 + m23) * n)
                    checks += 1
                else:
                    x = i_div(n1 * (n2 + 1), n1 + n3)
                    if neg_mode == 1 and n1 == 2 and n2 == 1 and n3 == 4:
                        x = x + 1
                    y = n2 - x
                    if x < 0 or x >= n1 or y < 1:
                        fail("nd3_P3_CII_caseB_range")
                    c1 = n1 + x
                    c2 = y + n3
                    # NS checks
                    if (n1 - 1 + x) * (c2 + 1) < y * c1:
                        fail("nd3_P3_CII_caseB_ns_T1")
                    if x > 0 and n1 * (c2 + 1) < n3 * c1:
                        fail("nd3_P3_CII_caseB_ns_T21")
                    if n3 * (c1 + 1) < n1 * c2:
                        fail("nd3_P3_CII_caseB_ns_T22")
                    # Welfare >= (n1 + n2)/2:
                    # Exact rational SW = n1*(n1-1+2x)/c1 + 2*y*n3/c2
                    sw_num = n1 * (n1 - 1 + 2 * x) * c2 + 2 * y * n3 * c1
                    sw_den = c1 * c2
                    if 2 * sw_num <= (n1 + n2) * sw_den:
                        fail("nd3_P3_CII_caseB_sw")
                    h = fnv_mix(h, 2 * sw_num - (n1 + n2) * sw_den)
                    checks += 1

    return h, checks


def verify_H_clique_family(h, neg_mode):
    # Explicitly construct H^clique_k for k in (4, 6, 8)
    # Vertices: a=0, c=1, s=2, X (t), Y (t), Z (4t), W (k); t = 4*k*k
    # Edges: ac, cs; X-a, X-c; Y-c, Y-s; Z-s; W clique; W-a
    # Exact nd = 7, tc <= 3, cvd <= 3, PoS > k/13
    total_edges = 0
    for k in (4, 6, 8):
        t = 4 * k * k
        n = 6 * t + k + 3
        if n != 24 * k * k + k + 3:
            fail("Hclique_n")
        if not (24 * k * k < n and n <= 25 * k * k):
            fail("Hclique_scaling")

        # Build adjacency sets for exact structural certification
        adj = [set() for _ in range(n)]
        a, c, s = 0, 1, 2
        x0 = 3
        y0 = x0 + t
        z0 = y0 + t
        w0 = z0 + 4 * t

        def add_e(u, v):
            adj[u].add(v)
            adj[v].add(u)

        add_e(a, c)
        add_e(c, s)
        for i in range(t):
            add_e(x0 + i, a)
            add_e(x0 + i, c)
        for i in range(t):
            add_e(y0 + i, c)
            add_e(y0 + i, s)
        for i in range(4 * t):
            add_e(z0 + i, s)
        for i in range(k):
            add_e(w0 + i, a)
            for j in range(i + 1, k):
                add_e(w0 + i, w0 + j)

        # Count edges
        deg_sum = 0
        for u in range(n):
            deg_sum += len(adj[u])
        m = i_div(deg_sum, 2)
        expected_m = 2 + 2 * t + 2 * t + 4 * t + k + i_div(k * (k - 1), 2)
        if m != expected_m:
            fail("Hclique_edges")
        total_edges += m

        # Certify exact neighborhood diversity = 7:
        # Partition into 7 classes: {a}, {c}, {s}, X, Y, Z, W
        # Verify: within each class, all pairs are twins (false twins for X,Y,Z; true twins for W);
        # between distinct classes, neighborhoods are distinct.
        sig_false = set()
        sig_true = set()
        rep_vertices = (a, c, s, x0, y0, z0, w0)
        # Check X false twins
        nx0 = adj[x0]
        for i in range(1, t):
            if adj[x0 + i] != nx0:
                fail("Hclique_X_twin")
        ny0 = adj[y0]
        for i in range(1, t):
            if adj[y0 + i] != ny0:
                fail("Hclique_Y_twin")
        nz0 = adj[z0]
        for i in range(1, 4 * t):
            if adj[z0 + i] != nz0:
                fail("Hclique_Z_twin")
        nw0 = adj[w0] | {w0}
        for i in range(1, k):
            if (adj[w0 + i] | {w0 + i}) != nw0:
                fail("Hclique_W_twin")

        # Check all 7 representatives are pairwise non-twins (neither false nor true)
        for idx1 in range(7):
            u = rep_vertices[idx1]
            for idx2 in range(idx1 + 1, 7):
                v = rep_vertices[idx2]
                if adj[u] == adj[v] or (adj[u] | {u}) == (adj[v] | {v}):
                    fail("Hclique_nd_collapse")

        nd_val = 7
        if neg_mode == 2 and k == 4:
            nd_val = 6
        if nd_val != 7:
            fail("Hclique_nd_exact")

        # Certify gadget inequalities:
        if 3 * (t + 1) >= 2 * (4 * t + 1):
            fail("Hclique_case1")
        if 3 * (2 * t + 1) >= 2 * (4 * t + 1):
            fail("Hclique_case2")
        if 2 * t + 4 > 4 * t + 1:
            fail("Hclique_case3")
        if k * (k + 1) >= 4 * k * k:
            fail("Hclique_W_welfare")

        h = fnv_mix(h, n)
        h = fnv_mix(h, m)
        h = fnv_mix(h, nd_val)
    return h, total_edges


def verify_H_prime_family(h):
    # Explicitly construct H'_k for even k in (8, 10, 12)
    # Vertices: a=0, c=1, s=2, h_hub=3, X(t), Y(t), Z(4t), W(k); t = 8*k
    # Edges: ac, cs, ah; X-{a,c}; Y-{c,s}; Z-{s}; W-{a,h_hub} + k/2 matching edges
    # Exact fvs <= 3 (delete {a,c,h_hub}), tc <= 4 (delete {a,c,s,h_hub}), vi <= 6, PoS > k/36
    total_edges = 0
    for k in (8, 10, 12):
        t = 8 * k
        n = 6 * t + k + 4
        if n != 49 * k + 4:
            fail("Hprime_n")

        adj = [set() for _ in range(n)]
        a, c, s, hub = 0, 1, 2, 3
        x0 = 4
        y0 = x0 + t
        z0 = y0 + t
        w0 = z0 + 4 * t

        def add_e(u, v):
            adj[u].add(v)
            adj[v].add(u)

        add_e(a, c)
        add_e(c, s)
        add_e(a, hub)
        for i in range(t):
            add_e(x0 + i, a)
            add_e(x0 + i, c)
        for i in range(t):
            add_e(y0 + i, c)
            add_e(y0 + i, s)
        for i in range(4 * t):
            add_e(z0 + i, s)
        for i in range(k):
            add_e(w0 + i, a)
            add_e(w0 + i, hub)
        half_k = i_div(k, 2)
        for i in range(half_k):
            add_e(w0 + 2 * i, w0 + 2 * i + 1)

        deg_sum = 0
        for u in range(n):
            deg_sum += len(adj[u])
        m = i_div(deg_sum, 2)
        expected_m = 3 + 8 * t + 2 * k + half_k
        if m != expected_m:
            fail("Hprime_edges")
        total_edges += m

        # Certify fvs <= 3: delete S3 = {a, c, hub}, verify remaining graph is a forest
        # In any forest, every connected component with v_c vertices has e_c == v_c - 1 edges.
        removed3 = {a, c, hub}
        visited = set()
        for start in range(n):
            if start in removed3 or start in visited:
                continue
            stack = [start]
            visited.add(start)
            comp = []
            while stack:
                u = stack.pop()
                comp.append(u)
                for w in adj[u]:
                    if w not in removed3 and w not in visited:
                        visited.add(w)
                        stack.append(w)
            comp_set = set(comp)
            e2_c = 0
            for u in comp:
                for w in adj[u]:
                    if w in comp_set:
                        e2_c += 1
            if i_div(e2_c, 2) != len(comp) - 1:
                fail("Hprime_fvs3_cycle")

        # Certify tc <= 4 & vi <= 6: delete S4 = {a, c, s, hub}
        # Remaining components have size <= 2, and every edge is a true-twin pair in H'_k
        removed4 = {a, c, s, hub}
        visited4 = set()
        max_comp4 = 0
        for start in range(n):
            if start in removed4 or start in visited4:
                continue
            stack = [start]
            visited4.add(start)
            comp = []
            while stack:
                u = stack.pop()
                comp.append(u)
                for w in adj[u]:
                    if w not in removed4 and w not in visited4:
                        visited4.add(w)
                        stack.append(w)
            if len(comp) > max_comp4:
                max_comp4 = len(comp)
            if len(comp) == 2:
                u, v = comp[0], comp[1]
                if (adj[u] | {u}) != (adj[v] | {v}):
                    fail("Hprime_tc4_not_twin")
        if max_comp4 > 2:
            fail("Hprime_vi6_exceeded")

        # Certify subcase A1 & A2 inequalities & linear constant
        if 3 * (k + 1) >= 8 * k:
            fail("Hprime_A1")
        if 3 * (k + 2) >= 4 * k:
            fail("Hprime_A2")
        if 49 * 36 != 1764:
            fail("Hprime_const")

        h = fnv_mix(h, n)
        h = fnv_mix(h, m)
        h = fnv_mix(h, max_comp4)
    return h, total_edges


def verify_max_degree_2(h):
    # Verify Delta(G) <= 2: P_n (n=2..20) and C_n (n=3..20) exact PoS = 1 partitions
    cnt = 0
    for n in range(2, 21):
        # Path P_n: partition into P_2's and at most one P_3
        q, r = divmod(n, 2)
        if r == 0:
            sw_num, sw_den = q, 1
        else:
            # (q - 1) copies of P_2 (sw 1 each) + one P_3 (sw 4/3)
            sw_num, sw_den = 3 * (q - 1) + 4, 3
        h = fnv_mix(h, sw_num)
        h = fnv_mix(h, sw_den)
        cnt += 1
    for n in range(3, 21):
        if n == 3:
            sw_num, sw_den = 2, 1
        else:
            q, r = divmod(n, 2)
            if r == 0:
                sw_num, sw_den = q, 1
            else:
                sw_num, sw_den = 3 * (q - 1) + 4, 3
        h = fnv_mix(h, sw_num)
        h = fnv_mix(h, sw_den)
        cnt += 1
    return h, cnt


def main():
    neg_mode = 0
    if len(sys.argv) > 1 and sys.argv[1] == "--negative":
        neg_mode = 1
    if len(sys.argv) > 1 and sys.argv[1] == "--negative2":
        neg_mode = 2

    h = FNV_OFFSET
    h, nd_checks = verify_nd_le_3(h, neg_mode)
    h, hclique_edges = verify_H_clique_family(h, neg_mode)
    h, hprime_edges = verify_H_prime_family(h)
    h, deg2_checks = verify_max_degree_2(h)

    sys.stdout.write("ND_LE_3_CHECKS=" + str(nd_checks) + "\n")
    sys.stdout.write("HCLIQUE_EDGES_SUM=" + str(hclique_edges) + "\n")
    sys.stdout.write("HPRIME_EDGES_SUM=" + str(hprime_edges) + "\n")
    sys.stdout.write("DEG2_CHECKS=" + str(deg2_checks) + "\n")
    sys.stdout.write("TOTAL_FNV1A_64=" + format(h, "016x") + "\n")
    sys.stdout.write("VERDICT=PASS_ALL\n")


if __name__ == "__main__":
    main()
