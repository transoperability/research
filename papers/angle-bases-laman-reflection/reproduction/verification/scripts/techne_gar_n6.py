import itertools, math, time
import numpy as np
from scipy.optimize import least_squares
from techne_angle_rigidity import generate_laman_graphs, angle_jacobian_rows, rational_rank, p_all

# 1. Test K4-e universality: for 500 random generic configurations of K4-e, does AT LEAST ONE 4-angle subset always have unique global realization (up to congruence)?
def has_unique_4_subset_k4e(p2, p3):
    pts = [np.array([0.0,0.0]), np.array([1.0,0.0]), np.array(p2, float), np.array(p3, float)]
    def bearing(a, b):
        d = pts[b] - pts[a]; return d / np.linalg.norm(d)
    def angle(a, b, c):
        return math.acos(max(-1.0, min(1.0, float(np.dot(bearing(b, a), bearing(b, c))))))
    # Fix q0=(0,0), q1=(1,0), q2=pts[2] (kills uniform O(2) + scale + trans). Check if any 4-subset containing (1,0,2),(0,1,2) plus two angles on v3 uniquely locates q3!
    # Also check ALL 70 4-subsets directly via signed rays for vertex 3 (or exact ray pairs at vertex 0,1 / 2,3)!
    # Notice: any subset with (1,0,2),(0,1,2) + one angle at 0 touching 3 + one angle at 1 touching 3:
    # Candidate angles at 0 touching 3: (1,0,3) or (2,0,3)
    # Candidate angles at 1 touching 3: (0,1,3) or (2,1,3)
    b12 = bearing(1, 2); ang12 = math.atan2(b12[1], b12[0])
    b02 = bearing(0, 2); ang02 = math.atan2(b02[1], b02[0])
    for ref0 in [0, 2]: # 0 means base ray 0->1 (ang=0), 2 means base ray 0->2 (ang=ang02)
        base0 = 0.0 if ref0 == 0 else ang02
        th0 = angle(1 if ref0==0 else 2, 0, 3)
        for ref1 in [0, 2]: # 0 means base ray 1->0 (ang=pi), 2 means base ray 1->2 (ang=ang12)
            base1 = math.pi if ref1 == 0 else ang12
            th1 = angle(0 if ref1==0 else 2, 1, 3)
            sols = []
            for s0 in [+1, -1]:
                u0 = np.array([math.cos(base0 + s0*th0), math.sin(base0 + s0*th0)])
                for s1 in [+1, -1]:
                    u1 = np.array([math.cos(base1 + s1*th1), math.sin(base1 + s1*th1)])
                    M = np.column_stack([u0, -u1])
                    det = np.linalg.det(M)
                    if abs(det) < 1e-10: continue
                    t0, t1 = np.linalg.solve(M, np.array([1.0, 0.0]))
                    if t0 > 1e-7 and t1 > 1e-7:
                        sols.append(t0 * u0)
            if len(sols) == 1:
                return True, (ref0, ref1)
    return False, None

rng = np.random.default_rng(999)
ok_cnt = 0
fail_cnt = 0
for _ in range(1000):
    p2 = rng.uniform(-5, 5, 2)
    p3 = rng.uniform(-5, 5, 2)
    if p2[1] < 0: p2[1] = -p2[1]
    if abs(p2[1]) < 0.05 or abs(p3[1]) < 0.05: continue
    ok, _ = has_unique_4_subset_k4e(p2, p3)
    if ok: ok_cnt += 1
    else: fail_cnt += 1
print(f"K4-e among 4 two-triangle angle choices: unique-4 exists={ok_cnt}, fails={fail_cnt}")

# Wait! Also what if we don't fix triangle 012 first -- e.g. what about (0,2,1), (0,3,1) etc.? No, vertices 2,3 only have deg 2 in K4-e!
#Wait: for fail cases in K4-e, why can ALL 4 two-triangle choices have >= 2 positive intersections? Because geometrically two reflections across 01, 02, 12 can STILL cross in the positive half-plane! When that happens, 5 angles ALWAYS suffice (any 5 fixing triangle 012 + BOTH angles of 3 at 0, or 3 angles at v0/v1!).

# 2. Now run MINIMAL GAR SEARCH on ALL 13 Laman graphs of n=6 (DOF = 2n-4 = 8, giant = 4n-9 = 15)!
from techne_gar_check import test_gar_subset
graphs = generate_laman_graphs(6)
p = [0,0, 11,3, 29,17, 7,43, 53,19, 41,61]
print(f"\n=== MINIMAL GAR SEARCH (n=6, all 13 Laman graphs, giant=15, DOF=8) ===")
t0 = time.time()
for gi, (c, edges) in enumerate(graphs[6].items()):
    triples, rows = angle_jacobian_rows(6, edges, p)
    # To avoid C(24, 8)=735k per graph, test random/greedy IAR bases of size 8 FIRST, then 9, 10!
    found = None
    # Deterministic + randomized greedy basis search of size 8..15
    for sz in range(8, 16):
        # First sample 800 subsets of size sz with full rank 8 (or exact comb for small triples if needed)
        import random
        rnd = random.Random(1000 + gi * 31 + sz)
        # Wait if sz == 8, let us test 300 full-rank bases! Actually build incremental basis from random orderings!
        trials = 120 if sz == 8 else 150
        for tr in range(trials):
            order = list(range(len(triples)))
            rnd.shuffle(order)
            # Pick full-rank basis of size 8 greedily, then add (sz - 8) extra constraints preferring low-deg/boundary links!
            # Fast numpy SVD rank check first, then exact Fraction check on hit!
            sub_idx = []
            A_f = np.array([[float(x) for x in r] for r in rows])
            cur_rk = 0
            for idx in order:
                cand = sub_idx + [idx]
                rk = np.linalg.matrix_rank(A_f[cand], tol=1e-9)
                if rk > cur_rk:
                    sub_idx.append(idx)
                    cur_rk = rk
                    if cur_rk == 8:
                        break
            if len(sub_idx) < sz:
                rem = [idx for idx in order if idx not in sub_idx]
                sub_idx.extend(rem[:sz - len(sub_idx)])
            T_sub = [triples[idx] for idx in sub_idx]
            ok, _ = test_gar_subset(6, edges, p, T_sub)
            if ok:
                # Verify exact rational rank == 8
                if rational_rank([rows[idx] for idx in sub_idx]) == 8:
                    found = (sz, T_sub)
                    break
        if found is not None:
            break
    print(f"  n=6 #{gi:2d} |T_G|={len(triples):2d} edges={edges[:4]}...: upper_GAR={found[0]} vs giant=15 (DOF=8)")
print(f"Done n=6 in {time.time()-t0:.2f}s")
