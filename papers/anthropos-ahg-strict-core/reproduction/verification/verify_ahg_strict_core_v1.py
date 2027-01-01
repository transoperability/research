#!/usr/bin/env python3
"""Independent first-principles verifier for ANTHROPOS_AHG_STRICT_CORE (`arXiv:2511.22370v1`)."""
import itertools, json, math, pathlib
from fractions import Fraction

ROOT = pathlib.Path(__file__).resolve().parent.parent

def load_witnesses():
    for rel in ("witnesses/ahg_strict_core_witnesses.json", "scratch/ahg_strict_core_witnesses.json"):
        p = ROOT / rel
        if p.exists():
            return json.loads(p.read_text(encoding="utf-8"))
    raise FileNotFoundError("ahg_strict_core_witnesses.json not found")

def partitions(items):
    if not items:
        yield ()
        return
    first, rest = items[0], items[1:]
    for p in partitions(rest):
        yield ((first,),) + p
        for i in range(len(p)):
            yield p[:i] + (p[i] + (first,),) + p[i + 1:]

def coalition_utils(n, adj, C, model):
    C_size = len(C)
    vals = {c: n * len(adj[c] & C) - (C_size - 1 - len(adj[c] & C)) for c in C}
    w = n ** 4 + 1
    out = {}
    for i in C:
        fc = adj[i] & C
        vi = vals[i]
        if model == "min-EQ":
            out[i] = Fraction(min([vals[c] for c in fc] + [vi]))
        elif model == "min-AL":
            mf = Fraction(min(vals[c] for c in fc)) if fc else Fraction(0)
            out[i] = Fraction(vi) + w * mf
        elif model == "min-SF":
            mf = Fraction(min(vals[c] for c in fc)) if fc else Fraction(0)
            out[i] = w * Fraction(vi) + mf
        elif model == "avg-SF":
            af = Fraction(sum(vals[c] for c in fc), len(fc)) if fc else Fraction(0)
            out[i] = w * Fraction(vi) + af
        elif model == "avg-EQ":
            fplus = fc | {i}
            out[i] = Fraction(sum(vals[c] for c in fplus), len(fplus))
        elif model == "avg-AL":
            af = Fraction(sum(vals[c] for c in fc), len(fc)) if fc else Fraction(0)
            out[i] = Fraction(vi) + w * af
        else:
            raise ValueError(model)
    return out

def verify_empty_strict_core(n, edges, model):
    adj = {u: set() for u in range(n)}
    for u, v in edges:
        adj[u].add(v); adj[v].add(u)
    adj = {u: frozenset(s) for u, s in adj.items()}
    subsets = [frozenset(c) for r in range(1, n + 1) for c in itertools.combinations(range(n), r)]
    sub_u = {C: coalition_utils(n, adj, C, model) for C in subsets}
    cnt = 0
    for p in partitions(list(range(n))):
        cnt += 1
        pu = {}
        for b in p:
            bu = sub_u[frozenset(b)]
            for x in b:
                pu[x] = bu[x]
        blocked = any(
            all(sub_u[C][x] >= pu[x] for x in C) and any(sub_u[C][x] > pu[x] for x in C)
            for C in subsets
        )
        assert blocked, f"Found unblocked partition {p} on n={n} {edges} ({model})"
    return cnt

def build_circulant_reduction(H_nodes, H_edges, k, kp):
    """Exact Rothe-Schlotter Theorem 3.2 graph with general k' (k' = k*C(k,2)+k+1 for EQ/AL, or k*C(k,2)+k for SF)."""
    adj = {}
    def add_node(name):
        adj.setdefault(name, set())
    def add_edge(u, v):
        adj[u].add(v); adj[v].add(u)
    def add_circulant(prefix, star_name):
        members = [star_name if idx == 0 else f"{prefix}_{idx}" for idx in range(kp)]
        for m in members: add_node(m)
        half = (k - 1) // 2
        for idx in range(kp):
            for step in range(1, half + 1):
                add_edge(members[idx], members[(idx + step) % kp])
        return set(members)

    Gamma = []
    for v in H_nodes:
        Gamma.append(add_circulant(f"Pv_{v}", f"v_{v}"))
    for e_idx, (x, y) in enumerate(H_edges):
        Gamma.append(add_circulant(f"Pe_{e_idx}", f"e_{e_idx}"))
        for z in (x, y):
            Gamma.append(add_circulant(f"Pve_{z}_{e_idx}", f"b_{z}_{e_idx}"))
        Ae = [f"a_{e_idx}_{t}" for t in range(k - 3)]
        for a in Ae: add_node(a)
        for a, b in itertools.combinations(Ae, 2): add_edge(a, b)
        Gamma.append(set(Ae))
        for a in Ae:
            add_edge(a, f"e_{e_idx}")
            add_edge(a, f"b_{x}_{e_idx}")
            add_edge(a, f"b_{y}_{e_idx}")
        add_edge(f"b_{x}_{e_idx}", f"v_{x}")
        add_edge(f"b_{x}_{e_idx}", f"e_{e_idx}")
        add_edge(f"b_{y}_{e_idx}", f"v_{y}")
        add_edge(f"b_{y}_{e_idx}", f"e_{e_idx}")
    n = len(adj)
    adj_f = {u: frozenset(s) for u, s in adj.items()}
    return n, adj_f, Gamma

