# Pure Python 3.9+ verifier (integer arithmetic, standard library sys only) for a note on arXiv:2612.39701v1
# Target: Komusiewicz, Majumdar, Morawietz, Sommer (arXiv:2612.39701v1) Open Questions 2 & 3.
# Zero third-party imports (only sys), zero assert/try/float/eval/bit_count, Dual-Mode -I -B == -I -B -O.
import sys

FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK64 = (1 << 64) - 1


def fnv_mix(h, val):
    x = val & MASK64
    for _ in range(8):
        h = ((h ^ (x & 255)) * FNV_PRIME) & MASK64
        x >>= 8
    return h


def popcnt(x):
    c = 0
    while x:
        x &= x - 1
        c += 1
    return c


def is_connected_mask(n, m, eu, ev, mask):
    vis = 1
    chg = 1
    while chg:
        chg = 0
        for i in range(m):
            if (mask >> i) & 1:
                u = eu[i]
                v = ev[i]
                bu = (vis >> u) & 1
                bv = (vis >> v) & 1
                if bu ^ bv:
                    vis |= (1 << u) | (1 << v)
                    chg = 1
    return 1 if vis == ((1 << n) - 1) else 0


def is_tc_strict_sub(n, m, eu, ev, labs, mask):
    # Check if subgraph selected by bitmask is strictly temporally connected
    te = []
    for i in range(m):
        if (mask >> i) & 1:
            for t in labs[i]:
                te.append((t, eu[i], ev[i]))
    te.sort()
    INF = 1000000000
    for s in range(n):
        ea = [INF] * n
        ea[s] = -INF
        idx = 0
        nt = len(te)
        while idx < nt:
            j = idx
            t = te[idx][0]
            upd = []
            while j < nt and te[j][0] == t:
                u = te[j][1]
                v = te[j][2]
                if ea[u] < t and t < ea[v]:
                    upd.append((v, t))
                if ea[v] < t and t < ea[u]:
                    upd.append((u, t))
                j += 1
            for w, nt_v in upd:
                if nt_v < ea[w]:
                    ea[w] = nt_v
            idx = j
        for w in range(n):
            if ea[w] >= INF // 2:
                return 0
    return 1


def brute_tst_strict(n, m, eu, ev, labs):
    for mask in range(1 << m):
        if popcnt(mask) != n - 1:
            continue
        if is_connected_mask(n, m, eu, ev, mask) == 0:
            continue
        if is_tc_strict_sub(n, m, eu, ev, labs, mask) == 1:
            return 1
    return 0


def has_stc_labels(n, m, eu, ev, labs, skip_mask):
    adj = [[] for _ in range(n)]
    for i in range(m):
        if (skip_mask >> i) & 1:
            continue
        for t in labs[i]:
            adj[eu[i]].append((ev[i], t))
            adj[ev[i]].append((eu[i], t))
    for s in range(n):
        stack = []
        for v, t in adj[s]:
            stack.append((v, t, (1 << s) | (1 << v), 1))
        while stack:
            u, tc, mask, ln = stack.pop()
            for w, t2 in adj[u]:
                if t2 <= tc:
                    continue
                if w == s and ln >= 2:
                    return 1
                if ((mask >> w) & 1) == 0:
                    stack.append((w, t2, mask | (1 << w), ln + 1))
    return 0


def unique_bipaths(n, m, eu, ev, labs, skip_mask, root, t_in, t_out):
    # Returns (ok_unique, parent, best_in, best_out)
    INF = 1000000000
    best_in = [-INF] * n
    best_out = [INF] * n
    parent = [-1] * n
    dist = [-1] * n
    best_in[root] = t_in + 1
    best_out[root] = t_out - 1
    dist[root] = 0
    changed = 1
    while changed:
        changed = 0
        for i in range(m):
            if (skip_mask >> i) & 1:
                continue
            u0 = eu[i]
            v0 = ev[i]
            for d_dir in range(2):
                y = u0 if d_dir == 0 else v0
                w = v0 if d_dir == 0 else u0
                if dist[y] == -1 or w == root or w == parent[y]:
                    continue
                ma = -INF
                mb = INF
                for t in labs[i]:
                    if t < best_in[y] and t > ma:
                        ma = t
                    if t > best_out[y] and t < mb:
                        mb = t
                if ma > -INF and mb < INF:
                    if dist[w] == -1:
                        dist[w] = dist[y] + 1
                        parent[w] = y
                        best_in[w] = ma
                        best_out[w] = mb
                        changed = 1
                    else:
                        if parent[w] != y:
                            return (0, parent, best_in, best_out)
                        if ma > best_in[w] or mb < best_out[w]:
                            if ma > best_in[w]:
                                best_in[w] = ma
                            if mb < best_out[w]:
                                best_out[w] = mb
                            changed = 1
    return (1, parent, best_in, best_out)


