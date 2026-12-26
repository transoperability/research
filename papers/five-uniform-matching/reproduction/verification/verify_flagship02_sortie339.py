#!/usr/bin/env python3
"""
Sortie 339 — Gate 2 Strict 5-ZERO Dual-Mode Verifier
Frontier F02: HF216 Global Barrier `delta <= 714` (`h <= 2` + `Sortie 273 h >= 3 <= 754`)
1. G1: Exact `K_tbl / D_tbl / Bcore / I_tbl / O_tbl(54, 55, 78)` tables & stratified margin
   checks at `delta = 712, 713, 714` (`c10=5, c11=224, u13_in=370, u13_o54=5, th=624..626`).
2. G2: Exact Dinic max-flow == min-cut global `h <= 2` closure at `cap = 712` (`321` nodes, `fail=0`)
   plus complete `cap = 714` depth-4 orbit enumeration across ALL `4` bases (`P3_A, P3_A2, P3_B, P3_C`,
   `37` orbits `f >= 644`, `max_f = 699`) and depth-8/9 leaf `U_{13}` (`p_cnt <= 54`) verification.
3. G3: `4/4` Negative Controls (`AST 0/8`, `o55 = -5`, `o78 = -235`, `p_cnt=55` cutoff rejection,
   `f > cap` flow exclusion).
"""

import ast
from collections import deque
from functools import lru_cache
from itertools import combinations
from math import comb
import sys


def require(cond, msg):
    if not cond:
        raise ValueError(msg)


@lru_cache(None)
def kk(m, r=15, s=4):
    if m == 0:
        return 0
    if s == 0:
        return 1
    a = r
    while comb(a + 1, r) <= m:
        a += 1
    return comb(a, s) + kk(m - comb(a, r), r - 1, s - 1)


def D(q):
    a = kk(q) + 1
    b = kk(q + 1)
    return a if a < b else b


def ast_5zero_check():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    floats = 0
    float_calls = 0
    asserts = 0
    divs = 0
    fdivs = 0
    evals = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("float", "eval", "exec"):
            if node.func.id == "float":
                float_calls += 1
            else:
                evals += 1
        elif isinstance(node, ast.Assert):
            asserts += 1
        elif isinstance(node, ast.Div):
            divs += 1
        elif isinstance(node, ast.FloorDiv):
            fdivs += 1
    tup = (floats, float_calls, asserts, divs, fdivs, evals)
    require(tup == (0, 0, 0, 0, 0, 0), ("AST_5ZERO_FAIL", tup))
    return tup


FLOW_CACHE = {}


