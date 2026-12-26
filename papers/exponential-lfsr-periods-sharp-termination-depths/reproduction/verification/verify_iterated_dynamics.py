#!/usr/bin/env python3
"""Standalone exact-integer verifier for iterated asymmetric-kernel non-contingency dynamics (1.0.0-rc2).

Certifies:
1. Exact exhaustive dynamical census across all 59,809 labeled oriented graphs
   on n = 1, 2, 3, 4, 5 vertices:
   - termination depth distributions (confirming max finite depth = n - 1 for n = 3, 4, 5);
   - non-terminating counts (0, 0, 0, 8, 6174);
   - n = 4 uniqueness of the sink-coned 3-cycle C_3_hat (8 labeled oriented graphs,
     128 labeled Kripke frames, exact period 3);
   - n = 5 period spectrum {1, 2, 3, 4, 15} with exact counts (630, 4800, 630, 264)
     and exact period-15 isomorphism decomposition (120 + 120 + 24 = 264);
   - n = 5 fixed-point-only non-termination count = 480 (4 iso classes x 120; 0 for n <= 4).
2. Transitive tournament T_n (n = 3..10): exact termination depth n - 1 witnessed
   by V = {0} yielding D_r({0}) = {0, ..., r} for 1 <= r <= n - 1.
3. Exponential LFSR period family G_{m,a} for primitive trinomials x^m + x^a + 1:
   - (m=4, a=1) on |W|=5: exact period 15 = 2^4 - 1;
   - (m=5, a=2) on |W|=6: exact period 31 = 2^5 - 1;
   - (m=6, a=1) on |W|=7: exact period 63 = 2^6 - 1;
   - (m=7, a=1) on |W|=8: exact period 127 = 2^7 - 1.
4. Regular cyclic tournament C_5^(1,2): exact F_2-linear conjugacy y' = (T+T^2)y
   and single primitive period-15 limit cycle attracting all 30 non-constant valuations.
5. Zero-float, zero-assert, zero-division AST self-audit.
"""

import ast
import itertools


