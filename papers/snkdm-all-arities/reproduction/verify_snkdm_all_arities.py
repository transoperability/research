#!/usr/bin/env python3
"""
Exact pure-integer verifier for the universal circulant + Mobius-ladder
degree-d hypergraph gadget for Symmetric Numerical k-Dimensional Matching
(SNkDM) across all fixed arities k >= 3.

Read-and-print only: stdlib sys only, zero float, zero assert, zero try,
zero division operators (/ or //), zero file writes.
Dual-mode: python3 -I -S -B -W error == python3 -I -S -B -O -W error.
Negative controls: --negative 1 | --negative 2 | --negative 3 -> exit 1.
"""

import sys

FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK64 = (1 << 64) - 1
MOD = 1000000007


def fnv_mix(h, val):
    v = val if val >= 0 else -val
    tag = 1 if val >= 0 else 2
    h = ((h ^ tag) * FNV_PRIME) & MASK64
    if v == 0:
        return ((h ^ 0) * FNV_PRIME) & MASK64
    while v > 0:
        h = ((h ^ (v & 255)) * FNV_PRIME) & MASK64
        v = v >> 8
    return h


def check(cond, msg):
    if not cond:
        sys.stderr.write("CHECK_FAILED: " + msg + "\n")
        sys.exit(1)


def idiv(a, b):
    q, _ = divmod(a, b)
    return q


def imod(a, b):
    _, r = divmod(a, b)
    return r


def mod_pow(base, pwr, mod):
    res = 1
    b = imod(base, mod)
    e = pwr
    while e > 0:
        if (e & 1) == 1:
            res = imod(res * b, mod)
        b = imod(b * b, mod)
        e = e >> 1
    return res


def circulant_d_reg(nR, d):
    edges = []
    seen = {}
    half_d = idiv(d, 2)
    shifts = [s for s in range(1, half_d + 1)]
    if imod(d, 2) == 1:
        shifts.append(idiv(nR, 2))
    for u in range(nR):
        for s in shifts:
            v = imod(u + s, nR)
            a, b = (u, v) if u < v else (v, u)
            key = a * nR + b
            if key not in seen:
                seen[key] = 1
                edges.append((a, b))
    edges.sort()
    return edges


def build_mobius_gadget(d, nR):
    G = circulant_d_reg(nR, d)
    nE = len(G)
    check(2 * nE == d * nR, "2*nE == d*nR")
    check(imod(nE, 3) == 0, "3 | nE")
    L = nE + 3
    m1 = idiv(2 * L, 3)
    half_m1 = idiv(m1, 2)
    j_edges = [(i, imod(i + 1, m1)) for i in range(m1)]
    j_edges.extend((i, i + half_m1) for i in range(half_m1))
    check(len(j_edges) == L, "len(j_edges) == L")

    p_idx = (0, idiv(L, 3), idiv(2 * L, 3))
    other_idx = [idx for idx in range(L) if idx not in p_idx]

    nv = 3 + nR + nE + 2 * L
    sub_base = 3 + nR + nE
    fillers = []
    mults = []
    core_verts = [[] for _ in range(m1)]
    other_pos = {other_idx[pos]: pos for pos in range(len(other_idx))}

    for idx in range(L):
        u, v = j_edges[idx]
        su = sub_base + 2 * idx
        sv = sub_base + 2 * idx + 1
        if idx == p_idx[0]:
            b_v = 0
        elif idx == p_idx[1]:
            b_v = 1
        elif idx == p_idx[2]:
            b_v = 2
        else:
            b_v = 3 + nR + other_pos[idx]
        fillers.append((b_v, su, sv))
        mults.append(d - 1)
        core_verts[u].append(su)
        core_verts[v].append(sv)

    for u in range(m1):
        cv = core_verts[u]
        check(len(cv) == 3, "Mobius core vertex degree 3")
        fillers.append((cv[0], cv[1], cv[2]))
        mults.append(1)

    for e_num in range(nE):
        a, b = G[e_num]
        fillers.append((3 + nR + e_num, 3 + a, 3 + b))
        mults.append(1)

    return nv, fillers, mults, G, j_edges, p_idx, other_idx, m1, L


def solve_tree_flow(m1, j_edges, bvals):
    L = len(j_edges)
    sv_u = [0] * L
    sv_v = [0] * L
    vsum = [0] * m1
    for idx in range(m1 - 1, L):
        sv_u[idx] = -bvals[idx]
        sv_v[idx] = 0
        u, v = j_edges[idx]
        vsum[u] += sv_u[idx]
        vsum[v] += sv_v[idx]
    for i in range(m1 - 1):
        sv_u[i] = -vsum[i]
        sv_v[i] = -bvals[i] - sv_u[i]
        vsum[i] += sv_u[i]
        vsum[i + 1] += sv_v[i]
    for u in range(m1):
        check(vsum[u] == 0, "tree flow vertex conservation")
    for idx in range(L):
        check(sv_u[idx] + sv_v[idx] + bvals[idx] == 0, "tree flow edge balance")
    return sv_u, sv_v


