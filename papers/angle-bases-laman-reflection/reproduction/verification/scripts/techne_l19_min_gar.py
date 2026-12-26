import random, time
import numpy as np
from techne_L19 import cycles_1idx, edges, n, p, triples, rows
from techne_l19_gar import is_l19_gar
from techne_angle_rigidity import rational_rank

# Start with giant reduced set (actually wait: full T_G has 98, or build a guaranteed Lemma-9/Lemma-16 cycle-compatible set of size ~52 first, then binary-prune / redundant-drop while preserving rank=34 AND passing adversarial + random GAR checks!)
# Even better: adversarial flip generator on L_19!
# For any triangle/cycle boundary or cut-pair (u, v), try reflecting one side across edge (u, v) and check if least_squares drops to another root!
# First let us test our analytical Lemma-8/9 cycle-by-cycle construction!
adj = [set() for _ in range(n)]
for u, v in edges:
    adj[u].add(v); adj[v].add(u)

triple_idx = {t: idx for idx, t in enumerate(triples)}
def get_t(i, j, k):
    return (min(i,k), j, max(i,k))

# Cycle-compatible construction following cycles_1idx order:
cov_edges = set()
chosen = set()
# Cycle 1: 3-cycle {3,12,10}: 2 angles fix all 3 bearings up to global O(2)!
c0 = [x-1 for x in cycles_1idx[0]]
chosen.add(get_t(c0[1], c0[0], c0[2]))
chosen.add(get_t(c0[0], c0[1], c0[2]))
for i in range(3):
    u, v = c0[i], c0[(i+1)%3]
    cov_edges.add((min(u,v), max(u,v)))

# Process cycles 2..17: for each new edge added in order, if an endpoint u ALREADY has >=2 covered edges, pick 2 angles at u linking (u,v) to 2 fixed edges at u (fixes b_{uv} uniquely with ZERO flip ambiguity!).
# Otherwise (vertex addition adding 2 new edges (u,w) and (w,v) forming 4-cycle), add the 3 new corners of the 4-cycle (Lemma 9!).
# Wait: for cycles adding 3 new edges (a-b-c-d sharing edge (a,d)): add 4 corners of the 4-cycle + 1 extra angle at a or d linking to a 2nd covered edge at a or d!
for cyc in cycles_1idx[1:]:
    cs = [x-1 for x in cyc]
    k = len(cs)
    cy_edges = [(min(cs[i], cs[(i+1)%k]), max(cs[i], cs[(i+1)%k])) for i in range(k)]
    new_es = [e for e in cy_edges if e not in cov_edges]
    if len(new_es) == 1:
        u, v = new_es[0]
        # Prefer endpoint with >= 2 covered edges
        placed = False
        for a, b in [(u, v), (v, u)]:
            cov_nbrs = [w for w in sorted(adj[a]) if (min(a,w), max(a,w)) in cov_edges]
            if len(cov_nbrs) >= 2:
                chosen.add(get_t(cov_nbrs[0], a, b))
                chosen.add(get_t(cov_nbrs[1], a, b))
                placed = True; break
        if not placed:
            # add corners of cyc touching new_es[0]
            for i in range(k):
                chosen.add(get_t(cs[(i-1)%k], cs[i], cs[(i+1)%k]))
    elif len(new_es) == 2 and k == 4:
        # 4-cycle sharing 2 edges! All 4 corners EXCEPT the corner strictly between the 2 ALREADY-covered edges!
        for i in range(k):
            e1 = (min(cs[(i-1)%k], cs[i]), max(cs[(i-1)%k], cs[i]))
            e2 = (min(cs[i], cs[(i+1)%k]), max(cs[i], cs[(i+1)%k]))
            if (e1 in new_es) or (e2 in new_es):
                chosen.add(get_t(cs[(i-1)%k], cs[i], cs[(i+1)%k]))
    else:
        # 4 corners of cycle + 1 anchor link at a shared vertex with >=2 cov edges
        for i in range(k):
            chosen.add(get_t(cs[(i-1)%k], cs[i], cs[(i+1)%k]))
        linked = False
        for i in range(k):
            v = cs[i]
            cov_nbrs = [w for w in sorted(adj[v]) if (min(v,w), max(v,w)) in cov_edges]
            new_nbrs = [cs[(i-1)%k], cs[(i+1)%k]]
            for nn in new_nbrs:
                if (min(v,nn), max(v,nn)) in new_es:
                    for cn in cov_nbrs:
                        t = get_t(cn, v, nn)
                        if t not in chosen:
                            chosen.add(t); linked = True; break
                    if linked: break
            if linked: break
    cov_edges.update(new_es)

T_cycle = sorted(chosen)
rk_cyc = rational_rank([rows[triple_idx[t]] for t in T_cycle])
ok_cyc = is_l19_gar(T_cycle, n_trials=40)
print(f"Analytical Cycle-GAR on L_19: |T|={len(T_cycle)} (vs giant 67), exact_rank={rk_cyc}/34, GAR_check={ok_cyc}")

# Can we prune even further (e.g. removing redundant angles while keeping rank==34 and GAR_check==True)?
cur = list(T_cycle)
rng = random.Random(42)
rng.shuffle(cur)
for t in list(cur):
    cand = [x for x in cur if x != t]
    if rational_rank([rows[triple_idx[x]] for x in cand]) == 34 and is_l19_gar(cand, n_trials=30):
        cur = cand
print(f"Greedy pruned GAR on L_19: |T|={len(cur)} (vs giant 67, saving {67-len(cur)} = {(67-len(cur))/67*100:.1f}%), exact_rank={rational_rank([rows[triple_idx[x]] for x in cur])}/34, GAR_check_80={is_l19_gar(cur, n_trials=80)}")
