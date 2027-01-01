import os, random, json, time, tempfile
import numpy as np
from scipy.optimize import least_squares
from techne_L19 import cycles_1idx, edges, n, p, triples, rows
from techne_angle_rigidity import rational_rank, rational_basis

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

def gar_check(T_sub, n_edge=30, n_hp=20, n_rand=20, seed=101):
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
    rng = random.Random(seed); rng_np = np.random.default_rng(seed)
    starts = []
    if n_edge == -1:
        for u, v in edges:
            duv = p2[v] - p2[u]; nuv = np.array([-duv[1], duv[0]]) / np.linalg.norm(duv)
            for tv in free_idx:
                q0 = p2.copy(); q0[tv] = p2[tv] - 2 * np.dot(p2[tv] - p2[u], nuv) * nuv
                starts.append(q0[free_idx].ravel())
    else:
        for _ in range(n_edge):
            u, v = rng.choice(edges); tv = rng.choice(free_idx)
            duv = p2[v] - p2[u]; nuv = np.array([-duv[1], duv[0]]) / np.linalg.norm(duv)
            q0 = p2.copy(); q0[tv] = p2[tv] - 2 * np.dot(p2[tv] - p2[u], nuv) * nuv
            starts.append(q0[free_idx].ravel())
    for _ in range(n_hp):
        u, v = rng.sample(range(n), 2)
        duv = p2[v] - p2[u]; nuv = np.array([-duv[1], duv[0]]) / np.linalg.norm(duv)
        q0 = p2.copy()
        for w in free_idx:
            if np.dot(p2[w] - p2[u], nuv) > 0: q0[w] = p2[w] - 2 * np.dot(p2[w] - p2[u], nuv) * nuv
        starts.append(q0[free_idx].ravel())
    for _ in range(n_rand):
        starts.append(rng_np.normal(0, 50.0, size=2*len(free_idx)))
    for x0 in starts:
        sol = least_squares(resid, x0, ftol=1e-11, xtol=1e-11, gtol=1e-11, max_nfev=150)
        if np.max(np.abs(sol.fun)) < 1e-6:
            q_sol = p2.copy()
            for k, v in enumerate(free_idx): q_sol[v] = sol.x[2*k:2*k+2]
            if min(np.linalg.norm(q_sol[a]-q_sol[b]) for a in range(n) for b in range(a+1, n)) < 1e-3: continue
            if min(np.max(np.abs(q_sol - p2)), np.max(np.abs(q_sol - p_refl))) > 1e-2:
                return False, len(starts)
    return True, len(starts)

t0 = time.time()
cur = sorted(chosen)
rng = random.Random(2026)
order = list(cur); rng.shuffle(order)
# Fast screen over 70 starts, then verify survivor against ALL 825 starts (and backtrack if any flip appears!)
for t in order:
    cand = [x for x in cur if x != t]
    if rational_rank([rows[triple_idx[x]] for x in cand]) == 34:
        ok, _ = gar_check(cand, 25, 15, 15, seed=101)
        if ok:
            cur = cand

# Now check cur against full 825-start adversarial sweep; if any flip sneaks through, add back minimal dropped angles until 825/825 passes!
ok_full, tot_starts = gar_check(cur, -1, 80, 150, seed=20261127)
print(f"After screen: |T|={len(cur)}, full {tot_starts}-start adv check: {ok_full} ({time.time()-t0:.1f}s)")
if not ok_full:
    dropped = [x for x in sorted(chosen) if x not in cur]
    for x in dropped:
        cur.append(x)
        ok_full, tot_starts = gar_check(cur, -1, 80, 150, seed=20261127)
        if ok_full:
            print(f"Restored up to |T|={len(cur)} -> {tot_starts}-start adv check: True!")
            break
rk_fin = rational_rank([rows[triple_idx[x]] for x in cur])
print(f"FINAL_L19: |T|={len(cur)} (vs giant 67, saving {67-len(cur)} = {(67-len(cur))/67*100:.1f}%), Q-rank={rk_fin}/34, adv_starts={tot_starts} ok={ok_full} ({time.time()-t0:.1f}s)")
# Negative control: test dropping 1 from cur -> must break rank or fail adv
neg_rk, neg_fl = 0, 0
for t in cur[:8]:
    c2 = [x for x in cur if x != t]
    if rational_rank([rows[triple_idx[x]] for x in c2]) < 34: neg_rk += 1
    else:
        okn, _ = gar_check(c2, -1, 40, 40, seed=7)
        if not okn: neg_fl += 1
print(f"NEGATIVE_CONTROL (drop 1 of first 8): rank_drops={neg_rk}, flip_breaks={neg_fl}")
iar34 = [triples[i] for i in rational_basis(rows)]
out_dir = tempfile.mkdtemp(prefix="angle_rigidity_replay_")
out_path = os.path.join(out_dir, "l19_witness_generated.json")
with open(out_path, "w") as f:
    json.dump({"n": n, "edges": edges, "p": p, "giant_bound": 67, "iar_basis_34": iar34, "cycle_gar_55": sorted(chosen), "adv_gar": cur, "adv_gar_size": len(cur), "adv_starts": tot_starts}, f, indent=2)
print(f"Wrote replay witness to {out_path}")