def check_mod_rank_and_zero_spurious(d, nv, fillers):
    # Compute nullspace basis over F_p (p = 1000000007) for fillers + F_0 = (0,1,2)
    rows = []
    allowed = {(0, 1, 2)}
    for f in fillers:
        row = [0] * nv
        row[f[0]] += 1
        row[f[1]] += 1
        row[f[2]] += 1
        rows.append(row)
        allowed.add(tuple(sorted(f)))
    f0 = [0] * nv
    f0[0] = 1
    f0[1] = 1
    f0[2] = 1
    rows.append(f0)

    nrows = len(rows)
    piv_cols = []
    r0 = 0
    for c in range(nv):
        p = -1
        for i in range(r0, nrows):
            if rows[i][c] != 0:
                p = i
                break
        if p == -1:
            continue
        rows[r0], rows[p] = rows[p], rows[r0]
        inv = mod_pow(rows[r0][c], MOD - 2, MOD)
        rr = rows[r0]
        for j in range(c, nv):
            rr[j] = imod(rr[j] * inv, MOD)
        for i in range(nrows):
            if i != r0 and rows[i][c] != 0:
                fac = rows[i][c]
                ri = rows[i]
                for j in range(c, nv):
                    ri[j] = imod(ri[j] - fac * rr[j], MOD)
        piv_cols.append(c)
        r0 += 1

    piv_set = set(piv_cols)
    free_cols = [c for c in range(nv) if c not in piv_set]
    kdim = len(free_cols)
    # Build random-free deterministic fingerprint hash over F_p nullspace
    weights = [mod_pow(1315423911, t + 1, MOD) for t in range(kdim)]
    vhash = [0] * nv
    for t in range(kdim):
        fc = free_cols[t]
        wt = weights[t]
        vhash[fc] = imod(vhash[fc] + wt, MOD)
        for i in range(r0):
            pc = piv_cols[i]
            val = imod(-rows[i][fc], MOD)
            vhash[pc] = imod(vhash[pc] + wt * val, MOD)

    # Hash lookup for all 3-multisets (u <= v <= w)
    neg_map = {}
    for w in range(nv):
        key = imod(-vhash[w], MOD)
        if key not in neg_map:
            neg_map[key] = []
        neg_map[key].append(w)

    spurious = 0
    for u in range(nv):
        hu = vhash[u]
        for v in range(u, nv):
            s = imod(hu + vhash[v], MOD)
            cands = neg_map.get(s)
            if cands is not None:
                for w in cands:
                    if w >= v and (u, v, w) not in allowed:
                        spurious += 1

    check(spurious == 0, "spurious == 0 for d=" + str(d))
    return kdim


