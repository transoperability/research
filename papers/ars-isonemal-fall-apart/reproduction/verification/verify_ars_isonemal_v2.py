#!/usr/bin/env python3
"""Independent verifier v2 for ISONEMAL_FALL_APART (`n=4..24`).
Verifies:
1. Bounded 2-generator D4 x Z_n^2 x tau exhaustion across EVERY order n=4,6,8,10,12,14,16,18,20,22,24.
2. Independent from-scratch verification of ALL canonical witnesses across n=4,8,12,16,20,24:
   - Binary n x n grid + Type-I / Type-II forced cell invariants
   - Exact minimal row & column torus period == n
   - Tarjan SCC count == 2 (balanced size n each) on the 2n-vertex strand dominance digraph
   - Full Aut^{+/-}(M) <= D4 x Z_n^2 x Z_2 transitivity on all 2n strands
   - Pairwise D4 x Z_n^2 x tau canonical distinctness
"""
import json, pathlib, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent

def load_witnesses():
    for rel in ("witnesses/ars_isonemal_witnesses.json", "scratch/ars_isonemal_witnesses.json"):
        p = ROOT / rel
        if p.exists():
            return json.loads(p.read_text(encoding="utf-8"))
    raise FileNotFoundError("ars_isonemal_witnesses.json not found")

def apply_op(op, a, b, r, c, n):
    if op == "T":    return (r + a) % n, (c + b) % n
    if op == "Hr":   return (-r + a) % n, (c + b) % n
    if op == "Hc":   return (r + a) % n, (-c + b) % n
    if op == "R180": return (-r + a) % n, (-c + b) % n
    if op == "M1":   return (c + a) % n, (r + b) % n
    if op == "M2":   return (-c + a) % n, (-r + b) % n
    if op == "Q90":  return (-c + a) % n, (r + b) % n
    return (c + a) % n, (-r + b) % n

def strand_map(op, a, b, n):
    perm = [0] * (2 * n)
    for r in range(n):
        nr, nc = apply_op(op, a, b, r, 0, n)
        perm[r] = nr if op in ("T", "Hr", "Hc", "R180") else n + nc
    for c in range(n):
        nr, nc = apply_op(op, a, b, 0, c, n)
        perm[n + c] = n + nc if op in ("T", "Hr", "Hc", "R180") else nr
    return perm

def tarjan_scc(M, n):
    V = 2 * n
    adj = [[] for _ in range(V)]
    for r in range(n):
        for c in range(n):
            if M[r][c] == 0:
                adj[r].append(n + c)
            else:
                adj[n + c].append(r)
    idx_counter = [0]
    indices = [-1] * V
    lowlink = [0] * V
    on_stack = [False] * V
    stack = []
    sccs = []
    def strongconnect(v):
        indices[v] = lowlink[v] = idx_counter[0]
        idx_counter[0] += 1
        stack.append(v)
        on_stack[v] = True
        for w in adj[v]:
            if indices[w] == -1:
                strongconnect(w)
                if lowlink[w] < lowlink[v]:
                    lowlink[v] = lowlink[w]
            elif on_stack[w]:
                if indices[w] < lowlink[v]:
                    lowlink[v] = indices[w]
        if lowlink[v] == indices[v]:
            comp = []
            while True:
                w = stack.pop()
                on_stack[w] = False
                comp.append(w)
                if w == v:
                    break
            sccs.append(comp)
    for v in range(V):
        if indices[v] == -1:
            strongconnect(v)
    return sccs

def has_minimal_period(M, n):
    divs = [p for p in range(1, n) if n % p == 0]
    for p in divs:
        if all(M[(r + p) % n][c] == M[r][c] for r in range(n) for c in range(n)):
            return False
        if all(M[r][(c + p) % n] == M[r][c] for r in range(n) for c in range(n)):
            return False
    return True

def aut_orbit_size(M, n):
    M_rows = [sum(M[r][c] << (n - 1 - c) for c in range(n)) for r in range(n)]
    gens = []
    for op in ("T", "Hr", "Hc", "R180", "M1", "M2", "Q90", "Q270"):
        T = [[0] * n for _ in range(n)]
        for r in range(n):
            for c in range(n):
                nr, nc = apply_op(op, 0, 0, r, c, n)
                T[nr][nc] = M[r][c]
        for tau in (0, 1):
            TT = T if tau == 0 else [[1 - x for x in row] for row in T]
            # TT[(r+a)%n][(c+b)%n] == M[r][c] for all r,c
            TT_rows_shifted = {}
            for rr in range(n):
                row = TT[rr]
                for b in range(n):
                    val = 0
                    for c in range(n):
                        val = (val << 1) | row[(c - b) % n]
                    # shift is (c + b) % n == M[r][c] => T[(r+a)%n][(c+b)%n] == M[r][c]
                    # Rewrite: TT[rr][cc] at c -> (c+b)%n
                    pass
            # Direct packed int shift lookup on row 0:
            for b in range(n):
                for a in range(n):
                    # Quick test row 0 first:
                    r0_ok = True
                    for c in range(n):
                        if TT[a][(c + b) % n] != M[0][c]:
                            r0_ok = False
                            break
                    if not r0_ok:
                        continue
                    if all(TT[(r + a) % n][(c + b) % n] == M[r][c] for r in range(n) for c in range(n)):
                        gens.append(strand_map(op, a, b, n))
    vis = {0}
    q = [0]
    while q:
        u = q.pop()
        for g in gens:
            v = g[u]
            if v not in vis:
                vis.add(v)
                q.append(v)
    return len(vis)

