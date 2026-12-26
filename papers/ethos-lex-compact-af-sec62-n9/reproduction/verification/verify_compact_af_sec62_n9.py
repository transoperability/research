#!/usr/bin/env python3
"""
Zero-trust pure-stdlib verifier for `ETHOS_LEX_COMPACT_AF_SEC62_N9`.
Verifies:
  1. First-principles AF evaluation (`eval_af`), looplessness, prf-compactness,
     nonempty stb, and 1-blocker obstructions to BOTH stb and stg on the three
     n = 9 minimal separation witnesses (t_stb = 5, 4, 2).
  2. Pure-RUP LRAT replay (no BreakID, no SAT solver trust) across:
       - Direct UNSAT proofs (`t8`, `t7_nowa`, `t6_nowa`)
       - Witness non-stb & non-stg UNSAT proofs (`wit_t5/t4/t2_nostb`, `wit_t5/t4/t2_nostg`)
       - Branch (A) locked-witness UNSAT proofs (`A_t1`, `A_t2`, `A_t3`, `A_t4`, `A_t5` as present)
  3. Positive controls (n=9 separation witnesses + asymmetric stb control F_na9)
     and negative controls (non-compact AF, non-blocker mutation, corrupt LRATs).
Pure Python 3 stdlib only; no floats; no asserts; no absolute user paths.
"""
import lzma
import os
import sys
import time

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DIR = os.path.join(BASE_DIR, "raw")


def eval_af(n, att_out):
    att_in = [0] * n
    for u in range(n):
        row = att_out[u]
        for v in range(n):
            if (row >> v) & 1:
                att_in[v] |= 1 << u
    full = (1 << n) - 1
    cf = []
    rng = [0] * (1 << n)
    adm = []
    for s in range(1 << n):
        ok = True
        o = s
        in_s = 0
        out_s = 0
        for u in range(n):
            if (s >> u) & 1:
                if att_out[u] & s:
                    ok = False
                    break
                o |= att_out[u]
                in_s |= att_in[u]
                out_s |= att_out[u]
        if ok:
            cf.append(s)
            rng[s] = o
            if (in_s & ~out_s) == 0:
                adm.append(s)
    stb = [s for s in cf if rng[s] == full]
    prf = [s for s in adm if not any(t != s and (s & t) == s for t in adm)]
    sem = [s for s in adm if not any(rng[t] != rng[s] and (rng[s] & rng[t]) == rng[s] for t in adm)]
    stg = [s for s in cf if not any(rng[t] != rng[s] and (rng[s] & rng[t]) == rng[s] for t in cf)]
    return stb, sem, prf, stg


def is_loopless(n, att_out):
    return all(((att_out[u] >> u) & 1) == 0 for u in range(n))


def is_prf_compact(n, att_out):
    if not is_loopless(n, att_out):
        return False, []
    stb, sem, prf, stg = eval_af(n, att_out)
    cov = 0
    for s in prf:
        cov |= s
    if cov != (1 << n) - 1:
        return False, prf
    return True, prf


def check_one_blocker(n, fam, E, b):
    if b < 0 or b >= n or E not in fam or ((E >> b) & 1):
        return False
    if not any((X >> b) & 1 for X in fam):
        return False
    P = set()
    for X in fam:
        for i in range(n):
            if (X >> i) & 1:
                for j in range(i + 1, n):
                    if (X >> j) & 1:
                        P.add((i, j))
    for u in range(n):
        if (E >> u) & 1:
            pair = (u, b) if u < b else (b, u)
            if pair not in P:
                return False
    return True


def add_lex_le(cl, nv, xs, ys):
    if len(xs) != len(ys):
        raise RuntimeError("lex vector length mismatch")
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
    n = 9
    N = 512
    nv, get_vp, cl, G, S, P, P_edge, cliqueP = build_base_nowa(6)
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


def build_A_cnf(t_stb):
    n = 9
    N = 512
    nv, get_vp, cl, G, S, P, P_edge, cliqueP = build_base_nowa(t_stb)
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
    return get_vp(), cl


