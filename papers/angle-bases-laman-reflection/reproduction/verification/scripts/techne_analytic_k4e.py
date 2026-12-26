import itertools, math
import numpy as np

# Exact analytic check of ALL 4-subsets on K4-e for BOTH p_all and random generic configurations!
# With vertex 0=(0,0), 1=(1,0) normalized! Any non-congruent realization with fixed 0=(0,0), 1=(1,0)
# comes from solving exact signed ray intersections!
# Wait: for general Laman graphs n=4..6, any subset T of size 2n-4 can be tested by solving
# all 2^|T| (or tree-pruned!) signed-angle constraint branches or exact algebraic continuation!
# First test K4-e:
p0 = np.array([0.0, 0.0])
p1 = np.array([1.0, 0.0])

def check_k4e_exact(p2, p3):
    # edges: (0,1), (0,2), (0,3), (1,2), (1,3)
    # triples: at 0: (1,0,2),(1,0,3),(2,0,3); at 1: (0,1,2),(0,1,3),(2,1,3); at 2: (0,2,1); at 3: (0,3,1)
    pts = [p0, p1, np.array(p2, float), np.array(p3, float)]
    def bearing(a, b):
        d = pts[b] - pts[a]
        return d / np.linalg.norm(d)
    def angle(a, b, c):
        # unsigned angle in (0, pi)
        return math.acos(max(-1.0, min(1.0, float(np.dot(bearing(b, a), bearing(b, c))))))
    edges = [(0,1),(0,2),(0,3),(1,2),(1,3)]
    adj = [[1,2,3],[0,2,3],[0,1],[0,1]]
    triples = []
    for j in range(4):
        for a in range(len(adj[j])):
            for b in range(a+1, len(adj[j])):
                triples.append((adj[j][a], j, adj[j][b]))
    # Notice: let's test the specific 4-subset [(1,0,2), (1,0,3), (0,1,2), (2,1,3)]
    # Fix gauge: q0=(0,0), q1=(1,0), q2 in upper half-plane (removes O(2) reflection symmetry across (0,1)!)
    # Check ALL 4-subsets of size 4 for EXACT number of non-degenerate realizations (with q2_y > 0 or fixed)!
    #Wait: for a general 4-subset of triples on K4-e, let us check ALL 2^4 = 16 sign assignments?
    # Better: check (1,0,2),(0,1,2),(1,0,3),(2,1,3):
    a102 = angle(1,0,2); a012 = angle(0,1,2)
    a103 = angle(1,0,3); a213 = angle(2,1,3)
    # Fix q0=(0,0), q1=(1,0), q2 uniquely determined in upper half plane (up to reflection across (0,1), assume y2>0)!
    # Wait: what if triangle 012 itself flips y2 < 0? That's uniform O(2) reflection of the whole framework ONLY if q3 flips too!
    # So fixing q2 = p2 completely kills uniform O(2) reflection AND fixes rotation/scale/translation!
    # So ANY q3 != p3 solving the constraints is a GENUINE non-congruent realization!
    b12 = bearing(1, 2)
    ang12 = math.atan2(b12[1], b12[0])
    sols = []
    for s0 in [+1, -1]:
        u0 = np.array([math.cos(s0 * a103), math.sin(s0 * a103)])
        for s1 in [+1, -1]:
            ang13 = ang12 + s1 * a213
            u1 = np.array([math.cos(ang13), math.sin(ang13)])
            # solve t0 * u0 = p1 + t1 * u1 => t0 u0 - t1 u1 = (1, 0)
            M = np.column_stack([u0, -u1])
            det = np.linalg.det(M)
            if abs(det) < 1e-10: continue
            t0, t1 = np.linalg.solve(M, np.array([1.0, 0.0]))
            if t0 > 1e-7 and t1 > 1e-7:
                q3 = t0 * u0
                sols.append(((s0, s1), q3))
    return sols

for label, p2, p3 in [
    ("p_all_norm", ((29/11, 17/11) if False else (0.0,0.0)), (0,0)),
]:
    pass

# Transform p_all[:8] = [0,0, 11,3, 29,17, 7,43] to p0=(0,0), p1=(1,0):
z1 = complex(11, 3)
p2_n = complex(29, 17) / z1
p3_n = complex(7, 43) / z1
sols = check_k4e_exact((p2_n.real, p2_n.imag), (p3_n.real, p3_n.imag))
print("p_all normalized sols for [(1,0,2),(1,0,3),(0,1,2),(2,1,3)]:", len(sols))
for sgn, q3 in sols:
    print(" ", sgn, q3)

# Test 20 random generic K4-e embeddings! How often are there 2+ valid positive intersections?!
rng = np.random.default_rng(123)
counts = {}
for _ in range(1000):
    p2 = rng.uniform(-5, 5, 2)
    p3 = rng.uniform(-5, 5, 2)
    if p2[1] < 0: p2[1] = -p2[1]
    k = len(check_k4e_exact(p2, p3))
    counts[k] = counts.get(k, 0) + 1
print("Random generic K4-e distribution of realization count for 4 angles [(1,0,2),(1,0,3),(0,1,2),(2,1,3)]:", counts)