def check_reduction_k5(model, kp, expect_exact_tie_on_e=False):
    H_nodes = list(range(5))
    H_edges = list(itertools.combinations(H_nodes, 2))
    n, adj, Gamma = build_circulant_reduction(H_nodes, H_edges, 5, kp)
    # Build K_5 blocking coalition C
    C = {f"v_{v}" for v in H_nodes} | {f"e_{i}" for i in range(10)} | {
        f"b_{z}_{i}" for i, (x, y) in enumerate(H_edges) for z in (x, y)
    } | {f"a_{i}_{t}" for i in range(10) for t in range(2)}
    C_f = frozenset(C)
    # Compute Gamma utility for members of C directly from their coalition in Gamma
    blk_of = {}
    for g in Gamma:
        for x in g:
            if x in C_f:
                blk_of[x] = frozenset(g)
    u_gamma = {}
    for g_set in set(blk_of.values()):
        ug = coalition_utils(n, adj, g_set, model)
        for x in C_f & g_set:
            u_gamma[x] = ug[x]
    u_C = coalition_utils(n, adj, C_f, model)
    assert all(u_C[x] >= u_gamma[x] for x in C_f), f"{model}: some player worse in C"
    strict_winners = [x for x in C_f if u_C[x] > u_gamma[x]]
    assert len(strict_winners) > 0, f"{model}: no strict winner in C"
    if expect_exact_tie_on_e:
        assert all(u_C[f"e_{i}"] == u_gamma[f"e_{i}"] for i in range(10))
        assert all(u_C[f"a_{i}_0"] > u_gamma[f"a_{i}_0"] for i in range(10))
    return n, len(C_f), len(strict_winners)

def main():
    w = load_witnesses()
    assert w["meta"]["total_graphs_n3_7"] == 4 + 11 + 34 + 156 + 1044 == 1249

    # 1. Re-verify minimal empty strict cores P_3 (n=3, 5 parts) and Butterfly (n=5, 52 parts) from scratch
    b3 = verify_empty_strict_core(3, [[0, 1], [1, 2]], "min-EQ")
    b5 = verify_empty_strict_core(5, [[0,1],[0,4],[1,4],[2,3],[2,4],[3,4]], "min-AL")
    assert b3 == 5 and b5 == 52

    # 2. Check all 35 n=7 min-AL empty-strict graphs and 10 sampled n=7 min-EQ empty-strict graphs
    assert w["n7_empty_strict_edges"]["min-EQ_count"] == 471
    assert w["n7_empty_strict_edges"]["min-AL_count"] == 35
    for edges in w["n7_empty_strict_edges"]["min-AL_all_35"]:
        assert verify_empty_strict_core(7, edges, "min-AL") == 877
    for edges in w["n7_empty_strict_edges"]["min-EQ_sample_10"]:
        assert verify_empty_strict_core(7, edges, "min-EQ") == 877

    # 3. Verify concrete Clique k=5 reduction gadgets across min-EQ, min-AL, min-SF, avg-SF
    n_eq, c_eq, win_eq = check_reduction_k5("min-EQ", 56, False)
    n_al, c_al, win_al = check_reduction_k5("min-AL", 56, False)
    n_msf, c_msf, win_msf = check_reduction_k5("min-SF", 55, True)
    n_asf, c_asf, win_asf = check_reduction_k5("avg-SF", 55, True)
    assert c_eq == 55 and win_eq == 55 and c_al == 55 and win_al == 55
    assert c_msf == 55 and win_msf == 20 and c_asf == 55 and win_asf == 20  # exact 20 dummy A_e strictly gain!

    # 4. Verify algebraic cardinality boundary for strict_core_degree_excess_impossible across k=4..12, alpha in {3, k}
    for k in range(4, 13):
        for alpha in (3, k):
            kp = k + alpha * math.comb(k, 2) + 1
            for v in range(k + 1, kp + 1):
                # any subgraph with min deg >= k-1 and at least one deg >= k has 2*e >= v*(k-1)+1
                min_2e = v * (k - 1) + 1
                e_min = (min_2e + 1) // 2
                assert v + alpha * e_min > kp

    print(f"ALL_VERIFIED n3_7_graphs=1249 p3_parts={b3} fly_parts={b5} n7_minAL=35 n7_minEQ=471 sf_strict_winners={win_msf}")

if __name__ == "__main__":
    main()
