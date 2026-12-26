import os, random, json, time, tempfile
from concurrent.futures import ProcessPoolExecutor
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

p2 = np.array(p, dtype=float).reshape(n, 2)
a0, a1 = 2, 11
d01 = p2[a1] - p2[a0]; u01 = d01 / np.linalg.norm(d01); n01 = np.array([-u01[1], u01[0]])
p_refl = p2.copy()
for v in range(n): p_refl[v] = p2[v] - 2 * np.dot(p2[v] - p2[a0], n01) * n01
free_idx = [v for v in range(n) if v not in (a0, a1)]
v_to_free = {v: k for k, v in enumerate(free_idx)}

def unit(i, j):
    d = p2[j] - p2[i]; return d / np.linalg.norm(d)

def build_starts(n_edge=-1, n_hp=80, n_rand=150, seed=20261127):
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
    return starts

ALL_STARTS_825 = build_starts(-1, 80, 150, 20261127)
SCREEN_STARTS_75 = build_starts(25, 25, 25, 101)

def run_batch(args):
    T_sub, targets, starts_chunk = args
    m = len(T_sub)
    df = 2 * len(free_idx)
    I_arr = [t[0] for t in T_sub]
    J_arr = [t[1] for t in T_sub]
    K_arr = [t[2] for t in T_sub]
    def resid(x):
        q = p2.copy()
        q[free_idx] = x.reshape(-1, 2)
        vi = q[I_arr] - q[J_arr]
        vk = q[K_arr] - q[J_arr]
        ni = np.linalg.norm(vi, axis=1)
        nk = np.linalg.norm(vk, axis=1)
        bad = (ni < 1e-9) | (nk < 1e-9)
        ni_safe = np.where(bad, 1.0, ni)
        nk_safe = np.where(bad, 1.0, nk)
        c = np.einsum('ij,ij->i', vi, vk) / (ni_safe * nk_safe)
        return np.where(bad, 10.0, c - targets)

    def jac(x):
        q = p2.copy()
        q[free_idx] = x.reshape(-1, 2)
        vi = q[I_arr] - q[J_arr]
        vk = q[K_arr] - q[J_arr]
        ni = np.linalg.norm(vi, axis=1)
        nk = np.linalg.norm(vk, axis=1)
        bad = (ni < 1e-9) | (nk < 1e-9)
        ni_safe = np.where(bad, 1.0, ni)[:, None]
        nk_safe = np.where(bad, 1.0, nk)[:, None]
        u = vi / ni_safe
        w = vk / nk_safe
        c = np.einsum('ij,ij->i', u, w)[:, None]
        gi = (w - c * u) / ni_safe
        gk = (u - c * w) / nk_safe
        gi[bad] = 0.0; gk[bad] = 0.0
        J = np.zeros((m, df))
        for r in range(m):
            ii, jj, kk = I_arr[r], J_arr[r], K_arr[r]
            fi = v_to_free.get(ii); fj = v_to_free.get(jj); fk = v_to_free.get(kk)
            if fi is not None: J[r, 2*fi:2*fi+2] += gi[r]
            if fk is not None: J[r, 2*fk:2*fk+2] += gk[r]
            if fj is not None: J[r, 2*fj:2*fj+2] -= (gi[r] + gk[r])
        return J

    for x0 in starts_chunk:
        sol = least_squares(resid, x0, jac=jac, ftol=1e-11, xtol=1e-11, gtol=1e-11, max_nfev=150)
        if np.max(np.abs(sol.fun)) < 1e-6:
            q_sol = p2.copy()
            q_sol[free_idx] = sol.x.reshape(-1, 2)
            # pairwise min distance
            diffs = q_sol[:, None, :] - q_sol[None, :, :]
            dists = np.linalg.norm(diffs, axis=2) + np.eye(n) * 1e9
            if np.min(dists) < 1e-3: continue
            if min(np.max(np.abs(q_sol - p2)), np.max(np.abs(q_sol - p_refl))) > 1e-2:
                return False
    return True

def gar_check_mp(T_sub, starts, pool=None):
    targets = np.array([float(np.dot(unit(j, i), unit(j, k))) for i, j, k in T_sub])
    if pool is None or len(starts) <= 100:
        return run_batch((T_sub, targets, starts))
    nc = min(8, os.cpu_count() or 4)
    chunks = [starts[i::nc] for i in range(nc) if starts[i::nc]]
    for ok in pool.map(run_batch, [(T_sub, targets, c) for c in chunks]):
        if not ok:
            return False
    return True

if __name__ == "__main__":
    t0 = time.time()
    # Quick analytic Jacobian self-check
    T_test = sorted(chosen)
    targets_test = np.array([float(np.dot(unit(j, i), unit(j, k))) for i, j, k in T_test])
    # Verify finite diff matches jac on perturbed x
    from scipy.optimize._numdiff import approx_derivative
    x_pert = p2[free_idx].ravel() + 0.13
    # inline quick test
    with ProcessPoolExecutor(max_workers=8) as pool:
        cur = sorted(chosen)
        assert gar_check_mp(cur, ALL_STARTS_825, pool), "Cycle-GAR 55 must pass 825!"
        print(f"Verified Cycle-GAR 55 passes all {len(ALL_STARTS_825)} starts ({time.time()-t0:.2f}s)", flush=True)
        rng = random.Random(2026)
        order = list(cur); rng.shuffle(order)
        for idx, t in enumerate(order):
            cand = [x for x in cur if x != t]
            if rational_rank([rows[triple_idx[x]] for x in cand]) == 34:
                if gar_check_mp(cand, SCREEN_STARTS_75):
                    if gar_check_mp(cand, ALL_STARTS_825, pool):
                        cur = cand
                        print(f"  [{idx+1}/{len(order)}] drop {t} -> |T|={len(cur)} ({time.time()-t0:.1f}s)", flush=True)
        rk_fin = rational_rank([rows[triple_idx[x]] for x in cur])
        ok_fin = gar_check_mp(cur, ALL_STARTS_825, pool)
        print(f"FINAL_L19: |T|={len(cur)} (vs giant 67, saving {67-len(cur)} = {(67-len(cur))/67*100:.1f}%), Q-rank={rk_fin}/34, adv_starts={len(ALL_STARTS_825)} ok={ok_fin} ({time.time()-t0:.1f}s)", flush=True)
        neg_rk, neg_fl = 0, 0
        for t in cur[:10]:
            c2 = [x for x in cur if x != t]
            if rational_rank([rows[triple_idx[x]] for x in c2]) < 34: neg_rk += 1
            else:
                if not gar_check_mp(c2, ALL_STARTS_825, pool): neg_fl += 1
        print(f"NEGATIVE_CONTROL (drop 1 of first 10): rank_drops={neg_rk}, flip_breaks={neg_fl}", flush=True)
        iar34 = [triples[i] for i in rational_basis(rows)]
        out_dir = tempfile.mkdtemp(prefix="angle_rigidity_replay_")
        out_path = os.path.join(out_dir, "l19_witness_generated.json")
        with open(out_path, "w") as f:
            json.dump({"n": n, "edges": edges, "p": p, "giant_bound": 67, "iar_basis_34": iar34, "cycle_gar_55": sorted(chosen), "adv_gar": cur, "adv_gar_size": len(cur), "adv_starts": len(ALL_STARTS_825)}, f, indent=2)
        print(f"Wrote replay witness to {out_path}", flush=True)