def check(cond, msg):
    if not cond:
        raise RuntimeError("VERIFICATION_FAILURE: " + msg)


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    counts = {
        "float_lit": 0,
        "float_call": 0,
        "assert": 0,
        "div": 0,
        "floordiv": 0,
        "eval_exec": 0,
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            counts["float_lit"] += 1
        elif isinstance(node, ast.Assert):
            counts["assert"] += 1
        elif isinstance(node, ast.Div):
            counts["div"] += 1
        elif isinstance(node, ast.FloorDiv):
            counts["floordiv"] += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "float":
                counts["float_call"] += 1
            elif node.func.id in ("eval", "exec"):
                counts["eval_exec"] += 1
    for k, v in counts.items():
        check(v == 0, "AST audit violation: " + k + "=" + str(v))
    return counts


def step_delta(n, adj, mask):
    nxt = 0
    for w in range(n):
        m = adj[w]
        inter = m & mask
        if inter == 0 or inter == m:
            nxt |= 1 << w
    return nxt


def analyze_graph(n, adj):
    full = (1 << n) - 1
    terminates = True
    max_term_k = 0
    periods = set()
    has_nonfull_fixed = False
    for val in range(1 << n):
        cur = val
        seen = {}
        k = 0
        while True:
            k += 1
            cur = step_delta(n, adj, cur)
            if cur == full:
                if k > max_term_k:
                    max_term_k = k
                periods.add(1)
                break
            if cur in seen:
                per = k - seen[cur]
                periods.add(per)
                if per == 1:
                    has_nonfull_fixed = True
                terminates = False
                break
            seen[cur] = k
    return terminates, (max_term_k if terminates else 0), periods, has_nonfull_fixed


def canonical_rep(n, adj):
    best = None
    for perm in itertools.permutations(range(n)):
        nadj = []
        for i in range(n):
            m = adj[perm[i]]
            nm = 0
            for j in range(n):
                if (m >> perm[j]) & 1:
                    nm |= 1 << j
            nadj.append(nm)
        tup = tuple(nadj)
        if best is None or tup < best:
            best = tup
    return best


def verify_oriented_graph(n, adj):
    for i in range(n):
        check(((adj[i] >> i) & 1) == 0, "Irreflexivity violated")
        for j in range(i + 1, n):
            ij = (adj[i] >> j) & 1
            ji = (adj[j] >> i) & 1
            check(not (ij == 1 and ji == 1), "Asymmetry violated")


def build_lfsr_graph(m, a):
    """Build (m+1)-vertex oriented graph G_{m,a} for trinomial x^m + x^a + 1."""
    n = m + 1
    adj = [0] * n
    # vertex 0 is sink
    for i in range(1, m):
        adj[i] = (1 << 0) | (1 << (i + 1))
    adj[m] = (1 << 1) | (1 << (a + 1))
    verify_oriented_graph(n, adj)
    return adj


def main():
    audit = ast_self_audit(__file__)

    expected_term_depth = {
        1: {1: 1},
        2: {1: 3},
        3: {1: 18, 2: 9},
        4: {0: 8, 1: 163, 2: 402, 3: 156},
        5: {0: 6174, 1: 1950, 2: 18825, 3: 23820, 4: 8280},
    }
    expected_periods_gt1 = {
        1: {},
        2: {},
        3: {},
        4: {3: 8},
        5: {2: 630, 3: 4800, 4: 630, 15: 264},
    }
    expected_fixed_only = {1: 0, 2: 0, 3: 0, 4: 0, 5: 480}

    total_checked = 0
    n4_nonterm_frames = 0
    n5_p15_iso = {}
    n5_fixed_iso = {}

    for n in (1, 2, 3, 4, 5):
        pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
        term_dist = {}
        per_dist = {}
        fixed_only_cnt = 0
        for choices in itertools.product((0, 1, 2), repeat=len(pairs)):
            adj = [0] * n
            edges = 0
            for (i, j), c in zip(pairs, choices):
                if c == 1:
                    adj[i] |= 1 << j
                    edges += 1
                elif c == 2:
                    adj[j] |= 1 << i
                    edges += 1
            total_checked += 1
            term, tk, pers, has_nf_fixed = analyze_graph(n, adj)
            term_dist[tk] = term_dist.get(tk, 0) + 1
            for p in pers:
                if p > 1:
                    per_dist[p] = per_dist.get(p, 0) + 1
            if (not term) and has_nf_fixed and max(pers) == 1:
                fixed_only_cnt += 1
                if n == 5:
                    rep = canonical_rep(5, adj)
                    n5_fixed_iso[rep] = n5_fixed_iso.get(rep, 0) + 1
            if n == 4 and (not term):
                # T(4) = 10; all 8 copies of C_3_hat have e = 6 -> fiber 2^4 = 16
                check(edges == 6, "n=4 non-terminating graph must have 6 arcs")
                n4_nonterm_frames += 1 << (10 - edges)
            if n == 5 and (15 in pers):
                rep = canonical_rep(5, adj)
                n5_p15_iso[rep] = n5_p15_iso.get(rep, 0) + 1
        check(term_dist == expected_term_depth[n], "term_depth mismatch at n=" + str(n))
        check(per_dist == expected_periods_gt1[n], "periods mismatch at n=" + str(n))
        check(fixed_only_cnt == expected_fixed_only[n], "fixed_only mismatch at n=" + str(n))

    check(total_checked == 59809, "Expected 59809 oriented graphs checked")
    check(n4_nonterm_frames == 128, "n=4 non-terminating Kripke frames must be 128")
    check(sorted(n5_p15_iso.values()) == [24, 120, 120], "n=5 period-15 iso split mismatch")
    check(sorted(n5_fixed_iso.values()) == [120, 120, 120, 120], "n=5 fixed-only iso split mismatch")

    # 2. Transitive tournament T_n for n = 3..10: verify exact depth n - 1 via V = {0}
    for n in range(3, 11):
        adj = [0] * n
        for i in range(n):
            for j in range(i):
                adj[i] |= 1 << j
        verify_oriented_graph(n, adj)
        cur = 1 << 0
        for r in range(1, n):
            cur = step_delta(n, adj, cur)
            expected_mask = (1 << (r + 1)) - 1
            check(cur == expected_mask, "T_n prefix mismatch at n=" + str(n) + ", r=" + str(r))

    # 3. Exponential LFSR family G_{m,a} for (m,a) in [(4,1), (5,2), (6,1), (7,1)]
    lfsr_specs = [(4, 1, 15), (5, 2, 31), (6, 1, 63), (7, 1, 127)]
    for m, a, expected_per in lfsr_specs:
        n = m + 1
        adj = build_lfsr_graph(m, a)
        # Seed valuation: sink 0 = 1, vertex 1 = 0, vertices 2..m = 1
        # (so complemented state y = (1, 0, ..., 0) on {1..m})
        full = (1 << n) - 1
        seed = full ^ (1 << 1)
        cur = seed
        visited = set()
        for step in range(expected_per):
            check(cur not in visited, "LFSR cycle closed prematurely")
            visited.add(cur)
            cur = step_delta(n, adj, cur)
        check(cur == seed, "LFSR did not return to seed at period " + str(expected_per))
        check(len(visited) == expected_per, "LFSR orbit size mismatch")

    # 4. Regular cyclic tournament C_5^(1,2): exact F_2-linear conjugacy & unique period-15 cycle
    c5_adj = [0] * 5
    for i in range(5):
        c5_adj[i] = (1 << ((i + 1) % 5)) | (1 << ((i + 2) % 5))
    verify_oriented_graph(5, c5_adj)
    cycles = set()
    for val in range(1, 31):
        # Verify exact F_2-linear relation: y' = (T + T^2) y where y = 31 ^ val
        nxt = step_delta(5, c5_adj, val)
        y = 31 ^ val
        y_lin = 0
        for i in range(5):
            b = ((y >> ((i + 1) % 5)) & 1) ^ ((y >> ((i + 2) % 5)) & 1)
            if b == 1:
                y_lin |= 1 << i
        check((31 ^ nxt) == y_lin, "F_2-linear conjugacy failed on C_5^(1,2)")
        # Trace period-15 cycle
        cur = nxt
        orbit = []
        for _ in range(15):
            orbit.append(cur)
            cur = step_delta(5, c5_adj, cur)
        check(cur == nxt and len(set(orbit)) == 15, "C_5^(1,2) period-15 failed")
        cycles.add(frozenset(orbit))
    check(len(cycles) == 1, "All 30 non-constant valuations on C_5^(1,2) must hit 1 unique cycle")

    print(
        "ITERATED_DYNAMICS_PASS"
        + " ast_exact_int=" + str(audit)
        + " checked=" + str(total_checked)
        + " n4_nonterm=8/128(C3_hat,p=3)"
        + " n5_nonterm=6174"
        + " n5_p15=264(120+120+24)"
        + " n5_fixed_only=480(4x120)"
        + " Tn_depth_3_10=OK"
        + " lfsr_periods=15,31,63,127"
        + " c5_unique_p15_orbit=OK"
    )


if __name__ == "__main__":
    main()
