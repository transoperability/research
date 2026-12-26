"""Exact rational verification for Cyclic Pendant Modules under avg-EQ.

Uses pure integer and fractions.Fraction arithmetic with zero floating-point
operations, zero division operators, and zero assert statements.
"""

import ast
from fractions import Fraction
from itertools import combinations
from pathlib import Path


def check_ast_hygiene(source_text):
    tree = ast.parse(source_text)
    floats = 0
    float_calls = 0
    asserts = 0
    divs = 0
    floor_divs = 0
    evals = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Assert):
            asserts += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            divs += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.FloorDiv):
            floor_divs += 1
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, (ast.Div, ast.FloorDiv)):
            divs += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "float":
                float_calls += 1
            elif node.func.id in ("eval", "exec"):
                evals += 1
    if floats or float_calls or asserts or divs or floor_divs or evals:
        raise RuntimeError(
            f"AST hygiene violation: floats={floats} float_calls={float_calls} "
            f"asserts={asserts} divs={divs} floor_divs={floor_divs} evals={evals}"
        )


def build_cyclic_multi_bridge(core_edges, m, bridges):
    adj = {i: set() for i in range(m)}
    for u, v in core_edges:
        adj[u].add(v)
        adj[v].add(u)
    next_id = m
    mod_nodes = {w: [] for w in range(m)}
    roots = {w: [] for w in range(m)}
    for w in range(m):
        for tw_j, m_edges in bridges[w]:
            nodes = list(range(next_id, next_id + tw_j))
            next_id += tw_j
            for nd in nodes:
                adj[nd] = set()
            root = nodes[0]
            roots[w].append(root)
            mod_nodes[w].append(nodes)
            adj[w].add(root)
            adj[root].add(w)
            for a, b in m_edges:
                adj[nodes[a]].add(nodes[b])
                adj[nodes[b]].add(nodes[a])
    return adj, next_id, mod_nodes, roots


def u_payoff(adj, N, S):
    S_set = set(S)
    s = len(S_set)
    deg_S = {i: len(adj[i] & S_set) for i in S_set}
    v = {i: (N + 1) * deg_S[i] - (s - 1) for i in S_set}
    u = {}
    for i in S_set:
        tot = v[i] + sum(v[j] for j in (adj[i] & S_set))
        u[i] = Fraction(tot, deg_S[i] + 1)
    return u


def is_connected(adj, S):
    if not S:
        return False
    S_set = set(S)
    start = next(iter(S_set))
    seen = {start}
    stack = [start]
    while stack:
        u = stack.pop()
        for v in adj[u]:
            if v in S_set and v not in seen:
                seen.add(v)
                stack.append(v)
    return len(seen) == len(S_set)


def strict_blockers(adj, N):
    V = list(range(N))
    uV = u_payoff(adj, N, V)
    blockers = []
    for sz in range(1, N):
        for S in combinations(V, sz):
            if not is_connected(adj, S):
                continue
            uS = u_payoff(adj, N, S)
            if all(uS[i] > uV[i] for i in S):
                blockers.append(S)
    return blockers


def core_adj_from_edges(core_edges, m):
    cadj = {i: set() for i in range(m)}
    for u, v in core_edges:
        cadj[u].add(v)
        cadj[v].add(u)
    return cadj


