import time
from ortools.sat.python import cp_model

t0 = time.time()
# Build G_12 (24 vertices: 0..11 Major, 12..23 minor)
E12 = []
for k in range(12):
    for d in (0, 4, 9):
        E12.append((k, 12 + (k + d) % 12))
assert len(E12) == 36

# Build G_19 (38 vertices: 0..18 Major, 19..37 minor)
adj19 = set()
E19_dir = set()
for r in range(19):
    for d in (0, 6, 14):
        u = r
        v = 19 + (r + d) % 19
        adj19.add((u, v))
        adj19.add((v, u))
        E19_dir.add((u, v))
assert len(adj19) == 2 * 57

phi_pitch = {0:0, 1:2, 2:3, 3:5, 4:6, 5:8, 6:10, 7:11, 8:13, 9:14, 10:16, 11:17}
# Find the 16 perfect chords
triad19_maj = {frozenset([r, (r+6)%19, (r+11)%19]): r for r in range(19)}
triad19_min = {frozenset([r, (r+5)%19, (r+11)%19]): 19 + r for r in range(19)}
anchors = {}
for k in range(12):
    mset = frozenset(phi_pitch[(k + x) % 12] for x in (0, 4, 7))
    if mset in triad19_maj:
        anchors[k] = triad19_maj[mset]
    nset = frozenset(phi_pitch[(k + x) % 12] for x in (0, 3, 7))
    if nset in triad19_min:
        anchors[12 + k] = triad19_min[nset]
print(f"Perfect chord anchors found: {len(anchors)}/24")

def solve_mces(anchored=True, enumerate_opt=False):
    model = cp_model.CpModel()
    X = [[model.NewBoolVar(f"x_{i}_{j}") for j in range(38)] for i in range(24)]
    for i in range(24):
        model.AddExactlyOne(X[i])
    for j in range(38):
        model.AddAtMostOne(X[i][j] for i in range(24))
    if anchored:
        for i, j in anchors.items():
            model.Add(X[i][j] == 1)
    else:
        # Break cyclic symmetry of G_19 by fixing vertex 0 (M_0^{12}) to M_0^{19} (0)
        # Note: all vertices in G_19 are vertex-transitive (D_19? Wait: Major and minor swap by inversion too!)
        # Actually wait: check if all vertices of G_19 are in one orbit or two (Maj/Min): M_0 -> m_{-?}
        # To be completely safe, just fix X[0][0] == 1 if 0 is in some orbit of a vertex; since G_19 is symmetric (bipartite + anti-automorphism!), every vertex is equivalent!
        model.Add(X[0][0] == 1)

    edge_vars = []
    # Preserved edge (u,v) in E12
    # Wait: if bipartite-preserving (or general), both endpoints u in Maj, v in Min -> can match (j1,j2) in adj19
    for idx, (u, v) in enumerate(E12):
        # z_{u,v} = 1 iff edge (u,v) preserved
        # Better: linearize via indicator on j1 -> sum of neighbors j2 of j1:
        # y_{idx, j1} = X[u][j1] AND (sum_{j2 in N(j1)} X[v][j2])
        ys = []
        for j1 in range(38):
            nbrs = [j2 for j2 in range(38) if (j1, j2) in adj19]
            y = model.NewBoolVar(f"e_{idx}_{j1}")
            model.Add(y <= X[u][j1])
            model.Add(y <= sum(X[v][j2] for j2 in nbrs))
            # For maximization, y <= ... suffices!
            ys.append(y)
        # Since sum_j1 X[u][j1] == 1, at most one y in ys can be 1!
        z = model.NewBoolVar(f"z_{idx}")
        model.Add(z == sum(ys))
        edge_vars.append(z)
    model.Maximize(sum(edge_vars))
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = 10.0
    solver.parameters.num_search_workers = 4
    status = solver.Solve(model)
    best = int(round(solver.ObjectiveValue()))
    print(f"anchored={anchored}: status={solver.StatusName(status)}, best_edges={best}/36 ({time.time()-t0:.2f}s)")
    if enumerate_opt and status == cp_model.OPTIMAL:
        # enumerate all solutions achieving best
        m2 = cp_model.CpModel()
        # re-solve cleanly with cut
        count = 0
        while True:
            sol_X = [(i, j) for i in range(24) for j in range(38) if solver.Value(X[i][j]) == 1]
            count += 1
            model.Add(sum(X[i][j] for i, j in sol_X) <= 23)
            model.Add(sum(edge_vars) >= best)
            st = solver.Solve(model)
            if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE) or int(round(solver.ObjectiveValue())) < best or count > 20:
                break
        print(f"anchored={anchored}: optimal multiplicity={count}")

solve_mces(anchored=True, enumerate_opt=True)
solve_mces(anchored=False, enumerate_opt=False)