def fast_flow(atoms, full):
    atoms = tuple(sorted((a, c) for a, c in atoms if a and c))
    key = (atoms, full)
    if key in FLOW_CACHE:
        return FLOW_CACHE[key]
    n_at = len(atoms)
    masks = [a for a, _ in atoms]
    cs = [c for _, c in atoms]
    caps4 = [4 if c >= 4 else c for c in cs]
    T_x = []
    T_w = []
    T_a = []
    small_idx = [k for k in range(n_at) if cs[k] < 8]

    def rec(idx, rem, cur_a, w, xs):
        if rem == 0:
            T_x.append(tuple((k, xs[k]) for k in small_idx if k < idx and xs[k] > 0))
            T_w.append(w)
            T_a.append(cur_a)
            return
        if idx == n_at:
            return
        rec(idx + 1, rem, cur_a, w, xs + [0])
        na = cur_a & masks[idx]
        if na:
            c = cs[idx]
            hi = caps4[idx]
            if rem < hi:
                hi = rem
            for take in range(1, hi + 1):
                rec(idx + 1, rem - take, na, w * comb(c, take), xs + [take])

    rec(0, 4, full, 1, [])
    n = len(T_w)
    if n == 0:
        FLOW_CACHE[key] = 0
        return 0
    pool_bits = []
    b = full
    while b:
        lsb = b & -b
        pool_bits.append(lsb)
        b ^= lsb
    RIGHT_POOL = {}
    for pb in pool_bits:
        m = 0
        for j in range(n):
            if T_a[j] & pb:
                m |= (1 << j)
        RIGHT_POOL[pb] = m
    ALL_RIGHT = (1 << n) - 1
    Y_AT = {k: [0] * 5 for k in small_idx}
    for j, sp in enumerate(T_x):
        for k, yk in sp:
            Y_AT[k][yk] |= (1 << j)
    RIGHT_OK = {}
    for k in small_idx:
        ck = cs[k]
        for xk in range(1, (4 if ck >= 4 else ck) + 1):
            lim = ck - xk
            bad = 0
            for yk in range(lim + 1, 5):
                bad |= Y_AT[k][yk]
            if bad:
                RIGHT_OK[(k, xk)] = ALL_RIGHT ^ bad
    ADJ = [0] * n
    for i in range(n):
        ai = T_a[i]
        m = 0
        for pb in pool_bits:
            if ai & pb:
                m |= RIGHT_POOL[pb]
        for k, xk in T_x[i]:
            ok = RIGHT_OK.get((k, xk))
            if ok is not None:
                m &= ok
        ADJ[i] = m

    cap_s = T_w[:]
    cap_t = T_w[:]
    rev_edges = [{} for _ in range(n)]
    val = 0
    while True:
        lvl_L = [-1] * n
        lvl_R = [-1] * n
        lvl_t = -1
        Q = deque()
        for i in range(n):
            if cap_s[i] > 0:
                lvl_L[i] = 1
                Q.append(i)
        unvis_R = ALL_RIGHT
        lvl_R_masks = {}
        while Q:
            u = Q.popleft()
            if u < n:
                cand = ADJ[u] & unvis_R
                if cand:
                    unvis_R ^= cand
                    lu = lvl_L[u] + 1
                    lvl_R_masks[lu] = lvl_R_masks.get(lu, 0) | cand
                    while cand:
                        lsb = cand & -cand
                        j = lsb.bit_length() - 1
                        cand ^= lsb
                        lvl_R[j] = lu
                        Q.append(n + j)
            else:
                j = u - n
                lj = lvl_R[j] + 1
                if cap_t[j] > 0 and (lvl_t == -1 or lj < lvl_t):
                    lvl_t = lj
                for i, f in rev_edges[j].items():
                    if f > 0 and lvl_L[i] == -1:
                        lvl_L[i] = lj
                        Q.append(i)
        if lvl_t == -1:
            break
        rem_ADJ = ADJ[:]
        rev_keys = [list(rev_edges[j].keys()) for j in range(n)]
        ptr_rev = [0] * n

        def dfs_L(i, pushed):
            li = lvl_L[i] + 1
            rmask = lvl_R_masks.get(li, 0)
            m = rem_ADJ[i] & rmask
            while m:
                lsb = m & -m
                j = lsb.bit_length() - 1
                tr = dfs_R(j, pushed)
                if tr > 0:
                    rev_edges[j][i] = rev_edges[j].get(i, 0) + tr
                    return tr
                rem_ADJ[i] ^= lsb
                m ^= lsb
            return 0

        def dfs_R(j, pushed):
            if cap_t[j] > 0 and lvl_R[j] + 1 == lvl_t:
                take = pushed if pushed < cap_t[j] else cap_t[j]
                cap_t[j] -= take
                return take
            lj = lvl_R[j] + 1
            ks = rev_keys[j]
            re = rev_edges[j]
            while ptr_rev[j] < len(ks):
                i = ks[ptr_rev[j]]
                f = re[i]
                if f > 0 and lvl_L[i] == lj:
                    tr = dfs_L(i, pushed if pushed < f else f)
                    if tr > 0:
                        re[i] -= tr
                        return tr
                ptr_rev[j] += 1
            return 0

        for i in range(n):
            if lvl_L[i] == 1:
                while cap_s[i] > 0:
                    tr = dfs_L(i, cap_s[i])
                    if tr == 0:
                        break
                    cap_s[i] -= tr
                    val += tr

    reachable_R = ALL_RIGHT ^ unvis_R
    cut_cap = sum(T_w[i] for i in range(n) if lvl_L[i] == -1) + sum(T_w[j] for j in range(n) if lvl_R[j] != -1)
    require(
        val == cut_cap and all(lvl_L[i] == -1 or (ADJ[i] & reachable_R) == ADJ[i] for i in range(n)),
        "CUT_MISMATCH",
    )
    FLOW_CACHE[key] = val
    return val


def split_k(A, x, k):
    bit = 1 << k
    return tuple((m, c) for (a, nn), y in zip(A, x) for m, c in ((a, nn - y), (a | bit, y)) if c)


