from operator import add
import ast
import os



def env_max(items, idx):
    if len(items) == 1:
        return items[0][idx]
    return list(map(max, *(it[idx] for it in items)))


def env_min(items, idx):
    if len(items) == 1:
        return items[0][idx]
    return list(map(min, *(it[idx] for it in items)))

def check(cond, msg):
    if not cond:
        raise RuntimeError(msg)


def F(n, s, k):
    if k > s:
        return -1000000000
    total = 0
    for i in range(k):
        total = total + (s - i) * (n - s - i - 1)
    return total




_FU_BASE_CACHE = {}


def forest_U_base(n, r, c_max, cap=30):
    key = (n, r, c_max)
    cached = _FU_BASE_CACHE.get(key)
    if cached is not None:
        return cached
    hi_k = r if r < cap else cap
    neg = -1000000000
    f = [[neg] * (min(sz, hi_k) + 1) for sz in range(r + 1)]
    f[0][0] = 0
    p_lim = r if r < c_max else c_max
    for p in range(1, p_lim + 1):
        p_hi = p if p < hi_k else hi_k
        fp = [F(n, p, kp) for kp in range(p_hi + 1)]
        for sz in range(p, r + 1):
            fsz = f[sz]
            fprev = f[sz - p]
            sz_hi = sz if sz < hi_k else hi_k
            prev_hi = (sz - p) if (sz - p) < hi_k else hi_k
            for k in range(sz_hi + 1):
                best = fsz[k]
                kp_lo = 0 if k - prev_hi <= 0 else k - prev_hi
                kp_hi = p_hi if p_hi < k else k
                for kp in range(kp_lo, kp_hi + 1):
                    val = fprev[k - kp] + fp[kp]
                    if val > best:
                        best = val
                fsz[k] = best
    res = f[r]
    _FU_BASE_CACHE[key] = res
    return res


def max_plus_conv(a, b, cap=30):
    la = len(a)
    lb = len(b)
    out_len = la + lb - 1
    if out_len > cap + 1:
        out_len = cap + 1
    neg = -1000000000
    res = [neg] * out_len
    for i in range(la):
        ai = a[i]
        if ai <= -100000000:
            continue
        j_hi = lb - 1
        if out_len - 1 - i < j_hi:
            j_hi = out_len - 1 - i
        for j in range(j_hi + 1):
            v = ai + b[j]
            if v > res[i + j]:
                res[i + j] = v
    return res


def ws_to_U_vec(ws, cap=30):
    ws_desc = sorted(ws, reverse=True)
    ln = len(ws_desc) if len(ws_desc) < cap else cap
    u = [0]
    acc = 0
    for i in range(ln):
        acc = acc + ws_desc[i]
        u.append(acc)
    return u


def deep_U_vec(n, base_ws, c1, r2, t_u, cap=30):
    base_u = ws_to_U_vec(base_ws, cap)
    c1_hi = c1 if c1 < cap else cap
    c1_u = [k * t_u + F(n, c1, k) for k in range(c1_hi + 1)]
    r2_base = forest_U_base(n, r2, c1, cap)
    r2_u = [k * t_u + v for k, v in enumerate(r2_base)]
    return max_plus_conv(base_u, max_plus_conv(c1_u, r2_u, cap), cap)


def D30_path(n):
    m, rem = divmod(n, 2)
    if rem == 0:
        return 30 * m * m - 450 * m
    return 30 * m * m - 420 * m - 225


def L_path(n):
    return 2240 if divmod(n, 2)[1] == 0 else 2255


def branch_lower_weights_29(n, s):
    res = [n - 2 * s]
    for j in range(2, 30):
        if s < j:
            break
        opts = [j * n - 2 * j * s + j * (j - 1)]
        for t in range(1, j - 1):
            a = j - t
            b = a - 1
            q = divmod(s - b, t + 1)[0]
            opts.append(a * n - 2 * b * s - 2 * q + b * (b - 1))
        res.append(min(opts))
    return res


def gen_partitions(total, max_val):
    if total == 0:
        yield ()
        return
    hi = min(total, max_val)
    for x in range(hi, 0, -1):
        for rest in gen_partitions(total - x, x):
            yield (x,) + rest


def gen_rooted_trees(m):
    if m == 1:
        yield (1, ())
        return
    for p in gen_partitions(m - 1, m - 1):
        groups = []
        i = 0
        while i < len(p):
            sz = p[i]
            cnt = 0
            while i < len(p) and p[i] == sz:
                cnt = cnt + 1
                i = i + 1
            subtrees = list(gen_rooted_trees(sz))
            combos = [()]
            for _ in range(cnt):
                next_combos = []
                for c in combos:
                    start_idx = 0
                    if c:
                        start_idx = subtrees.index(c[-1])
                    for idx in range(start_idx, len(subtrees)):
                        next_combos.append(c + (subtrees[idx],))
                combos = next_combos
            groups.append(combos)
        prod = [()]
        for g in groups:
            next_prod = []
            for cur in prod:
                for item in g:
                    next_prod.append(cur + item)
            prod = next_prod
        for children in prod:
            yield (m, children)


def get_tildes(tree, n, parent_tilde):
    sz, children = tree
    t = parent_tilde + (n - 2 * sz)
    res = [t]
    for ch in children:
        res.extend(get_tildes(ch, n, t))
    return res


def min_Sq_dp(S_max, n, max_q=29):
    dp = [[0] * (min(s, max_q) + 1) for s in range(S_max + 1)]
    q_cap_all = min(S_max - 1, max_q - 1) if S_max >= 1 else 0
    forest = [[1000000000] * (q_cap_all + 1) for _ in range(S_max)]
    if S_max >= 1:
        forest[0][0] = 0
    for s in range(1, S_max + 1):
        f_prev_s = forest[s - 1]
        for q in range(1, min(s, max_q) + 1):
            dp[s][q] = q * (n - 2 * s) + f_prev_s[q - 1]
        if s < S_max:
            qa_cap = min(s, q_cap_all)
            dp_s = dp[s]
            for qa in range(0, qa_cap + 1):
                cost = dp_s[qa]
                for sz in range(s, S_max):
                    f_sz = forest[sz]
                    f_src = forest[sz - s]
                    hi_qs = min(sz, sz - s + qa, q_cap_all)
                    for qs in range(qa, hi_qs + 1):
                        v = f_src[qs - qa] + cost
                        if v < f_sz[qs]:
                            f_sz[qs] = v
    return dp


def forest_dp(S_max, dp, max_q=29):
    f = [[1000000000] * (min(sz, max_q) + 1) for sz in range(S_max + 1)]
    f[0][0] = 0
    for a in range(1, S_max + 1):
        for qa in range(0, min(a, max_q) + 1):
            cost = dp[a][qa]
            for sz in range(a, S_max + 1):
                hi_qs = min(sz, sz - a + qa, max_q)
                for qs in range(qa, hi_qs + 1):
                    v = f[sz - a][qs - qa] + cost
                    if v < f[sz][qs]:
                        f[sz][qs] = v
    return f


def exact_min_L_branches(n, bs, dp):
    cur = [0] + [1000000000] * 29
    for s in bs:
        nxt = [1000000000] * 30
        for q in range(30):
            if cur[q] >= 1000000000:
                continue
            hi = min(s, 29 - q)
            for add in range(hi + 1):
                v = cur[q] + dp[s][add]
                if v < nxt[q + add]:
                    nxt[q + add] = v
        cur = nxt
    return cur[29]


def path_S_vec(n, s):
    res = [1000000000] * 30
    res[0] = 0
    acc = 0
    for j in range(1, min(s, 29) + 1):
        acc = acc + j * (n - 2 * s + j - 1)
        res[j] = acc
    return res


def disjoint_gap_lt(s1, U1, L1, s2, U2, L2, limit):
    a_lo = 30 - s2 if 30 > s2 else 0
    a_hi = 30 if 30 < s1 else s1
    max_u = max(map(add, U1[a_lo:a_hi + 1], U2[30 - a_hi:30 - a_lo + 1][::-1]))
    q_lo = 29 - s2 if 29 > s2 else 0
    q_hi = 29 if 29 < s1 else s1
    min_l = min(map(add, L1[q_lo:q_hi + 1], L2[29 - q_hi:29 - q_lo + 1][::-1]))
    if max_u - min_l < limit:
        return max_u - min_l
    return disjoint_gap(s1, U1, L1, s2, U2, L2)


def disjoint_gap(s1, U1, L1, s2, U2, L2):
    best = -1000000000
    a_lo = 30 - s2 if 30 > s2 else 0
    a_hi = 30 if 30 < s1 else s1
    for a1 in range(a_lo, a_hi + 1):
        a2 = 30 - a1
        u1a = U1[a1]
        u2a = U2[a2]
        q_lo = 29 - s2 if 29 > s2 else 0
        q_lo2 = 29 + a2 - s2
        if q_lo2 > q_lo:
            q_lo = q_lo2
        q_hi = s1 - a1
        if 29 < q_hi:
            q_hi = 29
        for q1 in range(q_lo, q_hi + 1):
            l1 = L1[q1]
            l2 = L2[29 - q1]
            if l1 >= 1000000000 or l2 >= 1000000000:
                continue
            v = (u1a - l1) + (u2a - l2)
            if v > best:
                best = v
    return best


def disjoint_branch_dp_margin(n, bs, dp, db_cache=None):
    m_len = len(bs)
    suf = [0] * (m_len + 1)
    for i in range(m_len - 1, -1, -1):
        suf[i] = suf[i + 1] + bs[i]
    cur = {(0, 0): 0}
    start_idx = 0
    if db_cache is not None:
        max_k = min(20, m_len - 1)
        for klen in range(max_k, 0, -1):
            kk = (n,) + tuple(bs[:klen])
            if kk in db_cache:
                cur = db_cache[kk]
                start_idx = klen
                break
    w1 = n - 2
    for idx in range(start_idx, m_len):
        s = bs[idx]
        if s == 1:
            c1 = m_len - idx
            best = -1000000000
            for (a, q), val in cur.items():
                da = 30 - a
                dq = 29 - q
                if da + dq <= c1:
                    vv = val + (da - dq) * w1
                    if vv > best:
                        best = vv
            return best - D30_path(n)
        rem_after = suf[idx + 1]
        min_aq_after = 59 - rem_after
        if min_aq_after < 0:
            min_aq_after = 0
        max_da = 30 if 30 < s else s
        U_s = [F(n, s, a) for a in range(max_da + 1)]
        dp_s = dp[s]
        nxt = {}
        for (a, q), caq in cur.items():
            min_daq = min_aq_after - a - q
            if min_daq < 0:
                min_daq = 0
            if min_daq > s:
                continue
            max_da_a = 30 - a
            if max_da < max_da_a:
                max_da_a = max_da
            max_dq_q = 29 - q
            for da in range(max_da_a + 1):
                lim_dq = s - da
                if max_dq_q < lim_dq:
                    lim_dq = max_dq_q
                lo_dq = min_daq - da
                if lo_dq < 0:
                    lo_dq = 0
                if lo_dq > lim_dq:
                    continue
                base = caq + U_s[da]
                na = a + da
                for dq in range(lo_dq, lim_dq + 1):
                    vv = base - dp_s[dq]
                    key = (na, q + dq)
                    old = nxt.get(key)
                    if old is None or vv > old:
                        nxt[key] = vv
        cur = nxt
        if db_cache is not None and idx < 20:
            db_cache[(n,) + tuple(bs[:idx + 1])] = cur
    return cur.get((30, 29), -1000000000) - D30_path(n)


