"""Pure-integer standard-library verifier for three-generator Type-II isonemal
prefabrics that fall apart (orders 4 to 24, zero floats, zero asserts,
zero division/modulo operators).

Compatible with Python 3.9+ under `/usr/bin/python3 -I -B -O`.
"""

import sys


def rem(a, n):
    _, r = divmod(a, n)
    return r


def bit_count(x):
    c = 0
    while x:
        x &= x - 1
        c += 1
    return c


def apply_op(op, a, b, r, c, n):
    if op == "T":
        return rem(r + a, n), rem(c + b, n)
    if op == "Hr":
        return rem(-r + a, n), rem(c + b, n)
    if op == "Hc":
        return rem(r + a, n), rem(-c + b, n)
    if op == "R180":
        return rem(-r + a, n), rem(-c + b, n)
    if op == "M1":
        return rem(c + a, n), rem(r + b, n)
    if op == "M2":
        return rem(-c + a, n), rem(-r + b, n)
    if op == "Q90":
        return rem(-c + a, n), rem(r + b, n)
    return rem(c + a, n), rem(-r + b, n)


def strand_map(op, a, b, n):
    perm = [0] * (2 * n)
    is_tr = op in ("T", "Hr", "Hc", "R180")
    for r in range(n):
        nr, nc = apply_op(op, a, b, r, 0, n)
        perm[r] = nr if is_tr else n + nc
    for c in range(n):
        nr, nc = apply_op(op, a, b, 0, c, n)
        perm[n + c] = n + nc if is_tr else nr
    return perm


def fval(r, c, kind):
    if kind == 1:
        r1 = rem(r, 2) == 0
        c1 = rem(c, 2) == 0
    else:
        r1 = rem(r, 4) < 2
        c1 = rem(c, 4) < 2
    if r1 and not c1:
        return 0
    if not r1 and c1:
        return 1
    return None


def valid_gen(op, a, b, tau, n, kind):
    modp = 2 if kind == 1 else 4
    for r in range(modp):
        for c in range(modp):
            nr, nc = apply_op(op, a, b, r, c, n)
            f1 = fval(r, c, kind)
            f2 = fval(nr, nc, kind)
            if (f1 is None) != (f2 is None):
                return False
            if f1 is not None and ((f1 ^ tau) != f2):
                return False
    return True


def proper_divisors(n):
    out = []
    for p in range(1, n):
        if rem(n, p) == 0:
            out.append(p)
    return out


def has_minimal_period(M, n, divs):
    for p in divs:
        ok_r = True
        for r in range(n):
            rp = r + p - n if r + p >= n else r + p
            for c in range(n):
                if M[rp][c] != M[r][c]:
                    ok_r = False
                    break
            if not ok_r:
                break
        if ok_r:
            return False
        ok_c = True
        for r in range(n):
            for c in range(n):
                cp = c + p - n if c + p >= n else c + p
                if M[r][cp] != M[r][c]:
                    ok_c = False
                    break
            if not ok_c:
                break
        if ok_c:
            return False
    return True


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


def fast_canon(M, n, divs):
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
                    cb = c + b0 - n if c + b0 >= n else c + b0
                    val = (val << 1) | TT[a][cb]
                row_mins.append((val, a, b0))
            min_v = min(x[0] for x in row_mins)
            if best is not None and min_v > best[0]:
                continue
            for val, a, b0 in row_mins:
                if val != min_v:
                    continue
                cand = tuple(
                    sum(TT[rem(r + a, n)][rem(c + b0, n)] << (n - 1 - c) for c in range(n))
                    for r in range(n)
                )
                if best is None or cand < best:
                    best = cand
                r0_t = TT[a]
                has_sub = False
                for p in divs:
                    if all(r0_t[rem(c + p, n)] == r0_t[c] for c in range(n)):
                        has_sub = True
                        break
                if has_sub:
                    for b in range(n):
                        if b == b0:
                            continue
                        if sum(r0_t[rem(c + b, n)] << (n - 1 - c) for c in range(n)) == min_v:
                            c2 = tuple(
                                sum(TT[rem(r + a, n)][rem(c + b, n)] << (n - 1 - c) for c in range(n))
                                for r in range(n)
                            )
                            if c2 < best:
                                best = c2
    return best