def suite_a_universal_all_d(neg_mode):
    h = FNV_OFFSET
    d_list = (3, 4, 5, 6, 7, 8, 9, 10, 11)
    total_fillers = 0
    for d in d_list:
        q = idiv(d, 6) + 1
        if q < 2:
            q = 2
        nR = 6 * q
        nv, fillers, mults, G, j_edges, p_idx, other_idx, m1, L = build_mobius_gadget(d, nR)
        nE = len(G)
        check(imod(nv, 3) == 0, "A1 3 | V_d")
        check(nv == 3 * (3 * d * q + 2 * q + 3), "A1 closed-form V_d")

        # Degree lock
        deg = [0] * nv
        deg[0] = 1
        deg[1] = 1
        deg[2] = 1
        for idx in range(len(fillers)):
            f = fillers[idx]
            mu = mults[idx]
            deg[f[0]] += mu
            deg[f[1]] += mu
            deg[f[2]] += mu
        for v in range(nv):
            check(deg[v] == d, "A1 deg == d")

        # Kirchhoff source flow sigma
        s0, s1, s2 = -5, 4, -5
        S_sum = s0 + s1 + s2
        sig = [0] * nv
        sig[0] = d * nR * s0
        sig[1] = d * nR * s1
        sig[2] = d * nR * s2
        for a in range(nR):
            sig[3 + a] = S_sum
        for e_num in range(nE):
            sig[3 + nR + e_num] = -2 * S_sum
        other_pos = {other_idx[pos]: pos for pos in range(len(other_idx))}
        bvals = [0] * L
        for idx in range(L):
            if idx == p_idx[0]:
                bvals[idx] = sig[0]
            elif idx == p_idx[1]:
                bvals[idx] = sig[1]
            elif idx == p_idx[2]:
                bvals[idx] = sig[2]
            else:
                bvals[idx] = sig[3 + nR + other_pos[idx]]
        sv_u, sv_v = solve_tree_flow(m1, j_edges, bvals)
        sub_base = 3 + nR + nE
        for idx in range(L):
            sig[sub_base + 2 * idx] = sv_u[idx]
            sig[sub_base + 2 * idx + 1] = sv_v[idx]
        if neg_mode == 3 and d == 5:
            sig[0] += 1
        for f in fillers:
            check(sig[f[0]] + sig[f[1]] + sig[f[2]] == 0, "A2 filler sigma sum == 0")
        check(sum(sig) == nR * S_sum, "A2 automatic consistency")

        # Nonzero group coefficients h
        hv = [0] * nv
        Rh = [2 * a + 1 for a in range(nR - 1)]
        Rh.append(-sum(Rh))
        for a in range(nR):
            hv[3 + a] = Rh[a]
        for e_num in range(nE):
            a, b = G[e_num]
            hv[3 + nR + e_num] = -(Rh[a] + Rh[b])
        hb = [0] * L
        for idx in range(L):
            if idx not in p_idx:
                hb[idx] = hv[3 + nR + other_pos[idx]]
        h_u, h_v = solve_tree_flow(m1, j_edges, hb)
        half_m1 = idiv(m1, 2)
        for i in range(half_m1):
            cidx = m1 + i
            au = h_u[cidx] if h_u[cidx] >= 0 else -h_u[cidx]
            av = h_v[cidx] if h_v[cidx] >= 0 else -h_v[cidx]
            delta = au + av + 1
            h_u[cidx] += delta
            h_v[cidx] -= delta
            for j in range(i, i + half_m1):
                h_u[j] -= delta
                h_v[j] += delta
        C_cyc = 0
        for i in range(m1):
            au = h_u[i] if h_u[i] >= 0 else -h_u[i]
            av = h_v[i] if h_v[i] >= 0 else -h_v[i]
            if au > C_cyc:
                C_cyc = au
            if av > C_cyc:
                C_cyc = av
        C_cyc += 1
        for i in range(m1):
            h_u[i] += C_cyc
            h_v[i] -= C_cyc
        for idx in range(L):
            hv[sub_base + 2 * idx] = h_u[idx]
            hv[sub_base + 2 * idx + 1] = h_v[idx]
        if neg_mode == 2 and d == 5:
            hv[3] = 0
        check(hv[0] == 0 and hv[1] == 0 and hv[2] == 0, "A3 port h == 0")
        for v in range(3, nv):
            check(hv[v] != 0, "A3 private h != 0")
        for f in fillers:
            check(hv[f[0]] + hv[f[1]] + hv[f[2]] == 0, "A3 filler h sum == 0")
        check(sum(hv) == 0, "A3 sum(h) == 0")

        total_fillers += len(fillers)
        h = fnv_mix(h, nv)
        h = fnv_mix(h, len(fillers))
        h = fnv_mix(h, C_cyc)
    return h, len(d_list), total_fillers


def suite_b_rank_and_zero_spurious(neg_mode):
    h = FNV_OFFSET
    cases = ((3, 12), (4, 12), (5, 6 if neg_mode == 1 else 12), (7, 12))
    total_triples_formula = 0
    for d, nR in cases:
        nv, fillers, _, _, _, _, _, _, _ = build_mobius_gadget(d, nR)
        kdim = check_mod_rank_and_zero_spurious(d, nv, fillers)
        total_triples_formula += idiv(nv * (nv + 1) * (nv + 2), 6)
        h = fnv_mix(h, d)
        h = fnv_mix(h, nv)
        h = fnv_mix(h, kdim)
    return h, total_triples_formula


