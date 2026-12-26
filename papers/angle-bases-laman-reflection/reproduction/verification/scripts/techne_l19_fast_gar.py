import os, random, json, time, tempfile
import numpy as np
from scipy.optimize import least_squares
from techne_L19 import cycles_1idx, edges, n, p, triples, rows
from techne_l19_adv import chosen, adversarial_flip_check, triple_idx
from techne_angle_rigidity import rational_rank, rational_basis

def fast_gar_screen(T_sub):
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
    rng = random.Random(101); rng_np = np.random.default_rng(101)
    starts = []
    # Screen: 35 edge-vflips + 25 halfplane + 25 random = 85 starts
    for _ in range(35):
        u, v = rng.choice(edges); tv = rng.choice(free_idx)
        duv = p2[v] - p2[u]; nuv = np.array([-duv[1], duv[0]]) / np.linalg.norm(duv)
        q0 = p2.copy(); q0[tv] = p2[tv] - 2 * np.dot(p2[tv] - p2[u], nuv) * nuv
        starts.append(q0[free_idx].ravel())
    for _ in range(25):
        u, v = rng.sample(range(n), 2)
        duv = p2[v] - p2[u]; nuv = np.array([-duv[1], duv[0]]) / np.linalg.norm(duv)
        q0 = p2.copy()
        for w in free_idx:
            if np.dot(p2[w] - p2[u], nuv) > 0: q0[w] = p2[w] - 2 * np.dot(p2[w] - p2[u], nuv) * nuv
        starts.append(q0[free_idx].ravel())
    for _ in range(25):
        starts.append(rng_np.normal(0, 50.0, size=2*len(free_idx)))
    for x0 in starts:
        sol = least_squares(resid, x0, ftol=1e-12, xtol=1e-12, gtol=1e-12, max_nfev=250)
        if np.max(np.abs(sol.fun)) < 1e-6:
            q_sol = p2.copy()
            for k, v in enumerate(free_idx): q_sol[v] = sol.x[2*k:2*k+2]
            if min(np.linalg.norm(q_sol[a]-q_sol[b]) for a in range(n) for b in range(a+1, n)) < 1e-3: continue
            if min(np.max(np.abs(q_sol - p2)), np.max(np.abs(q_sol - p_refl))) > 1e-2:
                return False
    return True

t0 = time.time()
cur = sorted(chosen)
rng = random.Random(2026)
order = list(cur); rng.shuffle(order)
for t in order:
    cand = [x for x in cur if x != t]
    if rational_rank([rows[triple_idx[x]] for x in cand]) == 34 and fast_gar_screen(cand):
        # confirm immediately against full 825-start adversarial sweep before accepting drop!
        ok_full, _ = adversarial_flip_check(cand)
        if ok_full:
            cur = cand
            print(f"  Dropped {t} -> |T|={len(cur)} (elapsed {time.time()-t0:.1f}s)", flush=True)

ok_fin, msg_fin = adversarial_flip_check(cur)
rk_fin = rational_rank([rows[triple_idx[x]] for x in cur])
print(f"FINAL_L19_GAR: |T|={len(cur)} (vs giant 67, analytical cycle-GAR 55, IAR_DOF 34), Q-rank={rk_fin}/34, adv_825={ok_fin} ({msg_fin})")
iar34 = [triples[i] for i in rational_basis(rows)]
out_dir = tempfile.mkdtemp(prefix="angle_rigidity_replay_")
out_path = os.path.join(out_dir, "l19_witness_generated.json")
with open(out_path, "w") as f:
    json.dump({"n": n, "edges": edges, "p": p, "giant_bound": 67, "iar_basis_34": iar34, "cycle_gar_55": sorted(chosen), "adv_gar": cur}, f, indent=2)
print(f"Wrote replay witness to {out_path}")