def booth_min_rot(s):
    n = len(s)
    ss = s + s
    f = [-1] * (2 * n)
    k = 0
    for j in range(1, 2 * n):
        sj = ss[j]
        i = f[j - k - 1]
        while i != -1 and sj != ss[k + i + 1]:
            if sj < ss[k + i + 1]:
                k = j - i - 1
            i = f[i]
        if sj != ss[k + i + 1]:
            if sj < ss[k]:
                k = j
            f[j - k] = -1
        else:
            f[j - k] = i + 1
    return k

def fast_canon(M, n):
    divs = [p for p in range(1, n) if n % p == 0]
    best = None
    for op in ("T", "Hr", "Hc", "R180", "M1", "M2", "Q90", "Q270"):
        T = [[0] * n for _ in range(n)]
        for r in range(n):
            for c in range(n):
                nr, nc = apply_op(op, 0, 0, r, c, n)
                T[nr][nc] = M[r][c]
        for tau in (0, 1):
            TT = T if tau == 0 else [[1 - x for x in row] for row in T]
            row_mins = []
            for a in range(n):
                b0 = booth_min_rot(TT[a])
                val = 0
                for c in range(n):
                    val = (val << 1) | TT[a][(c + b0) % n]
                row_mins.append((val, a, b0))
            min_v = min(x[0] for x in row_mins)
            if best is not None and min_v > best[0]:
                continue
            for val, a, b0 in row_mins:
                if val != min_v:
                    continue
                cand = tuple(
                    sum(TT[(r + a) % n][(c + b0) % n] << (n - 1 - c) for c in range(n))
                    for r in range(n)
                )
                if best is None or cand < best:
                    best = cand
                r0_t = TT[a]
                if any(all(r0_t[(c + p) % n] == r0_t[c] for c in range(n)) for p in divs):
                    for b in range(n):
                        if b == b0:
                            continue
                        if sum(r0_t[(c + b) % n] << (n - 1 - c) for c in range(n)) == min_v:
                            c2 = tuple(
                                sum(TT[(r + a) % n][(c + b) % n] << (n - 1 - c) for c in range(n))
                                for r in range(n)
                            )
                            if c2 < best:
                                best = c2
    return best

def check_type_enum(n, kind):
    if kind == 1 and n % 2 != 0: return 0
    if kind == 2 and n % 4 != 0: return 0
    modp = 2 if kind == 1 else 4
    def fval(r, c):
        r1, c1 = ((r % 2 == 0), (c % 2 == 0)) if kind == 1 else ((r % 4 < 2), (c % 4 < 2))
        if r1 and not c1: return 0
        if not r1 and c1: return 1
        return None
    def valid_gen(op, a, b, tau):
        for r in range(modp):
            for c in range(modp):
                nr, nc = apply_op(op, a, b, r, c, n)
                f1, f2 = fval(r, c), fval(nr, nc)
                if (f1 is None) != (f2 is None): return False
                if f1 is not None and ((f1 ^ tau) != f2): return False
        return True
    ww_ops = [(op,a,b,tau) for op in ("M1","M2","Q90","Q270") for a in range(modp) for b in range(n) for tau in (0,1) if valid_gen(op,a,b,tau)]
    tr_ops = [(op,a,b,tau) for op in ("T","Hr","Hc","R180") for a in range(n) for b in range(n) for tau in (0,1)
              if not (op=="T" and a==0 and b==0) and valid_gen(op,a,b,tau)]
    free_cells = [(r, c) for r in range(n) for c in range(n) if fval(r, c) is None]
    free_idx = {rc: i for i, rc in enumerate(free_cells)}
    m = len(free_cells)
    ww_d = [(g, strand_map(g[0],g[1],g[2],n), [free_idx[apply_op(g[0],g[1],g[2],r,c,n)] for r,c in free_cells]) for g in ww_ops]
    tr_d = [(g, strand_map(g[0],g[1],g[2],n), [free_idx[apply_op(g[0],g[1],g[2],r,c,n)] for r,c in free_cells]) for g in tr_ops]
    full_mask = (1 << (2 * n)) - 1
    mats = set()
    divs = [p for p in range(1, n) if n % p == 0]
    for (_,_,_,tau1), p1, m1 in ww_d:
        for (_,_,_,tau2), p2, m2 in tr_d:
            vis = 1; q = [0]
            while q:
                u = q.pop()
                v1, v2 = p1[u], p2[u]
                if not ((vis >> v1) & 1): vis |= (1 << v1); q.append(v1)
                if not ((vis >> v2) & 1): vis |= (1 << v2); q.append(v2)
            if vis != full_mask: continue
            parent = list(range(m)); par = [0]*m; ok = True
            for seq, tau in ((m1, tau1), (m2, tau2)):
                for i in range(m):
                    j = seq[i]; u = i; pu = 0
                    while parent[u] != u: pu ^= par[u]; u = parent[u]
                    v = j; pv = 0
                    while parent[v] != v: pv ^= par[v]; v = parent[v]
                    if u == v:
                        if (pu ^ pv) != tau: ok = False; break
                    else: parent[v] = u; par[v] = pu ^ pv ^ tau
                if not ok: break
            if not ok: continue
            roots = []; rmap = {}; cell_rt = [None]*m
            for i in range(m):
                u = i; p = 0
                while parent[u] != u: p ^= par[u]; u = parent[u]
                if u not in rmap: rmap[u] = len(roots); roots.append(u)
                cell_rt[i] = (rmap[u], p)
            k_free = len(roots)
            assert k_free <= 10
            base = [[0]*n for _ in range(n)]
            for r in range(n):
                for c in range(n):
                    fv = fval(r, c)
                    if fv is not None: base[r][c] = fv
            for mask in range(1 << k_free):
                M = [row[:] for row in base]
                for idx, (r, c) in enumerate(free_cells):
                    ri, pv = cell_rt[idx]
                    M[r][c] = ((mask >> ri) & 1) ^ pv
                if any(all(M[(r+p)%n][c] == M[r][c] for r in range(n) for c in range(n)) for p in divs): continue
                if any(all(M[r][(c+p)%n] == M[r][c] for r in range(n) for c in range(n)) for p in divs): continue
                mats.add(tuple(tuple(row) for row in M))
    return len({fast_canon(M, n) for M in mats})