def verify_lrat_bytes(nvars, clauses, raw_bytes):
    db = {}
    for idx, c in enumerate(clauses, 1):
        # deduplicate preserving semantic equivalence
        db[idx] = list(dict.fromkeys(c))
    derived_empty = False
    steps = 0
    for line in raw_bytes.decode("ascii").splitlines():
        toks = line.split()
        if not toks:
            continue
        cid = int(toks[0])
        if len(toks) > 1 and toks[1] == "d":
            for t in toks[2:]:
                v = int(t)
                if v == 0:
                    break
                db.pop(v, None)
            continue
        # parse added clause up to first 0, then hints up to second 0
        z1 = toks.index("0", 1)
        added = [int(t) for t in toks[1:z1]]
        z2 = toks.index("0", z1 + 1)
        hints = [int(t) for t in toks[z1 + 1 : z2]]
        # RUP check: assume negation of all literals in added
        falsified = set(-lit for lit in added)
        conflict = False
        for hid in hints:
            if hid < 0:
                raise RuntimeError("negative hint ID (RAT step rejected in pure-RUP verifier)")
            hc = db.get(hid)
            if hc is None:
                raise RuntimeError(f"missing hint clause {hid}")
            # unit-propagate under -added + forced literals
            unfalsified = [lit for lit in hc if -lit not in falsified]
            satisfied = any(lit in falsified for lit in hc)
            if satisfied:
                continue
            if len(unfalsified) == 0:
                conflict = True
                break
            if len(unfalsified) == 1:
                falsified.add(unfalsified[0])
            else:
                raise RuntimeError(f"hint {hid} not unit or conflict at step {cid}")
        if not conflict:
            raise RuntimeError(f"RUP check failed at step {cid}")
        db[cid] = list(dict.fromkeys(added))
        steps += 1
        if len(added) == 0:
            derived_empty = True
    if not derived_empty:
        raise RuntimeError("empty clause never derived")
    return steps


def verify_witness(name, fam, att, e0, blocker_e, blocker_b):
    ok_compact, prf = is_prf_compact(9, att)
    if not ok_compact or prf != sorted(fam):
        raise RuntimeError(f"{name}: prf mismatch")
    stb, sem, prf2, stg = eval_af(9, att)
    if e0 not in stb:
        raise RuntimeError(f"{name}: seed not in stb")
    if sem != stb:
        raise RuntimeError(f"{name}: sem != stb at n=9")
    if not check_one_blocker(9, fam, blocker_e, blocker_b):
        raise RuntimeError(f"{name}: 1-blocker check failed")