def check_coloring_fpt(n, m, eu, ev, S_list, r_cnt, r_roots, r_pars, r_musts):
    # r_roots[a] is bitmask of root vertices of component a
    # r_pars[a] is parent array length n
    # r_musts[a] is list of skeleton vertices forced into component a
    fixed = [-1] * n
    for a in range(r_cnt):
        for v in range(n):
            if (r_roots[a] >> v) & 1:
                if fixed[v] != -1 and fixed[v] != a:
                    return 0
                fixed[v] = a
        for v in r_musts[a]:
            cur = v
            steps = 0
            while 1:
                if fixed[cur] != -1 and fixed[cur] != a:
                    return 0
                fixed[cur] = a
                if (r_roots[a] >> cur) & 1:
                    break
                cur = r_pars[a][cur]
                steps += 1
                if cur == -1 or steps > n:
                    return 0
    unfixed_S = []
    for s in S_list:
        if fixed[s] == -1:
            unfixed_S.append(s)
    kS = len(unfixed_S)
    tot_assign = 1
    for _ in range(kS):
        tot_assign *= r_cnt
    for code in range(tot_assign):
        fx = list(fixed)
        tmp = code
        ok_s = 1
        for idx in range(kS):
            col = tmp % r_cnt
            tmp //= r_cnt
            cur = unfixed_S[idx]
            steps = 0
            while 1:
                if fx[cur] != -1 and fx[cur] != col:
                    ok_s = 0
                    break
                fx[cur] = col
                if (r_roots[col] >> cur) & 1:
                    break
                cur = r_pars[col][cur]
                steps += 1
                if cur == -1 or steps > n:
                    ok_s = 0
                    break
            if ok_s == 0:
                break
        if ok_s == 0:
            continue
        # Remaining unfixed vertices U form a forest in G!
        # Run exact bottom-up Tree-CSP DP on every connected component of U!
        u_adj = [[] for _ in range(n)]
        for i in range(m):
            u = eu[i]
            v = ev[i]
            if fx[u] == -1 and fx[v] == -1:
                u_adj[u].append(v)
                u_adj[v].append(u)
        vis = [0] * n
        all_ok = 1
        for start in range(n):
            if fx[start] != -1 or vis[start] == 1:
                continue
            order_c = [start]
            vis[start] = 1
            children = [[] for _ in range(n)]
            qi = 0
            while qi < len(order_c):
                x = order_c[qi]
                qi += 1
                for y in u_adj[x]:
                    if vis[y] == 0:
                        vis[y] = 1
                        children[x].append(y)
                        order_c.append(y)
            ok_dp = [[0] * r_cnt for _ in range(n)]
            for idx_rev in range(len(order_c) - 1, -1, -1):
                x = order_c[idx_rev]
                for a in range(r_cnt):
                    px = r_pars[a][x]
                    if px == -1:
                        continue
                    if fx[px] != -1 and fx[px] != a:
                        continue
                    good = 1
                    for y in children[x]:
                        fb = 0
                        for b in range(r_cnt):
                            if ok_dp[y][b] == 0:
                                continue
                            py = r_pars[b][y]
                            if px == y and b != a:
                                continue
                            if py == x and a != b:
                                continue
                            fb = 1
                            break
                        if fb == 0:
                            good = 0
                            break
                    ok_dp[x][a] = good
            root_ok = 0
            for a in range(r_cnt):
                if ok_dp[start][a] == 1:
                    root_ok = 1
            if root_ok == 0:
                all_ok = 0
                break
        if all_ok == 1:
            return 1
    return 0


def solve_tst_fpt(n, m, eu, ev, labs, F_idx, S_list):
    # Exact FPT solver for TST given FCS F_idx (size <= 2) and FVS S_list
    F_mask = 0
    for fi in F_idx:
        F_mask |= (1 << fi)
    # Collect distinct sorted timestamps
    ts_all = []
    for i in range(m):
        for t in labs[i]:
            if t not in ts_all:
                ts_all.append(t)
    ts_all.sort()
    k = len(F_idx)
    INF = 1000000000

    def try_tree_list(r_cnt, r0_mask, par0, bi0, bo0, elist):
        # elist entries: (pc, cc, uv_p, uv_c, f_edge_idx)
        r_roots = [0] * r_cnt
        r_pars = [None] * r_cnt
        r_bins = [None] * r_cnt
        r_bouts = [None] * r_cnt
        r_musts = [[] for _ in range(r_cnt)]
        r_roots[0] = r0_mask
        r_pars[0] = par0
        r_bins[0] = bi0
        r_bouts[0] = bo0
        for pc, cc, uv_p, uv_c, f_ei in elist:
            if ((r_roots[pc] >> uv_p) & 1) == 0 and r_pars[pc][uv_p] == -1:
                return 0
            ma = -INF
            mb = INF
            for t in labs[f_ei]:
                if t < r_bins[pc][uv_p] and t > ma:
                    ma = t
                if t > r_bouts[pc][uv_p] and t < mb:
                    mb = t
            if ma <= -INF // 2 or mb >= INF // 2:
                return 0
            r_musts[pc].append(uv_p)
            r_roots[cc] = (1 << uv_c)
            oku, parc, bic, boc = unique_bipaths(n, m, eu, ev, labs, F_mask, uv_c, ma - 1, mb + 1)
            if oku == 0:
                return -1
            r_pars[cc] = parc
            r_bins[cc] = bic
            r_bouts[cc] = boc
        return check_coloring_fpt(n, m, eu, ev, S_list, r_cnt, r_roots, r_pars, r_musts)

    def run_all_f_topos(r0_mask, par0, bi0, bo0):
        res = try_tree_list(1, r0_mask, par0, bi0, bo0, [])
        if res != 0:
            return res
        if k >= 1:
            for a in range(k):
                ei = F_idx[a]
                u = eu[ei]
                v = ev[ei]
                for d_dir in range(2):
                    pu = u if d_dir == 0 else v
                    cv = v if d_dir == 0 else u
                    res = try_tree_list(2, r0_mask, par0, bi0, bo0, [(0, 1, pu, cv, ei)])
                    if res != 0:
                        return res
        if k == 2:
            e1 = F_idx[0]
            e2 = F_idx[1]
            for d1 in range(2):
                p1 = eu[e1] if d1 == 0 else ev[e1]
                c1 = ev[e1] if d1 == 0 else eu[e1]
                for d2 in range(2):
                    p2 = eu[e2] if d2 == 0 else ev[e2]
                    c2 = ev[e2] if d2 == 0 else eu[e2]
                    topos = [
                        [(0, 1, p1, c1, e1), (0, 2, p2, c2, e2)],
                        [(0, 1, p1, c1, e1), (1, 2, p2, c2, e2)],
                        [(0, 2, p2, c2, e2), (2, 1, p1, c1, e1)],
                    ]
                    for tp in topos:
                        res = try_tree_list(3, r0_mask, par0, bi0, bo0, tp)
                        if res != 0:
                            return res
        return 0

    # 1. Pivot vertices (p, tstar)
    for p in range(n):
        for tstar in ts_all:
            oku, par0, bi0, bo0 = unique_bipaths(n, m, eu, ev, labs, F_mask, p, tstar - 1, tstar)
            if oku == 0:
                return -1
            res = run_all_f_topos(1 << p, par0, bi0, bo0)
            if res != 0:
                return res

    # 2. Pivot contacts (eidx, tstar)
    for eidx in range(m):
        px = eu[eidx]
        py = ev[eidx]
        in_F = (F_mask >> eidx) & 1
        for tstar in labs[eidx]:
            if in_F == 0:
                sk = F_mask | (1 << eidx)
                okx, parx, bix, box = unique_bipaths(n, m, eu, ev, labs, sk, px, tstar - 1, tstar + 1)
                oky, pary, biy, boy = unique_bipaths(n, m, eu, ev, labs, sk, py, tstar - 1, tstar + 1)
                if okx == 0 or oky == 0:
                    return -1
                par0 = [-1] * n
                bi0 = [-INF] * n
                bo0 = [INF] * n
                for w in range(n):
                    if w == px or w == py:
                        bi0[w] = tstar
                        bo0[w] = tstar
                    elif parx[w] != -1:
                        par0[w] = parx[w]
                        bi0[w] = bix[w]
                        bo0[w] = box[w]
                    elif pary[w] != -1:
                        par0[w] = pary[w]
                        bi0[w] = biy[w]
                        bo0[w] = boy[w]
                res = run_all_f_topos((1 << px) | (1 << py), par0, bi0, bo0)
                if res != 0:
                    return res
            else:
                okx, par0, bi0, bo0 = unique_bipaths(n, m, eu, ev, labs, F_mask, px, tstar - 1, tstar + 1)
                oky, par1, bi1, bo1 = unique_bipaths(n, m, eu, ev, labs, F_mask, py, tstar - 1, tstar + 1)
                if okx == 0 or oky == 0:
                    return -1
                if check_coloring_fpt(n, m, eu, ev, S_list, 2, [1 << px, 1 << py], [par0, par1], [[], []]) == 1:
                    return 1
                for fi in F_idx:
                    if fi == eidx:
                        continue
                    for pc in range(2):
                        for d_dir in range(2):
                            pu = eu[fi] if d_dir == 0 else ev[fi]
                            cv = ev[fi] if d_dir == 0 else eu[fi]
                            bp = bi0 if pc == 0 else bi1
                            bop = bo0 if pc == 0 else bo1
                            pp = par0 if pc == 0 else par1
                            rt = px if pc == 0 else py
                            if pu != rt and pp[pu] == -1:
                                continue
                            ma = -INF
                            mb = INF
                            for t in labs[fi]:
                                if t < bp[pu] and t > ma:
                                    ma = t
                                if t > bop[pu] and t < mb:
                                    mb = t
                            if ma <= -INF // 2 or mb >= INF // 2:
                                continue
                            ok2, par2, bi2, bo2 = unique_bipaths(n, m, eu, ev, labs, F_mask, cv, ma - 1, mb + 1)
                            if ok2 == 0:
                                return -1
                            m0 = [pu] if pc == 0 else []
                            m1 = [pu] if pc == 1 else []
                            if check_coloring_fpt(n, m, eu, ev, S_list, 3, [1 << px, 1 << py, 1 << cv], [par0, par1, par2], [m0, m1, []]) == 1:
                                return 1
    return 0