def suite_c_concrete_sn5dm_e2e():
    h = FNV_OFFSET
    d = 5
    nR = 12
    nv, fillers, mults, G, j_edges, p_idx, other_idx, m1, L = build_mobius_gadget(d, nR)
    nE = len(G)
    sub_base = 3 + nR + nE
    other_pos = {other_idx[pos]: pos for pos in range(len(other_idx))}

    # Two mixed groups: main triples cross groups (0, nv+1, nv+2) and (nv+0, 1, 2)
    groups_s = ((-5, 4, -5), (1, -2, 7))
    orig_w = []
    for gi in range(2):
        s0, s1, s2 = groups_s[gi]
        S_sum = s0 + s1 + s2
        sig = [0] * nv
        sig[0] = d * nR * s0
        sig[1] = d * nR * s1
        sig[2] = d * nR * s2
        for a in range(nR):
            sig[3 + a] = S_sum
        for e_num in range(nE):
            sig[3 + nR + e_num] = -2 * S_sum
        bvals = [0] * L
        for idx in range(L):
            if idx == p_idx[0]:
                bvals[idx] = sig[0]
            elif idx == p_idx[1]:
                bvals[idx] = sig[1]
            elif idx == p_idx[2]:
                bvals[idx] = sig[2]
            else:
                bvals[idx] = sig[3 + nR + other_pos[idx]]
        sv_u, sv_v = solve_tree_flow(m1, j_edges, bvals)
        for idx in range(L):
            sig[sub_base + 2 * idx] = sv_u[idx]
            sig[sub_base + 2 * idx + 1] = sv_v[idx]
        orig_w.extend(sig)

    shift0 = 1 - min(orig_w)
    pos_w = [w + shift0 for w in orig_w]
    T_orig = 3 * shift0
    N_orig = len(pos_w)
    check(3 * sum(pos_w) == N_orig * T_orig, "C1 consistent shifted catalogue")

    D_dum = idiv((d - 3) * N_orig, 3)
    L_pad = d * (max(pos_w) + 1) + T_orig + 1
    B_pad = 3 * L_pad + T_orig + (d - 3)
    cat = [L_pad + pw for pw in pos_w]
    cat.extend(1 for _ in range(D_dum))
    M_tot = len(cat)
    check(M_tot == 370, "C1 total SN5DM catalogue size == 370")
    check(d * sum(cat) == M_tot * B_pad, "C1 forced average B_pad exact")

    usage = [0] * M_tot
    tuples_5 = []
    dum_cursor = 0
    for mt in ((0, nv + 1, nv + 2), (nv, 1, 2)):
        d1 = N_orig + imod(dum_cursor, D_dum)
        dum_cursor += 1
        d2 = N_orig + imod(dum_cursor, D_dum)
        dum_cursor += 1
        tuples_5.append((mt[0], mt[1], mt[2], d1, d2))
    for gi in range(2):
        base = gi * nv
        for idx in range(len(fillers)):
            f = fillers[idx]
            for _ in range(mults[idx]):
                d1 = N_orig + imod(dum_cursor, D_dum)
                dum_cursor += 1
                d2 = N_orig + imod(dum_cursor, D_dum)
                dum_cursor += 1
                tuples_5.append((base + f[0], base + f[1], base + f[2], d1, d2))

    check(len(tuples_5) == M_tot, "C2 370 5-tuples")
    for tp in tuples_5:
        s = 0
        for u in tp:
            usage[u] += 1
            s += cat[u]
        check(s == B_pad, "C2 exact forced average sum")
    for u in range(M_tot):
        check(usage[u] == d, "C2 every item used 5 times")

    h = fnv_mix(h, M_tot)
    h = fnv_mix(h, B_pad)
    h = fnv_mix(h, len(tuples_5))
    return h, M_tot, B_pad


def main():
    neg_mode = 0
    if len(sys.argv) > 1 and sys.argv[1] == "--negative":
        neg_mode = 1
        if len(sys.argv) > 2:
            if sys.argv[2] == "2":
                neg_mode = 2
            elif sys.argv[2] == "3":
                neg_mode = 3

    hA, nd, tf = suite_a_universal_all_d(neg_mode)
    hB, ttc = suite_b_rank_and_zero_spurious(neg_mode)
    hC, mtot, bpad = suite_c_concrete_sn5dm_e2e()
    total = fnv_mix(fnv_mix(fnv_mix(FNV_OFFSET, hA), hB), hC)

    print("SUITE_A_ARITIES_VERIFIED=" + str(nd))
    print("SUITE_A_TOTAL_FILLERS=" + str(tf))
    print("SUITE_A_FNV1A_64=" + format(hA, "016x"))
    print("SUITE_B_MOD_RANK_ARITIES=3,4,5,7")
    print("SUITE_B_MULTISETS_COUNT_FORMULA=" + str(ttc))
    print("SUITE_B_FNV1A_64=" + format(hB, "016x"))
    print("SUITE_C_SN5DM_CATALOGUE_SIZE=" + str(mtot))
    print("SUITE_C_SN5DM_FORCED_TARGET=" + str(bpad))
    print("SUITE_C_FNV1A_64=" + format(hC, "016x"))
    print("TOTAL_FNV1A_64=" + format(total, "016x"))
    print("STATUS=PASS_ALL")


if __name__ == "__main__":
    main()