def inv_sym(op, a, b, n):
    """Return g = L^{-1} o t(a, b) such that M(g(r, c)) == M(r, c) ^ tau."""
    if op == "T":
        return "T", rem(a, n), rem(b, n)
    if op == "Hr":
        return "Hr", rem(-a, n), rem(b, n)
    if op == "Hc":
        return "Hc", rem(a, n), rem(-b, n)
    if op == "R180":
        return "R180", rem(-a, n), rem(-b, n)
    if op == "M1":
        return "M1", rem(b, n), rem(a, n)
    if op == "M2":
        return "M2", rem(-b, n), rem(-a, n)
    if op == "Q90":
        return "Q270", rem(b, n), rem(-a, n)
    return "Q90", rem(-b, n), rem(a, n)


def full_aut_info(M, n):
    syms = []
    for op in ("T", "Hr", "Hc", "R180", "M1", "M2", "Q90", "Q270"):
        T = [[0] * n for _ in range(n)]
        for r in range(n):
            for c in range(n):
                nr, nc = apply_op(op, 0, 0, r, c, n)
                T[nr][nc] = M[r][c]
        for tau in (0, 1):
            TT = T if tau == 0 else [[1 - x for x in row] for row in T]
            for a in range(n):
                for b in range(n):
                    if TT[a][b] != M[0][0]:
                        continue
                    ok = True
                    for r in range(n):
                        ra = r + a - n if r + a >= n else r + a
                        for c in range(n):
                            cb = c + b - n if c + b >= n else c + b
                            if TT[ra][cb] != M[r][c]:
                                ok = False
                                break
                        if not ok:
                            break
                    if ok:
                        iop, ia, ib = inv_sym(op, a, b, n)
                        syms.append((iop, ia, ib, tau, strand_map(iop, ia, ib, n)))
    vis = 1
    q = [0]
    while q:
        u = q.pop()
        for _, _, _, _, p in syms:
            v = p[u]
            if not ((vis >> v) & 1):
                vis |= 1 << v
                q.append(v)
    has_2gen = False
    for i in range(len(syms)):
        p1 = syms[i][4]
        for j in range(i + 1, len(syms)):
            p2 = syms[j][4]
            v2 = 1
            q2 = [0]
            while q2:
                u = q2.pop()
                for v in (p1[u], p2[u]):
                    if not ((v2 >> v) & 1):
                        v2 |= 1 << v
                        q2.append(v)
            if bit_count(v2) == 2 * n:
                has_2gen = True
                break
        if has_2gen:
            break
    return len(syms), bit_count(vis), has_2gen, syms


def enum_full_single_ww(n, kind):
    modp = 2 if kind == 1 else 4
    divs = proper_divisors(n)
    ww_red = [
        (op, a, b, tau)
        for op in ("M1", "M2", "Q90", "Q270")
        for a in range(modp)
        for b in range(n)
        for tau in (0, 1)
        if valid_gen(op, a, b, tau, n, kind)
    ]
    free_cells = [(r, c) for r in range(n) for c in range(n) if fval(r, c, kind) is None]
    free_idx = {rc: i for i, rc in enumerate(free_cells)}
    m = len(free_cells)
    base = [[0] * n for _ in range(n)]
    for r in range(n):
        for c in range(n):
            fv = fval(r, c, kind)
            if fv is not None:
                base[r][c] = fv

    mats = set()
    for g1 in ww_red:
        seq1 = [free_idx[apply_op(g1[0], g1[1], g1[2], r, c, n)] for r, c in free_cells]
        tau1 = g1[3]
        parent = list(range(m))
        par = [0] * m
        ok = True
        for i in range(m):
            j = seq1[i]
            u, pu = i, 0
            while parent[u] != u:
                pu ^= par[u]
                u = parent[u]
            v, pv = j, 0
            while parent[v] != v:
                pv ^= par[v]
                v = parent[v]
            if u == v:
                if (pu ^ pv) != tau1:
                    ok = False
                    break
            else:
                parent[v] = u
                par[v] = pu ^ pv ^ tau1
        if not ok:
            continue
        roots = []
        rmap = {}
        cell_rt = [None] * m
        for i in range(m):
            u, p = i, 0
            while parent[u] != u:
                p ^= par[u]
                u = parent[u]
            if u not in rmap:
                rmap[u] = len(roots)
                roots.append(u)
            cell_rt[i] = (rmap[u], p)
        k_free = len(roots)
        for mask in range(1 << k_free):
            M = [row[:] for row in base]
            for idx, (r, c) in enumerate(free_cells):
                ri, pv = cell_rt[idx]
                M[r][c] = ((mask >> ri) & 1) ^ pv
            if not has_minimal_period(M, n, divs):
                continue
            _, orb, _, _ = full_aut_info(M, n)
            if orb == 2 * n:
                mats.add(tuple(tuple(row) for row in M))
    canons = {}
    for M in mats:
        cn = fast_canon(M, n, divs)
        if cn not in canons:
            canons[cn] = M
    return canons