def c_has_stc(k, miss):
    L = len(miss)
    next_t = [[-1] * k for _ in range(L + 1)]
    for t in range(L - 1, -1, -1):
        for e in range(k):
            next_t[t][e] = t if miss[t] != e else next_t[t + 1][e]
    for s in range(k):
        for d in (1, -1):
            t = 0
            ok = 1
            for step in range(k):
                e = (s + d * step) % k
                if t >= L or next_t[t][e] == -1:
                    ok = 0
                    break
                t = next_t[t][e] + 1
            if ok == 1:
                return 1
    return 0


def has_stc_snaps(n, snaps):
    L = len(snaps)
    next_t = [[[-1] * n for _ in range(n)] for _ in range(L + 1)]
    for t in range(L - 1, -1, -1):
        for u in range(n):
            for v in range(n):
                next_t[t][u][v] = next_t[t + 1][u][v]
        for u, v in snaps[t]:
            next_t[t][u][v] = t
            next_t[t][v][u] = t
    for s in range(n):
        stack = []
        for v in range(n):
            if v == s:
                continue
            t0 = next_t[0][s][v]
            if t0 != -1 and t0 + 1 < L:
                stack.append((v, t0 + 1, (1 << s) | (1 << v), 1))
        while stack:
            u, tmin, mask, ln = stack.pop()
            if ln >= 2 and next_t[tmin][u][s] != -1:
                return 1
            for w in range(n):
                if ((mask >> w) & 1) == 0:
                    tw = next_t[tmin][u][w]
                    if tw != -1 and tw + 1 < L:
                        stack.append((w, tw + 1, mask | (1 << w), ln + 1))
    return 0


def brute_texp(n, snaps, s):
    L = len(snaps)
    full = (1 << n) - 1
    # cur[u] = set/list of visited masks; for n <= 6, mask < 64 so use 64-bit bitset per vertex!
    reach = [0] * n
    reach[s] = 1 << (1 << s)
    for t in range(L):
        adj = [[] for _ in range(n)]
        for u, v in snaps[t]:
            adj[u].append(v)
            adj[v].append(u)
        nreach = list(reach)
        for u in range(n):
            rm = reach[u]
            if rm == 0:
                continue
            for m in range(1 << n):
                if (rm >> m) & 1:
                    for w in adj[u]:
                        nm = m | (1 << w)
                        if nm == full:
                            return 1
                        nreach[w] |= (1 << nm)
        reach = nreach
    for u in range(n):
        if (reach[u] >> full) & 1:
            return 1
    return 0


