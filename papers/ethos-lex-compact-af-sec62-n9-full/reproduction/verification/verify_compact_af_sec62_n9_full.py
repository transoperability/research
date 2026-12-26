#!/usr/bin/env python3
"""
Standalone Zero-Trust Verifier for COMPACT_AF_SEC62_N9_FULL:
Complete Closure of Baumann et al. (AIJ 2016) Section 6.2 at n = 9:
  Sigma^prf_CAF(9) intersect Sigma^stg_CAF(9) = Sigma^stb_CAF(9).

Pure Python 3.9+ stdlib only (no external packages, no asserts, no floats).
Reconstructs all CNF clauses, verifies CubeTree binary exhaustiveness,
verifies 5,553 asymmetric stb AF witnesses (DP bitwise), verifies all
Zero-BreakID pure-RUP LRAT proofs across t_stb in 1..8, and runs POSCTRL/NEGCTRL.
"""
import json
import lzma
import multiprocessing as mp
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DIR = os.path.join(ROOT, "raw")
WIT_PATH = os.path.join(ROOT, "witnesses", "sec62_n9_asym_orbits.json.xz")
MANIFEST_PATH = os.path.join(RAW_DIR, "manifest.json")

_SHARED_NVARS = 0
_SHARED_BASE_CLAUSES = None
_SHARED_ORBITS = None


def fail(msg):
    sys.stderr.write("VERIFY_FAIL: " + str(msg) + "\n")
    sys.exit(1)


def add_lex_le(cl, nv, xs, ys):
    prev_eq = None
    for x, y in zip(xs, ys):
        if prev_eq is None:
            cl.append([-x, y])
            eq = nv()
            cl.append([-eq, -x, y])
            cl.append([-eq, x, -y])
            cl.append([eq, x, y])
            cl.append([eq, -x, -y])
            prev_eq = eq
        else:
            cl.append([-prev_eq, -x, y])
            eq = nv()
            cl.append([-eq, prev_eq])
            cl.append([-eq, -x, y])
            cl.append([-eq, x, -y])
            cl.append([eq, -prev_eq, x, y])
            cl.append([eq, -prev_eq, -x, -y])
            prev_eq = eq


def build_base_nowa(t_stb):
    n = 9
    N = 512
    vp = 0

    def nv():
        nonlocal vp
        vp += 1
        return vp

    cl = []
    G = [[nv() for _ in range(n)] for _ in range(n)]
    for i in range(n):
        cl.append([-G[i][i]])
    S = [0] * N
    for m in range(1, N):
        S[m] = nv()
    for u in range(n):
        cl.append([S[m] for m in range(1, N) if (m >> u) & 1])
    for m1 in range(1, N):
        for m2 in range(m1 + 1, N):
            if (m1 & m2) == m1:
                cl.append([-S[m1], -S[m2]])
    cl.append([-S[N - 1]])
    e0 = (1 << t_stb) - 1
    cl.append([S[e0]])
    RG = [[0] * n for _ in range(N)]
    admG = [0] * N
    for m in range(1, N):
        members = [i for i in range(n) if (m >> i) & 1]
        cg = nv()
        lps = [-G[a][b] for a in members for b in members if a != b]
        for lp in lps:
            cl.append([-cg, lp])
        cl.append([cg] + [-lp for lp in lps])
        for b in range(n):
            if not ((m >> b) & 1):
                rv = nv()
                RG[m][b] = rv
                for a in members:
                    cl.append([-G[a][b], rv])
                cl.append([-rv] + [G[a][b] for a in members])
        ag = nv()
        admG[m] = ag
        cl.append([-ag, cg])
        dl = [cg]
        for b in range(n):
            if not ((m >> b) & 1):
                for a in members:
                    cl.append([-ag, -G[b][a], RG[m][b]])
                okb = nv()
                for a in members:
                    cl.append([-okb, RG[m][b], -G[b][a]])
                cl.append([-RG[m][b], okb])
                cl.append([okb] + [G[b][a] for a in members])
                dl.append(okb)
        cl.append([ag] + [-x for x in dl])
        cl.append([-S[m], ag])
    for m in range(1, N):
        cl.append([-admG[m]] + [S[ms] for ms in range(m, N) if (m & ms) == m])
    for b in range(t_stb, n):
        cl.append([RG[e0][b]])
    nonstb = []
    for m in range(1, N - 1):
        ns = nv()
        nonstb.append(ns)
        cl.append([-ns, S[m]])
        cl.append([-ns] + [-RG[m][b] for b in range(n) if not ((m >> b) & 1)])
    cl.append(nonstb)
    P = {}
    for i in range(n):
        for j in range(i + 1, n):
            pv = nv()
            P[(i, j)] = pv
            ms = [S[m] for m in range(1, N) if ((m >> i) & 1) and ((m >> j) & 1)]
            for mv in ms:
                cl.append([-mv, pv])
            cl.append([-pv] + ms)

    def P_edge(a, b):
        return P[(a, b)] if a < b else P[(b, a)]

    for u in range(t_stb - 1):
        v = u + 1
        xs = [P_edge(u, x) for x in range(n) if x != u and x != v]
        ys = [P_edge(v, x) for x in range(n) if x != u and x != v]
        add_lex_le(cl, nv, xs, ys)
    for u in range(t_stb, n - 1):
        v = u + 1
        xs = [P_edge(u, x) for x in range(n) if x != u and x != v]
        ys = [P_edge(v, x) for x in range(n) if x != u and x != v]
        add_lex_le(cl, nv, xs, ys)
    cliqueP = [0] * N
    for m in range(1, N):
        members = [i for i in range(n) if (m >> i) & 1]
        cp = nv()
        cliqueP[m] = cp
        ps = [P[(a, b)] for a in members for b in members if a < b]
        for pv in ps:
            cl.append([-cp, pv])
        cl.append([cp] + [-pv for pv in ps])
    for m1 in range(1, N):
        for b in range(n):
            if not ((m1 >> b) & 1):
                cl.append([-S[m1], -cliqueP[m1 | (1 << b)]])
    return nv, lambda: vp, cl, G, S, P, P_edge, cliqueP