def enum_3gen_space(n, kind, max_k=12):
    modp = 2 if kind == 1 else 4
    divs = proper_divisors(n)
    ww_list = [
        (op, a, b, tau)
        for op in ("M1", "M2", "Q90", "Q270")
        for a in range(n)
        for b in range(n)
        for tau in (0, 1)
        if valid_gen(op, a, b, tau, n, kind)
    ]
    tr_list = [
        (op, a, b, tau)
        for op in ("T", "Hr", "Hc", "R180")
        for a in range(n)
        for b in range(n)
        for tau in (0, 1)
        if not (op == "T" and a == 0 and b == 0) and valid_gen(op, a, b, tau, n, kind)
    ]
    all_ops = ww_list + tr_list
    ww_red = [g for g in ww_list if g[1] < modp]
    free_cells = [(r, c) for r in range(n) for c in range(n) if fval(r, c, kind) is None]
    free_idx = {rc: i for i, rc in enumerate(free_cells)}
    m = len(free_cells)
    smap = {g: strand_map(g[0], g[1], g[2], n) for g in all_ops}
    fmap = {g: [free_idx[apply_op(g[0], g[1], g[2], r, c, n)] for r, c in free_cells] for g in all_ops}

    def get_uf(gens):
        parent = list(range(m))
        par = [0] * m
        for g in gens:
            seq = fmap[g]
            tau = g[3]
            for i in range(m):
                j = seq[i]
                u, pu = i, 0
                while parent[u] != u:
                    pu ^= par[u]
                    u = parent[u]
                v, pv = j, 0
                while parent[v] != v:
                    pv ^= par[v]
                    v = parent[v]
                if u == v:
                    if (pu ^ pv) != tau:
                        return None
                else:
                    parent[v] = u
                    par[v] = pu ^ pv ^ tau
        roots = []
        rmap = {}
        cell_rt = [None] * m
        for i in range(m):
            u, p = i, 0
            while parent[u] != u:
                p ^= par[u]
                u = parent[u]
            if u not in rmap:
                rmap[u] = len(roots)
                roots.append(u)
            cell_rt[i] = (rmap[u], p)
        return len(roots), cell_rt

    def orbit_size(gens):
        ps = [smap[g] for g in gens]
        vis = 1
        q = [0]
        while q:
            u = q.pop()
            for p in ps:
                v = p[u]
                if not ((vis >> v) & 1):
                    vis |= 1 << v
                    q.append(v)
        return bit_count(vis)

    base = [[0] * n for _ in range(n)]
    for r in range(n):
        for c in range(n):
            fv = fval(r, c, kind)
            if fv is not None:
                base[r][c] = fv
    mats = set()

    for g1 in ww_red:
        for g2 in all_ops:
            res2 = get_uf([g1, g2])
            if res2 is None:
                continue
            k2, rt2 = res2
            if orbit_size([g1, g2]) == 2 * n:
                if k2 <= max_k:
                    for mask in range(1 << k2):
                        M = [row[:] for row in base]
                        for idx, (r, c) in enumerate(free_cells):
                            ri, pv = rt2[idx]
                            M[r][c] = ((mask >> ri) & 1) ^ pv
                        if has_minimal_period(M, n, divs):
                            mats.add(tuple(tuple(row) for row in M))
            else:
                for g3 in all_ops:
                    if orbit_size([g1, g2, g3]) < 2 * n:
                        continue
                    res3 = get_uf([g1, g2, g3])
                    if res3 is None:
                        continue
                    k3, rt3 = res3
                    if k3 <= max_k:
                        for mask in range(1 << k3):
                            M = [row[:] for row in base]
                            for idx, (r, c) in enumerate(free_cells):
                                ri, pv = rt3[idx]
                                M[r][c] = ((mask >> ri) & 1) ^ pv
                            if has_minimal_period(M, n, divs):
                                mats.add(tuple(tuple(row) for row in M))

    canons = {}
    for M in mats:
        cn = fast_canon(M, n, divs)
        if cn not in canons:
            canons[cn] = M
    return canons


