"""Exact rational verification for Tree-Depth Invariance, Neighbor Veto, and Branch Peeling.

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


def build_core_and_trees(core_edges, m, trees):
    adj = {i: set() for i in range(m)}
    for u, v in core_edges:
        adj[u].add(v)
        adj[v].add(u)
    next_id = m
    tree_nodes = {}
    roots = {}
    for w in range(m):
        tw, t_edges = trees[w]
        nodes = list(range(next_id, next_id + tw))
        next_id += tw
        for nd in nodes:
            adj[nd] = set()
        root = nodes[0]
        roots[w] = root
        tree_nodes[w] = nodes
        adj[w].add(root)
        adj[root].add(w)
        for a, b in t_edges:
            adj[nodes[a]].add(nodes[b])
            adj[nodes[b]].add(nodes[a])
    return adj, next_id, tree_nodes, roots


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
    vis = {start}
    stack = [start]
    while stack:
        cur = stack.pop()
        for nb in adj[cur]:
            if nb in S_set and nb not in vis:
                vis.add(nb)
                stack.append(nb)
    return len(vis) == len(S_set)


def core_p3_c4():
    edges = [(0, 1), (1, 2), (3, 4), (4, 5), (5, 6), (6, 3)]
    for u in (0, 1, 2):
        for v in (3, 4, 5, 6):
            edges.append((u, v))
    return 7, edges


def core_k4():
    return 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]


def core_p4():
    return 4, [(0, 1), (1, 2), (2, 3)]


def core_c6():
    return 6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0)]


def delta_d0(core_adj, w):
    closed_w = {w} | core_adj[w]
    return sum(len(core_adj[z] - closed_w) + 1 for z in core_adj[w])


def make_path_edges(t):
    return [(i, i + 1) for i in range(t - 1)]


def make_star_edges(t):
    return [(0, i) for i in range(1, t)]


def make_root_branch_edges(t, r):
    if r == 0:
        return []
    edges = [(0, i) for i in range(1, r + 1)]
    cur = 1
    for nd in range(r + 1, t):
        edges.append((cur, nd))
        cur = nd
    return edges


def verify_all():
    src = Path(__file__).read_text(encoding="utf-8")
    check_ast_hygiene(src)

    grid_checks = 0
    instance_checks = 0
    neg_controls = 0

    # 1. Theorem 1: Hub-Perspective Tree-Order Invariance across cores & topologies
    cores = [core_k4(), core_p4(), core_c6(), core_p3_c4()]
    for m, core_edges in cores:
        core_adj = {i: set() for i in range(m)}
        for a, b in core_edges:
            core_adj[a].add(b)
            core_adj[b].add(a)
        for w in range(m):
            dC = len(core_adj[w])
            dd0 = delta_d0(core_adj, w)
            for tw in (1, 3, 6):
                for tz_other in (1, 4, 8):
                    for topo_fn in (make_path_edges, make_star_edges):
                        trees = []
                        for z in range(m):
                            if z == w:
                                trees.append((tw, topo_fn(tw)))
                            elif z == (w + 1) % m:
                                trees.append((tz_other, topo_fn(tz_other)))
                            else:
                                trees.append((1, []))
                        adj, N, tree_nodes, _ = build_core_and_trees(core_edges, m, trees)
                        uV = u_payoff(adj, N, range(N))
                        Hw = ({w} | core_adj[w]) | set(tree_nodes[w])
                        uH = u_payoff(adj, N, Hw)
                        lhs = Fraction(dC + 2) * (uV[w] - uH[w])
                        T_tot = sum(trees[z][0] - 1 for z in range(m) if z != w)
                        rhs = (
                            dd0 * tw
                            + (dd0 - dC - 2) * T_tot
                            + 2 * m * dd0
                            - (dC + 2) * (2 * m - dC - 2)
                        )
                        if lhs != Fraction(rhs):
                            raise RuntimeError("Theorem 1 identity mismatch")
                        grid_checks += 1

    # 2. Theorem 2: Neighbor-Veto Root-Degree Identity across K4, P4, C6, P3+C4
    for m, core_edges in cores:
        core_adj = {i: set() for i in range(m)}
        for a, b in core_edges:
            core_adj[a].add(b)
            core_adj[b].add(a)
        for w in range(m):
            for z in sorted(core_adj[w]):
                dCz = len(core_adj[z])
                closed_w = {w} | core_adj[w]
                dHz = len(core_adj[z] & closed_w)
                sum_V_nbr_z = sum(len(core_adj[y]) + 1 for y in core_adj[z])
                sum_H_nbr_z = sum(
                    len(core_adj[y] & closed_w) + (1 if y == w else 0)
                    for y in (core_adj[z] & closed_w)
                )
                for tz in (1, 5, 8):
                    for rz in range(0, tz):
                        if tz == 1 and rz > 0:
                            continue
                        if tz > 1 and rz == 0:
                            continue
                        trees = []
                        for v_idx in range(m):
                            if v_idx == z:
                                trees.append((tz, make_root_branch_edges(tz, rz)))
                            else:
                                trees.append((1, []))
                        adj, N, tree_nodes, _ = build_core_and_trees(core_edges, m, trees)
                        uV = u_payoff(adj, N, range(N))
                        Hw = closed_w | set(tree_nodes[w])
                        kH = len(Hw)
                        uH = u_payoff(adj, N, Hw)
                        lhs = Fraction((dCz + 2) * (dHz + 1)) * (uV[z] - uH[z])
                        A_V = (N + 1) * (dCz + 2 + sum_V_nbr_z) - (dCz + 2) * (N - 1)
                        A_H = (N + 1) * (dHz + sum_H_nbr_z) - (dHz + 1) * (kH - 1)
                        rhs = (dHz + 1) * (A_V + (N + 1) * rz) - (dCz + 2) * A_H
                        if lhs != Fraction(rhs):
                            raise RuntimeError("Theorem 2 neighbor-veto identity mismatch")
                        grid_checks += 1

    # 3. Theorem 3: Pendant-Tree-Plus-Hub Branch-Peeling Identity
    for m, core_edges in cores:
        core_adj = {i: set() for i in range(m)}
        for a, b in core_edges:
            core_adj[a].add(b)
            core_adj[b].add(a)
        for z in range(m):
            dCz = len(core_adj[z])
            sigma_Cz = sum(len(core_adj[y]) for y in core_adj[z])
            for tz in (2, 8, 12, 13):
                for rz in (1, tz - 1):
                    trees = []
                    for v_idx in range(m):
                        if v_idx == z:
                            trees.append((tz, make_root_branch_edges(tz, rz)))
                        else:
                            trees.append((1, []))
                    adj, N, tree_nodes, _ = build_core_and_trees(core_edges, m, trees)
                    uV = u_payoff(adj, N, range(N))
                    Tz_plus = set(tree_nodes[z]) | {z}
                    uT = u_payoff(adj, N, Tz_plus)
                    lhs = Fraction(2 * (dCz + 2)) * (uT[z] - uV[z])
                    rhs = (N + 1) * (dCz * rz - 2 * sigma_Cz - 2 * dCz) + 2 * (dCz + 2) * (N - 1 - tz)
                    if lhs != Fraction(rhs):
                        raise RuntimeError("Theorem 3 branch-peeling identity mismatch")
                    # Verify non-root tree vertices gain N-1-tz > 0 and root satisfies exact identity
                    root_z = tree_nodes[z][0]
                    for y in tree_nodes[z]:
                        if y == root_z:
                            if Fraction(rz + 2) * (uT[y] - uV[y]) != Fraction((rz + 2) * (N - 1 - tz) - (N + 1) * dCz):
                                raise RuntimeError("Root vertex identity mismatch in Tz_plus")
                        else:
                            if uT[y] - uV[y] != Fraction(N - 1 - tz):
                                raise RuntimeError("Non-root tree vertex gain mismatch in Tz_plus")
                    grid_checks += 1

    # 4. Exhaustive SC(G) comparisons on K4 (N=15, t=(1,8,1,1))
    m4, e4 = core_k4()
    k4_cases = [
        ("P8", make_path_edges(8), 31, 31),
        ("BinTree8", [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (2, 6), (3, 7)], 11, 11),
        ("NearStar_r6", make_root_branch_edges(8, 6), 0, 0),
        ("Star_K1_7", make_star_edges(8), 1, 1),
    ]
    for name, t1_edges, exp_weak, exp_strict in k4_cases:
        trees = [(1, []), (8, t1_edges), (1, []), (1, [])]
        adj, N, _, _ = build_core_and_trees(e4, m4, trees)
        uV = u_payoff(adj, N, range(N))
        weak_cnt = 0
        strict_cnt = 0
        for sz in range(1, N):
            for S in combinations(range(N), sz):
                if not is_connected(adj, S):
                    continue
                uS = u_payoff(adj, N, S)
                if all(uS[i] >= uV[i] for i in S):
                    weak_cnt += 1
                    if any(uS[i] > uV[i] for i in S):
                        strict_cnt += 1
        if weak_cnt != exp_weak or strict_cnt != exp_strict:
            raise RuntimeError(f"Exhaustive SC(G) mismatch for {name}: {weak_cnt}/{strict_cnt}")
        instance_checks += 1

    # 5. Negative controls: adding a second bridge edge breaks the single-bridge invariance
    adj_nc, N_nc, tnodes_nc, _ = build_core_and_trees(
        e4, m4, [(1, []), (8, make_star_edges(8)), (1, []), (1, [])]
    )
    # Add second bridge from vertex 1 to leaf tnodes_nc[1][1]
    adj_nc[1].add(tnodes_nc[1][1])
    adj_nc[tnodes_nc[1][1]].add(1)
    uV_nc = u_payoff(adj_nc, N_nc, range(N_nc))
    H1_nc = {0, 1, 2, 3} | set(tnodes_nc[1])
    uH1_nc = u_payoff(adj_nc, N_nc, H1_nc)
    # Single-bridge Theorem 1 formula gives 5*(uV[1]-uH1[1]) = 33, which must NOT match
    if Fraction(5) * (uV_nc[1] - uH1_nc[1]) == Fraction(33):
        raise RuntimeError("Negative control 1 failed")
    neg_controls += 1

    # Negative control 2: P3+C4 v0 at r=11 vs r=12 (t=12 vs t=13)
    m7, e7 = core_p3_c4()
    adj_p11, N11, tn11, _ = build_core_and_trees(
        e7, m7, [(1, [])] * 3 + [(12, make_star_edges(12))] + [(1, [])] * 3
    )
    uV11 = u_payoff(adj_p11, N11, range(N11))
    uT11 = u_payoff(adj_p11, N11, set(tn11[3]) | {3})
    if not (uT11[3] < uV11[3]):
        raise RuntimeError("Negative control 2 (P3+C4 r=11) failed")
    neg_controls += 1

    adj_p12, N12, tn12, _ = build_core_and_trees(
        e7, m7, [(1, [])] * 3 + [(13, make_star_edges(13))] + [(1, [])] * 3
    )
    uV12 = u_payoff(adj_p12, N12, range(N12))
    uT12 = u_payoff(adj_p12, N12, set(tn12[3]) | {3})
    if not (uT12[3] > uV12[3]):
        raise RuntimeError("Positive flip P3+C4 r=12 failed")
    instance_checks += 1

    print(
        f"GRID_CHECKS={grid_checks} INSTANCE_CHECKS={instance_checks} "
        f"NEG_CONTROLS={neg_controls} STATUS=PASS_ALL"
    )


if __name__ == "__main__":
    verify_all()