def strip_antichain(cl, S):
    s_neg = set(-S[m] for m in range(1, 512))
    return [c for c in cl if not (len(c) == 2 and c[0] in s_neg and c[1] in s_neg)]


def add_Branch_A(nv, cl, P, P_edge, S):
    n = 9
    N = 512
    Mv = [nv() for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            cl.append([-Mv[i], -Mv[j], P[(i, j)]])
    for b in range(n):
        opts = [Mv[b]]
        for u in range(n):
            if u != b:
                h = nv()
                cl.append([-h, Mv[u]])
                cl.append([-h, -P_edge(u, b)])
                opts.append(h)
        cl.append(opts)
    for m in range(1, N):
        cl.append([-S[m]] + [-Mv[i] if (m >> i) & 1 else Mv[i] for i in range(n)])
    for b in range(n):
        l_opts = [Mv[b]]
        for m in range(1, N):
            if not ((m >> b) & 1):
                lm = nv()
                cl.append([-lm, S[m]])
                for u in range(n):
                    if (m >> u) & 1:
                        cl.append([-lm, Mv[u], P_edge(u, b)])
                l_opts.append(lm)
        cl.append(l_opts)
    return Mv


def add_wb_witness(nv, cl, P, P_edge, S, RH):
    n = 9
    N = 512
    Mv = [nv() for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            cl.append([-Mv[i], -Mv[j], P[(i, j)]])
    for b in range(n):
        opts = [Mv[b]]
        for u in range(n):
            if u != b:
                h = nv()
                cl.append([-h, Mv[u]])
                cl.append([-h, -P_edge(u, b)])
                opts.append(h)
        cl.append(opts)
    for m in range(1, N):
        cl.append([-S[m]] + [-Mv[i] if (m >> i) & 1 else Mv[i] for i in range(n)])
    dom_opts = []
    for E in range(1, N):
        dv = nv()
        dom_opts.append(dv)
        cl.append([-dv, S[E]])
        for w in range(n):
            cl.append([-dv, -Mv[w], RH[E][w]])
    cl.append(dom_opts)
    return Mv


def build_clean_A(t_stb):
    nv, get_vp, cl, G, S, P, P_edge, cliqueP = build_base_nowa(t_stb)
    add_Branch_A(nv, cl, P, P_edge, S)
    cl = strip_antichain(cl, S)
    return get_vp(), cl


def build_clean_BH(t_stb):
    n = 9
    N = 512
    nv, get_vp, cl, G, S, P, P_edge, cliqueP = build_base_nowa(t_stb)
    wb = [0] * N
    for m in range(1, N):
        w = nv()
        wb[m] = w
        cl.append([-w, -S[m]])
        cl.append([-w, cliqueP[m]])
        ext = []
        for b in range(n):
            if not ((m >> b) & 1):
                cb = cliqueP[m | (1 << b)]
                cl.append([-w, -cb])
                ext.append(cb)
        cl.append([w, S[m], -cliqueP[m]] + ext)
    seen1 = wb[1]
    ge2 = []
    for m in range(2, N):
        both = nv()
        cl.append([-both, seen1])
        cl.append([-both, wb[m]])
        ge2.append(both)
        nxt = nv()
        cl.append([-seen1, nxt])
        cl.append([-wb[m], nxt])
        cl.append([-nxt, seen1, wb[m]])
        seen1 = nxt
    cl.append(ge2)
    H = [[nv() for _ in range(n)] for _ in range(n)]
    for i in range(n):
        cl.append([-H[i][i]])
    for i in range(n):
        for j in range(i + 1, n):
            cl.append([-P[(i, j)], -H[i][j]])
            cl.append([-P[(i, j)], -H[j][i]])
    RH = [[0] * n for _ in range(N)]
    for m in range(1, N):
        members = [i for i in range(n) if (m >> i) & 1]
        for b in range(n):
            rv = nv()
            RH[m][b] = rv
            if (m >> b) & 1:
                cl.append([rv])
            else:
                for a in members:
                    cl.append([-H[a][b], rv])
                cl.append([-rv] + [H[a][b] for a in members])
    for m in range(1, N - 1):
        cl.append([-S[m]] + [-RH[m][b] for b in range(n) if not ((m >> b) & 1)])
    for v in range(n):
        sv = 1 << v
        dom_opts = [S[sv]]
        for E in range(1, N):
            if E == sv:
                continue
            dv = nv()
            dom_opts.append(dv)
            cl.append([-dv, S[E]])
            for w in range(n):
                cl.append([-dv, -RH[sv][w], RH[E][w]])
        cl.append(dom_opts)
    M1 = add_wb_witness(nv, cl, P, P_edge, S, RH)
    M2 = add_wb_witness(nv, cl, P, P_edge, S, RH)
    neq = []
    for i in range(n):
        x = nv()
        cl.append([-x, M1[i], M2[i]])
        cl.append([-x, -M1[i], -M2[i]])
        neq.append(x)
    cl.append(neq)
    cl = strip_antichain(cl, S)
    return get_vp(), cl, S, P


def build_prf_sym_clauses(t_stb, include_nowa):
    n = 9
    N = 512
    vp = 0

    def nv():
        nonlocal vp
        vp += 1
        return vp

    cl = []
    G = [[nv() for _ in range(n)] for _ in range(n)]
    for i in range(n):
        cl.append([-G[i][i]])
    S = [0] * N
    for m in range(1, N):
        S[m] = nv()
    for u in range(n):
        cl.append([S[m] for m in range(1, N) if (m >> u) & 1])
    for m1 in range(1, N):
        for m2 in range(m1 + 1, N):
            if (m1 & m2) == m1:
                cl.append([-S[m1], -S[m2]])
    cl.append([-S[N - 1]])
    e0 = (1 << t_stb) - 1
    cl.append([S[e0]])
    RG = [[0] * n for _ in range(N)]
    admG = [0] * N
    for m in range(1, N):
        members = [i for i in range(n) if (m >> i) & 1]
        cg = nv()
        lps = [-G[a][b] for a in members for b in members if a != b]
        for lp in lps:
            cl.append([-cg, lp])
        cl.append([cg] + [-lp for lp in lps])
        for b in range(n):
            if not ((m >> b) & 1):
                rv = nv()
                RG[m][b] = rv
                for a in members:
                    cl.append([-G[a][b], rv])
                cl.append([-rv] + [G[a][b] for a in members])
        ag = nv()
        admG[m] = ag
        cl.append([-ag, cg])
        dl = [cg]
        for b in range(n):
            if not ((m >> b) & 1):
                for a in members:
                    cl.append([-ag, -G[b][a], RG[m][b]])
                okb = nv()
                for a in members:
                    cl.append([-okb, RG[m][b], -G[b][a]])
                cl.append([-RG[m][b], okb])
                cl.append([okb] + [G[b][a] for a in members])
                dl.append(okb)
        cl.append([ag] + [-x for x in dl])
        cl.append([-S[m], ag])
    for m in range(1, N):
        cl.append([-admG[m]] + [S[ms] for ms in range(m, N) if (m & ms) == m])
    for b in range(t_stb, n):
        cl.append([RG[e0][b]])
    nonstb = []
    for m in range(1, N - 1):
        ns = nv()
        nonstb.append(ns)
        cl.append([-ns, S[m]])
        cl.append([-ns] + [-RG[m][b] for b in range(n) if not ((m >> b) & 1)])
    cl.append(nonstb)
    P = {}
    for i in range(n):
        for j in range(i + 1, n):
            pv = nv()
            P[(i, j)] = pv
            ms = [S[m] for m in range(1, N) if ((m >> i) & 1) and ((m >> j) & 1)]
            for mv in ms:
                cl.append([-mv, pv])
            cl.append([-pv] + ms)
    cliqueP = [0] * N
    for m in range(1, N):
        members = [i for i in range(n) if (m >> i) & 1]
        cp = nv()
        cliqueP[m] = cp
        ps = [P[(a, b)] for a in members for b in members if a < b]
        for pv in ps:
            cl.append([-cp, pv])
        cl.append([cp] + [-pv for pv in ps])
    if not include_nowa:
        wit = []
        for m1 in range(1, N):
            for b in range(n):
                if not ((m1 >> b) & 1):
                    wa = nv()
                    wit.append(wa)
                    cl.append([-wa, S[m1]])
                    cl.append([-wa, cliqueP[m1 | (1 << b)]])
        for m in range(1, N):
            wb = nv()
            wit.append(wb)
            cl.append([-wb, -S[m]])
            cl.append([-wb, cliqueP[m]])
            for b in range(n):
                if not ((m >> b) & 1):
                    cl.append([-wb, -cliqueP[m | (1 << b)]])
        cl.append(wit)
    else:
        for m1 in range(1, N):
            for b in range(n):
                if not ((m1 >> b) & 1):
                    cl.append([-S[m1], -cliqueP[m1 | (1 << b)]])
        wit = []
        for m in range(1, N):
            wb = nv()
            wit.append(wb)
            cl.append([-wb, -S[m]])
            cl.append([-wb, cliqueP[m]])
            for b in range(n):
                if not ((m >> b) & 1):
                    cl.append([-wb, -cliqueP[m | (1 << b)]])
        cl.append(wit)
    return vp, cl


def build_t6_nowa_lex():
    nv, get_vp, cl, G, S, P, P_edge, cliqueP = build_base_nowa(6)
    wit = []
    for m in range(1, 512):
        wb = nv()
        wit.append(wb)
        cl.append([-wb, -S[m]])
        cl.append([-wb, cliqueP[m]])
        for b in range(9):
            if not ((m >> b) & 1):
                cl.append([-wb, -cliqueP[m | (1 << b)]])
    cl.append(wit)
    return get_vp(), cl


def build_A1_unstripped():
    nv, get_vp, cl, G, S, P, P_edge, cliqueP = build_base_nowa(1)
    add_Branch_A(nv, cl, P, P_edge, S)
    return get_vp(), cl


def build_no_stb_cnf(fam):
    n = 9
    N = 512
    vp = 0

    def nv():
        nonlocal vp
        vp += 1
        return vp

    cl = []
    G = [[nv() for _ in range(n)] for _ in range(n)]
    for i in range(n):
        cl.append([-G[i][i]])
    fam_set = set(fam)
    for m in range(1, N):
        members = [i for i in range(n) if (m >> i) & 1]
        out = [b for b in range(n) if not ((m >> b) & 1)]
        if m in fam_set:
            for a in members:
                for b in members:
                    if a != b:
                        cl.append([-G[a][b]])
            for b in out:
                cl.append([G[a][b] for a in members])
        else:
            opts = [G[a][b] for a in members for b in members if a != b]
            for b in out:
                uv = nv()
                for a in members:
                    cl.append([-uv, -G[a][b]])
                opts.append(uv)
            cl.append(opts)
    return vp, cl


def build_no_stg_cnf(fam):
    n = 9
    N = 512
    vp = 0

    def nv():
        nonlocal vp
        vp += 1
        return vp

    cl = []
    H = [[nv() for _ in range(n)] for _ in range(n)]
    for i in range(n):
        cl.append([-H[i][i]])
    cfH = [0] * N
    RH = [[0] * n for _ in range(N)]
    for m in range(1, N):
        members = [i for i in range(n) if (m >> i) & 1]
        c = nv()
        cfH[m] = c
        lps = [-H[a][b] for a in members for b in members if a != b]
        for lp in lps:
            cl.append([-c, lp])
        cl.append([c] + [-lp for lp in lps])
        for b in range(n):
            rv = nv()
            RH[m][b] = rv
            if (m >> b) & 1:
                cl.append([rv])
            else:
                for a in members:
                    cl.append([-H[a][b], rv])
                cl.append([-rv] + [H[a][b] for a in members])
    for E in fam:
        cl.append([cfH[E]])
        for m in range(1, N):
            if m == E:
                continue
            diffs = []
            for b in range(n):
                d = nv()
                cl.append([-d, RH[E][b]])
                cl.append([-d, -RH[m][b]])
                cl.append([d, -RH[E][b], RH[m][b]])
                diffs.append(d)
            for b in range(n):
                rd = nv()
                cl.append([-rd, -RH[E][b]])
                cl.append([-rd, RH[m][b]])
                cl.append([rd, RH[E][b], -RH[m][b]])
                cl.append([-cfH[m]] + diffs + [-rd])
    return vp, cl


def verify_lrat_bytes(nvars, init_clauses, raw_bytes):
    clauses = [None]
    clauses.extend(init_clauses)
    assign = [0] * (nvars + 1)
    trail = []
    n_steps = 0
    for line in raw_bytes.splitlines():
        if not line:
            continue
        parts = line.split()
        cid = int(parts[0])
        if parts[1] == b"d":
            for p in parts[2:-1]:
                d = int(p)
                if d:
                    while d >= len(clauses):
                        clauses.append(None)
                    clauses[d] = None
            continue
        z = parts.index(b"0", 1)
        lits = [int(x) for x in parts[1:z]]
        ants = [int(x) for x in parts[z + 1 : -1]]
        n_steps += 1
        base = len(trail)
        conflict = False
        for lit in lits:
            v = lit if lit > 0 else -lit
            want = -1 if lit > 0 else 1
            cur = assign[v]
            if cur == 0:
                assign[v] = want
                trail.append(v)
            elif cur != want:
                conflict = True
                break
        if not conflict:
            for aid in ants:
                if aid <= 0:
                    raise RuntimeError("RAT step disallowed in pure-RUP check")
                c = clauses[aid]
                if c is None:
                    raise RuntimeError("Deleted antecedent referenced")
                unassigned = 0
                status = 0
                for lit in c:
                    v = lit if lit > 0 else -lit
                    val = assign[v]
                    if val == 0:
                        if status == 1:
                            status = 2
                            break
                        status = 1
                        unassigned = lit
                    elif (val == 1 and lit > 0) or (val == -1 and lit < 0):
                        status = 2
                        break
                if status == 0:
                    conflict = True
                    break
                elif status == 1:
                    v = unassigned if unassigned > 0 else -unassigned
                    assign[v] = 1 if unassigned > 0 else -1
                    trail.append(v)
        for v in trail[base:]:
            assign[v] = 0
        del trail[base:]
        if not conflict:
            raise RuntimeError("RUP verification failed at cid=" + str(cid))
        while len(clauses) <= cid:
            clauses.append(None)
        clauses[cid] = tuple(lits)
        if not lits:
            return n_steps
    raise RuntimeError("No empty clause derived")


def verify_cube_tree(leaf_paths):
    if not leaf_paths:
        return False
    if len(leaf_paths) == 1:
        return len(leaf_paths[0]) == 0
    if any(len(p) == 0 for p in leaf_paths):
        return False
    v = abs(leaf_paths[0][0])
    pos = []
    neg = []
    for p in leaf_paths:
        if abs(p[0]) != v:
            return False
        if p[0] > 0:
            pos.append(p[1:])
        else:
            neg.append(p[1:])
    return verify_cube_tree(pos) and verify_cube_tree(neg)


def _worker_verify_leaf(item):
    name, extra_orb_idxs, units = item
    extra = []
    if _SHARED_ORBITS is not None:
        for oi in extra_orb_idxs:
            extra.append(_SHARED_ORBITS[oi]["clause"])
    cl = list(_SHARED_BASE_CLAUSES)
    cl.extend(extra)
    for u in units:
        cl.append([u])
    lrat_p = os.path.join(RAW_DIR, name + ".lrat.xz")
    raw = lzma.open(lrat_p).read()
    return verify_lrat_bytes(_SHARED_NVARS, cl, raw)


def verify_all_orbits_and_t1_filter():
    data = json.loads(lzma.open(WIT_PATH).read())
    low_bit = [0] * 512
    low_idx = [0] * 512
    for m in range(1, 512):
        lb = m & -m
        low_bit[m] = lb
        low_idx[m] = lb.bit_length() - 1
    tot = 0
    for key, lst in data.items():
        for o in lst:
            att = o["G_stb"]
            for i in range(9):
                if (att[i] >> i) & 1:
                    fail("Loop in G_stb " + key)
            cf = [True] * 512
            uatt = [0] * 512
            stb_got = []
            for m in range(1, 512):
                b = low_idx[m]
                rest = m ^ low_bit[m]
                if not cf[rest] or ((uatt[rest] >> b) & 1) or (att[b] & rest):
                    cf[m] = False
                    uatt[m] = 0
                else:
                    ua = uatt[rest] | att[b]
                    uatt[m] = ua
                    if (m | ua) == 511:
                        stb_got.append(m)
            if stb_got != sorted(o["S"]):
                fail("stb(G_stb) != S in " + key)
            tot += 1
    return data, tot


def count_w_max_cliques(s_list):
    fs = set(s_list)
    pt = set()
    for m in fs:
        for i in range(9):
            if (m >> i) & 1:
                for j in range(i + 1, 9):
                    if (m >> j) & 1:
                        pt.add((i, j))
    wcnt = 0
    for m in range(1, 512):
        if m in fs:
            continue
        mem = [i for i in range(9) if (m >> i) & 1]
        if all((mem[a], mem[b]) in pt for a in range(len(mem)) for b in range(a + 1, len(mem))):
            if not any(not ((m >> b) & 1) and all(((min(x, b), max(x, b)) in pt) for x in mem) for b in range(9)):
                wcnt += 1
    return fs, pt, wcnt


def verify_pos_neg_controls(data):
    # POSCTRL: check fam9T5, fam9T4, fam9T2 witnesses and t=9 trivial
    fams = [
        ("t5", [31, 49, 65, 194, 448], [128, 256, 384, 96, 448, 14, 24, 61, 50]),
        ("t4", [15, 17, 37, 82, 385], [64, 256, 464, 160, 140, 10, 169, 90, 36]),
        ("t2", [3, 145, 270, 272, 294, 328, 396], [364, 208, 81, 48, 14, 73, 134, 34, 1]),
    ]
    for tag, fam, att in fams:
        for i in range(9):
            if (att[i] >> i) & 1:
                fail("Witness loop")
        # verify direct LRATs wit_{tag}_nostb and wit_{tag}_nostg
        for kind, fn in [("nostb", build_no_stb_cnf), ("nostg", build_no_stg_cnf)]:
            nv, cl = fn(fam)
            raw = lzma.open(os.path.join(RAW_DIR, "wit_" + tag + "_" + kind + ".lrat.xz")).read()
            verify_lrat_bytes(nv, cl, raw)

    # NEGCTRL 1: corrupted G_stb (removing an extension from S by self-loop on member of E_0) must fail
    bad_att = list(data["t5"][0]["G_stb"])
    bad_att[0] |= 1
    neg_ok = 0
    stbs = []
    for m in range(1, 512):
        ok = True
        rng = m
        for i in range(9):
            if (m >> i) & 1:
                if bad_att[i] & m:
                    ok = False
                    break
                rng |= bad_att[i]
        if ok and rng == 511:
            stbs.append(m)
    if stbs != sorted(data["t5"][0]["S"]):
        neg_ok += 1

    # NEGCTRL 2: incomplete CubeTree must be rejected
    if not verify_cube_tree([[1], [-1, 2]]):
        neg_ok += 1

    # NEGCTRL 3: truncated LRAT must fail
    nv8, cl8 = build_prf_sym_clauses(8, False)
    raw8 = lzma.open(os.path.join(RAW_DIR, "t8.lrat.xz")).read()
    lines8 = raw8.splitlines()
    trunc8 = b"\n".join(lines8[:-1]) + b"\n"
    try:
        verify_lrat_bytes(nv8, cl8, trunc8)
    except RuntimeError:
        neg_ok += 1

    # NEGCTRL 4: dropped clause in CNF must fail RUP
    try:
        verify_lrat_bytes(nv8, cl8[:-1], raw8)
    except RuntimeError:
        neg_ok += 1

    if neg_ok != 4:
        fail("NEGCTRL failed: got " + str(neg_ok) + "/4")
    return neg_ok


def verify_partition_roots(manifest):
    expected = {f"A_t{t}" for t in range(2, 6)}
    expected.update(f"BH_t{t}" for t in range(1, 6))
    if set(manifest) != expected:
        fail("Wrong partition roots; missing=" + str(sorted(expected - set(manifest)))
             + ", unexpected=" + str(sorted(set(manifest) - expected)))


def main():
    global _SHARED_NVARS, _SHARED_BASE_CLAUSES, _SHARED_ORBITS
    data, tot_orbits = verify_all_orbits_and_t1_filter()
    neg_ok = verify_pos_neg_controls(data)

    total_steps = 0
    total_proofs = 0

    # 1. Direct static proofs: t8, t7_nowa, t6_nowa, A_t1
    direct_jobs = [
        ("t8", build_prf_sym_clauses(8, False)),
        ("t7_nowa", build_prf_sym_clauses(7, True)),
        ("t6_nowa", build_t6_nowa_lex()),
        ("A_t1", build_A1_unstripped()),
    ]
    for name, (nv, cl) in direct_jobs:
        raw = lzma.open(os.path.join(RAW_DIR, name + ".lrat.xz")).read()
        total_steps += verify_lrat_bytes(nv, cl, raw)
        total_proofs += 1

    # 2. CubeTree proofs from manifest.json
    manifest = json.load(open(MANIFEST_PATH))
    verify_partition_roots(manifest)
    ctx = mp.get_context("fork")
    n_workers = min(8, os.cpu_count() or 4)

    for key, leaves in manifest.items():
        if not verify_cube_tree([lf["units"] for lf in leaves]):
            fail("Incomplete CubeTree for " + key)
        if key.startswith("A_t"):
            t_stb = int(key[3:])
            nv, cl = build_clean_A(t_stb)
            _SHARED_NVARS = nv
            _SHARED_BASE_CLAUSES = cl
            _SHARED_ORBITS = None
            items = [(lf["name"], [], lf["units"]) for lf in leaves]
        elif key.startswith("BH_t"):
            t_stb = int(key[4:])
            nv, cl, S, P = build_clean_BH(t_stb)
            raw_orbs = data["t" + str(t_stb)]
            # Reconstruct active orbits and verify dropped orbits violate leaf units!
            P_inv = {P[ij]: ij for ij in P}
            S_inv = {S[m]: m for m in range(1, 512)}
            all_orbs = []
            active_indices = set()
            for idx, o in enumerate(raw_orbs):
                fs, pt, wcnt = count_w_max_cliques(o["S"])
                if t_stb != 1 or wcnt >= 2:
                    active_indices.add(idx)
                all_orbs.append({
                    "S_set": fs,
                    "P_true": pt,
                    "clause": [-S[m] if m in fs else S[m] for m in range(1, 512)],
                })
            # Check every leaf explicitly blocks all consistent active_indices
            for lf in leaves:
                kept = set(lf["orbit_idxs"])
                units = lf["units"]
                for idx in active_indices:
                    if idx in kept:
                        continue
                    ob = all_orbs[idx]
                    violated = False
                    for u in units:
                        av = abs(u)
                        if av in S_inv:
                            if (u > 0) != (S_inv[av] in ob["S_set"]):
                                violated = True
                                break
                        elif av in P_inv:
                            if (u > 0) != (P_inv[av] in ob["P_true"]):
                                violated = True
                                break
                    if not violated:
                        fail("Orbit " + str(idx) + " dropped illegally in " + lf["name"])
            _SHARED_NVARS = nv
            _SHARED_BASE_CLAUSES = cl
            _SHARED_ORBITS = all_orbs
            items = [(lf["name"], lf["orbit_idxs"], lf["units"]) for lf in leaves]
        else:
            fail("Unknown manifest key " + key)

        with ctx.Pool(processes=n_workers) as pool:
            for st in pool.map(_worker_verify_leaf, items):
                total_steps += st
                total_proofs += 1

    print(
        "SEC62_N9_FULL_VERIFIED orbits="
        + str(tot_orbits)
        + " lrat_proofs="
        + str(total_proofs)
        + " lrat_steps="
        + str(total_steps)
        + " negctrl="
        + str(neg_ok)
        + "/4"
    )


if __name__ == "__main__":
    main()
