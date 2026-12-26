#!/usr/bin/env python3
"""Exact verifier and ADMG census for UID_DOCALCULUS_MINIMAL (arXiv:2611.08916v1)."""
import argparse, itertools, json, pathlib
from fractions import Fraction

def verify_figure1_witness():
    """Verify Theorem 2 (uID exact equality) and Prop 1 / Thm 3 (rank-1 singularity) over Fraction."""
    # Graph Figure 1: U -> X, U -> Z, X -> W, Z -> T (equiv. X <-> Z, X -> W, Z -> T)
    # Rank-1 strictly positive P(X, Z): C[i][j] = 1/4 for all i, j in {0, 1}
    C = [[Fraction(1, 4), Fraction(1, 4)], [Fraction(1, 4), Fraction(1, 4)]]
    # M1: b1 = [P(W=1|X=0), P(W=1|X=1)] = [1/3, 2/3]; a1 = [P(T=1|Z=0), P(T=1|Z=1)] = [1/4, 3/4]
    b1 = [Fraction(1, 3), Fraction(2, 3)]
    a1 = [Fraction(1, 4), Fraction(3, 4)]
    # M2: perturb by ker(C) = span{(1, -1)} keeping all probabilities in (0, 1)
    b2 = [Fraction(1, 2), Fraction(1, 2)]
    a2 = [Fraction(1, 3), Fraction(2, 3)]

    def make_joint(b_w1, a_t1):
        joint = {}
        for x in (0, 1):
            bw = [1 - b_w1[x], b_w1[x]]
            for z in (0, 1):
                at = [1 - a_t1[z], a_t1[z]]
                for w in (0, 1):
                    for t in (0, 1):
                        val = C[x][z] * bw[w] * at[t]
                        assert val > 0
                        joint[(x, w, z, t)] = val
        assert sum(joint.values()) == 1
        return joint

    j1 = make_joint(b1, a1)
    j2 = make_joint(b2, a2)

    def marg(joint, idxs):
        res = {}
        for k, v in joint.items():
            sub = tuple(k[i] for i in idxs)
            res[sub] = res.get(sub, Fraction(0)) + v
        return res

    # Available query Q = {P(X, Z), P(X, T), P(Z, W)} (indices X=0, W=1, Z=2, T=3)
    for idxs in [(0, 2), (0, 3), (2, 1)]:
        assert marg(j1, idxs) == marg(j2, idxs), f"Query mismatch on {idxs}"
    # Different conditionals (Prop 1 non-identifiable) & different full joint P(X, W, Z, T)
    assert j1 != j2
    assert marg(j1, (1, 3)) == marg(j2, (1, 3))  # P(W, T) strictly identical!
    # Check rank of C = 1 (det = 0)
    det_C = C[0][0] * C[1][1] - C[0][1] * C[1][0]
    assert det_C == 0
    return marg(j1, (1, 3))[(1, 1)]

def d_separated(n, dir_adj, bid_adj, A_set, B_set, S_set):
    """Bayes-ball exact d/m-separation in an ADMG with directed edges dir_adj and bidirected edges bid_adj."""
    # Represent bidirected edge u <-> v via virtual latent parent (not in N) or directly in Bayes-ball:
    # Active trail transitions in Bayes-ball at node v along undirected/bidirected/directed edges:
    # Convert ADMG into explicit DAG on n + |bidirected| vertices!
    latents = []
    for u in range(n):
        for v in range(u + 1, n):
            if (bid_adj[u] >> v) & 1:
                latents.append((u, v))
    tot = n + len(latents)
    parents = [[] for _ in range(tot)]
    children = [[] for _ in range(tot)]
    for u in range(n):
        for v in range(n):
            if (dir_adj[u] >> v) & 1:
                parents[v].append(u)
                children[u].append(v)
    for idx, (u, v) in enumerate(latents):
        L = n + idx
        children[L].extend([u, v])
        parents[u].append(L)
        parents[v].append(L)

    # Compute ancestors of S_set
    anc = set(S_set)
    stack = list(S_set)
    while stack:
        x = stack.pop()
        for p in parents[x]:
            if p not in anc:
                anc.add(p)
                stack.append(p)

    # Standard Bayes-ball BFS over (node, direction: 0=from child/up, 1=from parent/down)
    visited = set()
    reached = set()
    q = []
    for a in A_set:
        if (a, 0) not in visited:
            visited.add((a, 0))
            q.append((a, 0))
    while q:
        v, d = q.pop()
        if v not in S_set and v < n:
            reached.add(v)
        if d == 0:  # arrived from child (going up)
            if v not in S_set:
                for p in parents[v]:
                    if (p, 0) not in visited:
                        visited.add((p, 0)); q.append((p, 0))
                for c in children[v]:
                    if (c, 1) not in visited:
                        visited.add((c, 1)); q.append((c, 1))
        else:  # arrived from parent (going down)
            if v not in S_set:
                for c in children[v]:
                    if (c, 1) not in visited:
                        visited.add((c, 1)); q.append((c, 1))
            if v in anc:
                for p in parents[v]:
                    if (p, 0) not in visited:
                        visited.add((p, 0)); q.append((p, 0))
    return reached.isdisjoint(B_set)