def main():
    t0_ns = time.time_ns()
    witnesses = [
        ("F_prf9_t5", [31, 49, 65, 194, 448], [128, 256, 384, 96, 448, 14, 24, 61, 50], 31, 65, 1),
        ("F_prf9_t4", [15, 17, 37, 82, 385], [64, 256, 464, 160, 140, 10, 169, 90, 36], 15, 17, 1),
        ("F_prf9_t2", [3, 145, 270, 272, 294, 328, 396], [364, 208, 81, 48, 14, 73, 134, 34, 1], 3, 272, 7),
    ]
    for name, fam, att, e0, be, bb in witnesses:
        verify_witness(name, fam, att, e0, be, bb)

    # Positive control: F_na9 (asymmetric stb witness at n=9, stb == sem == prf == stg != empty)
    fna9_fam = [1, 2, 132, 176, 296, 324, 336]
    fna9_att = [510, 509, 59, 215, 14, 70, 171, 331, 130]
    stb9, sem9, prf9, stg9 = eval_af(9, fna9_att)
    if not is_loopless(9, fna9_att) or stb9 != sorted(fna9_fam) or sem9 != stb9 or prf9 != stb9 or stg9 != stb9:
        raise RuntimeError("posctrl F_na9 failed")
    pos_ok = 4

    # LRAT replay
    specs = [
        ("t8", lambda: build_prf_sym_clauses(8, False)),
        ("t7_nowa", lambda: build_prf_sym_clauses(7, True)),
        ("t6_nowa", build_t6_nowa_lex),
        ("wit_t5_nostb", lambda: build_no_stb_cnf([31, 49, 65, 194, 448])),
        ("wit_t5_nostg", lambda: build_no_stg_cnf([31, 49, 65, 194, 448])),
        ("wit_t4_nostb", lambda: build_no_stb_cnf([15, 17, 37, 82, 385])),
        ("wit_t4_nostg", lambda: build_no_stg_cnf([15, 17, 37, 82, 385])),
        ("wit_t2_nostb", lambda: build_no_stb_cnf([3, 145, 270, 272, 294, 328, 396])),
        ("wit_t2_nostg", lambda: build_no_stg_cnf([3, 145, 270, 272, 294, 328, 396])),
        ("A_t1", lambda: build_A_cnf(1)),
        ("A_t2", lambda: build_A_cnf(2)),
        ("A_t3", lambda: build_A_cnf(3)),
        ("A_t4", lambda: build_A_cnf(4)),
        ("A_t5", lambda: build_A_cnf(5)),
    ]
    required = ["t8", "t7_nowa", "t6_nowa", "wit_t5_nostb", "wit_t5_nostg",
                "wit_t4_nostb", "wit_t4_nostg", "wit_t2_nostb", "wit_t2_nostg", "A_t1"]
    seen = {name for name, fn in specs if os.path.exists(os.path.join(RAW_DIR, f"{name}.lrat.xz"))}
    missing = [name for name in required if name not in seen]
    if missing:
        raise RuntimeError("missing required LRAT proof files: " + ", ".join(missing))
    lrat_count = 0
    total_steps = 0
    sample_cnf = None
    sample_raw = None
    for name, fn in specs:
        xz_p = os.path.join(RAW_DIR, f"{name}.lrat.xz")
        if not os.path.exists(xz_p):
            continue
        nv, cls = fn()
        with lzma.open(xz_p, "rb") as f:
            raw_bytes = f.read()
        steps = verify_lrat_bytes(nv, cls, raw_bytes)
        lrat_count += 1
        total_steps += steps
        if name == "wit_t5_nostb":
            sample_cnf = (nv, cls)
            sample_raw = raw_bytes

    if lrat_count != len(required) or sample_cnf is None:
        raise RuntimeError("LRAT proof count mismatch")

    # Negative controls
    neg_ok = 0
    # 1. Self-loop fails prf-compactness
    bad_loop = list(witnesses[0][2])
    bad_loop[0] |= 1
    ok_bad, _ = is_prf_compact(9, bad_loop)
    if ok_bad:
        raise RuntimeError("negctrl1 failed: self-loop accepted")
    neg_ok += 1

    # 2. Drop critical extension from fam destroys 1-blocker
    if check_one_blocker(9, [31, 49, 65, 448], 65, 1):
        raise RuntimeError("negctrl2 failed: broken 1-blocker accepted")
    neg_ok += 1

    # 3. Corrupt LRAT hint ID rejected
    lines = sample_raw.decode("ascii").splitlines()
    bad_lines = list(lines)
    for idx_l, ln in enumerate(bad_lines):
        toks = ln.split()
        if len(toks) > 1 and toks[1] != "d":
            z1 = toks.index("0", 1)
            toks.insert(z1 + 1, "999999999")
            bad_lines[idx_l] = " ".join(toks)
            break
    bad_lrat_1 = ("\n".join(bad_lines) + "\n").encode("ascii")
    rejected = False
    try:
        verify_lrat_bytes(sample_cnf[0], sample_cnf[1], bad_lrat_1)
    except RuntimeError:
        rejected = True
    if not rejected:
        raise RuntimeError("negctrl3 failed: corrupt hint accepted")
    neg_ok += 1

    # 4. Truncated LRAT (missing empty clause) rejected
    lines = sample_raw.decode("ascii").splitlines()
    bad_lrat_2 = ("\n".join(lines[:-1]) + "\n").encode("ascii")
    rejected2 = False
    try:
        verify_lrat_bytes(sample_cnf[0], sample_cnf[1], bad_lrat_2)
    except RuntimeError:
        rejected2 = True
    if not rejected2:
        raise RuntimeError("negctrl4 failed: truncated LRAT accepted")
    neg_ok += 1

    dt_ms = (time.time_ns() - t0_ns) // 1000000
    print(f"ETHOS_SEC62_N9_VERIFIED witnesses=3 lrat_proofs={lrat_count} lrat_steps={total_steps} posctrl={pos_ok}/4 negctrl={neg_ok}/4 ms={dt_ms}")


if __name__ == "__main__":
    main()