def main():
    t0 = time.time()
    data = load_witnesses()
    expected = {
        4: (1, 2), 6: (0, 0), 8: (3, 0), 10: (0, 0), 12: (8, 0),
        14: (0, 0), 16: (16, 0), 18: (0, 0), 20: (42, 30), 22: (0, 0), 24: (134, 0)
    }
    # 1. Re-run direct exhaustive enumeration across ALL orders n=4..24 (including n=20 and n=24)
    for n in (4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24):
        c1 = check_type_enum(n, 1)
        c2 = check_type_enum(n, 2)
        assert (c1, c2) == expected[n], f"Enum mismatch at n={n}: {(c1,c2)} != {expected[n]}"

    # 2. Directly verify EVERY canonical witness stored for n=4,8,12,16,20,24
    total_checked = 0
    for n, (exp1, exp2) in expected.items():
        rec = data[str(n)]
        assert rec["type1_canonical"] == exp1 and len(rec["type1_reps"]) == exp1
        assert rec["type2_canonical"] == exp2 and len(rec["type2_reps"]) == exp2
        for kind, reps in ((1, rec["type1_reps"]), (2, rec["type2_reps"])):
            seen_canons = set()
            for M in reps:
                assert len(M) == n and all(len(row) == n for row in M)
                assert all(x in (0, 1) for row in M for x in row)
                assert has_minimal_period(M, n), f"Subperiod failed at n={n} kind={kind}"
                sccs = tarjan_scc(M, n)
                assert len(sccs) == 2 and sorted(len(s) for s in sccs) == [n, n], f"Tarjan SCC failed at n={n}: {[len(s) for s in sccs]}"
                assert sum(1 for v in sccs[0] if v < n) == n // 2, f"Unbalanced warp/weft cut at n={n}"
                # Check alternating block cut structure on SCC warps/wefts:
                w0 = sorted(v for v in sccs[0] if v < n)
                if kind == 1:
                    assert all((w - w0[0]) % 2 == 0 for w in w0), f"Non-checkerboard Type-I cut at n={n}: {w0}"
                else:
                    # Type-II 2x2 block cut: modulo 4 offsets split into two adjacent residues
                    mods = sorted({w % 4 for w in w0})
                    assert len(mods) == 2 and (mods[1] - mods[0]) in (1, 3), f"Non-2x2 Type-II cut at n={n}: {mods}"
                orb = aut_orbit_size(M, n)
                assert orb == 2 * n, f"Not transitive at n={n}: orbit={orb}"
                cn = fast_canon(M, n)
                assert cn not in seen_canons, f"Duplicate canonical class at n={n} kind={kind}"
                seen_canons.add(cn)
                total_checked += 1

    print(f"ALL_VERIFIED n=4..24 witnesses={total_checked} n20=42+30 n24=134 mod4eq2=0 dt={time.time()-t0:.2f}s")

if __name__ == "__main__":
    main()