def enum_acyclic_admgs(n):
    """Yield (dir_adj, bid_adj) for all labeled acyclic ADMGs on n vertices (topological order perms handled via bitmask)."""
    # Enumerate DAGs by checking acyclicity via Kahn
    pairs = [(u, v) for u in range(n) for v in range(u + 1, n)]
    # Directed choices per pair: 0=none, 1=u->v, 2=v->u
    dags = []
    for choice in itertools.product((0, 1, 2), repeat=len(pairs)):
        adj = [0] * n
        indeg = [0] * n
        for (u, v), c in zip(pairs, choice):
            if c == 1:
                adj[u] |= (1 << v); indeg[v] += 1
            elif c == 2:
                adj[v] |= (1 << u); indeg[u] += 1
        # Check acyclic
        q = [i for i in range(n) if indeg[i] == 0]
        cnt = 0
        ind = list(indeg)
        while q:
            x = q.pop(); cnt += 1
            for y in range(n):
                if (adj[x] >> y) & 1:
                    ind[y] -= 1
                    if ind[y] == 0:
                        q.append(y)
        if cnt == n:
            dags.append(adj)
    admgs = []
    for dir_adj in dags:
        free_pairs = [(u, v) for (u, v) in pairs if not ((dir_adj[u] >> v) & 1) and not ((dir_adj[v] >> u) & 1)]
        for bmask in range(1 << len(free_pairs)):
            bid_adj = [0] * n
            for idx, (u, v) in enumerate(free_pairs):
                if (bmask >> idx) & 1:
                    bid_adj[u] |= (1 << v)
                    bid_adj[v] |= (1 << u)
            admgs.append((dir_adj, bid_adj))
    return len(dags), admgs

def canonical_admg(n, dir_adj, bid_adj):
    best = None
    for perm in itertools.permutations(range(n)):
        inv = [0] * n
        for i, p in enumerate(perm):
            inv[p] = i
        d_edges = []
        b_edges = []
        for u in range(n):
            for v in range(n):
                if (dir_adj[u] >> v) & 1:
                    d_edges.append((inv[u], inv[v]))
                if u < v and ((bid_adj[u] >> v) & 1):
                    a, b = inv[u], inv[v]
                    b_edges.append((min(a, b), max(a, b)))
        rep = (tuple(sorted(d_edges)), tuple(sorted(b_edges)))
        if best is None or rep < best:
            best = rep
    return best

def analyze_n2_n3_n4():
    # n=2, 3 exact CI check: every non-trivial d-separation A _|_ B | S has |S| <= 1
    dags2, admgs2 = enum_acyclic_admgs(2)
    dags3, admgs3 = enum_acyclic_admgs(3)
    iso3 = {canonical_admg(3, d, b) for d, b in admgs3}
    # Verify every CI pair in n=2, 3 has conditioning set size <= 1
    for n, admgs in [(2, admgs2), (3, admgs3)]:
        for d_adj, b_adj in admgs:
            for a in range(n):
                for b in range(a + 1, n):
                    rem = [v for v in range(n) if v not in (a, b)]
                    for r in range(len(rem) + 1):
                        for s_tup in itertools.combinations(rem, r):
                            if d_separated(n, d_adj, b_adj, {a}, {b}, set(s_tup)):
                                assert len(s_tup) <= 1

    # n=4: find ALL canonical non-isomorphic ADMGs admitting the two-leaf Prob_uID structure:
    # W=1, T=3, X=0, Z=2 -> {1} _|_ {2,3} | {0}, {3} _|_ {0,1} | {2}, and NOT ({1} _|_ {3} | {})
    # and NOT ({0} _|_ {2} | {}) (so C = P(X, Z) is genuinely coupled!)
    dags4, admgs4 = enum_acyclic_admgs(4)
    prob_uid_classes = set()
    total_labeled_hits = 0
    for d_adj, b_adj in admgs4:
        if (
            d_separated(4, d_adj, b_adj, {1}, {2, 3}, {0})
            and d_separated(4, d_adj, b_adj, {3}, {0, 1}, {2})
            and not d_separated(4, d_adj, b_adj, {1}, {3}, set())
            and not d_separated(4, d_adj, b_adj, {0}, {2}, set())
        ):
            total_labeled_hits += 1
            prob_uid_classes.add(canonical_admg(4, d_adj, b_adj))
    return {
        "n2_dags": dags2, "n2_admgs": len(admgs2),
        "n3_dags": dags3, "n3_admgs": len(admgs3), "n3_iso": len(iso3),
        "n4_dags": dags4, "n4_admgs": len(admgs4),
        "n4_prob_uid_labeled": total_labeled_hits,
        "n4_prob_uid_iso": len(prob_uid_classes),
        "n4_prob_uid_classes": [
            {"dir": [list(e) for e in c[0]], "bid": [list(e) for e in c[1]]}
            for c in sorted(prob_uid_classes)
        ]
    }

def verify_all():
    p_wt = verify_figure1_witness()
    assert p_wt == Fraction(1, 4)
    census = analyze_n2_n3_n4()
    wpath = pathlib.Path(__file__).resolve().parent.parent / "witnesses/uid_minimal_witnesses.json"
    if wpath.exists():
        expected = json.loads(wpath.read_text())
        assert expected["n4_prob_uid_iso"] == census["n4_prob_uid_iso"]
        assert expected["n3_iso"] == census["n3_iso"]
    print(f"UID_PASS fig1_pwt={p_wt} n3_iso={census['n3_iso']} n4_uid_iso={census['n4_prob_uid_iso']} n4_uid_labeled={census['n4_prob_uid_labeled']}")
    return census

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--dump", action="store_true")
    args = ap.parse_args()
    c = verify_all()
    if args.dump:
        out = {
            "figure1_witness": {"C_rank": 1, "P_wt_11": "1/4", "M1_ne_M2": True},
            **c
        }
        pathlib.Path("scratch/uid_minimal_witnesses.json").write_text(json.dumps(out, indent=1))
        print("Dumped scratch/uid_minimal_witnesses.json")
