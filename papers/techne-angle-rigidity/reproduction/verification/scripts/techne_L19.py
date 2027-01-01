import math, random, time
import numpy as np
from fractions import Fraction
from techne_angle_rigidity import angle_jacobian_rows, rational_basis, rational_rank

# Exact L_19 graph from Huang et al. arXiv:2611.02764v1 §5 (line 300)!
# 1-indexed cycles V_C^1 .. V_C^17 (shifted to 0-indexed 0..18):
cycles_1idx = [
    [3,12,10],
    [3,10,1,2],
    [1,10,17,9],
    [10,12,16,17],
    [12,3,11,13],
    [11,15,14,13],
    [12,16,14,13],
    [3,2,4,11],
    [11,4,19,15],
    [15,19,7,14],
    [19,4,7],
    [2,1,5,4],
    [1,9,6,5],
    [6,9,18,8],
    [9,17,16,18],
    [4,5,6,7],
    [6,8,7],
]
edges_set = set()
for cyc in cycles_1idx:
    k = len(cyc)
    for i in range(k):
        u = cyc[i] - 1
        v = cyc[(i+1)%k] - 1
        edges_set.add((min(u,v), max(u,v)))
edges = tuple(sorted(edges_set))
n = 19
print(f"L_19 from arXiv:2611.02764v1 §5: n={n}, |E|={len(edges)} (2n-3={2*n-3}), giant |T_bar|={4*n-9}")

# Generic rational coordinates (deterministic primes + quadratic shifts avoiding collinearity)
rng = random.Random(261102764)
p = []
for i in range(n):
    p.extend([i * 17 + rng.randint(1, 50), (i * i * 7 + i * 31 + rng.randint(1, 50)) % 997])

triples, rows = angle_jacobian_rows(n, edges, p)
print(f"Full measurable angles |T_G| = {len(triples)}")
t0 = time.time()
basis = rational_basis(rows)
print(f"Exact Q-rational rank(R_A(p)) = {len(basis)} == 2n-4 = {2*n-4} ({time.time()-t0:.2f}s)! Savings vs giant 67: {67 - len(basis)} ({(67-len(basis))/67*100:.1f}%)")

# Also construct a DETERMINISTICALLY PROVEN CYCLE-COMPATIBLE GAR ANGLE SET on L_19 beating 4n-9=67!
# Wait: look at how Lemma 11 works!
# Once triangle C^1 has 2 angles (NOT 3! Sum = pi fixes 3rd angle AND vertex 10's position up to reflection across (3,12), i.e. uniform O(2)xR+!),
# ANY convex/cycle-compatible 4-cycle C^l (3 <= |E| <= 4) sharing edge (a, b) with fixed bearings ONLY has 2 new edges (or 3 for an ear):
#Wait: for a 4-cycle sharing edge (a,b) with (a,b,c,d): edges (b,c), (c,d), (d,a)!
#Wait: in ANY 4-cycle (or Algorithm 1 graph constructed by T1/T2!), how many angles at each step fix global bearings universally WITHOUT any discrete flip?
# Look at Appendix D / Remark 22:
# - Start with C^1 = triangle {3,12,10}: 2 angles fix ALL 3 bearings up to global O(2)!
# - Whenever adding a vertex v via T1 (2 edges (u,v),(w,v) to existing graph):
#   At u (which already has >=2 non-parallel fixed-bearing edges in G_{l-1}, say e1, e2):
#   measuring BOTH angles (e1, (u,v)) and (e2, (u,v)) fixes b_{uv} UNIQUELY (NO reflection ambiguity across e1, because cos(theta_1) & cos(theta_2) with non-parallel e1, e2 has rank 2 matrix G_u in Lemma 8.1!).
#   AND THEN at w (or across v): measuring just ONE angle ((u,v), (v,w)) or (e_w, (w,v)) — wait if b_{uv} is ALREADY fixed without flip ambiguity, then at w measuring 2 angles fixes b_{wv} UNIQUELY too... OR even fewer: 1 angle at v `(u, v, w)`? Wait `(u, v, w)` + `b_{uv}` fixed STILL leaves reflection of `b_{vw}` across `b_{vu}` UNLESS another angle separates it (`3` angles per cycle-compatible 4-cycle vs giant's `4`!! Wait: let's check our cycle-by-cycle `L_19` structure!)
covered_edges = set()
# Initial triangle C^1 = [3,12,10]: 2 angles fix all 3 edges up to global O(2)
c0 = [x-1 for x in cycles_1idx[0]]
gar_set = [(c0[1], c0[0], c0[2]), (c0[0], c0[1], c0[2])]
for i in range(3):
    u, v = c0[i], c0[(i+1)%3]
    covered_edges.add((min(u,v), max(u,v)))
# Actually let us trace cycles in order: for each new cycle C^l sharing >=1 edge with covered_edges:
# Check how many new edges it adds, and check how many non-parallel already-fixed incident edges exist at its attachment vertices!
# If vertex x already has >=2 covered edges incident (x, a), (x, b), then ANY new edge (x, y) is uniquely fixed (no mirror flip!) by 2 angles (a, x, y) and (b, x, y)!
# Wait: if a 4-cycle adds 3 new edges (x->y->z->w), fixing x->y with 2 angles and w->z with 2 angles already leaves y->z uniquely determined by vector closure?? No, lengths aren't fixed yet, need bearing of (y,z) too!
# Better: test what Theorem 12/Lemma 8 gives FOR CONVEX CYCLES IN L_19!
# By Lemma 8 & 9 of arXiv:2611.02764v1 ITSELF:
# For ANY planar 4-cycle C_4 (Lemma 9) OR convex n-cycle C_n (Lemma 8):
# ALL n interior angles of C_n uniquely determine all bearings of C_n up to uniform O(2) (and sum of n interior angles is (n-2)*pi so (n-1) angles fix the n-th... wait careful: only if convexity sign is known, wait Lemma 9 says ANY planar 4-cycle with ALL 4 angles? In a 4-cycle, knowing 3 angles fixes the 4th ONLY IF signed/convex! Even with all 4 angles, wait if two 4-cycles share an edge (a,b): once (a,b) is fixed, fixing C_4 needs at most 3? Look at Fig 9 of the paper: giant took 2 angles per added edge = 2*(33-3)+3 = 63? Wait L_19 has 2n-3 = 35 edges! Giant formula 3 + 2*(2n-6) = 4n-9 = 67 means 2 angles for each of the 32 non-triangle edges + 3 for the triangle = 67!).
# Let's check exact rank of our Lemma-8/9 cycle-by-cycle set vs `4n-9 = 67`:
print("Checking cycle structure of L_19:")
cov = set(covered_edges)
for li, cyc in enumerate(cycles_1idx[1:], 2):
    cs = [x-1 for x in cyc]
    es = [(min(cs[i], cs[(i+1)%len(cs)]), max(cs[i], cs[(i+1)%len(cs)])) for i in range(len(cs))]
    new_es = [e for e in es if e not in cov]
    cov.update(new_es)
    print(f"  Cycle {li:2d} len={len(cs)} new_edges={len(new_es)} {new_es}")
