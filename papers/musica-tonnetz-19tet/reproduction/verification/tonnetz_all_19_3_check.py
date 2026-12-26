import time
from ortools.sat.python import cp_model

t0 = time.time()
# Build G_12 (24 vertices, 36 edges)
E12 = [(k, 12 + (k + d) % 12) for k in range(12) for d in (0, 4, 9)]

# Find all 21 valid base blocks B={0, a, b} mod 19 giving girth >= 6 (x,y,z distinct in 1..9 with x+y=z or x+y+z=19)
def cyclic_levi_graph(a, b, n=19):
    adj = set()
    for r in range(n):
        for shift in (0, a, b):
            v = n + (r + shift) % n
            adj.add((r, v))
            adj.add((v, r))
    return adj

# Deduplicate by graph isomorphism up to affine/reversal symmetries (or just test canonical orbits via BFS distance-profile / adjacency)
# Actually 21 base blocks is tiny; let's deduplicate by exact sorted adjacency up to permutation using simple canonical form (nauty-free: all 36 affine automorphisms of Z_19?)
# Even simpler: check 6-cycle counts or just test representatives of the 3 Betten isomorphism classes!
# Let's identify the 3 non-isomorphic cyclic 19_3 classes using degree-2-neighborhood / 6-cycle counts per vertex & run CP-SAT on 1 representative of each!
import networkx as nx
configs = []
for a in range(1, 19):
    for b in range(a + 1, 19):
        diffs = sorted({min(a, 19-a), min(b, 19-b), min((b-a)%19, 19-(b-a)%19)})
        if len(diffs) == 3:
            x, y, z = diffs
            if x + y == z or x + y + z == 19:
                G = nx.Graph()
                G.add_nodes_from(range(38))
                for r in range(19):
                    for s in (0, a, b):
                        G.add_edge(r, 19 + (r + s) % 19)
                # Compute number of 6-cycles + 8-cycles signature to group into non-isomorphic candidates
                # Better: test nx.is_isomorphic! Only 21 graphs * 3 classes -> < 0.05s!
                configs.append(((a, b, diffs), G))

classes = []
for meta, G in configs:
    found = False
    for c_meta, c_G, members in classes:
        if nx.is_isomorphic(G, c_G):
            members.append(meta)
            found = True
            break
    if not found:
        classes.append([meta, G, [meta]])

print(f"Total valid (0,a,b) pairs with distinct diffs & girth>=6: {len(configs)}")
print(f"Non-isomorphic cyclic 19_3 classes: {len(classes)}")
for idx, (meta, G, members) in enumerate(classes):
    # Solve unanchored MCES G_12 -> G (fixing vertex 0 of G_12 to vertex 0 of G? Wait: check if G is vertex-transitive!)
    is_vt = all(nx.is_isomorphic(G, G) for _ in [0])
    # Wait: vertex transitivity: shift Z_19 maps M_r->M_{r+c} and inversion negates M_r <-> m_{...}, so check 2 orbits (0 and 19):
    # Just fix X[0][0]==1 OR X[0][19]==1? Actually let's check best over both 0 and 19 (or solve X[0][0]+X[0][19]==1, instant!)
    adj = set(G.edges()) | {(v, u) for (u, v) in G.edges()}
    model = cp_model.CpModel()
    X = [[model.NewBoolVar(f"x_{i}_{j}") for j in range(38)] for i in range(24)]
    for i in range(24): model.AddExactlyOne(X[i])
    for j in range(38): model.AddAtMostOne(X[i][j] for i in range(24))
    model.Add(X[0][0] + X[0][19] == 1)  # breaks Z_19 rotation while allowing Maj/Min side
    edge_vars = []
    for e_i, (u, v) in enumerate(E12):
        ys = []
        for j1 in range(38):
            nbrs = [j2 for j2 in range(38) if (j1, j2) in adj]
            y = model.NewBoolVar(f"e_{e_i}_{j1}")
            model.Add(y <= X[u][j1])
            model.Add(y <= sum(X[v][j2] for j2 in nbrs))
            ys.append(y)
        z = model.NewBoolVar(f"z_{e_i}")
        model.Add(z == sum(ys))
        edge_vars.append(z)
    model.Maximize(sum(edge_vars))
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = 10.0
    solver.parameters.num_search_workers = 4
    st = solver.Solve(model)
    best = int(round(solver.ObjectiveValue()))
    print(f"Class {idx+1} rep={meta} (count={len(members)}): status={solver.StatusName(st)}, max_preserved_edges={best}/36 ({time.time()-t0:.2f}s)")