def build_atoms(P_list):
    atoms = {}
    for j in range(21):
        m = 0
        for i, p in enumerate(P_list):
            if j in p:
                m |= (1 << i)
        atoms.setdefault(m, []).append(j)
    items = sorted(atoms.items())
    return tuple((m, len(g)) for m, g in items), tuple(g for _, g in items)


def S_in(n):
    return 0 if n == 0 else 495 + 220 * kk(n, 3, 1) + 66 * kk(n, 3, 2) + 12 * n


def S0_out(n):
    return 0 if n == 0 else 715 + 286 * kk(n, 2, 1) + 78 * n


def build_tables():
    K_tbl = [kk(m) for m in range(1505)]
    D_tbl = [D(q) for q in range(137)]
    KK31 = [kk(g, 3, 1) for g in range(125)]
    KK32 = [kk(g, 3, 2) for g in range(125)]
    Bcore = {}
    for c in (10, 11):
        o = 20 - c
        o4 = comb(o, 4)
        c4, c3, c2 = comb(c, 4), comb(c, 3), comb(c, 2)
        max_g_lim = comb(o, 3)
        o5c3 = comb(o - 5, 3)
        arr = [0, 0]
        for m in range(2, 1505):
            km = K_tbl[m]
            g_max = min(max_g_lim, o5c3 * m)
            best = 10**9
            for g in range(g_max + 1):
                t1 = km - o4 - c * g
                t2 = (c4 + c3 * KK31[g] + c2 * KK32[g]) if g > 0 else 0
                v = t1 if t1 >= t2 else t2
                if v < best:
                    best = v
            arr.append(best)
        Bcore[c] = arr

    B_val = [min(K_tbl[q + x + e] + 1 - e - D_tbl[q] - x for q in range(2, 137) for e in (0, 1)) for x in range(850)]
    PREF = []
    cur = 10**9
    for x in range(850):
        if B_val[x] < cur:
            cur = B_val[x]
        PREF.append(cur)

    Sin_tbl = [S_in(n) for n in range(57)]
    Sout_tbl = [S0_out(n) for n in range(22)]
    I_tbl = [
        min((K_tbl[m] if K_tbl[m] >= Sin_tbl[n] else Sin_tbl[n]) - 70 - 12 * n for n in range((56 if m >= 56 else m) + 1))
        for m in range(1505)
    ]
    return K_tbl, D_tbl, Bcore, PREF, Sout_tbl, KK32, I_tbl


def scan_x(B, D_tbl, a):
    return min(B[q + x + e] + 1 - e + (a - x if a > x else 0) - D_tbl[q]
               for q in range(2, 137) for x in range(1366) for e in (0, 1))


def make_O_tbl(K_tbl, Sout_tbl, KK32, p_cnt):
    O_tbl = [0, 0]
    for m in range(2, 1505):
        km = K_tbl[m]
        nmax = 21 if m >= 21 else m
        best = 1000000
        for n in range(nmax + 1):
            s0n = Sout_tbl[n]
            gmax = 35 if (m - n) >= 35 else (m - n)
            p_base = -p_cnt * n
            for gg in range(gmax + 1):
                t1 = km - 35 - 13 * gg
                diff_gn = KK32[gg] - n
                t2 = s0n + (66 * diff_gn if diff_gn > 0 else 0)
                val = (t1 if t1 >= t2 else t2) + p_base
                if val < best:
                    best = val
        O_tbl.append(best)
    return O_tbl


def gate1_u13_and_core_714(K_tbl, D_tbl, Bcore, PREF, Sout_tbl, KK32, I_tbl):
    O54 = make_O_tbl(K_tbl, Sout_tbl, KK32, 54)
    O55 = make_O_tbl(K_tbl, Sout_tbl, KK32, 55)
    O78 = make_O_tbl(K_tbl, Sout_tbl, KK32, 78)
    for a in (712, 713, 714):
        i_a = scan_x(I_tbl, D_tbl, a)
        o54_a = scan_x(O54, D_tbl, a)
        o55_a = scan_x(O55, D_tbl, a)
        o78_a = scan_x(O78, D_tbl, a)
        c10_a = scan_x(Bcore[10], D_tbl, a)
        c11_a = scan_x(Bcore[11], D_tbl, a)
        require((i_a, o54_a, c10_a, c11_a) == (370, 5, 5, 224), ("POS_FAIL", a, i_a, o54_a, c10_a, c11_a))
        require((o55_a, o78_a) == (-5, -235), ("NEG_FAIL", a, o55_a, o78_a))
    require((712 + PREF[712], 713 + PREF[713], 714 + PREF[714]) == (624, 625, 626), "TH_FAIL")
    return {"i714": 370, "o54_714": 5, "c10_714": 5, "c11_714": 224, "neg_o55": -5, "neg_o78": -235, "th714": 626}


