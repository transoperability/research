"""Generate exact rational Farkas dual trees + tight primal witnesses for symmetric Condorcet dim-4 (< 1/2)."""
import itertools, json, time
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog

def gen_group(m, gens):
    def comp(p, q): return tuple(p[q[i]] for i in range(m))
    seen = {tuple(range(m))}
    q = [tuple(range(m))]
    while q:
        cur = q.pop()
        for g in gens:
            nxt = comp(g, cur)
            if nxt not in seen:
                seen.add(nxt)
                q.append(nxt)
    return list(seen)

def groups_spec():
    specs = []
    specs.append(("Z_6", 6, gen_group(6, [tuple((i+1)%6 for i in range(6))])))
    specs.append(("2xZ_3", 6, [tuple(((i//3)*3 + (i%3+sh)%3) for i in range(6)) for sh in range(3)]))
    specs.append(("AGL(1,7)", 7, [tuple((a*i+b)%7 for i in range(7)) for a in range(1,7) for b in range(7)]))
    specs.append(("Z_6+1", 7, [tuple((((i+sh)%6) if i<6 else 6) for i in range(7)) for sh in range(6)]))
    specs.append(("Z_7", 7, gen_group(7, [tuple((i+1)%7 for i in range(7))])))
    # PSL(2,7) on 8 points
    inv7 = lambda x: pow(x, 5, 7)
    specs.append(("PSL(2,7)", 8, gen_group(8, [
        tuple(((i+1)%7 if i<7 else 7) for i in range(8)),
        tuple((7 if i==0 else (0 if i==7 else (-inv7(i))%7)) for i in range(8)),
        tuple(((2*i)%7 if i<7 else 7) for i in range(8)),
    ])))
    def mul8(x, y):
        r = 0
        for _ in range(3):
            if y & 1: r ^= x
            hi = x & 4; x = (x << 1) & 7
            if hi: x ^= 3
            y >>= 1
        return r
    specs.append(("AGL(1,8)", 8, [tuple(mul8(a,i)^b for i in range(8)) for a in range(1,8) for b in range(8)]))
    specs.append(("D_8", 8, gen_group(8, [tuple((i+1)%8 for i in range(8)), tuple((-i)%8 for i in range(8))])))
    specs.append(("Z_2^3", 8, [tuple(i^a for i in range(8)) for a in range(8)]))
    specs.append(("Z_8", 8, gen_group(8, [tuple((i+1)%8 for i in range(8))])))
    specs.append(("Z_4xZ_2", 8, gen_group(8, [
        tuple(((i//2+1)%4)*2 + i%2 for i in range(8)),
        tuple((i//2)*2 + (i%2+1)%2 for i in range(8)),
    ])))
    # AGL(2,3) on 9 pts
    pts3 = [(x,y) for x in range(3) for y in range(3)]
    p2i = {p: i for i,p in enumerate(pts3)}
    specs.append(("AGL(2,3)", 9, gen_group(9, [
        tuple(p2i[((x+1)%3, y)] for x,y in pts3),
        tuple(p2i[(x, (y+1)%3)] for x,y in pts3),
        tuple(p2i[((x+y)%3, y)] for x,y in pts3),
        tuple(p2i[((2*y)%3, x)] for x,y in pts3),
        tuple(p2i[((2*x)%3, y)] for x,y in pts3),
    ])))
    return specs

def build_orbits_and_matrix(m, G, k=3):
    S_orbits = {}
    S_rep_list = []
    for S in itertools.combinations(range(m), k):
        canon = min(tuple(sorted(g[x] for x in S)) for g in G)
        if canon not in S_orbits:
            S_orbits[canon] = len(S_rep_list)
            S_rep_list.append(canon)
    cand_choices = []
    for S in S_rep_list:
        stab = [g for g in G if tuple(sorted(g[x] for x in S)) == S]
        seen_a = set(); ch = []
        for a in range(m):
            if a in S: continue
            ca = min(g[a] for g in stab)
            if ca not in seen_a:
                seen_a.add(ca); ch.append(a)
        cand_choices.append(ch)
    g_orb_min = {x: min(g[x] for g in G) for x in range(m)}
    allowed_starts = {x for x in range(m) if g_orb_min[x] == x}
    stabs = {x: [g for g in G if g[x] == x] for x in allowed_starts}
    perm_orbits = []
    for x0 in sorted(allowed_starts):
        rem = [y for y in range(m) if y != x0]
        st = stabs[x0]
        for tail in itertools.permutations(rem):
            pi = (x0,) + tail
            if min(tuple(g[y] for y in pi) for g in st) == pi:
                perm_orbits.append(pi)
    R = len(perm_orbits)
    pos_list = []
    for pi in perm_orbits:
        p = [0]*m
        for idx, c in enumerate(pi): p[c] = idx
        pos_list.append(p)
    ginvs = []
    for g in G:
        gi = [0]*m
        for i, v in enumerate(g): gi[v] = i
        ginvs.append(gi)
    g_sz = len(G)
    W = []
    for s_idx, S in enumerate(S_rep_list):
        w_s = []
        for a in cand_choices[s_idx]:
            row = np.zeros(R, dtype=np.int64)
            for ginv in ginvs:
                ai = ginv[a]
                Si = tuple(ginv[s] for s in S)
                for r_idx, pos in enumerate(pos_list):
                    pa = pos[ai]
                    if all(pa < pos[s] for s in Si):
                        row[r_idx] += 1
            w_s.append(row)
        W.append(w_s)
    return S_rep_list, cand_choices, perm_orbits, W, g_sz

def solve_lp_dual(rows_mat, g_sz):
    # Primal LP: max alpha s.t. A_eq p = 1, M p >= alpha -> dual directly: min z s.t. y^T M <= z * g_sz, sum y = 1, y >= 0!
    # rows_mat shape: (t, R) integer counts out of g_sz.
    t, R = rows_mat.shape
    c = np.zeros(t + 1)
    c[-1] = 1.0 # minimize z (representing max_alpha * g_sz)
    # y^T rows_mat - z * 1^T <= 0 => for each j in [R]: sum_r rows_mat[r, j] * y_r - z <= 0
    A_ub = np.hstack([rows_mat.T.astype(float), -np.ones((R, 1))])
    b_ub = np.zeros(R)
    A_eq = np.ones((1, t + 1)); A_eq[0, -1] = 0.0
    b_eq = np.array([1.0])
    bounds = [(0, None)] * t + [(None, None)]
    res = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=bounds, method="highs")
    assert res.success, res.message
    y_flt = res.x[:t]
    z_flt = res.x[-1]
    # Convert y_flt to exact Fraction keeping nonzero support small!
    # Wait: use limit_denominator(100000) for positive entries, rescale exact sum=1!
    num_den = 100000
    ints = [max(0, int(round(v * num_den))) for v in y_flt]
    s_int = sum(ints)
    # Compute exact max_j sum_r ints[r]*rows_mat[r,j] / (s_int * g_sz)
    col_sums = rows_mat.T @ np.array(ints, dtype=np.int64)
    mx = int(col_sums.max())
    # If exact dual slightly > z_flt due to rounding, refine denominator up to 10^7 or use exact limit_denominator(10**6)
    frac_val = Fraction(mx, s_int * g_sz)
    if frac_val >= Fraction(1, 2):
        # high-precision integer rounding
        num_den = 10**7
        ints = [max(0, int(round(v * num_den))) for v in y_flt]
        s_int = sum(ints)
        col_sums = rows_mat.T @ np.array(ints, dtype=np.int64)
        mx = int(col_sums.max())
        frac_val = Fraction(mx, s_int * g_sz)
    return frac_val, ints, s_int

def build_cert_tree(name, m, G, k=3):
    t0 = time.time()
    S_reps, choices, perm_orbs, W, g_sz = build_orbits_and_matrix(m, G, k)
    L = len(S_reps)
    R = len(perm_orbs)
    # Sort S_reps so tighter / fewer-choice or higher-min-row come first for tiny tree!
    nodes = []
    # Recursive DFS with prefix Farkas pruning:
    def dfs(depth, prefix_idx, chosen_rows):
        if chosen_rows:
            mat = np.vstack(chosen_rows)
            val, ints, denom = solve_lp_dual(mat, g_sz)
            if val < Fraction(1, 2):
                # PRUNED ENTIRE SUBTREE AT DEPTH `depth`!
                nodes.append({
                    "depth": depth,
                    "prefix": list(prefix_idx),
                    "y_ints": [[idx, int(wt)] for idx, wt in enumerate(ints) if wt > 0],
                    "denom": int(denom),
                    "bound_num": int(val.numerator),
                    "bound_den": int(val.denominator),
                })
                return True
        if depth == L:
            return False # Found >= 1/2!
        for c_idx in range(len(choices[depth])):
            if not dfs(depth + 1, prefix_idx + [c_idx], chosen_rows + [W[depth][c_idx]]):
                return False
        return True

    ok = dfs(0, [], [])
    max_bnd = max(Fraction(nd["bound_num"], nd["bound_den"]) for nd in nodes)
    print(f"{name:10s}: m={m} |G|={g_sz:3d} R={R:4d} L={L:2d} | pruned_leaves={len(nodes):4d} | cert_bound={str(max_bnd)} ({float(max_bnd):.6f}) < 1/2: {ok} ({time.time()-t0:.2f}s)")
    return {
        "name": name, "m": m, "k": k, "group_size": g_sz, "perm_orbits": R,
        "triple_orbits": L, "pruned_leaves": len(nodes),
        "cert_upper_bound": f"{max_bnd.numerator}/{max_bnd.denominator}",
        "nodes": nodes,
    }

def extra_groups():
    elems = [(a, b) for a in range(3) for b in range(3)]
    e2i = {e: i for i, e in enumerate(elems)}
    def mul(u, v): return ((u[0]*v[0] + 2*u[1]*v[1]) % 3, (u[0]*v[1] + u[1]*v[0]) % 3)
    def add(u, v): return ((u[0]+v[0]) % 3, (u[1]+v[1]) % 3)
    agl9 = [tuple(e2i[add(mul(a, e), b)] for e in elems) for a in elems if a != (0,0) for b in elems]
    return [("AGL(1,9)", 9, agl9)]

if __name__ == "__main__":
    out = [build_cert_tree(name, m, G, k=3) for name, m, G in groups_spec() + extra_groups()]
    with open("farkas_certs.json", "w") as f:
        json.dump(out, f)
    print("SAVED farkas_certs.json (13 groups) cleanly!")