def check_family_type2_3gen(n):
    divs = proper_divisors(n)
    g1 = ("M1", 0, 4, 1)
    g2_list = []
    for b in range(0, n, 2):
        if valid_gen("M1", 2, b, 0, n, 2):
            g2_list.append(("M1", 2, b, 0))
    g3_list = []
    for b in range(1, n, 2):
        if valid_gen("M2", 1, b, 1, n, 2):
            g3_list.append(("M2", 1, b, 1))

    free_cells = [(r, c) for r in range(n) for c in range(n) if fval(r, c, 2) is None]
    free_idx = {rc: i for i, rc in enumerate(free_cells)}
    m = len(free_cells)
    base = [[0] * n for _ in range(n)]
    for r in range(n):
        for c in range(n):
            fv = fval(r, c, 2)
            if fv is not None:
                base[r][c] = fv

    mats = set()
    for g2 in g2_list:
        for g3 in g3_list:
            gens = [g1, g2, g3]
            ps = [strand_map(g[0], g[1], g[2], n) for g in gens]
            vis = 1
            q = [0]
            while q:
                u = q.pop()
                for p in ps:
                    v = p[u]
                    if not ((vis >> v) & 1):
                        vis |= 1 << v
                        q.append(v)
            if bit_count(vis) != 2 * n:
                continue
            parent = list(range(m))
            par = [0] * m
            ok = True
            for g in gens:
                seq = [free_idx[apply_op(g[0], g[1], g[2], r, c, n)] for r, c in free_cells]
                tau = g[3]
                for i in range(m):
                    j = seq[i]
                    u, pu = i, 0
                    while parent[u] != u:
                        pu ^= par[u]
                        u = parent[u]
                    v, pv = j, 0
                    while parent[v] != v:
                        pv ^= par[v]
                        v = parent[v]
                    if u == v:
                        if (pu ^ pv) != tau:
                            ok = False
                            break
                    else:
                        parent[v] = u
                        par[v] = pu ^ pv ^ tau
                if not ok:
                    break
            if not ok:
                continue
            roots = []
            rmap = {}
            cell_rt = [None] * m
            for i in range(m):
                u, p = i, 0
                while parent[u] != u:
                    p ^= par[u]
                    u = parent[u]
                if u not in rmap:
                    rmap[u] = len(roots)
                    roots.append(u)
                cell_rt[i] = (rmap[u], p)
            k_free = len(roots)
            if k_free <= 12:
                for mask in range(1 << k_free):
                    M = [row[:] for row in base]
                    for idx, (r, c) in enumerate(free_cells):
                        ri, pv = cell_rt[idx]
                        M[r][c] = ((mask >> ri) & 1) ^ pv
                    if has_minimal_period(M, n, divs):
                        mats.add(tuple(tuple(row) for row in M))

    canons = {}
    for M in mats:
        cn = fast_canon(M, n, divs)
        if cn not in canons:
            canons[cn] = M
    return canons