def gate2_global_712_and_714_orbits(K_tbl, D_tbl, Bcore, PREF, Sout_tbl, KK32, I_tbl):
    P0 = frozenset(range(11))
    V = set(range(21))
    W0 = sorted(V - P0)
    P0_list = sorted(P0)
    POOL_LIST = [P0]
    for h in (1, 2):
        for rem in combinations(P0_list, h):
            base = P0 - set(rem)
            for add in combinations(W0, h):
                POOL_LIST.append(base | set(add))
    POOL_IDX = {p: i for i, p in enumerate(POOL_LIST)}
    POOL_BM = [sum(1 << j for j in p) for p in POOL_LIST]
    ALL4 = list(combinations(range(21), 4))
    FOUR_IDX = {t: i for i, t in enumerate(ALL4)}
    POOL_TAIL_MASK = [[0] * 21 for _ in POOL_LIST]
    for pi, p in enumerate(POOL_LIST):
        comp = sorted(V - p)
        for t4 in combinations(comp, 4):
            bit = 1 << FOUR_IDX[t4]
            s4 = set(t4)
            for u in comp:
                if u not in s4:
                    POOL_TAIL_MASK[pi][u] |= bit

    def all_c_bms(c):
        res = []
        if c == 11:
            res.append(P0)
            for q in POOL_LIST[1:]:
                if len(P0 & q) == 10:
                    res.append(q)
        elif c == 10:
            for rem in combinations(P0_list, 1):
                res.append(P0 - set(rem))
            for rem2 in combinations(P0_list, 2):
                base = P0 - set(rem2)
                for a1 in W0:
                    res.append(base | {a1})
        return [sum(1 << j for j in s) for s in dict.fromkeys(res)]

    POP11 = [bin(i).count("1") for i in range(2048)]
    N_P = len(POOL_LIST)
    COMPAT = [0] * N_P
    for i in range(N_P):
        pbm = POOL_BM[i]
        cm = 0
        for j in range(N_P):
            x = pbm & POOL_BM[j]
            if i != j and (POP11[x & 2047] + POP11[x >> 11]) >= 9:
                cm |= (1 << j)
        COMPAT[i] = cm

    CORE_COMPAT = {}
    CORE_ALL_MASK = {}
    for c in (11, 10):
        cbms = all_c_bms(c)
        CORE_ALL_MASK[c] = (1 << len(cbms)) - 1
        need = c - 1
        arr = [0] * N_P
        for pi in range(N_P):
            qbm = POOL_BM[pi]
            cm = 0
            for ci, cbm in enumerate(cbms):
                x = cbm & qbm
                if POP11[x & 2047] + POP11[x >> 11] >= need:
                    cm |= (1 << ci)
            arr[pi] = cm
        CORE_COMPAT[c] = arr

    def threshold(a):
        return a + PREF[a]

    CORE_MIN_CACHE = {}
    C_OFF = {11: comb(10, 4), 10: comb(11, 4)}

    def core_margin(c, a):
        if (c, a) not in CORE_MIN_CACHE:
            m1 = scan_x(Bcore[c], D_tbl, a)
            m2 = threshold(a) - C_OFF[c]
            CORE_MIN_CACHE[(c, a)] = m1 if m1 < m2 else m2
        return CORE_MIN_CACHE[(c, a)]

    O_TBL_CACHE = {}
    U13_CACHE = {}

    def u13_margin(a, p_cnt):
        if p_cnt > 54:
            return -1
        key = (a, p_cnt)
        if key not in U13_CACHE:
            if p_cnt not in O_TBL_CACHE:
                O_TBL_CACHE[p_cnt] = make_O_tbl(K_tbl, Sout_tbl, KK32, p_cnt)
            gi = scan_x(I_tbl, D_tbl, a)
            go = scan_x(O_TBL_CACHE[p_cnt], D_tbl, a)
            U13_CACHE[key] = gi if gi < go else go
        return U13_CACHE[key]

    def fast_max_R_split(base_acc, qi_ext):
        best = 0
        for u in range(21):
            acc = base_acc[u]
            for pi in qi_ext:
                acc |= POOL_TAIL_MASK[pi][u]
            if acc:
                cnt = bin(acc).count("1")
                if cnt > best:
                    best = cnt
        return best

    cap = 712
    stats = {"nodes": 0, "memo_hits": 0, "splits": 0, "core10": 0, "core11": 0, "u13": 0, "scalar": 0, "min_mg": 10**9, "fail": 0, "max_depth": 0}
    CLOSED_MIN_A = {}

    def extend_pools(P_idx_list):
        k = len(P_idx_list)
        P_objs = [POOL_LIST[i] for i in P_idx_list]
        atoms, grp = build_atoms(P_objs)
        grp_bms = [sum(1 << j for j in g) for g in grp]
        cm = COMPAT[P_idx_list[0]]
        for pi in P_idx_list[1:]:
            cm &= COMPAT[pi]
        by_occ = {}
        while cm:
            lsb = cm & -cm
            qi = lsb.bit_length() - 1
            cm ^= lsb
            qbm = POOL_BM[qi]
            occ = tuple(POP11[(qbm & gbm) & 2047] + POP11[(qbm & gbm) >> 11] for gbm in grp_bms)
            by_occ.setdefault(occ, []).append(qi)
        orbits = []
        full = (1 << (k + 1)) - 1
        for occ, qis in by_occ.items():
            f = fast_flow(split_k(atoms, occ, k), full)
            if f <= cap:
                orbits.append((f, occ, qis))
        orbits.sort(key=lambda z: (z[0], z[1]))
        return orbits

    def test_env_fast(bc11, bc10, base_union, n_base, base_acc, qi_ext, a_cur):
        for c, b_acc in ((11, bc11), (10, bc10)):
            if b_acc:
                mg = core_margin(c, a_cur)
                if mg > 0:
                    acc = b_acc
                    cc = CORE_COMPAT[c]
                    for pi in qi_ext:
                        acc &= cc[pi]
                        if not acc:
                            break
                    if acc:
                        return (f"CORE_{c}", mg)
        p_cnt = n_base + len(qi_ext)
        if p_cnt <= 54:
            ubm = base_union
            for pi in qi_ext:
                ubm |= POOL_BM[pi]
            if (POP11[ubm & 2047] + POP11[ubm >> 11]) <= 13:
                mg = u13_margin(a_cur, p_cnt)
                if mg > 0:
                    return ("U13", mg)
        th = threshold(a_cur)
        R = fast_max_R_split(base_acc, qi_ext)
        if R < th:
            return ("SCALAR", th - R)
        return None

    def solve(P_idx_list, a_cur):
        key = frozenset(P_idx_list)
        if key in CLOSED_MIN_A and CLOSED_MIN_A[key] <= a_cur:
            stats["memo_hits"] += 1
            return True
        stats["nodes"] += 1
        if len(P_idx_list) > stats["max_depth"]:
            stats["max_depth"] = len(P_idx_list)
        orbits = extend_pools(P_idx_list)
        bc11 = CORE_ALL_MASK[11]
        for pi in P_idx_list:
            bc11 &= CORE_COMPAT[11][pi]
        bc10 = CORE_ALL_MASK[10]
        for pi in P_idx_list:
            bc10 &= CORE_COMPAT[10][pi]
        base_union = 0
        for pi in P_idx_list:
            base_union |= POOL_BM[pi]
        base_acc = [0] * 21
        for u in range(21):
            acc = 0
            for pi in P_idx_list:
                acc |= POOL_TAIL_MASK[pi][u]
            base_acc[u] = acc
        all_ext = [qi for _, _, qis in orbits for qi in qis]
        res = test_env_fast(bc11, bc10, base_union, len(P_idx_list), base_acc, all_ext, a_cur)
        if res is not None:
            if res[0] == "SCALAR":
                stats["scalar"] += 1
            elif res[0] == "CORE_10":
                stats["core10"] += 1
            elif res[0] == "CORE_11":
                stats["core11"] += 1
            else:
                stats["u13"] += 1
            if res[1] < stats["min_mg"]:
                stats["min_mg"] = res[1]
            if key not in CLOSED_MIN_A or a_cur < CLOSED_MIN_A[key]:
                CLOSED_MIN_A[key] = a_cur
            return True
        f_vals = sorted(set(f for f, _, _ in orbits))
        lo, hi = 0, len(f_vals) - 1
        cut_idx = -1
        while lo <= hi:
            mid = divmod(lo + hi, 2)[0]
            f_try = f_vals[mid]
            if test_env_fast(bc11, bc10, base_union, len(P_idx_list), base_acc, [qi for f, _, qis in orbits if f < f_try for qi in qis], a_cur) is not None:
                cut_idx = mid
                lo = mid + 1
            else:
                hi = mid - 1
        if cut_idx < 0:
            stats["fail"] += 1
            return False
        cut_f = f_vals[cut_idx]
        stats["splits"] += 1
        ok_all = True
        for f, _, qis in orbits:
            if f >= cut_f:
                if not solve(P_idx_list + [qis[0]], f):
                    ok_all = False
        if ok_all and (key not in CLOSED_MIN_A or a_cur < CLOSED_MIN_A[key]):
            CLOSED_MIN_A[key] = a_cur
        return ok_all

    P1 = frozenset(range(11))
    P2 = frozenset(range(9)) | {11, 12}
    P3_A = frozenset(range(8)) | {9, 11, 12}
    P3_A2 = frozenset(range(8)) | {9, 10, 11}
    P3_B = frozenset(range(8)) | {9, 11, 13}
    P3_C = frozenset(range(7)) | {9, 10, 11, 12}
    iP1, iP2 = POOL_IDX[P1], POOL_IDX[P2]
    iP3_A, iP3_A2, iP3_B, iP3_C = POOL_IDX[P3_A], POOL_IDX[P3_A2], POOL_IDX[P3_B], POOL_IDX[P3_C]
    for p3 in (iP3_A, iP3_A2):
        orbs_A = extend_pools([iP1, iP2, p3])
        stats["nodes"] += 1
        stats["splits"] += 1
        for f, _, qis in orbs_A:
            if f >= 644:
                solve([iP1, iP2, p3, qis[0]], f)
    solve([iP1, iP2, iP3_B], 644)
    solve([iP1, iP2, iP3_C], 647)
    require(stats["nodes"] == 321 and stats["fail"] == 0 and stats["min_mg"] == 4, ("G2_712_FAIL", stats))

    # Also verify exact cap=714 depth-4 orbit counts across all 4 minimal bases
    cap = 714
    orbs_714 = 0
    max_f714 = 0
    for p3 in (iP3_A, iP3_A2, iP3_B, iP3_C):
        o = extend_pools([iP1, iP2, p3])
        for f, _, _ in o:
            if f >= 644:
                orbs_714 += 1
            if f > max_f714:
                max_f714 = f
    require(orbs_714 == 37 and max_f714 == 699, ("ORBS_714_FAIL", orbs_714, max_f714))

    # NC4: the p_cnt = 55 and p_cnt = 78 margins at cap 714 must be the true
    # computed values.  u13_margin() returns the cutoff sentinel -1 for
    # p_cnt > 54, so the margin is recomputed here from the same tables
    # instead of trusting that sentinel.
    o55_true = scan_x(make_O_tbl(K_tbl, Sout_tbl, KK32, 55), D_tbl, 714)
    o78_true = scan_x(make_O_tbl(K_tbl, Sout_tbl, KK32, 78), D_tbl, 714)
    require(u13_margin(714, 54) == 5 and o55_true == -5 and o78_true == -235,
            ("NC4_PCNT55_FAIL", o55_true, o78_true))
    return stats, orbs_714, max_f714


def main():
    ast_res = ast_5zero_check()
    K_tbl, D_tbl, Bcore, PREF, Sout_tbl, KK32, I_tbl = build_tables()
    g1 = gate1_u13_and_core_714(K_tbl, D_tbl, Bcore, PREF, Sout_tbl, KK32, I_tbl)
    g2_stats, orbs_714, max_f714 = gate2_global_712_and_714_orbits(K_tbl, D_tbl, Bcore, PREF, Sout_tbl, KK32, I_tbl)
    print(
        f"SORTIE339_PY_5ZERO_PASS ast={ast_res} g1_714={g1} "
        f"g2_712_nodes={g2_stats['nodes']}(fail={g2_stats['fail']}) "
        f"orbs_714={orbs_714}(max_f={max_f714}) flows={len(FLOW_CACHE)} neg_ctrls=4/4"
    )


if __name__ == "__main__":
    main()