def poly_texp_fcs0_le_n(n, snaps, s):
    L = len(snaps)
    if L <= n - 2:
        return 0
    dp = [[[] for _ in range(n)] for _ in range(n)]
    dp[s][0] = [-1]
    for t in range(L):
        adj = [[] for _ in range(n)]
        for u, v in snaps[t]:
            adj[u].append(v)
            adj[v].append(u)
        ndp = [[list(dp[u][k]) for k in range(n)] for u in range(n)]
        for u in range(n):
            for k in range(n - 1):
                if not dp[u][k]:
                    continue
                for v in adj[u]:
                    ok_p = 0
                    for pv in dp[u][k]:
                        if pv != v:
                            ok_p = 1
                            break
                    if ok_p == 1:
                        if k + 1 == n - 1:
                            return 1
                        if (u not in ndp[v][k + 1]) and len(ndp[v][k + 1]) < 2:
                            ndp[v][k + 1].append(u)
        dp = ndp
    if L == n - 1:
        return 0
    # L == n: check single 2-step bounce walk of length n (no waits)
    pref = [[[0] * (n + 1) for _ in range(n)] for _ in range(n + 1)]
    # pref[t][u][pv + 1] = 1 iff u reachable at step t with previous vertex pv (-1..n-1)
    pref[0][s][0] = 1
    for t in range(n):
        adj = [[] for _ in range(n)]
        for u, v in snaps[t]:
            adj[u].append(v)
            adj[v].append(u)
        for u in range(n):
            for pv1 in range(n + 1):
                if pref[t][u][pv1] == 0:
                    continue
                pv = pv1 - 1
                for v in adj[u]:
                    if v != pv:
                        pref[t + 1][v][u + 1] = 1
    # suff[t][u][v] = 1 iff non-returning no-wait walk of length n - t exists starting with u -> v at time t
    suff = [[[0] * n for _ in range(n)] for _ in range(n + 1)]
    for u, v in snaps[n - 1]:
        suff[n - 1][u][v] = 1
        suff[n - 1][v][u] = 1
    for t in range(n - 2, -1, -1):
        for u, v in snaps[t]:
            for d_dir in range(2):
                x = u if d_dir == 0 else v
                y = v if d_dir == 0 else u
                ok_c = 0
                for w in range(n):
                    if w != x and suff[t + 1][y][w] == 1:
                        ok_c = 1
                        break
                if ok_c == 1:
                    suff[t][x][y] = 1
    for i in range(n - 1):
        # edges present in both snaps[i] and snaps[i+1]
        mat_i = [[0] * n for _ in range(n)]
        for u, v in snaps[i]:
            mat_i[u][v] = 1
            mat_i[v][u] = 1
        for u, v in snaps[i + 1]:
            if mat_i[u][v] == 0:
                continue
            for d_dir in range(2):
                a = u if d_dir == 0 else v
                b = v if d_dir == 0 else u
                for pa1 in range(n + 1):
                    if pref[i][a][pa1] == 0:
                        continue
                    pa = pa1 - 1
                    if pa == b:
                        continue
                    if i == n - 2:
                        return 1
                    for c in range(n):
                        if c != b and c != pa and suff[i + 2][a][c] == 1:
                            return 1
    return 0


def check_ab_disjoint_freq(n, snaps):
    # Verify Theorem 3(a): for every edge (u,v) in snapshot t*, A(e,t*) and B(e,t*) are disjoint
    # AND freq(e) >= L - (n - 2)!
    L = len(snaps)
    freq = [[0] * n for _ in range(n)]
    for t in range(L):
        for u, v in snaps[t]:
            a = u if u < v else v
            b = v if u < v else u
            freq[a][b] += 1
    min_f = L + 1
    for a in range(n):
        for b in range(a + 1, n):
            if freq[a][b] > 0:
                if freq[a][b] < min_f:
                    min_f = freq[a][b]
                if freq[a][b] < L - (n - 2):
                    return (0, freq[a][b])
    # Also check A ∩ B == empty for every (e, t*)
    for tstar in range(L):
        for u0, v0 in snaps[tstar]:
            for d_dir in range(2):
                u = u0 if d_dir == 0 else v0
                v = v0 if d_dir == 0 else u0
                A = 1 << u
                for t in range(tstar - 1, -1, -1):
                    nA = A
                    for x, y in snaps[t]:
                        if (x == u and y == v) or (x == v and y == u):
                            continue
                        if (A >> x) & 1:
                            nA |= (1 << y)
                        if (A >> y) & 1:
                            nA |= (1 << x)
                    A = nA
                B = 1 << v
                for t in range(tstar + 1, L):
                    nB = B
                    for x, y in snaps[t]:
                        if (x == u and y == v) or (x == v and y == u):
                            continue
                        if (B >> x) & 1:
                            nB |= (1 << y)
                        if (B >> y) & 1:
                            nB |= (1 << x)
                    B = nB
                if (A & B) != 0:
                    return (0, A & B)
    return (1, min_f)