def run_all():
    checks = 0
    fails = 0

    def rec(ok, label):
        nonlocal checks, fails
        checks += 1
        if not ok:
            fails += 1
            print("FAIL:", label)

    # 1. Exhaustive full-stabilizer checks at n=4,6
    c4_1 = enum_full_single_ww(4, 1)
    c4_2 = enum_full_single_ww(4, 2)
    c6_1 = enum_full_single_ww(6, 1)
    rec(len(c4_1) == 1 and len(c4_2) == 2, "n4_full_1_2")
    rec(len(c6_1) == 0, "n6_type1_full_0")

    # 2. Complete 3-generator classification at n=8 (Type I & II), n=10 (Type I), n=12 (Type II)
    c8_1 = enum_3gen_space(8, 1)
    c8_2 = enum_3gen_space(8, 2)
    c10_1 = enum_3gen_space(10, 1)
    c12_2 = enum_3gen_space(12, 2)
    rec(len(c8_1) == 3, "n8_type1_3gen_3")
    rec(len(c8_2) == 2, "n8_type2_3gen_2")
    rec(len(c10_1) == 0, "n10_type1_3gen_0")
    rec(len(c12_2) == 0, "n12_type2_3gen_0")

    # Verify Z_2^3 character surjection & no 2-gen on both n=8 Type-II classes
    n8_no2gen = 0
    n8_scc_ok = 0
    for cn, M in sorted(c8_2.items()):
        aut_sz, orb, has_2, syms = full_aut_info(M, 8)
        sccs = tarjan_scc(M, 8)
        if aut_sz == 16 and orb == 16 and not has_2:
            n8_no2gen += 1
        if len(sccs) == 2 and sorted(len(s) for s in sccs) == [8, 8]:
            n8_scc_ok += 1
        imgs = set()
        for op, a, b, _, _ in syms:
            chi1 = 1 if op in ("M1", "M2") else 0
            chi2 = 1 if op in ("R180", "M2") else 0
            chi3 = 0 if rem(b, 4) < 2 else 1
            imgs.add((chi1, chi2, chi3))
        ab_ok = all((rem(a, 4) < 2) == (rem(b, 4) < 2) for _, a, b, _, _ in syms)
        rec(len(imgs) == 8 and ab_ok and all(op in ("T", "R180", "M1", "M2") for op, _, _, _, _ in syms), "n8_z2_3_char_surjection")
    rec(n8_no2gen == 2 and n8_scc_ok == 2, "n8_type2_both_no2gen_scc8")

    # 3. Order 16 and Order 24 Type-II 3-generator families (missed by 2-generator enum)
    c16_2 = check_family_type2_3gen(16)
    rec(len(c16_2) == 16, "n16_type2_3gen_16")
    n16_no2 = 0
    n16_scc = 0
    for cn, M in c16_2.items():
        aut_sz, orb, has_2, _ = full_aut_info(M, 16)
        sccs = tarjan_scc(M, 16)
        if aut_sz == 32 and orb == 32 and not has_2:
            n16_no2 += 1
        if len(sccs) == 2 and sorted(len(s) for s in sccs) == [16, 16]:
            n16_scc += 1
    rec(n16_no2 == 16 and n16_scc == 16, "n16_all_16_no2gen_scc16")

    c24_2 = check_family_type2_3gen(24)
    rec(len(c24_2) == 60, "n24_type2_3gen_60")
    n24_no2 = 0
    n24_scc = 0
    for cn, M in c24_2.items():
        aut_sz, orb, has_2, _ = full_aut_info(M, 24)
        sccs = tarjan_scc(M, 24)
        if aut_sz == 48 and orb == 48 and not has_2:
            n24_no2 += 1
        if len(sccs) == 2 and sorted(len(s) for s in sccs) == [24, 24]:
            n24_scc += 1
    rec(n24_no2 == 60 and n24_scc == 60, "n24_all_60_no2gen_scc24")

    # 4. Negative control: breaking forced cell (0, 2) -> 1 in first n=8 Type-II class collapses 2 SCCs to 1 SCC
    M_bad = [list(row) for row in next(iter(sorted(c8_2.items())))[1]]
    M_bad[0][2] = 1
    sccs_bad = tarjan_scc(M_bad, 8)
    rec(len(sccs_bad) == 1 and len(sccs_bad[0]) == 16, "negative_control_forced_cell_collapse")

    total_no2 = n8_no2gen + n16_no2 + n24_no2
    total_cls = len(c8_2) + len(c16_2) + len(c24_2)
    neg_ctrl = 1 if (len(sccs_bad) == 1 and len(sccs_bad[0]) == 16) else 0
    status = "TYPE2_3GEN_PASS" if fails == 0 else "TYPE2_3GEN_FAIL"
    print(
        f"{status} checks={checks} fails={fails} "
        f"n8_t2={len(c8_2)} n10_t1={len(c10_1)} n12_t2={len(c12_2)} "
        f"n16_t2={len(c16_2)} n24_t2={len(c24_2)} "
        f"no2gen={total_no2}/{total_cls} negative_control={neg_ctrl}"
    )
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    sys.exit(run_all())
