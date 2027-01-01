import itertools, time, math
import numpy as np
from scipy.optimize import least_squares
from techne_angle_rigidity import generate_laman_graphs, canon_graph, angle_jacobian_rows, rational_rank, p_all

def is_laman(n, edges):
    if len(edges) != 2*n - 3:
        return False
    for k in range(2, n):
        lim = 2*k - 3
        for sub in itertools.combinations(range(n), k):
            sset = set(sub)
            cnt = sum(1 for u, v in edges if u in sset and v in sset)
            if cnt > lim:
                return False
    return True

graphs = generate_laman_graphs(7)
t0 = time.time()
all7 = list(itertools.combinations(range(7), 2))
seen7 = set()
tested = 0
for comb in itertools.combinations(all7, 11):
    degs = [0]*7
    for u, v in comb:
        degs[u] += 1; degs[v] += 1
    if min(degs) < 2: continue
    tested += 1
    if is_laman(7, comb):
        seen7.add(canon_graph(7, comb))
print(f"Exhaustive Laman check n=7: tested(deg>=2)={tested}, brute={len(seen7)} vs henneberg={len(graphs[7])} ({time.time()-t0:.2f}s)")

def test_gar_subset(n, edges, p, T_sub):
    p2 = np.array(p, dtype=float).reshape(n, 2)
    def unit(i, j):
        d = p2[j] - p2[i]
        return d / np.linalg.norm(d)
    targets = [float(np.dot(unit(j, i), unit(j, k))) for i, j, k in T_sub]
    d01 = p2[1] - p2[0]
    u01 = d01 / np.linalg.norm(d01)
    n01 = np.array([-u01[1], u01[0]])
    p_refl = p2.copy()
    for v in range(2, n):
        dv = p2[v] - p2[0]
        p_refl[v] = p2[v] - 2 * np.dot(dv, n01) * n01

    def resid(x):
        q = np.vstack([p2[:2], x.reshape(n - 2, 2)])
        out = []
        for idx, (i, j, k) in enumerate(T_sub):
            vi = q[i] - q[j]; vk = q[k] - q[j]
            ni = np.linalg.norm(vi); nk = np.linalg.norm(vk)
            if ni < 1e-9 or nk < 1e-9:
                out.append(10.0)
            else:
                out.append(np.dot(vi, vk) / (ni * nk) - targets[idx])
        return np.array(out)

    rng = np.random.default_rng(42)
    # Test both mirror reflections of vertex subsets across lines & random perturbations!
    for trial in range(50):
        x0 = rng.normal(0, 20, size=2*(n-2))
        sol = least_squares(resid, x0, ftol=1e-13, xtol=1e-13, gtol=1e-13, max_nfev=400)
        if np.max(np.abs(sol.fun)) < 1e-7:
            q_sol = np.vstack([p2[:2], sol.x.reshape(n - 2, 2)])
            mind = min(np.linalg.norm(q_sol[a]-q_sol[b]) for a in range(n) for b in range(a+1, n))
            if mind < 1e-4:
                continue
            d_id = np.max(np.abs(q_sol - p2))
            d_ref = np.max(np.abs(q_sol - p_refl))
            if min(d_id, d_ref) > 1e-3:
                return False, q_sol
    return True, None

for n in [4, 5]:
    print(f"\n=== EXACT MINIMAL GAR SEARCH (n={n}, giant |T_bar|={4*n-9}, DOF={2*n-4}) ===")
    p = p_all[:2*n]
    for gi, (c, edges) in enumerate(graphs[n].items()):
        triples, rows = angle_jacobian_rows(n, edges, p)
        found_sz = None
        for sz in range(2*n - 4, len(triples) + 1):
            for comb in itertools.combinations(range(len(triples)), sz):
                sub_rows = [rows[idx] for idx in comb]
                if rational_rank(sub_rows) != 2*n - 4:
                    continue
                T_sub = [triples[idx] for idx in comb]
                ok, bad_q = test_gar_subset(n, edges, p, T_sub)
                if ok:
                    found_sz = sz
                    print(f"  Graph n={n} #{gi} edges={edges}: min_GAR={sz} (T={T_sub}) vs giant={4*n-9}")
                    break
            if found_sz is not None:
                break