def tail_disjoint_dp(n, rest, dp):
    cur = [[-1000000000] * 30 for _ in range(31)]
    cur[0][0] = 0
    for s in rest:
        nxt = [[-1000000000] * 30 for _ in range(31)]
        U_s = [F(n, s, a) for a in range(min(s, 30) + 1)]
        for a in range(31):
            for q in range(30):
                if cur[a][q] <= -100000000:
                    continue
                for da in range(min(s, 30 - a) + 1):
                    for dq in range(min(s - da, 29 - q) + 1):
                        v = cur[a][q] + U_s[da] - dp[s][dq]
                        if v > nxt[a + da][q + dq]:
                            nxt[a + da][q + dq] = v
        cur = nxt
    return cur


def tail_decoupled_UL(n, rest, dp):
    u_cur = [0] + [-1000000000] * 30
    l_cur = [0] + [1000000000] * 29
    for s in rest:
        u_nxt = [-1000000000] * 31
        U_s = [F(n, s, a) for a in range(min(s, 30) + 1)]
        for a in range(31):
            if u_cur[a] <= -100000000:
                continue
            for da in range(min(s, 30 - a) + 1):
                v = u_cur[a] + U_s[da]
                if v > u_nxt[a + da]:
                    u_nxt[a + da] = v
        u_cur = u_nxt
        l_nxt = [1000000000] * 30
        for q in range(30):
            if l_cur[q] >= 1000000000:
                continue
            for dq in range(min(s, 29 - q) + 1):
                v = l_cur[q] + dp[s][dq]
                if v < l_nxt[q + dq]:
                    l_nxt[q + dq] = v
        l_cur = l_nxt
    return u_cur, l_cur


def make_T2(s2, U2, L2, tail_pts):
    T2 = [[-1000000000] * 30 for _ in range(31)]
    for at, qt, vt in tail_pts:
        max_a2 = min(s2, 30 - at)
        max_q_base = 29 - qt
        for a2 in range(max_a2 + 1):
            a_rem = 30 - at - a2
            u2a = U2[a2] + vt
            row = T2[a_rem]
            max_q2 = min(s2 - a2, max_q_base)
            for q2 in range(max_q2 + 1):
                if L2[q2] >= 1000000000:
                    continue
                q_rem = max_q_base - q2
                v = u2a - L2[q2]
                if v > row[q_rem]:
                    row[q_rem] = v
    return T2


def eval_with_T2(s1, U1, L1, T2):
    best = -1000000000
    max_a1 = 30 if 30 < s1 else s1
    for a1 in range(max_a1 + 1):
        u1a = U1[a1]
        t2a = T2[a1]
        max_q1 = s1 - a1
        if 29 < max_q1:
            max_q1 = 29
        for q1 in range(max_q1 + 1):
            l1 = L1[q1]
            if l1 >= 1000000000:
                continue
            v = (u1a - l1) + t2a[q1]
            if v > best:
                best = v
    return best


def branch_bounds_dc(n, s, dp, fdp):
    res = []
    for d in range(1, s - 1):
        t_u = d * (n - 2 * s + d - 1)
        chain_ws = [j * (n - 2 * s + j - 1) for j in range(1, d + 1)]
        chain_pref = [0]
        for w in chain_ws:
            chain_pref.append(chain_pref[-1] + w)
        for c1 in range(1, s - d):
            r2 = s - d - c1
            if r2 <= c1:
                ws = list(chain_ws)
                for x in range(1, c1 + 1):
                    ws.append(t_u + x * (n - 2 * c1 + x - 1))
                for x in range(1, r2 + 1):
                    ws.append(t_u + x * (n - 2 * r2 + x - 1))
                ws.sort(reverse=True)
                U_vec = [0] + [sum(ws[:a]) for a in range(1, min(s, 30) + 1)]
            else:
                U_vec = deep_U_vec(n, chain_ws, c1, r2, t_u, 30)
            L_vec = [1000000000] * 30
            L_vec[0] = 0
            for q in range(1, min(s, 29) + 1):
                if q <= d:
                    L_vec[q] = chain_pref[q]
                else:
                    rem_q = q - d
                    best_child_L = 1000000000
                    for q1 in range(max(0, rem_q - r2), min(c1, rem_q) + 1):
                        q2 = rem_q - q1
                        val = dp[c1][q1] + fdp[r2][q2] + rem_q * t_u
                        if val < best_child_L:
                            best_child_L = val
                    L_vec[q] = chain_pref[d] + best_child_L
            res.append((d, c1, U_vec, L_vec))
    return res


def forest_realizations(r_sz, t_u, n):
    res = []
    for p in gen_partitions(r_sz, r_sz):
        groups = []
        i = 0
        while i < len(p):
            sz = p[i]
            cnt = 0
            while i < len(p) and p[i] == sz:
                cnt = cnt + 1
                i = i + 1
            trees = [get_tildes(tr, n, t_u) for tr in gen_rooted_trees(sz)]
            combos = [[]]
            for _ in range(cnt):
                nxt = []
                for c in combos:
                    start = 0
                    if c:
                        start = trees.index(c[-1])
                    for idx in range(start, len(trees)):
                        nxt.append(c + [trees[idx]])
                combos = nxt
            groups.append(combos)
        prod = [[]]
        for g in groups:
            nxt = []
            for cur in prod:
                for item in g:
                    nxt.append(cur + item)
            prod = nxt
        for f_lists in prod:
            flat = []
            for lst in f_lists:
                flat.extend(lst)
            res.append(flat)
    return res


def third_level_split(n, s, d, c1, d2, c1_2, dp, fdp):
    r2 = s - d - c1
    r2_2 = c1 - d2 - c1_2
    check(r2 <= 5 and r2_2 <= 5, f"Expected r2,r2_2 in (1,2,3,4) in 3rd-level split, got {r2},{r2_2}")
    chain_ws = [j * (n - 2 * s + j - 1) for j in range(1, d + 1)]
    chain_pref = [0]
    for w in chain_ws:
        chain_pref.append(chain_pref[-1] + w)
    t_u = chain_ws[-1]
    r2_options = forest_realizations(r2, t_u, n)
    r2_precomp = []
    for r2_ws in r2_options:
        r2_sorted = sorted(r2_ws)
        r2_pref = [0]
        for w in r2_sorted:
            r2_pref.append(r2_pref[-1] + w)
        r2_precomp.append((r2_ws, r2_pref))
    t_u2 = t_u + d2 * (n - 2 * c1 + d2 - 1)
    c2_ws = [t_u + j * (n - 2 * c1 + j - 1) for j in range(1, d2 + 1)]
    c2_pref = [0]
    for w in c2_ws:
        c2_pref.append(c2_pref[-1] + w)
    r2_2_options = forest_realizations(r2_2, t_u2, n)
    r2_2_precomp = []
    for r2_2_ws in r2_2_options:
        r2_2_sorted = sorted(r2_2_ws)
        r2_2_pref = [0]
        for w in r2_2_sorted:
            r2_2_pref.append(r2_2_pref[-1] + w)
        r2_2_precomp.append((r2_2_ws, r2_2_pref))

    out = []
    c1_2_path = [t_u2 + x * (n - 2 * c1_2 + x - 1) for x in range(1, c1_2 + 1)]
    for r2_ws in r2_options:
        for r2_2_ws in r2_2_options:
            conc_ws = chain_ws + r2_ws + c2_ws + r2_2_ws + c1_2_path
            ws_asc = sorted(conc_ws)
            ws_desc = sorted(conc_ws, reverse=True)
            U_conc = [0] + [sum(ws_desc[:a]) for a in range(1, min(s, 30) + 1)]
            L_conc = [0] + [sum(ws_asc[:q]) for q in range(1, min(s, 29) + 1)]
            out.append((True, conc_ws, U_conc, L_conc, 0, 0))

    for d3 in range(1, c1_2 - 1):
        t_u3 = t_u2 + d3 * (n - 2 * c1_2 + d3 - 1)
        c3_ws = [t_u2 + j * (n - 2 * c1_2 + j - 1) for j in range(1, d3 + 1)]
        c3_pref = [0]
        for w in c3_ws:
            c3_pref.append(c3_pref[-1] + w)
        for c1_3 in range(1, c1_2 - d3):
            r2_3 = c1_2 - d3 - c1_3
            if r2_3 <= c1_3:
                c1_2_np = list(c3_ws)
                for x in range(1, c1_3 + 1):
                    c1_2_np.append(t_u3 + x * (n - 2 * c1_3 + x - 1))
                for x in range(1, r2_3 + 1):
                    c1_2_np.append(t_u3 + x * (n - 2 * r2_3 + x - 1))
            else:
                c1_2_np = None
            L_c1_2 = [1000000000] * 30
            L_c1_2[0] = 0
            for qc in range(1, min(c1_2, 29) + 1):
                if qc <= d3:
                    L_c1_2[qc] = c3_pref[qc]
                else:
                    rem_qc = qc - d3
                    best_ch = 1000000000
                    for q1 in range(max(0, rem_qc - r2_3), min(c1_3, rem_qc) + 1):
                        q2 = rem_qc - q1
                        val = dp[c1_3][q1] + fdp[r2_3][q2] + rem_qc * t_u3
                        if val < best_ch:
                            best_ch = val
                    L_c1_2[qc] = c3_pref[d3] + best_ch
            for r2_2_ws, r2_2_pref in r2_2_precomp:
                L_c1 = [1000000000] * 30
                L_c1[0] = 0
                for qc in range(1, min(c1, 29) + 1):
                    if qc <= d2:
                        L_c1[qc] = c2_pref[qc]
                    else:
                        rem_qc = qc - d2
                        best_sub2 = 1000000000
                        for qr in range(max(0, rem_qc - c1_2), min(r2_2, rem_qc) + 1):
                            val = c2_pref[d2] + r2_2_pref[qr] + L_c1_2[rem_qc - qr]
                            if val < best_sub2:
                                best_sub2 = val
                        L_c1[qc] = best_sub2
                if c1_2_np is None:
                    _u_t3_mid = deep_U_vec(n, chain_ws + c2_ws + r2_2_ws + c3_ws, c1_3, r2_3, t_u3, 30)
                for r2_ws, r2_pref in r2_precomp:
                    if c1_2_np is not None:
                        ws3 = sorted(chain_ws + r2_ws + c2_ws + r2_2_ws + c1_2_np, reverse=True)
                        U3 = [0] + [sum(ws3[:a]) for a in range(1, min(s, 30) + 1)]
                    else:
                        U3 = max_plus_conv(_u_t3_mid, ws_to_U_vec(r2_ws, 30), 30)
                    L3 = [1000000000] * 30
                    L3[0] = 0
                    for q in range(1, min(s, 29) + 1):
                        if q <= d:
                            L3[q] = chain_pref[q]
                        else:
                            rem_q = q - d
                            best_sub = 1000000000
                            for qr in range(max(0, rem_q - c1), min(r2, rem_q) + 1):
                                val = chain_pref[d] + r2_pref[qr] + L_c1[rem_q - qr]
                                if val < best_sub:
                                    best_sub = val
                            L3[q] = best_sub
                    out.append((False, None, U3, L3, d3, c1_3))
    return out


