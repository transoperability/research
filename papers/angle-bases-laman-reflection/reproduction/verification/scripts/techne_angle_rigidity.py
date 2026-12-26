import itertools, time, math
from fractions import Fraction
import numpy as np
from ortools.sat.python import cp_model

def canon_graph(n, edges):
    # Exact canonical label for small n <= 7
    adj = [0]*n
    for u, v in edges:
        adj[u] |= (1 << v)
        adj[v] |= (1 << u)
    # degree sequence invariant filter first, then min tuple of upper triangle
    # Wait for n <= 7, 7! = 5040; group vertices by (deg, neighbor_degs) to cut permutations ~10-100x!
    degs = [adj[i].bit_count() for i in range(n)]
    sig = []
    for i in range(n):
        nd = tuple(sorted(degs[j] for j in range(n) if (adj[i] >> j) & 1))
        sig.append(((degs[i], nd), i))
    sig.sort()
    groups = []
    for k, g in itertools.groupby(sig, key=lambda x: x[0]):
        groups.append([x[1] for x in g])
    best = None
    for prod in itertools.product(*(itertools.permutations(g) for g in groups)):
        perm = [v for sub in prod for v in sub]
        # perm[new_idx] = old_idx
        inv = [0]*n
        for new_i, old_i in enumerate(perm):
            inv[old_i] = new_i
        bits = 0
        for u, v in edges:
            nu, nv = inv[u], inv[v]
            if nu > nv: nu, nv = nv, nu
            bits |= (1 << (nu * n + nv))
        if best is None or bits < best:
            best = bits
    return best

def generate_laman_graphs(max_n=7):
    # Recursive Henneberg moves (T1: vertex addition; T2: edge split)
    # Wait: T1 + T2 generate ALL Laman graphs!
    t0 = time.time()
    graphs = {}
    # n=3: triangle
    tri = ((0,1),(0,2),(1,2))
    graphs[3] = {canon_graph(3, tri): tri}
    for n in range(4, max_n + 1):
        prev = graphs[n - 1]
        cur = {}
        new_v = n - 1
        for _, edges in prev.items():
            eset = set(edges)
            # T1: pick 2 distinct vertices u, v in 0..n-2
            for u, v in itertools.combinations(range(n - 1), 2):
                ne = tuple(sorted(eset | {(min(u,new_v), max(u,new_v)), (min(v,new_v), max(v,new_v))}))
                c = canon_graph(n, ne)
                if c not in cur:
                    cur[c] = ne
            # T2: pick an edge (u, v) and a third vertex w != u, v; remove (u,v), add (u,new_v),(v,new_v),(w,new_v)
            for (u, v) in edges:
                for w in range(n - 1):
                    if w == u or w == v: continue
                    ne = tuple(sorted((eset - {(u, v)}) | {(u, new_v), (v, new_v), (w, new_v)}))
                    c = canon_graph(n, ne)
                    if c not in cur:
                        cur[c] = ne
        graphs[n] = cur
        print(f"n={n}: non-isomorphic Laman graphs = {len(cur)} ({time.time()-t0:.2f}s)")
    return graphs

def rational_rank(rows):
    # Exact rank over Q via Fraction Gaussian elimination (rows are small: <= 30 x 14)
    mat = [[Fraction(x) for x in r] for r in rows]
    m = len(mat)
    if m == 0: return 0
    k = len(mat[0])
    rk = 0
    for col in range(k):
        piv = None
        for r in range(rk, m):
            if mat[r][col] != 0:
                piv = r
                break
        if piv is None: continue
        mat[rk], mat[piv] = mat[piv], mat[rk]
        inv = Fraction(1, 1) / mat[rk][col]
        for r in range(rk + 1, m):
            if mat[r][col] != 0:
                fac = mat[r][col] * inv
                for c in range(col, k):
                    mat[r][c] -= fac * mat[rk][c]
        rk += 1
    return rk

def rational_basis(rows):
    # Return indices of a row basis (linearly independent rows of max rank) using exact Fractions!
    mat = [[Fraction(x) for x in r] for r in rows]
    m = len(mat)
    k = len(mat[0])
    basis_idx = []
    cur_pivots = []
    # Incremental Gaussian reduction
    reduced = []
    for idx, r in enumerate(mat):
        vec = list(r)
        for pcol, prow in cur_pivots:
            if vec[pcol] != 0:
                fac = vec[pcol] / prow[pcol]
                for c in range(pcol, k):
                    vec[c] -= fac * prow[c]
        pcol = None
        for c in range(k):
            if vec[c] != 0:
                pcol = c
                break
        if pcol is not None:
            cur_pivots.append((pcol, vec))
            basis_idx.append(idx)
    return basis_idx

def angle_jacobian_rows(n, edges, p):
    # T_G = {(i, j, k): (j, i), (j, k) in E, i < k}
    # Use signed-angle Jacobian row: d(alpha_ji - alpha_jk)/dp, exact rational!
    # Check all triples are non-collinear (cross product != 0 => sin(theta_ijk) != 0)
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    triples = []
    rows = []
    for j in range(n):
        nbrs = sorted(adj[j])
        for a in range(len(nbrs)):
            i = nbrs[a]
            dx1 = p[2*i] - p[2*j]
            dy1 = p[2*i+1] - p[2*j+1]
            d1 = dx1*dx1 + dy1*dy1
            for b in range(a+1, len(nbrs)):
                k = nbrs[b]
                dx2 = p[2*k] - p[2*j]
                dy2 = p[2*k+1] - p[2*j+1]
                d2 = dx2*dx2 + dy2*dy2
                if dx1*dy2 - dy1*dx2 == 0:
                    return None, None # collinear!
                row = [Fraction(0)] * (2*n)
                # alpha_ji = atan2(dy1, dx1) => d(alpha_ji) = (-dy1/d1)(dxi - dxj) + (dx1/d1)(dyi - dyj)
                g1x, g1y = Fraction(-dy1, d1), Fraction(dx1, d1)
                g2x, g2y = Fraction(-dy2, d2), Fraction(dx2, d2)
                row[2*i]   += g1x; row[2*i+1] += g1y
                row[2*j]   -= g1x; row[2*j+1] -= g1y
                row[2*k]   -= g2x; row[2*k+1] -= g2y
                row[2*j]   += g2x; row[2*j+1] += g2y
                triples.append((i, j, k))
                rows.append(row)
    return triples, rows

# Fixed deterministic non-degenerate generic integer coords in general position!
# Use distinct prime-related / quadratic curve points or deterministic seed avoiding 3-collinear/4-cocyclic
p_all = [0,0, 11,3, 29,17, 7,43, 53,19, 41,61, 83,29] # n<=7

graphs = generate_laman_graphs(7)
print("\n=== EXACT IAR RANK & MINIMAL BASIS TEST ON ALL LAMAN GRAPHS (n=3..7) ===")
for n in range(3, 8):
    fail_rk = 0
    min_TG = 999
    max_TG = 0
    for c, edges in graphs[n].items():
        triples, rows = angle_jacobian_rows(n, edges, p_all[:2*n])
        if triples is None:
            print(f"COLLINEAR DETECTED n={n}!")
            continue
        basis = rational_basis(rows)
        if len(basis) != 2*n - 4:
            fail_rk += 1
        min_TG = min(min_TG, len(triples))
        max_TG = max(max_TG, len(triples))
    print(f"n={n}: graphs={len(graphs[n])}, all rank==(2n-4={2*n-4})? fail={fail_rk}, |T_G| in [{min_TG},{max_TG}], giant |T_bar|={4*n-9}")