def main():
    check_ast_hygiene(Path(__file__).read_text(encoding="utf-8"))

    k4_edges = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    p4_edges = [(0, 1), (1, 2), (2, 3)]
    c6_edges = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0)]
    p3c4_edges = [
        (0, 1), (1, 2), (3, 4), (4, 5), (5, 6), (6, 3),
        (0, 3), (0, 4), (0, 5), (0, 6),
        (1, 3), (1, 4), (1, 5), (1, 6),
        (2, 3), (2, 4), (2, 5), (2, 6),
    ]

    cores = [
        ("K4", 4, k4_edges),
        ("P4", 4, p4_edges),
        ("C6", 6, c6_edges),
        ("P3+C4", 7, p3c4_edges),
    ]

    # 6-vertex module variants with identical (t=6, r=3):
    # base tree: root=0, neighbors={1,2,3}, extra={4,5} attached to 1
    base_mod_edges = [(0, 1), (0, 2), (0, 3), (1, 4), (1, 5)]
    mod_variants = [
        ("tree", base_mod_edges),
        ("dist_tri", base_mod_edges + [(4, 5)]),
        ("near_tri", base_mod_edges + [(2, 3)]),
        ("both_tri", base_mod_edges + [(4, 5), (2, 3)]),
        ("near_k4", base_mod_edges + [(1, 2), (2, 3), (1, 3)]),
        ("full_dense", base_mod_edges + [(1, 2), (2, 3), (1, 3), (4, 5), (2, 4)]),
    ]

    grid_checks = 0
    invariance_checks = 0

    for cname, m, cedges in cores:
        cadj = core_adj_from_edges(cedges, m)
        w = 0
        z = sorted(cadj[w])[0]
        # Build reference tree system and compare against cyclic variants at z
        ref_sigs = None
        for vname, medges in mod_variants:
            bridges = {u: [(1, [])] for u in range(m)}
            bridges[w] = [(2, [(0, 1)]), (1, [])]
            bridges[z] = [(6, medges), (2, [(0, 1)])]
            adj, N, mod_nodes, roots = build_cyclic_multi_bridge(cedges, m, bridges)
            V = list(range(N))
            uV = u_payoff(adj, N, V)

            # Theorem 1: Invariance of H_w^full, H_w^({0}), neighbor veto at z, and M_{z,K}^+
            Hw_full = set([w]) | cadj[w] | set(mod_nodes[w][0]) | set(mod_nodes[w][1])
            Hw_part = set([w]) | cadj[w] | set(mod_nodes[w][0])
            uHf = u_payoff(adj, N, Hw_full)
            uHp = u_payoff(adj, N, Hw_part)
            Mz_p = set([z]) | set(mod_nodes[z][0])
            Mz_all = set([z]) | set(mod_nodes[z][0]) | set(mod_nodes[z][1])
            uMp = u_payoff(adj, N, Mz_p)
            uMall = u_payoff(adj, N, Mz_all)
            sigs = (
                uV[w] - uHf[w],
                uV[w] - uHp[w],
                uV[z] - uHf[z],
                uV[z] - uHp[z],
                uMp[z] - uV[z],
                uMall[z] - uV[z],
                uMp[roots[z][0]] - uV[roots[z][0]],
            )
            if ref_sigs is None:
                ref_sigs = sigs
            elif sigs != ref_sigs:
                raise RuntimeError(f"Theorem 1 invariance failed on {cname} {vname}")
            invariance_checks += 7

            # Theorem 2: Exact Pure-Module Peeling M_{z,0} (without z)
            for mod_idx in [0, 1]:
                M = mod_nodes[z][mod_idx]
                t_zj = len(M)
                x = roots[z][mod_idx]
                M_set = set(M)
                N_M_x = adj[x] & M_set
                r_zj = len(N_M_x)
                d_Cz = len(cadj[z])
                b_z = len(bridges[z])
                Sigma_in = sum(len(adj[y] & M_set) for y in N_M_x)
                uM = u_payoff(adj, N, M)

                # (i) Non-root, non-neighbor vertices
                for v in M:
                    if v != x and v not in N_M_x:
                        rhs_v = Fraction(N - t_zj, 1)
                        if uM[v] - uV[v] != rhs_v:
                            raise RuntimeError(f"Thm 2(i) failed on {cname} {vname}")
                        grid_checks += 1

                # (ii) Root-neighbors
                for y in N_M_x:
                    dy = len(adj[y] & M_set)
                    lhs_y = (dy + 1) * (uM[y] - uV[y])
                    rhs_y = Fraction((dy + 1) * (N - t_zj) - (N + 1), 1)
                    if lhs_y != rhs_y:
                        raise RuntimeError(f"Thm 2(ii) failed on {cname} {vname}")
                    grid_checks += 1

                # (iii) Root x
                lhs_x = (r_zj + 1) * (r_zj + 2) * (uM[x] - uV[x])
                rhs_x = Fraction(
                    (N + 1) * (Sigma_in - 1 - (r_zj + 1) * (d_Cz + b_z))
                    + (r_zj + 1) * (r_zj + 2) * (N - t_zj),
                    1,
                )
                if lhs_x != rhs_x:
                    raise RuntimeError(f"Thm 2(iii) failed on {cname} {vname}")
                grid_checks += 1

                # Theorem 3: Sigma_in = r_zj + 2 * c_root + c_ext
                c_root = 0
                for u1, u2 in combinations(N_M_x, 2):
                    if u2 in adj[u1]:
                        c_root += 1
                outer = M_set - N_M_x - {x}
                c_ext = 0
                for u1 in N_M_x:
                    c_ext += len(adj[u1] & outer)
                if Sigma_in != r_zj + 2 * c_root + c_ext:
                    raise RuntimeError(f"Thm 3 Sigma_in decomposition failed on {cname} {vname}")
                grid_checks += 1

    # Exhaustive SC(G) instances (Table 1)
    instances = [
        # Group 1: K4, b=(1,1,1,1), t=(1,5,1,1), N=12, K_{1,4} + chords
        ("K4_t5_c0", 4, k4_edges, {0: [(1, [])], 1: [(5, [(0,1),(0,2),(0,3),(0,4)])], 2: [(1, [])], 3: [(1, [])]}, 0, Fraction(-11, 30)),
        ("K4_t5_c1", 4, k4_edges, {0: [(1, [])], 1: [(5, [(0,1),(0,2),(0,3),(0,4),(1,2)])], 2: [(1, [])], 3: [(1, [])]}, 1, Fraction(1, 2)),
        ("K4_t5_K5", 4, k4_edges, {0: [(1, [])], 1: [(5, list(combinations(range(5), 2)))], 2: [(1, [])], 3: [(1, [])]}, 1, Fraction(29, 6)),
        # Group 2: K4, b=(1,1,1,1), t=(1,6,1,1), N=13, K_{1,5} + chords (leaf veto vs covered)
        ("K4_t6_c0", 4, k4_edges, {0: [(1, [])], 1: [(6, [(0,1),(0,2),(0,3),(0,4),(0,5)])], 2: [(1, [])], 3: [(1, [])]}, 0, Fraction(1, 3)),
        ("K4_t6_c2", 4, k4_edges, {0: [(1, [])], 1: [(6, [(0,1),(0,2),(0,3),(0,4),(0,5),(1,2),(3,4)])], 2: [(1, [])], 3: [(1, [])]}, 0, Fraction(5, 3)),
        ("K4_t6_c3cov", 4, k4_edges, {0: [(1, [])], 1: [(6, [(0,1),(0,2),(0,3),(0,4),(0,5),(1,2),(2,3),(4,5)])], 2: [(1, [])], 3: [(1, [])]}, 1, Fraction(7, 3)),
        # Group 3: K4, b=(2,1,1,1), t=(2,6,1,1), N=14, distant vs near triangle
        ("K4_b2_dist", 4, k4_edges, {0: [(1, []),(1, [])], 1: [(6, base_mod_edges + [(4,5)])], 2: [(1, [])], 3: [(1, [])]}, 3, Fraction(-1, 1)),
        ("K4_b2_near", 4, k4_edges, {0: [(1, []),(1, [])], 1: [(6, base_mod_edges + [(2,3)])], 2: [(1, [])], 3: [(1, [])]}, 4, Fraction(1, 2)),
        ("K4_b2_k4p", 4, k4_edges, {0: [(1, []),(1, [])], 1: [(6, base_mod_edges + [(1,2),(2,3),(1,3)])], 2: [(1, [])], 3: [(1, [])]}, 6, Fraction(7, 2)),
    ]

    inst_checks = 0
    for name, m, cedges, bridges, exp_bl, exp_root_diff in instances:
        adj, N, mod_nodes, roots = build_cyclic_multi_bridge(cedges, m, bridges)
        bl = strict_blockers(adj, N)
        uV = u_payoff(adj, N, list(range(N)))
        M1 = mod_nodes[1][0]
        uM1 = u_payoff(adj, N, M1)
        x1 = roots[1][0]
        if len(bl) != exp_bl:
            raise RuntimeError(f"Instance {name}: expected {exp_bl} blockers, got {len(bl)}")
        if uM1[x1] - uV[x1] != exp_root_diff:
            raise RuntimeError(f"Instance {name}: expected root diff {exp_root_diff}, got {uM1[x1] - uV[x1]}")
        inst_checks += 1

    # Negative controls: verify broken/perturbed invariants fail equality
    neg_controls = 0
    adj_nc, N_nc, mod_nc, roots_nc = build_cyclic_multi_bridge(
        k4_edges, 4, {0: [(1, [])], 1: [(5, [(0,1),(0,2),(0,3),(0,4),(1,2)])], 2: [(1, [])], 3: [(1, [])]}
    )
    uV_nc = u_payoff(adj_nc, N_nc, list(range(N_nc)))
    M_nc = mod_nc[1][0]
    uM_nc = u_payoff(adj_nc, N_nc, M_nc)
    x_nc = roots_nc[1][0]
    # Wrong Sigma_in (tree value 4 instead of 6) must fail Thm 2(iii)
    wrong_rhs = Fraction((N_nc + 1) * (4 - 1 - 5 * 4) + 30 * (N_nc - 5), 1)
    if 30 * (uM_nc[x_nc] - uV_nc[x_nc]) == wrong_rhs:
        raise RuntimeError("Negative control 1 unexpectedly matched!")
    neg_controls += 1

    # Wrong c_root (0 instead of 1) must fail Thm 3 decomposition
    Sigma_actual = sum(len(adj_nc[y] & set(M_nc)) for y in (adj_nc[x_nc] & set(M_nc)))
    if Sigma_actual == 4 + 2 * 0 + 0:
        raise RuntimeError("Negative control 2 unexpectedly matched!")
    neg_controls += 1

    print(
        f"INVARIANCE_CHECKS={invariance_checks} GRID_CHECKS={grid_checks} "
        f"INSTANCE_CHECKS={inst_checks} NEG_CONTROLS={neg_controls} STATUS=PASS_ALL"
    )


if __name__ == "__main__":
    main()