def fourth_level_split(n, s, d, c1, d2, c1_2, d3, c1_3, dp, fdp):
    r2 = s - d - c1
    r2_2 = c1 - d2 - c1_2
    r2_3 = c1_2 - d3 - c1_3
    check(r2 <= 5 and r2_2 <= 5 and r2_3 <= 5, f"Expected r2..r2_3 <= 5 in 4th-level split, got {r2},{r2_2},{r2_3}")
    chain_ws = [j * (n - 2 * s + j - 1) for j in range(1, d + 1)]
    chain_pref = [0]
    for w in chain_ws:
        chain_pref.append(chain_pref[-1] + w)
    t_u = chain_ws[-1]
    r2_options = forest_realizations(r2, t_u, n)

    t_u2 = t_u + d2 * (n - 2 * c1 + d2 - 1)
    c2_ws = [t_u + j * (n - 2 * c1 + j - 1) for j in range(1, d2 + 1)]
    c2_pref = [0]
    for w in c2_ws:
        c2_pref.append(c2_pref[-1] + w)
    r2_2_options = forest_realizations(r2_2, t_u2, n)

    t_u3 = t_u2 + d3 * (n - 2 * c1_2 + d3 - 1)
    c3_ws = [t_u2 + j * (n - 2 * c1_2 + j - 1) for j in range(1, d3 + 1)]
    c3_pref = [0]
    for w in c3_ws:
        c3_pref.append(c3_pref[-1] + w)
    r2_3_options = forest_realizations(r2_3, t_u3, n)

    out = []
    c1_3_path = [t_u3 + x * (n - 2 * c1_3 + x - 1) for x in range(1, c1_3 + 1)]
    for r2_ws in r2_options:
        for r2_2_ws in r2_2_options:
            for r2_3_ws in r2_3_options:
                conc_ws = chain_ws + r2_ws + c2_ws + r2_2_ws + c3_ws + r2_3_ws + c1_3_path
                ws_asc = sorted(conc_ws)
                ws_desc = sorted(conc_ws, reverse=True)
                U_conc = [0] + [sum(ws_desc[:a]) for a in range(1, min(s, 30) + 1)]
                L_conc = [0] + [sum(ws_asc[:q]) for q in range(1, min(s, 29) + 1)]
                out.append((True, conc_ws, U_conc, L_conc))

    for d4 in range(1, c1_3 - 1):
        t_u4 = t_u3 + d4 * (n - 2 * c1_3 + d4 - 1)
        c4_ws = [t_u3 + j * (n - 2 * c1_3 + j - 1) for j in range(1, d4 + 1)]
        c4_pref = [0]
        for w in c4_ws:
            c4_pref.append(c4_pref[-1] + w)
        for c1_4 in range(1, c1_3 - d4):
            r2_4 = c1_3 - d4 - c1_4
            if r2_4 <= c1_4:
                c1_3_np = list(c4_ws)
                for x in range(1, c1_4 + 1):
                    c1_3_np.append(t_u4 + x * (n - 2 * c1_4 + x - 1))
                for x in range(1, r2_4 + 1):
                    c1_3_np.append(t_u4 + x * (n - 2 * r2_4 + x - 1))
            else:
                c1_3_np = None
            L_c1_3 = [1000000000] * 30
            L_c1_3[0] = 0
            for qc in range(1, min(c1_3, 29) + 1):
                if qc <= d4:
                    L_c1_3[qc] = c4_pref[qc]
                else:
                    rem_qc = qc - d4
                    best_ch = 1000000000
                    for q1 in range(max(0, rem_qc - r2_4), min(c1_4, rem_qc) + 1):
                        q2 = rem_qc - q1
                        val = dp[c1_4][q1] + fdp[r2_4][q2] + rem_qc * t_u4
                        if val < best_ch:
                            best_ch = val
                    L_c1_3[qc] = c4_pref[d4] + best_ch
            for r2_3_ws in r2_3_options:
                r2_3_sorted = sorted(r2_3_ws)
                r2_3_pref = [0]
                for w in r2_3_sorted:
                    r2_3_pref.append(r2_3_pref[-1] + w)
                L_c1_2 = [1000000000] * 30
                L_c1_2[0] = 0
                for qc in range(1, min(c1_2, 29) + 1):
                    if qc <= d3:
                        L_c1_2[qc] = c3_pref[qc]
                    else:
                        rem_qc = qc - d3
                        best_sub3 = 1000000000
                        for qr in range(max(0, rem_qc - c1_3), min(r2_3, rem_qc) + 1):
                            val = c3_pref[d3] + r2_3_pref[qr] + L_c1_3[rem_qc - qr]
                            if val < best_sub3:
                                best_sub3 = val
                        L_c1_2[qc] = best_sub3
                for r2_2_ws in r2_2_options:
                    r2_2_sorted = sorted(r2_2_ws)
                    r2_2_pref = [0]
                    for w in r2_2_sorted:
                        r2_2_pref.append(r2_2_pref[-1] + w)
                    L_c1 = [1000000000] * 30
                    L_c1[0] = 0
                    for qc in range(1, min(c1, 29) + 1):
                        if qc <= d2:
                            L_c1[qc] = c2_pref[qc]
                        else:
                            rem_qc = qc - d2
                            best_sub2 = 1000000000
                            for qr in range(max(0, rem_qc - c1_2), min(r2_2, rem_qc) + 1):
                                val = c2_pref[d2] + r2_2_pref[qr] + L_c1_2[rem_qc - qr]
                                if val < best_sub2:
                                    best_sub2 = val
                            L_c1[qc] = best_sub2
                    if c1_3_np is None:
                        _u_f4_mid = deep_U_vec(n, chain_ws + c2_ws + r2_2_ws + c3_ws + r2_3_ws + c4_ws, c1_4, r2_4, t_u4, 30)
                    for r2_ws in r2_options:
                        r2_sorted = sorted(r2_ws)
                        r2_pref = [0]
                        for w in r2_sorted:
                            r2_pref.append(r2_pref[-1] + w)
                        if c1_3_np is not None:
                            ws4 = sorted(chain_ws + r2_ws + c2_ws + r2_2_ws + c3_ws + r2_3_ws + c1_3_np, reverse=True)
                            U4 = [0] + [sum(ws4[:a]) for a in range(1, min(s, 30) + 1)]
                        else:
                            U4 = max_plus_conv(_u_f4_mid, ws_to_U_vec(r2_ws, 30), 30)
                        L4 = [1000000000] * 30
                        L4[0] = 0
                        for q in range(1, min(s, 29) + 1):
                            if q <= d:
                                L4[q] = chain_pref[q]
                            else:
                                rem_q = q - d
                                best_sub = 1000000000
                                for qr in range(max(0, rem_q - c1), min(r2, rem_q) + 1):
                                    val = chain_pref[d] + r2_pref[qr] + L_c1[rem_q - qr]
                                    if val < best_sub:
                                        best_sub = val
                                L4[q] = best_sub
                        out.append((False, None, U4, L4))
    return out


def refined_bounds_for_dc(n, s, d, c1, dp, fdp):
    r2 = s - d - c1
    check(r2 in (1, 2, 3, 4, 5), f"Expected r2 in (1, 2, 3, 4, 5) for refinement, got {r2}")
    chain_ws = [j * (n - 2 * s + j - 1) for j in range(1, d + 1)]
    chain_pref = [0]
    for w in chain_ws:
        chain_pref.append(chain_pref[-1] + w)
    t_u = chain_ws[-1]
    r2_options = forest_realizations(r2, t_u, n)
    r2_precomp = []
    for r2_ws in r2_options:
        r2_asc = sorted(r2_ws)
        r2_pref = [0]
        for w in r2_asc:
            r2_pref.append(r2_pref[-1] + w)
        r2_precomp.append((r2_ws, r2_pref))
    out = []
    c1_path_ws = [t_u + x * (n - 2 * c1 + x - 1) for x in range(1, c1 + 1)]
    for r2_ws in r2_options:
        ws_all = chain_ws + r2_ws + c1_path_ws
        ws_asc = sorted(ws_all)
        ws_desc = sorted(ws_all, reverse=True)
        U_vec = [0] + [sum(ws_desc[:a]) for a in range(1, min(s, 30) + 1)]
        L_vec = [0] + [sum(ws_asc[:q]) for q in range(1, min(s, 29) + 1)]
        out.append((True, ws_all, U_vec, L_vec, 0, 0))
    for d2 in range(1, c1 - 1):
        t_u2 = t_u + d2 * (n - 2 * c1 + d2 - 1)
        c2_ws = [t_u + j * (n - 2 * c1 + j - 1) for j in range(1, d2 + 1)]
        c2_pref = [0]
        for w in c2_ws:
            c2_pref.append(c2_pref[-1] + w)
        for c1_2 in range(1, c1 - d2):
            r2_2 = c1 - d2 - c1_2
            L_c1 = [1000000000] * 30
            L_c1[0] = 0
            for qc in range(1, min(c1, 29) + 1):
                if qc <= d2:
                    L_c1[qc] = c2_pref[qc]
                else:
                    rem_qc = qc - d2
                    best_ch = 1000000000
                    for q1 in range(max(0, rem_qc - r2_2), min(c1_2, rem_qc) + 1):
                        q2 = rem_qc - q1
                        val = dp[c1_2][q1] + fdp[r2_2][q2] + rem_qc * t_u2
                        if val < best_ch:
                            best_ch = val
                    L_c1[qc] = c2_pref[d2] + best_ch
            if r2_2 <= c1_2:
                c1_np_ws = list(c2_ws)
                for x in range(1, c1_2 + 1):
                    c1_np_ws.append(t_u2 + x * (n - 2 * c1_2 + x - 1))
                for x in range(1, r2_2 + 1):
                    c1_np_ws.append(t_u2 + x * (n - 2 * r2_2 + x - 1))
            else:
                c1_np_ws = None
            if c1_np_ws is None:
                _u_ref_mid = deep_U_vec(n, chain_ws + c2_ws, c1_2, r2_2, t_u2, 30)
            for r2_ws, r2_pref in r2_precomp:
                if c1_np_ws is not None:
                    ws_all = chain_ws + r2_ws + c1_np_ws
                    ws_all.sort(reverse=True)
                    U_vec = [0] + [sum(ws_all[:a]) for a in range(1, min(s, 30) + 1)]
                else:
                    U_vec = max_plus_conv(_u_ref_mid, ws_to_U_vec(r2_ws, 30), 30)
                L_vec = [1000000000] * 30
                L_vec[0] = 0
                for q in range(1, min(s, 29) + 1):
                    if q <= d:
                        L_vec[q] = chain_pref[q]
                    else:
                        rem_q = q - d
                        best_sub = 1000000000
                        for qr in range(max(0, rem_q - c1), min(r2, rem_q) + 1):
                            qc = rem_q - qr
                            val = chain_pref[d] + r2_pref[qr] + L_c1[qc]
                            if val < best_sub:
                                best_sub = val
                        L_vec[q] = best_sub
                out.append((False, None, U_vec, L_vec, d2, c1_2))
    return out


