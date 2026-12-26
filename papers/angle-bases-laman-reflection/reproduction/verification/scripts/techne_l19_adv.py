import random, math, time
import numpy as np
from scipy.optimize import least_squares
from techne_L19 import cycles_1idx, edges, n, p, triples, rows
from techne_angle_rigidity import rational_rank

# Reproduce the 34-element pruned GAR candidate from techne_l19_min_gar and test ADVERSARIAL flips!
triple_idx = {t: idx for idx, t in enumerate(triples)}
def get_t(i, j, k):
    return (min(i,k), j, max(i,k))
adj = [set() for _ in range(n)]
for u, v in edges:
    adj[u].add(v); adj[v].add(u)

cov_edges = set(); chosen = set()
c0 = [x-1 for x in cycles_1idx[0]]
chosen.add(get_t(c0[1], c0[0], c0[2]))
chosen.add(get_t(c0[0], c0[1], c0[2]))
for i in range(3):
    u, v = c0[i], c0[(i+1)%3]
    cov_edges.add((min(u,v), max(u,v)))
for cyc in cycles_1idx[1:]:
    cs = [x-1 for x in cyc]; k = len(cs)
    cy_edges = [(min(cs[i], cs[(i+1)%k]), max(cs[i], cs[(i+1)%k])) for i in range(k)]
    new_es = [e for e in cy_edges if e not in cov_edges]
    if len(new_es) == 1:
        u, v = new_es[0]; placed = False
        for a, b in [(u, v), (v, u)]:
            cov_nbrs = [w for w in sorted(adj[a]) if (min(a,w), max(a,w)) in cov_edges]
            if len(cov_nbrs) >= 2:
                chosen.add(get_t(cov_nbrs[0], a, b)); chosen.add(get_t(cov_nbrs[1], a, b))
                placed = True; break
        if not placed:
            for i in range(k): chosen.add(get_t(cs[(i-1)%k], cs[i], cs[(i+1)%k]))
    elif len(new_es) == 2 and k == 4:
        for i in range(k):
            e1 = (min(cs[(i-1)%k], cs[i]), max(cs[(i-1)%k], cs[i]))
            e2 = (min(cs[i], cs[(i+1)%k]), max(cs[i], cs[(i+1)%k]))
            if (e1 in new_es) or (e2 in new_es):
                chosen.add(get_t(cs[(i-1)%k], cs[i], cs[(i+1)%k]))
    else:
        for i in range(k): chosen.add(get_t(cs[(i-1)%k], cs[i], cs[(i+1)%k]))
        linked = False
        for i in range(k):
            v = cs[i]; cov_nbrs = [w for w in sorted(adj[v]) if (min(v,w), max(v,w)) in cov_edges]
            for nn in [cs[(i-1)%k], cs[(i+1)%k]]:
                if (min(v,nn), max(v,nn)) in new_es:
                    for cn in cov_nbrs:
                        t = get_t(cn, v, nn)
                        if t not in chosen: chosen.add(t); linked = True; break
                    if linked: break
            if linked: break
    cov_edges.update(new_es)

def adversarial_flip_check(T_sub):
    p2 = np.array(p, dtype=float).reshape(n, 2)
    def unit(i, j):
        d = p2[j] - p2[i]; return d / np.linalg.norm(d)
    targets = [float(np.dot(unit(j, i), unit(j, k))) for i, j, k in T_sub]
    a0, a1 = 2, 11
    d01 = p2[a1] - p2[a0]; u01 = d01 / np.linalg.norm(d01); n01 = np.array([-u01[1], u01[0]])
    p_refl = p2.copy()
    for v in range(n): p_refl[v] = p2[v] - 2 * np.dot(p2[v] - p2[a0], n01) * n01
    free_idx = [v for v in range(n) if v not in (a0, a1)]
    def resid(x):
        q = p2.copy()
        for k, v in enumerate(free_idx): q[v] = x[2*k:2*k+2]
        out = np.empty(len(T_sub))
        for idx, (i, j, k) in enumerate(T_sub):
            vi = q[i] - q[j]; vk = q[k] - q[j]
            ni = np.linalg.norm(vi); nk = np.linalg.norm(vk)
            out[idx] = 10.0 if (ni < 1e-9 or nk < 1e-9) else (np.dot(vi, vk)/(ni*nk) - targets[idx])
        return out
    starts = []
    # 1) Adversarial single-vertex reflections across EVERY edge (u, v) in G!
    for u, v in edges:
        duv = p2[v] - p2[u]; nuv = np.array([-duv[1], duv[0]]) / np.linalg.norm(duv)
        for target_v in free_idx:
            q0 = p2.copy()
            q0[target_v] = p2[target_v] - 2 * np.dot(p2[target_v] - p2[u], nuv) * nuv
            starts.append(("edge_vflip", q0[free_idx].ravel()))
    # 2) Reflect ALL vertices of each side of random cuts / half-planes + 150 random starts
    rng = random.Random(20261127)
    rng_np = np.random.default_rng(20261127)
    for _ in range(150):
        starts.append(("rand", rng_np.normal(0, 50.0, size=2*len(free_idx))))
    for _ in range(80):
        # half-plane flip across random pair (u, v)
        u, v = rng.sample(range(n), 2)
        duv = p2[v] - p2[u]; nuv = np.array([-duv[1], duv[0]]) / np.linalg.norm(duv)
        q0 = p2.copy()
        for w in free_idx:
            if np.dot(p2[w] - p2[u], nuv) > 0:
                q0[w] = p2[w] - 2 * np.dot(p2[w] - p2[u], nuv) * nuv
        starts.append(("halfplane_flip", q0[free_idx].ravel()))
    for kind, x0 in starts:
        sol = least_squares(resid, x0, ftol=1e-12, xtol=1e-12, gtol=1e-12, max_nfev=300)
        if np.max(np.abs(sol.fun)) < 1e-6:
            q_sol = p2.copy()
            for k, v in enumerate(free_idx): q_sol[v] = sol.x[2*k:2*k+2]
            if min(np.linalg.norm(q_sol[a]-q_sol[b]) for a in range(n) for b in range(a+1, n)) < 1e-3: continue
            if min(np.max(np.abs(q_sol - p2)), np.max(np.abs(q_sol - p_refl))) > 1e-2:
                return False, kind
    return True, f"passed {len(starts)} adversarial+random starts"

from techne_l19_gar import is_l19_gar
cur = sorted(chosen)
rng = random.Random(42)
rng.shuffle(cur)
for t in list(cur):
    cand = [x for x in cur if x != t]
    if rational_rank([rows[triple_idx[x]] for x in cand]) == 34 and is_l19_gar(cand, n_trials=30):
        cur = cand
print("Pruned set size:", len(cur))
ok_adv, msg = adversarial_flip_check(cur)
print("Adversarial flip check on pruned-34:", ok_adv, msg)
print("Analytical Cycle-GAR 55 check:", adversarial_flip_check(sorted(chosen)))