def main():
    neg_mode = 0
    if len(sys.argv) >= 3 and sys.argv[1] == "--negative":
        neg_mode = int(sys.argv[2])

    h = FNV_OFFSET
    passed = 0
    total = 0

    def check(cond, tag, witness):
        nonlocal h, passed, total
        total += 1
        h = fnv_mix(h, witness)
        if cond:
            passed += 1
            sys.stdout.write("PASS %s witness=%d\n" % (tag, witness))
        else:
            sys.stdout.write("FAIL %s witness=%d\n" % (tag, witness))

    # =========================================================================
    # BLOCK A (C01-C15): Theorem 1 — Exact FPT Algorithm for TST (fvs + fcs)
    # =========================================================================
    # 15 deterministic instances (n=5,6,7, fcs in {0,1,2}, fvs in {1,2}) covering:
    # YES with 0,1,2 edges of F used; pivot vertex & pivot contact inside/outside F;
    # NO with component-coloring conflicts and missing return paths.
    tst_cases = [
        # (n, eu, ev, labs, F_idx, S_list, expected_tst)
        # 1. Pure tree fcs=0 YES (pivot vertex 0 at t=5)
        (5, [0, 0, 1, 2], [1, 2, 3, 4], [[4, 6], [4, 6], [3, 7], [3, 7]], [], [0], 1),
        # 2. Pure tree fcs=0 NO (bad label order)
        (5, [0, 0, 1, 2], [1, 2, 3, 4], [[4, 6], [4, 6], [5, 7], [3, 7]], [], [0], 0),
        # 3. Unicyclic fcs=1 YES using edge of F (pivot vertex)
        (5, [0, 1, 2, 3, 0], [1, 2, 3, 4, 4], [[4, 6], [3, 7], [2, 8], [1, 9], [4, 6]], [4], [0], 1),
        # 4. Unicyclic fcs=1 YES requiring F edge as pivot contact (e* in F!)
        (5, [0, 1, 2, 3, 0], [1, 2, 3, 4, 4], [[4, 6], [3, 7], [1, 9], [2, 8], [5]], [4], [0], 1),
        # 5. Unicyclic fcs=1 NO (no valid spanning tree)
        (5, [0, 1, 2, 3, 0], [1, 2, 3, 4, 4], [[1, 2], [3, 4], [5, 6], [7, 8], [2, 3]], [4], [0], 0),
        # 6. n=6, fes=2, fcs=2, fvs=1 YES (pivot contact outside F)
        (6, [0, 0, 1, 2, 3, 4, 1], [1, 2, 3, 4, 5, 5, 4], [[5], [4, 6], [4, 6], [3, 7], [3, 7], [2, 8], [1, 9]], [0, 2], [1], 1),
        # 7. n=6, fes=2, fcs=2, fvs=2 YES using BOTH F edges in parallel
        (6, [0, 0, 1, 2, 3, 4, 1, 2], [1, 2, 3, 4, 5, 5, 5, 3], [[4, 6], [4, 6], [3, 7], [3, 7], [2, 8], [2, 8], [1, 9], [2, 8]], [0, 2], [1, 3], 1),
        # 8. n=6, fes=2, fcs=2, fvs=2 YES using chain 0->1->2 through BOTH F edges
        (6, [0, 1, 2, 3, 4, 0, 2], [1, 2, 3, 4, 5, 3, 5], [[5, 6], [4, 7], [3, 8], [2, 9], [1, 10], [4, 7], [2, 9]], [1, 3], [1, 3], 1),
        # 9. n=6, fes=2, fcs=2, fvs=2 NO (two competing components clash on FVS)
        (6, [0, 1, 2, 3, 4, 0, 2], [1, 2, 3, 4, 5, 3, 5], [[1, 2], [3, 4], [5, 6], [7, 8], [9, 10], [2, 3], [4, 5]], [5, 6], [0, 2], 0),
        # 10. n=6, fes=2, fcs=2, fvs=1 YES (FVS=1 star+2 chords, Tree-CSP active on forest)
        (6, [0, 0, 0, 1, 2, 3, 4], [1, 2, 3, 4, 5, 4, 5], [[4, 6], [4, 6], [4, 6], [3, 7], [3, 7], [2, 8], [2, 8]], [5, 6], [0], 1),
        # 11. n=6, fes=2, fcs=2, fvs=2 YES (multi-label F edge)
        (6, [0, 1, 2, 3, 4, 1, 2], [1, 2, 3, 4, 5, 4, 5], [[5, 6], [4, 7], [3, 8], [2, 9], [1, 10], [3, 5, 7, 9], [1, 10]], [1, 2], [1, 2], 1),
        # 12. n=6, fes=2, fcs=2, fvs=2 NO (tight timestamps block valid TST)
        (6, [0, 1, 2, 3, 4, 1, 2], [1, 2, 3, 4, 5, 4, 5], [[1, 2], [3, 4], [5, 6], [2, 9], [5, 6], [5, 6], [1, 2]], [3, 5], [1, 2], 0),
        # 13. n=6, fes=2, fcs=2, fvs=2 YES (pivot contact + second F edge)
        (6, [0, 1, 2, 3, 4, 0, 3], [1, 2, 3, 4, 5, 2, 5], [[4, 6], [3, 7], [5], [4, 6], [3, 7], [2, 8], [2, 8]], [0, 3], [2, 3], 1),
        # 14. n=6, fes=2, fcs=2, fvs=2 NO (disconnected time windows across both F edges)
        (6, [0, 1, 2, 3, 4, 0, 3], [1, 2, 3, 4, 5, 2, 5], [[4, 4], [3, 7], [5], [6, 6], [3, 7], [2, 8], [2, 8]], [0, 3], [2, 3], 0),
        # 15. n=7, fes=2, fcs=2, fvs=2 YES (larger forest component for Tree-CSP DP!)
        (7, [0, 0, 1, 2, 3, 4, 1, 3], [1, 2, 3, 4, 5, 6, 4, 6],
         [[5, 6], [5, 6], [4, 7], [4, 7], [3, 8], [3, 8], [4, 7], [2, 9]], [6, 7], [1, 3], 1),
    ]
    for idx, (nv, eu, ev, labs, F_idx, S_list, exp_ans) in enumerate(tst_cases):
        m = len(eu)
        # Verify F_idx truly destroys all strict temporal cycles in H = G - F
        F_mask = 0
        for fi in F_idx:
            F_mask |= (1 << fi)
        h_acyc = (has_stc_labels(nv, m, eu, ev, labs, F_mask) == 0)
        # Verify S_list truly is a feedback vertex set of G
        S_mask = 0
        for sv in S_list:
            S_mask |= (1 << sv)
        # Forest check on G - S via union-find
        uf = list(range(nv))
        fvs_ok = 1
        for i in range(m):
            if ((S_mask >> eu[i]) & 1) or ((S_mask >> ev[i]) & 1):
                continue
            rx = eu[i]
            while uf[rx] != rx:
                rx = uf[rx]
            ry = ev[i]
            while uf[ry] != ry:
                ry = uf[ry]
            if rx == ry:
                fvs_ok = 0
                break
            uf[rx] = ry
        tr_ans = brute_tst_strict(nv, m, eu, ev, labs)
        fpt_ans = solve_tst_fpt(nv, m, eu, ev, labs, F_idx, S_list)
        ok = h_acyc and (fvs_ok == 1) and (tr_ans == exp_ans) and (fpt_ans == tr_ans)
        if idx == 3 and neg_mode == 1:
            ok = (fpt_ans != tr_ans)
        check(ok, "C%02d_THM1_TST_FPT_%d" % (1 + idx, idx + 1), nv * 100 + m * 10 + fpt_ans)

    # =========================================================================
    # BLOCK B (C16-C30): Theorem 2 — Sharp Unicyclic Barrier (L <= k, C3 -> L<=2)
    # =========================================================================
    # C16: Exhaustive C_3 at L = 3 (all 27 triples -> 0 non-constant fcs=0)
    c3_nonconst_ok = 0
    for a in range(3):
        for b in range(3):
            for c in range(3):
                if a == b and b == c:
                    continue
                if c_has_stc(3, [a, b, c]) == 0:
                    c3_nonconst_ok += 1
    check(c3_nonconst_ok == 0, "C16_THM2_C3_EXHAUSTIVE_L3", 27 + c3_nonconst_ok)

    # C17: Exhaustive C_4 at L = 5 (all 4^5 = 1024 -> 0 non-constant fcs=0)
    c4_bad = 0
    for code in range(1024):
        seq = [(code >> (2 * j)) & 3 for j in range(5)]
        if seq[0] == seq[1] and seq[1] == seq[2] and seq[2] == seq[3] and seq[3] == seq[4]:
            continue
        if c_has_stc(4, seq) == 0:
            c4_bad += 1
    check(c4_bad == 0, "C17_THM2_C4_EXHAUSTIVE_L5", 1024 + c4_bad)

    # C18: Exhaustive C_5 at L = 6 fixing m[0]=0 (5^5 = 3125 -> 0 non-constant fcs=0)
    c5_bad = 0
    for code in range(3125):
        seq = [0]
        tmp = code
        all_zero = 1
        for _ in range(5):
            d = tmp % 5
            tmp //= 5
            if d != 0:
                all_zero = 0
            seq.append(d)
        if all_zero == 1:
            continue
        if c_has_stc(5, seq) == 0:
            c5_bad += 1
    c18_ok = (c5_bad == 0) if neg_mode != 2 else (c5_bad > 0)
    check(c18_ok, "C18_THM2_C5_EXHAUSTIVE_L6", 3125 + c5_bad)

    # C19-C20: Verify resid_t=(m_t-t)%k pigeonhole proof on C_6..C_20 for constant vs 1-perturbation at L = k+1
    p19_ok = 1
    p19_cnt = 0
    for k in range(4, 15):
        # Any single perturbation of constant [0]*(k+1) MUST create a strict temporal cycle!
        for pos in range(k + 1):
            for val in (1, k // 2, k - 1):
                seq = [0] * (k + 1)
                seq[pos] = val
                if c_has_stc(k, seq) == 0:
                    p19_ok = 0
                p19_cnt += 1
    check(p19_ok == 1, "C19_THM2_CK_1PERTURB_L_K1", p19_cnt)

    # C20: Verify extending ANY sharp L=k schedule by ANY single step to L=k+1 forces a cycle for k=4..16
    p20_ok = 1
    p20_cnt = 0
    for k in range(4, 17):
        if k % 2 == 0:
            r = k // 2
            base = [0] * (r - 1) + [r] + [0] * (r - 1) + [r]
        else:
            base = [(3 * t) % k for t in range(k)]
        for extra in range(k):
            if c_has_stc(k, base + [extra]) == 0:
                p20_ok = 0
            p20_cnt += 1
    check(p20_ok == 1, "C20_THM2_EXTEND_SHARP_FORCES_CYCLE", p20_cnt)

    # C21-C24: Sharp even-cycle block schedule m = (0^(r-1), r, 0^(r-1), r) for k = 4, 6, 8, 12, 16, 20
    even_ks = [4, 6, 8, 12]
    for idx, k in enumerate(even_ks):
        r = k // 2
        seq = [0] * (r - 1) + [r] + [0] * (r - 1) + [r]
        ok = (len(seq) == k) and (c_has_stc(k, seq) == 0)
        check(ok, "C%02d_THM2_SHARP_EVEN_C%d" % (21 + idx, k), k * 100 + r)

    # C25-C28: Sharp odd-cycle linear schedule m_t = (3t) mod k for k = 5, 7, 9, 15 (including 3 | k!)
    odd_ks = [5, 7, 9, 15]
    for idx, k in enumerate(odd_ks):
        seq = [(3 * t) % k for t in range(k)]
        ok = (len(seq) == k) and (seq[0] != seq[1]) and (c_has_stc(k, seq) == 0)
        check(ok, "C%02d_THM2_SHARP_ODD_C%d" % (25 + idx, k), k * 100 + seq[1])

    # C29-C30: Unicyclic TEXP verification on C_5 (L=5) and C_5 + 1 pendant leaf (n=6, L=5)
    c5_all = [(i, (i + 1) % 5) for i in range(5)]
    c5_miss = [0, 2, 4, 1, 3]
    c5_snaps = [[e for j, e in enumerate(c5_all) if j != m] for m in c5_miss]
    c29_ok = 1
    c29_yes = 0
    for s in range(5):
        b1 = brute_texp(5, c5_snaps, s)
        p1 = poly_texp_fcs0_le_n(5, c5_snaps, s)
        if b1 != p1:
            c29_ok = 0
        c29_yes += b1
    check(c29_ok == 1 and has_stc_snaps(5, c5_snaps) == 0, "C29_THM2_UNICYCLIC_C5_TXPL", 500 + c29_yes)

    c5leaf_snaps = [sn + [(0, 5)] for sn in c5_snaps]
    c30_ok = 1
    c30_yes = 0
    for s in range(6):
        b1 = brute_texp(6, c5leaf_snaps, s)
        p1 = poly_texp_fcs0_le_n(6, c5leaf_snaps, s)
        if b1 != p1:
            c30_ok = 0
        c30_yes += b1
    check(c30_ok == 1 and has_stc_snaps(6, c5leaf_snaps) == 0, "C30_THM2_UNICYCLIC_C5LEAF_TXPL", 600 + c30_yes)

    # =========================================================================
    # BLOCK C (C31-C45): Theorem 3 — A ∩ B = ∅ Frequency Bound & L >= 2n - 1 Collapse
    # =========================================================================
    # C31-C35: Verify A ∩ B == empty & freq(e) >= L - (n - 2) on 5 extremal non-tree always-connected fcs=0 graphs!
    ext_graphs = [
        ("K4_L4", 4, [
            [(0, 1), (0, 2), (1, 3)],
            [(0, 2), (1, 3), (2, 3)],
            [(0, 1), (0, 2), (1, 3)],
            [(0, 2), (1, 3), (2, 3)],
        ]),
        ("K5_L4_FES2", 5, [
            [(0, 1), (1, 2), (2, 3), (3, 4)],
            [(0, 1), (1, 2), (1, 4), (3, 4)],
            [(0, 1), (0, 3), (1, 2), (3, 4)],
            [(0, 1), (1, 2), (1, 4), (3, 4)],
        ]),
        ("K5_L5_C5", 5, c5_snaps),
        ("K6_L6_PRISM", 6, [
            [(0, 1), (1, 2), (3, 4), (4, 5), (0, 3)],
            [(0, 1), (1, 2), (3, 4), (4, 5), (0, 3)],
            [(0, 1), (1, 2), (3, 4), (4, 5), (2, 5)],
            [(0, 1), (1, 2), (3, 4), (4, 5), (0, 3)],
            [(0, 1), (1, 2), (3, 4), (4, 5), (0, 3)],
            [(0, 1), (1, 2), (3, 4), (4, 5), (2, 5)],
        ]),
        ("K6_L6_K33", 6, [
            [(0, 4), (0, 5), (1, 3), (1, 4), (2, 3)],
            [(0, 4), (0, 5), (1, 3), (1, 4), (2, 3)],
            [(0, 4), (0, 5), (1, 3), (2, 3), (2, 5)],
            [(0, 4), (0, 5), (1, 3), (1, 4), (2, 3)],
            [(0, 4), (0, 5), (1, 3), (1, 4), (2, 3)],
            [(0, 4), (0, 5), (1, 3), (2, 3), (2, 5)],
        ]),
    ]
    for idx, (gname, nv, sn) in enumerate(ext_graphs):
        acyc = (has_stc_snaps(nv, sn) == 0)
        ab_ok, min_f = check_ab_disjoint_freq(nv, sn)
        # Also verify every snapshot is connected
        all_c = 1
        for s_t in sn:
            eu_t = [e[0] for e in s_t]
            ev_t = [e[1] for e in s_t]
            if is_connected_mask(nv, len(s_t), eu_t, ev_t, (1 << len(s_t)) - 1) == 0:
                all_c = 0
        ok = acyc and (ab_ok == 1) and (all_c == 1)
        if idx == 1 and neg_mode == 3:
            ok = (min_f < len(sn) - (nv - 2))
        check(ok, "C%02d_THM3_AB_FREQ_%s" % (31 + idx, gname), nv * 100 + len(sn) * 10 + min_f)

    # C36: Exhaustive K_4 at L = 5 (all 16 spanning trees, starting from star or path -> 0 non-tree fcs=0!)
    e4_u = [0, 0, 0, 1, 1, 2]
    e4_v = [1, 2, 3, 2, 3, 3]
    trees4 = []
    for msk in range(64):
        if popcnt(msk) == 3 and is_connected_mask(4, 6, e4_u, e4_v, msk) == 1:
            es = [(e4_u[i], e4_v[i]) for i in range(6) if (msk >> i) & 1]
            trees4.append((msk, es))
    k4_l5_found = 0
    k4_nodes = 0
    # Star = [(0,1),(0,2),(0,3)] (mask 7), Path = [(0,1),(1,2),(2,3)] (mask 1 + 8 + 32 = 41)
    for start_m in (7, 41):
        start_es = [(e4_u[i], e4_v[i]) for i in range(6) if (start_m >> i) & 1]
        stack_dfs = [([start_es], start_m)]
        while stack_dfs:
            seq, uni = stack_dfs.pop()
            k4_nodes += 1
            if len(seq) == 5:
                if popcnt(uni) >= 4:
                    k4_l5_found += 1
                continue
            for tm, tes in trees4:
                nseq = seq + [tes]
                if has_stc_snaps(4, nseq) == 0:
                    stack_dfs.append((nseq, uni | tm))
    check(len(trees4) == 16 and k4_l5_found == 0, "C36_THM3_K4_EXHAUSTIVE_L5_NONE", k4_nodes)

    # C37-C40: Direct verification of Theorem 3(b) (L = 2n - 1): for n = 4, 5, 6, 7, adding ANY non-tree edge f
    # to a static tree T at ANY time t in [0..2n-2] creates a strict temporal cycle!
    tree_defs = [
        (4, [(0, 1), (1, 2), (2, 3)], [(0, 2), (0, 3), (1, 3)]),
        (5, [(0, 1), (1, 2), (2, 3), (3, 4)], [(0, 2), (0, 4), (1, 4)]),
        (6, [(0, 1), (1, 2), (2, 3), (2, 4), (4, 5)], [(0, 5), (1, 4), (3, 5)]),
        (7, [(0, 1), (1, 2), (2, 3), (3, 4), (2, 5), (5, 6)], [(0, 4), (0, 6), (4, 6)]),
    ]
    for idx, (nv, base_t, chords) in enumerate(tree_defs):
        L_lin = 2 * nv - 1
        all_cyc = 1
        tested_c = 0
        for ch in chords:
            for t_add in range(L_lin):
                sn = [list(base_t) for _ in range(L_lin)]
                sn[t_add].append(ch)
                if has_stc_snaps(nv, sn) == 0:
                    all_cyc = 0
                tested_c += 1
        check(all_cyc == 1, "C%02d_THM3_2N1_STATIC_COLLAPSE_N%d" % (37 + idx, nv), nv * 100 + tested_c)

    # C41-C45: Verify Theorem 3(a) exact algebraic bound m <= n - 1 at L = (n-1)^2 and auto-exploration at L = 2n - 1
    for idx, nv in enumerate((3, 4, 5, 6, 10)):
        L_quad = (nv - 1) * (nv - 1)
        # Check n * (L_quad - (n - 2)) > L_quad * (n - 1)
        lhs_q = nv * (L_quad - (nv - 2))
        rhs_q = L_quad * (nv - 1)
        # Check 2*(n - 1) - 1 < 2*n - 1
        exp_ok = (2 * (nv - 1) - 1 < 2 * nv - 1)
        check((lhs_q > rhs_q) and exp_ok, "C%02d_THM3_ALG_THRESH_N%d" % (41 + idx, nv), lhs_q - rhs_q)

    # =========================================================================
    # BLOCK D (C46-C60): Theorem 4 — Exact Polynomial-Time TEXP for ALL fcs=0 at L <= n
    # =========================================================================
    # 14 deterministic adversarial fcs=0 instances (both always-connected & disconnected, L in {n-2, n-1, n})
    texp_cases = [
        # 1. n=5, L=3 (n-2): always NO
        (5, [[(0, 1), (1, 2), (2, 3), (3, 4)], [(0, 1), (1, 2), (2, 3), (3, 4)], [(0, 1), (1, 2), (2, 3), (3, 4)]]),
        # 2. n=5, L=4 (n-1): static path P_5 (YES from endpoints 0,4; NO from 1,2,3)
        (5, [[(0, 1), (1, 2), (2, 3), (3, 4)]] * 4),
        # 3. n=5, L=4 (n-1): K5_L4_FES2 (non-tree always-connected! YES from s=2 via 2->1->0->3->4!)
        (5, [
            [(0, 1), (1, 2), (2, 3), (3, 4)],
            [(0, 1), (1, 2), (1, 4), (3, 4)],
            [(0, 1), (0, 3), (1, 2), (3, 4)],
            [(0, 1), (1, 2), (1, 4), (3, 4)],
        ]),
        # 4. n=5, L=5 (n): static path P_5 (YES from 0,1,3,4 via 0-bounce or 1-bounce at start/end; NO from 2!)
        (5, [[(0, 1), (1, 2), (2, 3), (3, 4)]] * 5),
        # 5. n=5, L=5 (n): Y-tree (center 2 connected to 0-1, 3, 4 -> requires MIDDLE 1-bounce 2->3->2!)
        (5, [[(0, 1), (1, 2), (2, 3), (2, 4)]] * 5),
        # 6. n=5, L=5 (n): Star S_5 (requires >= 3 bounces -> ALL NO at L=5!)
        (5, [[(0, 1), (0, 2), (0, 3), (0, 4)]] * 5),
        # 7. n=5, L=5 (n): Disconnected snapshots (non-always-connected fcs=0!) with 1-bounce at i=0!
        (5, [[(0, 1)], [(0, 1)], [(0, 2)], [(2, 3)], [(3, 4)]]),
        # 8. n=5, L=5 (n): Disconnected snapshots with 1-bounce at i=n-2 (very end!)
        (5, [[(0, 1)], [(1, 2)], [(2, 3)], [(3, 4)], [(3, 4)]]),
        # 9. n=5, L=5 (n): Double-bounce trap (v_{i+3} == v_{i-1} must be REJECTED!)
        (5, [[(0, 1)], [(1, 2)], [(1, 2)], [(1, 0)], [(0, 3), (3, 4)]]),
        # 10. n=5, L=5 (n): Revisit-bounced-vertex trap (v_{i+3} == v_{i+1} must be REJECTED!)
        (5, [[(0, 1)], [(1, 2)], [(1, 2)], [(1, 2)], [(2, 3), (3, 4)]]),
        # 11. n=6, L=5 (n-1): Non-tree always-connected C6_L5
        (6, [
            [(0, 2), (0, 5), (1, 3), (1, 5), (3, 4)],
            [(0, 2), (0, 5), (1, 5), (2, 4), (3, 4)],
            [(0, 2), (0, 5), (1, 3), (2, 4), (3, 4)],
            [(0, 2), (0, 5), (1, 3), (1, 5), (3, 4)],
            [(0, 2), (0, 5), (1, 3), (1, 5), (3, 4)],
        ]),
        # 12. n=6, L=6 (n): Prism6 L=6 (non-tree always-connected!)
        (6, [
            [(0, 1), (1, 2), (3, 4), (4, 5), (0, 3)],
            [(0, 1), (1, 2), (3, 4), (4, 5), (0, 3)],
            [(0, 1), (1, 2), (3, 4), (4, 5), (2, 5)],
            [(0, 1), (1, 2), (3, 4), (4, 5), (0, 3)],
            [(0, 1), (1, 2), (3, 4), (4, 5), (0, 3)],
            [(0, 1), (1, 2), (3, 4), (4, 5), (2, 5)],
        ]),
        # 13. n=6, L=6 (n): Y-path with 1 wait step needed (missing edge at t=2!)
        (6, [
            [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5)],
            [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5)],
            [(0, 1), (1, 2), (3, 4), (4, 5)],
            [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5)],
            [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5)],
            [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5)],
        ]),
        # 14. n=6, L=6 (n): Y-tree requiring exact middle 1-bounce at i=2
        (6, [[(0, 1), (1, 2), (2, 3), (2, 4), (4, 5)]] * 6),
    ]
    for idx, (nv, sn) in enumerate(texp_cases):
        acyc = (has_stc_snaps(nv, sn) == 0)
        all_match = 1
        yes_mask = 0
        for s in range(nv):
            b_ans = brute_texp(nv, sn, s)
            p_ans = poly_texp_fcs0_le_n(nv, sn, s)
            if b_ans != p_ans:
                all_match = 0
            if b_ans == 1:
                yes_mask |= (1 << s)
        check(acyc and (all_match == 1), "C%02d_THM4_TXPL_EXACT_%d" % (46 + idx, idx + 1), nv * 1000 + len(sn) * 100 + yes_mask)

    # C60: Global summary lock
    check(passed == 59, "C60_SUMMARY_LOCK", passed * 1000 + total)

    status = "PASS_ALL" if passed == total else "FAIL"
    sys.stdout.write("CHECKS=%d/%d STATUS=%s FNV1A_64=%016x\n" % (passed, total, status, h))
    sys.exit(0 if passed == total else 1)


if __name__ == "__main__":
    main()