def top29_merge(a, b):
    res = []
    ia = 0
    ib = 0
    la = len(a)
    lb = len(b)
    while len(res) < 30 and (ia < la or ib < lb):
        if ib >= lb or (ia < la and a[ia] >= b[ib]):
            res.append(a[ia])
            ia = ia + 1
        else:
            res.append(b[ib])
            ib = ib + 1
    return res


def bot28_merge(a, b):
    res = []
    ia = 0
    ib = 0
    la = len(a)
    lb = len(b)
    while len(res) < 29 and (ia < la or ib < lb):
        if ib >= lb or (ia < la and a[ia] <= b[ib]):
            res.append(a[ia])
            ia = ia + 1
        else:
            res.append(b[ib])
            ib = ib + 1
    return res


def spider_d30(a, b, c):
    n = a + b + c + 1
    weights = [0]
    for L in (a, b, c):
        for d in range(1, L + 1):
            weights.append(d * (n - 2 * L + d - 1))
    weights.sort()
    return sum(weights[-30:]) - sum(weights[:30])


def ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    counts = {
        "floats": 0,
        "float_calls": 0,
        "asserts": 0,
        "divs": 0,
        "fdivs": 0,
        "evals": 0,
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            counts["floats"] = counts["floats"] + 1
        elif isinstance(node, ast.Assert):
            counts["asserts"] = counts["asserts"] + 1
        elif isinstance(node, ast.BinOp):
            if isinstance(node.op, ast.Div):
                counts["divs"] = counts["divs"] + 1
            elif isinstance(node.op, ast.FloorDiv):
                counts["fdivs"] = counts["fdivs"] + 1
        elif isinstance(node, ast.AugAssign):
            if isinstance(node.op, ast.Div):
                counts["divs"] = counts["divs"] + 1
            elif isinstance(node.op, ast.FloorDiv):
                counts["fdivs"] = counts["fdivs"] + 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "float":
                counts["float_calls"] = counts["float_calls"] + 1
            elif node.func.id in ("eval", "exec"):
                counts["evals"] = counts["evals"] + 1
    for k, v in counts.items():
        check(v == 0, f"AST violation {k}={v}")
    return counts


def main():
    ast_audit(os.path.abspath(__file__))
    checks = 0

    # 1. Path formula D29(P_n) and exact two-branch allocation identity for 58 <= n <= 165
    for n in range(60, 176):
        ts = []
        for u in range(n):
            s = 0
            for v in range(n):
                s = s + abs(u - v)
            ts.append(s)
        ts.sort()
        d29_direct = sum(ts[-30:]) - sum(ts[:30])
        d29p = D30_path(n)
        check(d29_direct == d29p, f"Path mismatch at n={n}")
        checks = checks + 1

        m, rem = divmod(n, 2)
        s2 = m - 1 if rem == 0 else m
        Lp = L_path(n)
        for a in range(30 - min(30, s2), min(30, m) + 1):
            b = 30 - a
            U = F(n, m, a) + F(n, s2, b)
            expected_diff = -(n - 30) * (a - 15) * (a - 15)
            check(U - Lp - d29p == expected_diff, f"Two-branch identity failed at n={n}, a={a}")
            checks = checks + 1

    # 2. Cross-check min_Sq_dp against all 1842 rooted trees of size 11 at n=58
    dp_global = {60: min_Sq_dp(30, 60)}
    fdp_global = {}
    dp60 = dp_global[60]
    rooted_count = 0
    for tr in gen_rooted_trees(11):
        rooted_count = rooted_count + 1
        ws = sorted(get_tildes(tr, 60, 0))
        for q in range(1, 12):
            check(sum(ws[:q]) >= dp60[11][q], f"DP bound violated at s=11, q={q}")
            checks = checks + 1

    # 2b. Decoupling threshold at n=115..109 and coupled Case 1 non-path verification for 58 <= n <= 114
    for n in range(122, 126):
        m, rem = divmod(n, 2)
        s2 = m - 1 if rem == 0 else m
        if n not in dp_global:
            dp_global[n] = min_Sq_dp(m, n)
        dp = dp_global[n]
        min_L = min(dp[m][q] + dp[s2][29 - q] for q in range(30))
        check(min_L >= L_path(n), f"Expected decoupled min_L == L_path at n={n}, got {min_L}")
        checks = checks + 1

    c1_worst = -1000000000
    for n in range(60, 122):
        m, rem = divmod(n, 2)
        s2 = m - 1 if rem == 0 else m
        d29p = D30_path(n)
        if n not in dp_global:
            dp_global[n] = min_Sq_dp(m, n)
        dp = dp_global[n]
        if n not in fdp_global:
            fdp_global[n] = forest_dp(m, dp)
        fdp = fdp_global[n]
        b1_dc = branch_bounds_dc(n, m, dp, fdp)
        b2_dc = branch_bounds_dc(n, s2, dp, fdp)
        p1_S = path_S_vec(n, m)
        p2_S = path_S_vec(n, s2)
        p1_U = [F(n, m, a) for a in range(31)]
        p2_U = [F(n, s2, b) for b in range(31)]
        p1_ws = [j * (n - 2 * m + j - 1) for j in range(1, m + 1)]
        p2_ws = [j * (n - 2 * s2 + j - 1) for j in range(1, s2 + 1)]
        ref1_cache = {}
        ref2_cache = {}
        ref1_env_cache = {}
        ref2_env_cache = {}
        t3_1_cache = {}
        t3_2_cache = {}
        t3_1_env_cache = {}
        t3_2_env_cache = {}
        f4_1_cache = {}
        f4_2_cache = {}

        for d, c1, U1, L1 in b1_dc:
            v = disjoint_gap_lt(m, U1, L1, s2, p2_U, p2_S, d29p) - d29p
            if v >= 0:
                if (d, c1) not in ref1_cache:
                    ref1_cache[(d, c1)] = refined_bounds_for_dc(n, m, d, c1, dp, fdp)
                for is_conc, ws1, U1r, L1r, d2, c1_2 in ref1_cache[(d, c1)]:
                    if is_conc:
                        all_ws = sorted([0] + ws1 + p2_ws)
                        vr = sum(all_ws[-30:]) - sum(all_ws[:30]) - d29p
                        check(vr < 0, f"Refined Case1 B1np failed at n={n}, d={d}, c1={c1}: {vr}")
                        if vr > c1_worst:
                            c1_worst = vr
                        checks = checks + 1
                    else:
                        vr = disjoint_gap_lt(m, U1r, L1r, s2, p2_U, p2_S, d29p) - d29p
                        if vr >= 0:
                            k1 = (d, c1, d2, c1_2)
                            if k1 not in t3_1_cache:
                                t3_1_cache[k1] = third_level_split(n, m, d, c1, d2, c1_2, dp, fdp)
                            for ic3, ws3, U3, L3, d3, c1_3 in t3_1_cache[k1]:
                                if ic3:
                                    all_ws = sorted([0] + ws3 + p2_ws)
                                    v3 = sum(all_ws[-30:]) - sum(all_ws[:30]) - d29p
                                    check(v3 < 0, f"3rd-level Case1 B1np failed at n={n}: {v3}")
                                    if v3 > c1_worst:
                                        c1_worst = v3
                                    checks = checks + 1
                                else:
                                    v3 = disjoint_gap_lt(m, U3, L3, s2, p2_U, p2_S, d29p) - d29p
                                    if v3 >= 0:
                                        for ic4, ws4, U4, L4 in fourth_level_split(n, m, d, c1, d2, c1_2, d3, c1_3, dp, fdp):
                                            if ic4:
                                                all_ws = sorted([0] + ws4 + p2_ws)
                                                v4 = sum(all_ws[-30:]) - sum(all_ws[:30]) - d29p
                                            else:
                                                v4 = disjoint_gap_lt(m, U4, L4, s2, p2_U, p2_S, d29p) - d29p
                                            check(v4 < 0, f"4th-level Case1 B1np failed at n={n}: {v4}")
                                            if v4 > c1_worst:
                                                c1_worst = v4
                                            checks = checks + 1
                                    else:
                                        if v3 > c1_worst:
                                            c1_worst = v3
                                        checks = checks + 1
                        else:
                            if vr > c1_worst:
                                c1_worst = vr
                            checks = checks + 1
            else:
                if v > c1_worst:
                    c1_worst = v
                checks = checks + 1
        for d, c1, U2, L2 in b2_dc:
            v = disjoint_gap_lt(m, p1_U, p1_S, s2, U2, L2, d29p) - d29p
            if v >= 0:
                if (d, c1) not in ref2_cache:
                    ref2_cache[(d, c1)] = refined_bounds_for_dc(n, s2, d, c1, dp, fdp)
                for is_conc, ws2, U2r, L2r, d2, c1_2 in ref2_cache[(d, c1)]:
                    if is_conc:
                        all_ws = sorted([0] + p1_ws + ws2)
                        vr = sum(all_ws[-30:]) - sum(all_ws[:30]) - d29p
                        check(vr < 0, f"Refined Case1 B2np failed at n={n}, d={d}, c1={c1}: {vr}")
                        if vr > c1_worst:
                            c1_worst = vr
                        checks = checks + 1
                    else:
                        vr = disjoint_gap_lt(m, p1_U, p1_S, s2, U2r, L2r, d29p) - d29p
                        if vr >= 0:
                            k2 = (d, c1, d2, c1_2)
                            if k2 not in t3_2_cache:
                                t3_2_cache[k2] = third_level_split(n, s2, d, c1, d2, c1_2, dp, fdp)
                            for ic3, ws3, U3, L3, d3, c1_3 in t3_2_cache[k2]:
                                if ic3:
                                    all_ws = sorted([0] + p1_ws + ws3)
                                    v3 = sum(all_ws[-30:]) - sum(all_ws[:30]) - d29p
                                    check(v3 < 0, f"3rd-level Case1 B2np failed at n={n}: {v3}")
                                    if v3 > c1_worst:
                                        c1_worst = v3
                                    checks = checks + 1
                                else:
                                    v3 = disjoint_gap_lt(m, p1_U, p1_S, s2, U3, L3, d29p) - d29p
                                    if v3 >= 0:
                                        for ic4, ws4, U4, L4 in fourth_level_split(n, s2, d, c1, d2, c1_2, d3, c1_3, dp, fdp):
                                            if ic4:
                                                all_ws = sorted([0] + p1_ws + ws4)
                                                v4 = sum(all_ws[-30:]) - sum(all_ws[:30]) - d29p
                                            else:
                                                v4 = disjoint_gap_lt(m, p1_U, p1_S, s2, U4, L4, d29p) - d29p
                                            check(v4 < 0, f"4th-level Case1 B2np failed at n={n}: {v4}")
                                            if v4 > c1_worst:
                                                c1_worst = v4
                                            checks = checks + 1
                                    else:
                                        if v3 > c1_worst:
                                            c1_worst = v3
                                        checks = checks + 1
                        else:
                            if vr > c1_worst:
                                c1_worst = vr
                            checks = checks + 1
            else:
                if v > c1_worst:
                    c1_worst = v
                checks = checks + 1
        B1_U_env = [max(it[2][a] for it in b1_dc) for a in range(min(m, 30) + 1)]
        B1_L_env = [min(it[3][q] for it in b1_dc) for q in range(min(m, 29) + 1)]
        B2_U_env = [max(it[2][a] for it in b2_dc) for a in range(min(s2, 30) + 1)]
        B2_L_env = [min(it[3][q] for it in b2_dc) for q in range(min(s2, 29) + 1)]
        b1_act = []
        for it1 in b1_dc:
            mu = max(it1[2][a] + B2_U_env[30 - a] for a in range(max(0, 30 - s2), min(30, m) + 1))
            ml = min(it1[3][q] + B2_L_env[29 - q] for q in range(max(0, 29 - s2), min(29, m) + 1))
            if mu - ml < d29p:
                if mu - ml - d29p > c1_worst:
                    c1_worst = mu - ml - d29p
                checks = checks + 1
            else:
                b1_act.append(it1)
        b2_act = []
        if b1_act:
            for it2 in b2_dc:
                mu = max(B1_U_env[a] + it2[2][30 - a] for a in range(max(0, 30 - s2), min(30, m) + 1))
                ml = min(B1_L_env[q] + it2[3][29 - q] for q in range(max(0, 29 - s2), min(29, m) + 1))
                if mu - ml < d29p:
                    if mu - ml - d29p > c1_worst:
                        c1_worst = mu - ml - d29p
                    checks = checks + 1
                else:
                    b2_act.append(it2)
        for d1, c1_1, U1, L1 in b1_act:
            for d2, c1_2, U2, L2 in b2_act:
                max_u = max(U1[a] + U2[30 - a] for a in range(max(0, 30 - s2), min(30, m) + 1))
                min_l = min(L1[q] + L2[29 - q] for q in range(max(0, 29 - s2), min(29, m) + 1))
                if max_u - min_l < d29p:
                    checks = checks + 1
                    if max_u - min_l - d29p > c1_worst:
                        c1_worst = max_u - min_l - d29p
                    continue
                v = disjoint_gap_lt(m, U1, L1, s2, U2, L2, d29p) - d29p
                if v >= 0:
                    if m - d1 - c1_1 <= 5:
                        if (d1, c1_1) not in ref1_cache:
                            ref1_cache[(d1, c1_1)] = refined_bounds_for_dc(n, m, d1, c1_1, dp, fdp)
                        list1 = ref1_cache[(d1, c1_1)]
                    else:
                        list1 = [(False, None, U1, L1, 0, 0)]
                    if s2 - d2 - c1_2 <= 5:
                        if (d2, c1_2) not in ref2_cache:
                            ref2_cache[(d2, c1_2)] = refined_bounds_for_dc(n, s2, d2, c1_2, dp, fdp)
                        list2 = ref2_cache[(d2, c1_2)]
                    else:
                        list2 = [(False, None, U2, L2, 0, 0)]
                    if m - d1 - c1_1 <= 5:
                        if (d1, c1_1) not in ref1_env_cache:
                            ref1_env_cache[(d1, c1_1)] = (env_max(list1, 2), env_min(list1, 3))
                        U1_env, L1_env = ref1_env_cache[(d1, c1_1)]
                    else:
                        U1_env, L1_env = U1, L1
                    if s2 - d2 - c1_2 <= 5:
                        if (d2, c1_2) not in ref2_env_cache:
                            ref2_env_cache[(d2, c1_2)] = (env_max(list2, 2), env_min(list2, 3))
                        U2_env, L2_env = ref2_env_cache[(d2, c1_2)]
                    else:
                        U2_env, L2_env = U2, L2
                    list1_act = [it1 for it1 in list1 if disjoint_gap_lt(m, it1[2], it1[3], s2, U2_env, L2_env, d29p) >= d29p]
                    list2_act = [it2 for it2 in list2 if disjoint_gap_lt(m, U1_env, L1_env, s2, it2[2], it2[3], d29p) >= d29p] if list1_act else []
                    _alo = 30 - s2 if 30 > s2 else 0
                    _ahi = 30 if 30 < m else m
                    _qlo = 29 - s2 if 29 > s2 else 0
                    _qhi = 29 if 29 < m else m
                    _g1 = {}
                    for it in list1_act:
                        _g1.setdefault((it[0], it[4], it[5]), []).append(it)
                    _g2 = {}
                    for it in list2_act:
                        _g2.setdefault((it[0], it[4], it[5]), []).append(it)
                    _g1e = [(k, grp, env_max(grp, 2)[_alo:_ahi + 1], env_min(grp, 3)[_qlo:_qhi + 1], env_max(grp, 2), env_min(grp, 3)) for k, grp in _g1.items()]
                    _g2e = [(k, grp, env_max(grp, 2)[30 - _ahi:30 - _alo + 1][::-1], env_min(grp, 3)[29 - _qhi:29 - _qlo + 1][::-1], env_max(grp, 2), env_min(grp, 3)) for k, grp in _g2.items()]
                    for _k1, _grp1, _gu1s, _gl1s, _gU1, _gL1 in _g1e:
                        for _k2, _grp2, _gu2r, _gl2r, _gU2, _gL2 in _g2e:
                            if not (_k1[0] and _k2[0]):
                                _ggap = max(map(add, _gu1s, _gu2r)) - min(map(add, _gl1s, _gl2r))
                                if _ggap < d29p:
                                    _gv = _ggap - d29p
                                    if _gv > c1_worst:
                                        c1_worst = _gv
                                    checks = checks + len(_grp1) * len(_grp2)
                                    continue
                                _gdv = disjoint_gap(m, _gU1, _gL1, s2, _gU2, _gL2) - d29p
                                if _gdv < 0:
                                    if _gdv > c1_worst:
                                        c1_worst = _gdv
                                    checks = checks + len(_grp1) * len(_grp2)
                                    continue
                            for ic1, ws1, U1r, L1r, d2_1, c1_2_1 in _grp1:
                                _u1s = U1r[_alo:_ahi + 1]
                                _l1s = L1r[_qlo:_qhi + 1]
                                for ic2, ws2, U2r, L2r, d2_2, c1_2_2 in _grp2:
                                    _u2r = U2r[30 - _ahi:30 - _alo + 1][::-1]
                                    _l2r = L2r[29 - _qhi:29 - _qlo + 1][::-1]
                                    if ic1 and ic2:
                                        all_ws = sorted([0] + ws1 + ws2)
                                        vr = sum(all_ws[-30:]) - sum(all_ws[:30]) - d29p
                                        check(vr < 0, f"Refined Case1 bothnp failed at n={n}: {vr}")
                                        if vr > c1_worst:
                                            c1_worst = vr
                                        checks = checks + 1
                                    else:
                                        _gap = max(map(add, _u1s, _u2r)) - min(map(add, _l1s, _l2r))
                                        if _gap < d29p:
                                            vr = _gap - d29p
                                        else:
                                            vr = disjoint_gap(m, U1r, L1r, s2, U2r, L2r) - d29p
                                        if vr >= 0:
                                            if not ic1 and d2_1 > 0 and m - d1 - c1_1 <= 5 and c1_1 - d2_1 - c1_2_1 <= 5:
                                                k1 = (d1, c1_1, d2_1, c1_2_1)
                                                if k1 not in t3_1_cache:
                                                    t3_1_cache[k1] = third_level_split(n, m, d1, c1_1, d2_1, c1_2_1, dp, fdp)
                                                sub1 = t3_1_cache[k1]
                                            else:
                                                sub1 = [(ic1, ws1, U1r, L1r, 0, 0)]
                                            if not ic2 and d2_2 > 0 and s2 - d2 - c1_2 <= 5 and c1_2 - d2_2 - c1_2_2 <= 5:
                                                k2 = (d2, c1_2, d2_2, c1_2_2)
                                                if k2 not in t3_2_cache:
                                                    t3_2_cache[k2] = third_level_split(n, s2, d2, c1_2, d2_2, c1_2_2, dp, fdp)
                                                sub2 = t3_2_cache[k2]
                                            else:
                                                sub2 = [(ic2, ws2, U2r, L2r, 0, 0)]
                                            if not ic1 and d2_1 > 0 and m - d1 - c1_1 <= 5 and c1_1 - d2_1 - c1_2_1 <= 5:
                                                if k1 not in t3_1_env_cache:
                                                    t3_1_env_cache[k1] = (env_max(sub1, 2), env_min(sub1, 3))
                                                sU1e, sL1e = t3_1_env_cache[k1]
                                            else:
                                                sU1e, sL1e = U1r, L1r
                                            if not ic2 and d2_2 > 0 and s2 - d2 - c1_2 <= 5 and c1_2 - d2_2 - c1_2_2 <= 5:
                                                if k2 not in t3_2_env_cache:
                                                    t3_2_env_cache[k2] = (env_max(sub2, 2), env_min(sub2, 3))
                                                sU2e, sL2e = t3_2_env_cache[k2]
                                            else:
                                                sU2e, sL2e = U2r, L2r
                                            sub1_a = [it for it in sub1 if disjoint_gap_lt(m, it[2], it[3], s2, sU2e, sL2e, d29p) >= d29p]
                                            sub2_a = [it for it in sub2 if disjoint_gap_lt(m, sU1e, sL1e, s2, it[2], it[3], d29p) >= d29p] if sub1_a else []
                                            for s_ic1, s_ws1, s_U1, s_L1, d3_1, c1_3_1 in sub1_a:
                                                for s_ic2, s_ws2, s_U2, s_L2, d3_2, c1_3_2 in sub2_a:
                                                    if s_ic1 and s_ic2:
                                                        all_ws = sorted([0] + s_ws1 + s_ws2)
                                                        v3 = sum(all_ws[-30:]) - sum(all_ws[:30]) - d29p
                                                        check(v3 < 0, f"3rd-level Case1 bothnp failed at n={n}: {v3}")
                                                        if v3 > c1_worst:
                                                            c1_worst = v3
                                                        checks = checks + 1
                                                    else:
                                                        v3 = disjoint_gap_lt(m, s_U1, s_L1, s2, s_U2, s_L2, d29p) - d29p
                                                        if v3 >= 0:
                                                            if not s_ic1 and d3_1 > 0 and m - d1 - c1_1 <= 5 and c1_1 - d2_1 - c1_2_1 <= 5 and c1_2_1 - d3_1 - c1_3_1 <= 5:
                                                                fk1 = (d1, c1_1, d2_1, c1_2_1, d3_1, c1_3_1)
                                                                if fk1 not in f4_1_cache:
                                                                    f4_1_cache[fk1] = fourth_level_split(n, m, d1, c1_1, d2_1, c1_2_1, d3_1, c1_3_1, dp, fdp)
                                                                f1 = f4_1_cache[fk1]
                                                            else:
                                                                f1 = [(s_ic1, s_ws1, s_U1, s_L1)]
                                                            if not s_ic2 and d3_2 > 0 and s2 - d2 - c1_2 <= 5 and c1_2 - d2_2 - c1_2_2 <= 5 and c1_2_2 - d3_2 - c1_3_2 <= 5:
                                                                fk2 = (d2, c1_2, d2_2, c1_2_2, d3_2, c1_3_2)
                                                                if fk2 not in f4_2_cache:
                                                                    f4_2_cache[fk2] = fourth_level_split(n, s2, d2, c1_2, d2_2, c1_2_2, d3_2, c1_3_2, dp, fdp)
                                                                f2 = f4_2_cache[fk2]
                                                            else:
                                                                f2 = [(s_ic2, s_ws2, s_U2, s_L2)]
                                                            for ic4_1, ws4_1, U4_1, L4_1 in f1:
                                                                for ic4_2, ws4_2, U4_2, L4_2 in f2:
                                                                    if ic4_1 and ic4_2:
                                                                        all_ws = sorted([0] + ws4_1 + ws4_2)
                                                                        v4 = sum(all_ws[-30:]) - sum(all_ws[:30]) - d29p
                                                                    else:
                                                                        v4 = disjoint_gap_lt(m, U4_1, L4_1, s2, U4_2, L4_2, d29p) - d29p
                                                                    check(v4 < 0, f"4th-level Case1 bothnp failed at n={n}: {v4}")
                                                                    if v4 > c1_worst:
                                                                        c1_worst = v4
                                                                    checks = checks + 1
                                                        else:
                                                            if v3 > c1_worst:
                                                                c1_worst = v3
                                                            checks = checks + 1
                                        else:
                                            if vr > c1_worst:
                                                c1_worst = vr
                                            checks = checks + 1
                else:
                    if v > c1_worst:
                        c1_worst = v
                    checks = checks + 1

    # 3. Prefix-pruned discrete-concavity scan for 58 <= n <= 165
    st = {"tight": 0, "pruned": 0, "leaves": 0, "worst_margin": -1000000000, "checks": checks, "spiders": 0}
    decoupled_cnt = 0
    disj_cnt = 0
    coupled_cases = []
    max_tight_n = 0

    for n in range(60, 176):
        m, rem = divmod(n, 2)
        d29p = D30_path(n)
        path_bs = (m, m - 1) if rem == 0 else (m, m)
        marg = [[(s - j) * (n - s - j - 1) for j in range(min(30, s))] for s in range(m + 1)]
        lb_w = [branch_lower_weights_29(n, s) for s in range(m + 1)]
        if n not in dp_global:
            dp_global[n] = min_Sq_dp(m, n)
        dp = dp_global[n]
        db_cache = {}

        def dfs(rem_sum, max_s, prefix, u_list, l_list):
            nonlocal decoupled_cnt, disj_cnt, max_tight_n
            if rem_sum == 0:
                st["leaves"] = st["leaves"] + 1
                if prefix == path_bs:
                    return
                max_U = sum(u_list[:30])
                min_L_lb = sum(l_list[:29])
                st["checks"] = st["checks"] + 1
                if max_U - min_L_lb < d29p:
                    return
                st["tight"] = st["tight"] + 1
                if n > max_tight_n:
                    max_tight_n = n
                if len(prefix) == 3:
                    st["spiders"] = st["spiders"] + 1
                min_L = exact_min_L_branches(n, prefix, dp)
                margin = max_U - min_L - d29p
                if margin < 0:
                    decoupled_cnt = decoupled_cnt + 1
                    if margin > st["worst_margin"]:
                        st["worst_margin"] = margin
                else:
                    m_disj = disjoint_branch_dp_margin(n, prefix, dp, db_cache)
                    if m_disj < 0:
                        disj_cnt = disj_cnt + 1
                        if m_disj > st["worst_margin"]:
                            st["worst_margin"] = m_disj
                    else:
                        coupled_cases.append((n, prefix))
                return
            hi = min(rem_sum, max_s)
            for s in range(hi, 0, -1):
                nxt_u = top29_merge(u_list, marg[s])
                nxt_l = bot28_merge(l_list, lb_w[s])
                rem2 = rem_sum - s
                if rem2 == 0:
                    dfs(0, s, prefix + (s,), nxt_u, nxt_l)
                else:
                    hi_rem = min(s, rem2)
                    max_rem_m = hi_rem * (n - hi_rem - 1)
                    ub_u_list = top29_merge(nxt_u, [max_rem_m] * min(30, rem2))
                    ub_U = sum(ub_u_list[:30])
                    min_rem_w = n - 2 * hi_rem
                    lb_l_list = bot28_merge(nxt_l, [min_rem_w] * min(29, rem2))
                    lb_L = sum(lb_l_list[:29])
                    st["checks"] = st["checks"] + 1
                    if ub_U - lb_L < d29p:
                        st["pruned"] = st["pruned"] + 1
                    else:
                        dfs(rem2, s, prefix + (s,), nxt_u, nxt_l)

        dfs(n - 1, m, (), [], [])

    # Close remaining Case 2 configurations with coupled (d, c_1) + two/three-level refinement
    dp_cache = dp_global
    fdp_cache = fdp_global
    tail_cache = {}
    b_cache = {}
    t3_cache = {}
    f4_cache = {}
    T2_b2_cache = {}
    env1_c2_cache = {}
    env2_c2_cache = {}
    senv1_c2_cache = {}
    senv2_c2_cache = {}
    c2_coupled_worst = -1000000000
    for n, bs in coupled_cases:
        if n not in dp_cache:
            m = divmod(n, 2)[0]
            dp_cache[n] = min_Sq_dp(m, n)
            fdp_cache[n] = forest_dp(m, dp_cache[n])
        dp = dp_cache[n]
        fdp = fdp_cache[n]
        s1, s2, rest = bs[0], bs[1], bs[2:]
        d29p = D30_path(n)
        if (n, rest) not in tail_cache:
            tail_tab = tail_disjoint_dp(n, rest, dp)
            tail_pts = [(at, qt, tail_tab[at][qt]) for at in range(31) for qt in range(30) if tail_tab[at][qt] > -100000000]
            tail_U, tail_L = tail_decoupled_UL(n, rest, dp)
            tail_cache[(n, rest)] = (tail_pts, tail_U, tail_L)
        tail_pts, tail_U, tail_L = tail_cache[(n, rest)]
        if (n, s1) not in b_cache:
            b_cache[(n, s1)] = branch_bounds_dc(n, s1, dp, fdp)
        if (n, s2) not in b_cache:
            b_cache[(n, s2)] = branch_bounds_dc(n, s2, dp, fdp)
        b1_dc = b_cache[(n, s1)]
        b2_dc = b_cache[(n, s2)]
        p1_U = [F(n, s1, a) for a in range(min(s1, 30) + 1)]
        p2_U = [F(n, s2, a) for a in range(min(s2, 30) + 1)]
        p1_S = path_S_vec(n, s1)
        p2_S = path_S_vec(n, s2)
        T2_p2 = make_T2(s2, p2_U, p2_S, tail_pts)

        def make_t2_uv(U, L, cap_a1=30, cap_q1=29):
            u2tr = [-1000000000] * (cap_a1 + 1)
            for a1 in range(cap_a1 + 1):
                lim_a2 = 30 - a1
                if s2 < lim_a2:
                    lim_a2 = s2
                best_u = -1000000000
                for a2 in range(lim_a2 + 1):
                    val_u = U[a2] + tail_U[30 - a1 - a2]
                    if val_u > best_u:
                        best_u = val_u
                u2tr[a1] = best_u
            l2tr = [1000000000] * (cap_q1 + 1)
            for q1 in range(cap_q1 + 1):
                lim_q2 = 29 - q1
                if s2 < lim_q2:
                    lim_q2 = s2
                best_l = 1000000000
                for q2 in range(lim_q2 + 1):
                    val_l = L[q2] + tail_L[29 - q1 - q2]
                    if val_l < best_l:
                        best_l = val_l
                l2tr[q1] = best_l
            return u2tr, l2tr

        if (n, s2, rest) not in T2_b2_cache:
            T2_b2_cache[(n, s2, rest)] = [[d2, c1_2, U2, L2, None, *make_t2_uv(U2, L2, 30, 29)] for d2, c1_2, U2, L2 in b2_dc]
        T2_b2 = T2_b2_cache[(n, s2, rest)]
        ref1_c2 = {}
        ref2_c2 = {}
        T2_ref_c2 = {}
        T2_t3_c2 = {}
        T2_f4_c2 = {}

        w_bs = -1000000000
        vp = eval_with_T2(s1, p1_U, p1_S, T2_p2) - d29p
        if vp >= 0:
            p1_ws = [j * (n - 2 * s1 + j - 1) for j in range(1, s1 + 1)]
            p2_ws = [j * (n - 2 * s2 + j - 1) for j in range(1, s2 + 1)]
            rest_opts = [[]]
            for r in rest:
                if r == 1:
                    rest_opts = [o + [n - 2] for o in rest_opts]
                else:
                    rest_opts = [o + [n - 4, 2 * n - 6] for o in rest_opts] + [o + [n - 2, n - 2] for o in rest_opts]
            for r_ws in rest_opts:
                all_ws = sorted([0] + p1_ws + p2_ws + r_ws)
                vr = sum(all_ws[-30:]) - sum(all_ws[:30]) - d29p
                if vr > w_bs:
                    w_bs = vr
        else:
            if vp > w_bs:
                w_bs = vp

        for d1, c1_1, U1, L1 in b1_dc:
            v = eval_with_T2(s1, U1, L1, T2_p2) - d29p
            if v >= 0:
                if (d1, c1_1) not in ref1_c2:
                    ref1_c2[(d1, c1_1)] = refined_bounds_for_dc(n, s1, d1, c1_1, dp, fdp)
                for ic1, ws1, U1r, L1r, d2_1, c1_2_1 in ref1_c2[(d1, c1_1)]:
                    if ic1 and all(r == 1 for r in rest):
                        p2_ws = [j * (n - 2 * s2 + j - 1) for j in range(1, s2 + 1)]
                        all_ws = sorted([0] + ws1 + p2_ws + [n - 2] * len(rest))
                        vr = sum(all_ws[-30:]) - sum(all_ws[:30]) - d29p
                        if vr > w_bs:
                            w_bs = vr
                    else:
                        vr = eval_with_T2(s1, U1r, L1r, T2_p2) - d29p
                        if vr >= 0 and not ic1 and s1 - d1 - c1_1 <= 5 and c1_1 - d2_1 - c1_2_1 <= 5:
                            p2_ws = [j * (n - 2 * s2 + j - 1) for j in range(1, s2 + 1)]
                            k1 = (n, s1, d1, c1_1, d2_1, c1_2_1)
                            if k1 not in t3_cache:
                                t3_cache[k1] = third_level_split(n, s1, d1, c1_1, d2_1, c1_2_1, dp, fdp)
                            for ic3, ws3, U3, L3, d3_1, c1_3_1 in t3_cache[k1]:
                                if ic3 and all(r == 1 for r in rest):
                                    all_ws = sorted([0] + ws3 + p2_ws + [n - 2] * len(rest))
                                    v3 = sum(all_ws[-30:]) - sum(all_ws[:30]) - d29p
                                    if v3 > w_bs:
                                        w_bs = v3
                                else:
                                    v3 = eval_with_T2(s1, U3, L3, T2_p2) - d29p
                                    if v3 >= 0 and not ic3 and d3_1 > 0 and s1 - d1 - c1_1 <= 5 and c1_1 - d2_1 - c1_2_1 <= 5 and c1_2_1 - d3_1 - c1_3_1 <= 5:
                                        fk1 = (n, s1, d1, c1_1, d2_1, c1_2_1, d3_1, c1_3_1)
                                        if fk1 not in f4_cache:
                                            f4_cache[fk1] = fourth_level_split(n, s1, d1, c1_1, d2_1, c1_2_1, d3_1, c1_3_1, dp, fdp)
                                        for ic4, ws4, U4, L4 in f4_cache[fk1]:
                                            if ic4 and all(r == 1 for r in rest):
                                                all_ws = sorted([0] + ws4 + p2_ws + [n - 2] * len(rest))
                                                v4 = sum(all_ws[-30:]) - sum(all_ws[:30]) - d29p
                                            else:
                                                v4 = eval_with_T2(s1, U4, L4, T2_p2) - d29p
                                            if v4 > w_bs:
                                                w_bs = v4
                                    else:
                                        if v3 > w_bs:
                                            w_bs = v3
                        else:
                            if vr > w_bs:
                                w_bs = vr
            else:
                if v > w_bs:
                    w_bs = v

        for row_b2 in T2_b2:
            d2, c1_2, U2, L2, T2_np, u2t, l2t = row_b2
            mu0 = max(p1_U[a1] + u2t[a1] for a1 in range(min(s1, 30) + 1))
            ml0 = min(p1_S[q1] + l2t[q1] for q1 in range(min(s1, 29) + 1))
            if mu0 - ml0 < d29p:
                if mu0 - ml0 - d29p > w_bs:
                    w_bs = mu0 - ml0 - d29p
                continue
            if T2_np is None:
                T2_np = make_T2(s2, U2, L2, tail_pts)
                row_b2[4] = T2_np
            v = eval_with_T2(s1, p1_U, p1_S, T2_np) - d29p
            if v >= 0:
                if (d2, c1_2) not in ref2_c2:
                    ref2_c2[(d2, c1_2)] = refined_bounds_for_dc(n, s2, d2, c1_2, dp, fdp)
                if (d2, c1_2) not in T2_ref_c2:
                    T2_ref_c2[(d2, c1_2)] = [[ic2, ws2, U2r, L2r, d2_2, c1_2_2, None, *make_t2_uv(U2r, L2r)] for ic2, ws2, U2r, L2r, d2_2, c1_2_2 in ref2_c2[(d2, c1_2)]]
                for row2 in T2_ref_c2[(d2, c1_2)]:
                    ic2, ws2, U2r, L2r, d2_2, c1_2_2, T2_r, u2tr, l2tr = row2
                    if ic2 and all(r == 1 for r in rest):
                        p1_ws = [j * (n - 2 * s1 + j - 1) for j in range(1, s1 + 1)]
                        all_ws = sorted([0] + p1_ws + ws2 + [n - 2] * len(rest))
                        vr = sum(all_ws[-30:]) - sum(all_ws[:30]) - d29p
                        if vr > w_bs:
                            w_bs = vr
                    else:
                        mu = max(p1_U[a1] + u2tr[a1] for a1 in range(min(s1, 30) + 1))
                        ml = min(p1_S[q1] + l2tr[q1] for q1 in range(min(s1, 29) + 1))
                        if mu - ml < d29p:
                            vr = mu - ml - d29p
                        else:
                            if T2_r is None:
                                T2_r = make_T2(s2, U2r, L2r, tail_pts)
                                row2[6] = T2_r
                            vr = eval_with_T2(s1, p1_U, p1_S, T2_r) - d29p
                        if vr >= 0 and not ic2 and s2 - d2 - c1_2 <= 5 and c1_2 - d2_2 - c1_2_2 <= 5:
                            p1_ws = [j * (n - 2 * s1 + j - 1) for j in range(1, s1 + 1)]
                            k2 = (n, s2, d2, c1_2, d2_2, c1_2_2)
                            if k2 not in t3_cache:
                                t3_cache[k2] = third_level_split(n, s2, d2, c1_2, d2_2, c1_2_2, dp, fdp)
                            if k2 not in T2_t3_c2:
                                T2_t3_c2[k2] = [[s_ic2, s_ws2, s_U2, s_L2, d3_2, c1_3_2, None, *make_t2_uv(s_U2, s_L2)] for s_ic2, s_ws2, s_U2, s_L2, d3_2, c1_3_2 in t3_cache[k2]]
                            for r3 in T2_t3_c2[k2]:
                                ic3, ws3, U3, L3, d3_2, c1_3_2, T2_3, u2t3, l2t3 = r3
                                if ic3 and all(r == 1 for r in rest):
                                    all_ws = sorted([0] + p1_ws + ws3 + [n - 2] * len(rest))
                                    v3 = sum(all_ws[-30:]) - sum(all_ws[:30]) - d29p
                                    if v3 > w_bs:
                                        w_bs = v3
                                else:
                                    mu3 = max(p1_U[a1] + u2t3[a1] for a1 in range(min(s1, 30) + 1))
                                    ml3 = min(p1_S[q1] + l2t3[q1] for q1 in range(min(s1, 29) + 1))
                                    if mu3 - ml3 < d29p:
                                        v3 = mu3 - ml3 - d29p
                                    else:
                                        if T2_3 is None:
                                            T2_3 = make_T2(s2, U3, L3, tail_pts)
                                            r3[6] = T2_3
                                        v3 = eval_with_T2(s1, p1_U, p1_S, T2_3) - d29p
                                    if v3 >= 0 and not ic3 and d3_2 > 0 and s2 - d2 - c1_2 <= 5 and c1_2 - d2_2 - c1_2_2 <= 5 and c1_2_2 - d3_2 - c1_3_2 <= 5:
                                        fk2 = (n, s2, d2, c1_2, d2_2, c1_2_2, d3_2, c1_3_2)
                                        if fk2 not in f4_cache:
                                            f4_cache[fk2] = fourth_level_split(n, s2, d2, c1_2, d2_2, c1_2_2, d3_2, c1_3_2, dp, fdp)
                                        if fk2 not in T2_f4_c2:
                                            T2_f4_c2[fk2] = [[ic4, ws4, U4, L4, None, *make_t2_uv(U4, L4)] for ic4, ws4, U4, L4 in f4_cache[fk2]]
                                        for r4 in T2_f4_c2[fk2]:
                                            ic4, ws4, U4, L4, T2_4, u2t4, l2t4 = r4
                                            if ic4 and all(r == 1 for r in rest):
                                                all_ws = sorted([0] + p1_ws + ws4 + [n - 2] * len(rest))
                                                v4 = sum(all_ws[-30:]) - sum(all_ws[:30]) - d29p
                                            else:
                                                mu4 = max(p1_U[a1] + u2t4[a1] for a1 in range(min(s1, 30) + 1))
                                                ml4 = min(p1_S[q1] + l2t4[q1] for q1 in range(min(s1, 29) + 1))
                                                if mu4 - ml4 < d29p:
                                                    v4 = mu4 - ml4 - d29p
                                                else:
                                                    if T2_4 is None:
                                                        T2_4 = make_T2(s2, U4, L4, tail_pts)
                                                        r4[4] = T2_4
                                                    v4 = eval_with_T2(s1, p1_U, p1_S, T2_4) - d29p
                                            if v4 > w_bs:
                                                w_bs = v4
                                    else:
                                        if v3 > w_bs:
                                            w_bs = v3
                        else:
                            if vr > w_bs:
                                w_bs = vr
            else:
                if v > w_bs:
                    w_bs = v

        B1_U_env = [max(it[2][a] for it in b1_dc) for a in range(min(s1, 30) + 1)]
        B1_L_env = [min(it[3][q] for it in b1_dc) for q in range(min(s1, 29) + 1)]
        B2_u_env = [max(it[5][a1] for it in T2_b2) for a1 in range(min(s1, 30) + 1)]
        B2_l_env = [min(it[6][q1] for it in T2_b2) for q1 in range(min(s1, 29) + 1)]
        b1_act = []
        for it1 in b1_dc:
            mu = max(it1[2][a1] + B2_u_env[a1] for a1 in range(min(s1, 30) + 1))
            ml = min(it1[3][q1] + B2_l_env[q1] for q1 in range(min(s1, 29) + 1))
            if mu - ml < d29p:
                if mu - ml - d29p > w_bs:
                    w_bs = mu - ml - d29p
            else:
                b1_act.append(it1)
        b2_act = []
        if b1_act:
            for it2 in T2_b2:
                mu = max(B1_U_env[a1] + it2[5][a1] for a1 in range(min(s1, 30) + 1))
                ml = min(B1_L_env[q1] + it2[6][q1] for q1 in range(min(s1, 29) + 1))
                if mu - ml < d29p:
                    if mu - ml - d29p > w_bs:
                        w_bs = mu - ml - d29p
                else:
                    b2_act.append(it2)
        for d1, c1_1, U1, L1 in b1_act:
            for row_b2 in b2_act:
                d2, c1_2, U2, L2, T2_np, u2t, l2t = row_b2
                max_u = max(map(add, U1[:min(s1, 30) + 1], u2t[:min(s1, 30) + 1]))
                min_l = min(map(add, L1[:min(s1, 29) + 1], l2t[:min(s1, 29) + 1]))
                if max_u - min_l < d29p:
                    if max_u - min_l - d29p > w_bs:
                        w_bs = max_u - min_l - d29p
                    continue
                if T2_np is None:
                    T2_np = make_T2(s2, U2, L2, tail_pts)
                    row_b2[4] = T2_np
                v = eval_with_T2(s1, U1, L1, T2_np) - d29p
                if v >= 0:
                    if s1 - d1 - c1_1 <= 5:
                        if (d1, c1_1) not in ref1_c2:
                            ref1_c2[(d1, c1_1)] = refined_bounds_for_dc(n, s1, d1, c1_1, dp, fdp)
                        list1 = ref1_c2[(d1, c1_1)]
                    else:
                        list1 = [(False, None, U1, L1, 0, 0)]
                    if s2 - d2 - c1_2 <= 5:
                        if (d2, c1_2) not in ref2_c2:
                            ref2_c2[(d2, c1_2)] = refined_bounds_for_dc(n, s2, d2, c1_2, dp, fdp)
                        if (d2, c1_2) not in T2_ref_c2:
                            T2_ref_c2[(d2, c1_2)] = [[ic2, ws2, U2r, L2r, d2_2, c1_2_2, None, *make_t2_uv(U2r, L2r)] for ic2, ws2, U2r, L2r, d2_2, c1_2_2 in ref2_c2[(d2, c1_2)]]
                        list2 = T2_ref_c2[(d2, c1_2)]
                    else:
                        list2 = [[False, None, U2, L2, 0, 0, T2_np, u2t, l2t]]
                    if s1 - d1 - c1_1 <= 5:
                        ek1 = (n, s1, d1, c1_1)
                        if ek1 not in env1_c2_cache:
                            env1_c2_cache[ek1] = (env_max(list1, 2), env_min(list1, 3))
                        U1_env, L1_env = env1_c2_cache[ek1]
                    else:
                        U1_env, L1_env = U1, L1
                    if s2 - d2 - c1_2 <= 5:
                        ek2 = (n, s2, d2, c1_2, rest)
                        if ek2 not in env2_c2_cache:
                            env2_c2_cache[ek2] = (env_max(list2, 7), env_min(list2, 8))
                        u2_env, l2_env = env2_c2_cache[ek2]
                    else:
                        u2_env, l2_env = u2t, l2t
                    list1_act = [it1 for it1 in list1 if max(it1[2][a1] + u2_env[a1] for a1 in range(min(s1, 30) + 1)) - min(it1[3][q1] + l2_env[q1] for q1 in range(min(s1, 29) + 1)) >= d29p]
                    list2_act = [it2 for it2 in list2 if max(U1_env[a1] + it2[7][a1] for a1 in range(min(s1, 30) + 1)) - min(L1_env[q1] + it2[8][q1] for q1 in range(min(s1, 29) + 1)) >= d29p] if list1_act else []
                    for row2 in list2_act:
                        ic2, ws2, U2r, L2r, d2_2, c1_2_2, T2_r, u2tr, l2tr = row2
                        for ic1, ws1, U1r, L1r, d2_1, c1_2_1 in list1_act:
                            if ic1 and ic2 and all(r == 1 for r in rest):
                                all_ws = sorted([0] + ws1 + ws2 + [n - 2] * len(rest))
                                vr = sum(all_ws[-30:]) - sum(all_ws[:30]) - d29p
                                if vr > w_bs:
                                    w_bs = vr
                            else:
                                max_ur = max(map(add, U1r[:min(s1, 30) + 1], u2tr[:min(s1, 30) + 1]))
                                min_lr = min(map(add, L1r[:min(s1, 29) + 1], l2tr[:min(s1, 29) + 1]))
                                if max_ur - min_lr < d29p:
                                    if max_ur - min_lr - d29p > w_bs:
                                        w_bs = max_ur - min_lr - d29p
                                    continue
                                if T2_r is None:
                                    T2_r = make_T2(s2, U2r, L2r, tail_pts)
                                    row2[6] = T2_r
                                vr = eval_with_T2(s1, U1r, L1r, T2_r) - d29p
                                if vr >= 0:
                                    if not ic1 and d2_1 > 0 and s1 - d1 - c1_1 <= 5 and c1_1 - d2_1 - c1_2_1 <= 5:
                                        k1 = (n, s1, d1, c1_1, d2_1, c1_2_1)
                                        if k1 not in t3_cache:
                                            t3_cache[k1] = third_level_split(n, s1, d1, c1_1, d2_1, c1_2_1, dp, fdp)
                                        sub1 = t3_cache[k1]
                                    else:
                                        sub1 = [(ic1, ws1, U1r, L1r, 0, 0)]
                                    if not ic2 and d2_2 > 0 and s2 - d2 - c1_2 <= 5 and c1_2 - d2_2 - c1_2_2 <= 5:
                                        k2 = (n, s2, d2, c1_2, d2_2, c1_2_2)
                                        if k2 not in t3_cache:
                                            t3_cache[k2] = third_level_split(n, s2, d2, c1_2, d2_2, c1_2_2, dp, fdp)
                                        if k2 not in T2_t3_c2:
                                            T2_t3_c2[k2] = [[s_ic2, s_ws2, s_U2, s_L2, d3_2, c1_3_2, None, *make_t2_uv(s_U2, s_L2)] for s_ic2, s_ws2, s_U2, s_L2, d3_2, c1_3_2 in t3_cache[k2]]
                                        sub2 = T2_t3_c2[k2]
                                    else:
                                        sub2 = [[ic2, ws2, U2r, L2r, 0, 0, T2_r, u2tr, l2tr]]
                                    if not ic1 and d2_1 > 0 and s1 - d1 - c1_1 <= 5 and c1_1 - d2_1 - c1_2_1 <= 5:
                                        if k1 not in senv1_c2_cache:
                                            senv1_c2_cache[k1] = (env_max(sub1, 2), env_min(sub1, 3))
                                        sU1e, sL1e = senv1_c2_cache[k1]
                                    else:
                                        sU1e, sL1e = U1r, L1r
                                    if not ic2 and d2_2 > 0 and s2 - d2 - c1_2 <= 5 and c1_2 - d2_2 - c1_2_2 <= 5:
                                        sk2 = (k2, rest)
                                        if sk2 not in senv2_c2_cache:
                                            senv2_c2_cache[sk2] = (env_max(sub2, 7), env_min(sub2, 8))
                                        su2e, sl2e = senv2_c2_cache[sk2]
                                    else:
                                        su2e, sl2e = u2tr, l2tr
                                    sub1_a = [it for it in sub1 if max(it[2][a1] + su2e[a1] for a1 in range(min(s1, 30) + 1)) - min(it[3][q1] + sl2e[q1] for q1 in range(min(s1, 29) + 1)) >= d29p]
                                    sub2_a = [it for it in sub2 if max(sU1e[a1] + it[7][a1] for a1 in range(min(s1, 30) + 1)) - min(sL1e[q1] + it[8][q1] for q1 in range(min(s1, 29) + 1)) >= d29p] if sub1_a else []
                                    for r3 in sub2_a:
                                        s_ic2, s_ws2, s_U2, s_L2, d3_2, c1_3_2, T2_s2, u2t3, l2t3 = r3
                                        for s_ic1, s_ws1, s_U1, s_L1, d3_1, c1_3_1 in sub1_a:
                                            if s_ic1 and s_ic2 and all(r == 1 for r in rest):
                                                all_ws = sorted([0] + s_ws1 + s_ws2 + [n - 2] * len(rest))
                                                v3 = sum(all_ws[-30:]) - sum(all_ws[:30]) - d29p
                                                if v3 > w_bs:
                                                    w_bs = v3
                                            else:
                                                mu3 = max(s_U1[a1] + u2t3[a1] for a1 in range(min(s1, 30) + 1))
                                                ml3 = min(s_L1[q1] + l2t3[q1] for q1 in range(min(s1, 29) + 1))
                                                if mu3 - ml3 < d29p:
                                                    v3 = mu3 - ml3 - d29p
                                                else:
                                                    if T2_s2 is None:
                                                        T2_s2 = make_T2(s2, s_U2, s_L2, tail_pts)
                                                        r3[6] = T2_s2
                                                    v3 = eval_with_T2(s1, s_U1, s_L1, T2_s2) - d29p
                                                if v3 >= 0:
                                                    if not s_ic1 and d3_1 > 0 and s1 - d1 - c1_1 <= 5 and c1_1 - d2_1 - c1_2_1 <= 5 and c1_2_1 - d3_1 - c1_3_1 <= 5:
                                                        fk1 = (n, s1, d1, c1_1, d2_1, c1_2_1, d3_1, c1_3_1)
                                                        if fk1 not in f4_cache:
                                                            f4_cache[fk1] = fourth_level_split(n, s1, d1, c1_1, d2_1, c1_2_1, d3_1, c1_3_1, dp, fdp)
                                                        f1 = f4_cache[fk1]
                                                    else:
                                                        f1 = [(s_ic1, s_ws1, s_U1, s_L1)]
                                                    if not s_ic2 and d3_2 > 0 and s2 - d2 - c1_2 <= 5 and c1_2 - d2_2 - c1_2_2 <= 5 and c1_2_2 - d3_2 - c1_3_2 <= 5:
                                                        fk2 = (n, s2, d2, c1_2, d2_2, c1_2_2, d3_2, c1_3_2)
                                                        if fk2 not in f4_cache:
                                                            f4_cache[fk2] = fourth_level_split(n, s2, d2, c1_2, d2_2, c1_2_2, d3_2, c1_3_2, dp, fdp)
                                                        if fk2 not in T2_f4_c2:
                                                            T2_f4_c2[fk2] = [[ic4, ws4, U4, L4, None, *make_t2_uv(U4, L4)] for ic4, ws4, U4, L4 in f4_cache[fk2]]
                                                        f2 = T2_f4_c2[fk2]
                                                    else:
                                                        f2 = [[s_ic2, s_ws2, s_U2, s_L2, T2_s2, u2t3, l2t3]]
                                                    for r4 in f2:
                                                        ic4_2, ws4_2, U4_2, L4_2, T2_4, u2t4, l2t4 = r4
                                                        for ic4_1, ws4_1, U4_1, L4_1 in f1:
                                                            if ic4_1 and ic4_2 and all(r == 1 for r in rest):
                                                                all_ws = sorted([0] + ws4_1 + ws4_2 + [n - 2] * len(rest))
                                                                v4 = sum(all_ws[-30:]) - sum(all_ws[:30]) - d29p
                                                            else:
                                                                mu4 = max(U4_1[a1] + u2t4[a1] for a1 in range(min(s1, 30) + 1))
                                                                ml4 = min(L4_1[q1] + l2t4[q1] for q1 in range(min(s1, 29) + 1))
                                                                if mu4 - ml4 < d29p:
                                                                    v4 = mu4 - ml4 - d29p
                                                                else:
                                                                    if T2_4 is None:
                                                                        T2_4 = make_T2(s2, U4_2, L4_2, tail_pts)
                                                                        r4[4] = T2_4
                                                                    v4 = eval_with_T2(s1, U4_1, L4_1, T2_4) - d29p
                                                            if v4 > w_bs:
                                                                w_bs = v4
                                                else:
                                                    if v3 > w_bs:
                                                        w_bs = v3
                                else:
                                    if vr > w_bs:
                                        w_bs = vr
                else:
                    if v > w_bs:
                        w_bs = v

        check(w_bs < 0, f"Coupled Case2 failed at n={n}, bs={bs}: {w_bs}")
        st["checks"] = st["checks"] + 1
        if w_bs > c2_coupled_worst:
            c2_coupled_worst = w_bs
        if w_bs > st["worst_margin"]:
            st["worst_margin"] = w_bs

    # 4. Exact spider sanity checks (negative margin vs path)
    check(spider_d30(30, 28, 1) < D30_path(60), "Spider (30,28,1) failed")
    check(spider_d30(20, 20, 19) < D30_path(60), "Spider (19,19,19) failed")
    st["checks"] = st["checks"] + 2

    print(
        f"DETAILS: max_tight_n={max_tight_n} c1_worst={c1_worst} decoupled_c2={decoupled_cnt} disj_c2={disj_cnt} "
        f"coupled_c2={len(coupled_cases)} c2_coupled_worst={c2_coupled_worst}"
    )
    print(
        f"SUMMARY: checks={st['checks']} pruned={st['pruned']} leaves={st['leaves']} "
        f"tight={st['tight']} worst_margin={st['worst_margin']} rooted={rooted_count} "
        f"spiders={st['spiders']} fails=0 PASS"
    )


if __name__ == "__main__":
    main()
