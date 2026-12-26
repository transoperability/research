#!/usr/bin/env python3
"""
Fast Independent Verifier for TENSOR_RANK_233_GF4:
Proves R_{F_4}(<2, 3, 3>) = 15 from scratch + independently replays the complete
nonexistence proof traces for both 0-rank-2 (6,806 nodes) and >=1-rank-2 (10,573 nodes).
"""
import argparse
import gzip
import json
import os
import time
from collections import deque

MUL4 = [[0,0,0,0],[0,1,2,3],[0,2,3,1],[0,3,1,2]]
INV4 = [0,1,3,2]

SCALE_BYTE = [[0]*256 for _ in range(4)]
for s in range(4):
    for b in range(256):
        out = 0
        for c in range(4):
            x = (b >> (2*c)) & 3
            if x:
                out |= MUL4[s][x] << (2*c)
        SCALE_BYTE[s][b] = out

SCALE12 = [[0]*4096 for _ in range(4)]
CANON12 = [0]*4096
for r in range(4096):
    b0, b1 = r & 255, (r >> 8) & 15
    for s in range(4):
        SCALE12[s][r] = SCALE_BYTE[s][b0] | (SCALE_BYTE[s][b1] << 8)
    for c in range(6):
        x = (r >> (2*c)) & 3
        if x:
            CANON12[r] = SCALE12[INV4[x]][r]
            break

GEN12 = [[0]*4096 for _ in range(7)]
for v in range(4096):
    a=(v>>0)&3; b=(v>>2)&3; c=(v>>4)&3; d=(v>>6)&3; e=(v>>8)&3; f=(v>>10)&3
    g_vecs = (
        (d,e,f,a,b,c),
        (a^d,b^e,c^f,d,e,f),
        (MUL4[2][a],MUL4[2][b],MUL4[2][c],d,e,f),
        (b,a,c,e,d,f),
        (b,c,a,e,f,d),
        (a^b,b,c,d^e,e,f),
        (MUL4[2][a],b,c,MUL4[2][d],e,f),
    )
    for g in range(7):
        nv = g_vecs[g]
        GEN12[g][v] = nv[0] | (nv[1]<<2) | (nv[2]<<4) | (nv[3]<<6) | (nv[4]<<8) | (nv[5]<<10)

def scale_gen(row: int, s: int) -> int:
    if s == 0: return 0
    if s == 1: return row
    sb = SCALE_BYTE[s]
    out = 0; shift = 0
    while row:
        out |= sb[row & 255] << shift
        row >>= 8; shift += 8
    return out

def canon_gen(row: int, ncols: int) -> int:
    for c in range(ncols):
        x = (row >> (2*c)) & 3
        if x:
            return scale_gen(row, INV4[x])
    return 0

def rref6_key_only(A):
    # Unrolled in-place RREF on list A (copied) -> returns packed mat_key12 directly!
    m = len(A)
    r = 0
    S12 = SCALE12
    for c in range(6):
        sh = 2 * c
        p = -1
        for i in range(r, m):
            if (A[i] >> sh) & 3:
                p = i; break
        if p == -1: continue
        if p != r: A[r], A[p] = A[p], A[r]
        ar = A[r] = S12[INV4[(A[r] >> sh) & 3]][A[r]]
        for i in range(m):
            if i != r:
                f = (A[i] >> sh) & 3
                if f: A[i] ^= S12[f][ar]
        r += 1
        if r == 6: break
    if r == 1: return 1 | (A[0] << 4)
    if r == 2: return 2 | (A[0] << 4) | (A[1] << 16)
    if r == 3: return 3 | (A[0] << 4) | (A[1] << 16) | (A[2] << 28)
    k = r
    for i in range(r): k |= A[i] << (4 + 12*i)
    return k

def rref6_fast(rows):
    A = list(rows)
    m = len(A); r = 0; pivs = []
    S12 = SCALE12
    for c in range(6):
        sh = 2 * c; p = -1
        for i in range(r, m):
            if (A[i] >> sh) & 3: p = i; break
        if p == -1: continue
        A[r], A[p] = A[p], A[r]
        ar = A[r] = S12[INV4[(A[r] >> sh) & 3]][A[r]]
        for i in range(m):
            if i != r:
                f = (A[i] >> sh) & 3
                if f: A[i] ^= S12[f][ar]
        pivs.append(c); r += 1
    return A[:r], pivs

def rref_gen(rows, ncols: int):
    if ncols == 6:
        return rref6_fast(rows)
    A = list(rows); m = len(A); r = 0; pivs = []
    for c in range(ncols):
        sh = 2 * c; p = -1
        for i in range(r, m):
            if (A[i] >> sh) & 3: p = i; break
        if p == -1: continue
        A[r], A[p] = A[p], A[r]
        ar = A[r] = scale_gen(A[r], INV4[(A[r] >> sh) & 3])
        for i in range(m):
            if i != r:
                f = (A[i] >> sh) & 3
                if f: A[i] ^= scale_gen(ar, f)
        pivs.append(c); r += 1
    return A[:r], pivs

def mat_key12(rows) -> int:
    n = len(rows)
    if n == 1: return 1 | (rows[0] << 4)
    if n == 2: return 2 | (rows[0] << 4) | (rows[1] << 16)
    if n == 3: return 3 | (rows[0] << 4) | (rows[1] << 16) | (rows[2] << 28)
    k = n
    for i, r in enumerate(rows): k |= r << (4 + 12*i)
    return k

def perp_key12(rows) -> int:
    A, pivs = rref6_fast(rows)
    is_piv = set(pivs)
    S = []
    for f in range(6):
        if f not in is_piv:
            x = 1 << (2*f)
            for ri, p in enumerate(pivs):
                v = (A[ri] >> (2*f)) & 3
                if v: x |= v << (2*p)
            S.append(x)
    return rref6_key_only(S)

def unpack12(k: int):
    d = k & 15
    return [(k >> (4 + 12*i)) & 4095 for i in range(d)]

def mat_rank4(r12: int) -> int:
    a=(r12>>0)&3; b=(r12>>2)&3; c=(r12>>4)&3
    d=(r12>>6)&3; e=(r12>>8)&3; f=(r12>>10)&3
    if (MUL4[a][e]^MUL4[b][d]) or (MUL4[a][f]^MUL4[c][d]) or (MUL4[b][f]^MUL4[c][e]): return 2
    return 1 if r12 else 0

def row_col_dims4(rows):
    rs, cs = [], []
    for b in rows:
        a=(b>>0)&3; x=(b>>2)&3; c=(b>>4)&3; d=(b>>6)&3; e=(b>>8)&3; f=(b>>10)&3
        rs.append(a | (x<<2) | (c<<4)); rs.append(d | (e<<2) | (f<<4))
        cs.append(a | (d<<2)); cs.append(x | (e<<2)); cs.append(c | (f<<2))
    return len(rref_gen(rs, 3)[0]), len(rref_gen(cs, 2)[0])

def modeB_generic(V, pivs, ncols: int, u_len: int, w_len: int, max_test_r: int) -> int:
    rho = len(V)
    if max_test_r < rho: return rho
    max_e = max_test_r - rho
    assert max_e <= 2
    is_piv = set(pivs)
    nonpiv = [c for c in range(ncols) if c not in is_piv]
    q = len(nonpiv)

    us = [m for m in range(1, 1 << (2*u_len)) if canon_gen(m, u_len) == m]
    ws = [m for m in range(1, 1 << (2*w_len)) if canon_gen(m, w_len) == m]
    shift_w = 2 * w_len
    piv_v = list(zip(pivs, V))
    w_nibbles = [[(w >> (2*k)) & 3 for k in range(w_len)] for w in ws]
    zspan = []
    buckets = {}

    if q <= 9:
        szq = 1 << (2*q)
        sb = SCALE_BYTE
        SC_Q2 = [0]*szq; SC_Q3 = [0]*szq; CAN_Q = [0]*szq; LEAD_Q = [0]*szq
        for r in range(szq):
            b0 = r & 255; b1 = (r >> 8) & 255; b2 = (r >> 16) & 3
            SC_Q2[r] = sb[2][b0] | (sb[2][b1] << 8) | (sb[2][b2] << 16)
            SC_Q3[r] = sb[3][b0] | (sb[3][b1] << 8) | (sb[3][b2] << 16)
        SC_Q = (None, None, SC_Q2, SC_Q3)
        for r in range(1, szq):
            for c in range(q):
                x = (r >> (2*c)) & 3
                if x:
                    LEAD_Q[r] = x
                    CAN_Q[r] = r if x == 1 else SC_Q[INV4[x]][r]
                    break
        can_q = CAN_Q.__getitem__
    else:
        can_q = lambda r: canon_gen(r, q)

    for u in us:
        u_vals = [(u >> (2*i)) & 3 for i in range(u_len)]
        mat_basis = [[0]*4 for _ in range(w_len)]
        proj_basis = [[0]*4 for _ in range(w_len)]
        for k in range(w_len):
            base_mat = 0
            for i, ui in enumerate(u_vals):
                if ui: base_mat |= ui << (i * shift_w + 2*k)
            red = base_mat
            for p, vr in piv_v:
                f = (red >> (2*p)) & 3
                if f: red ^= scale_gen(vr, f)
            p0 = 0
            for qi, np in enumerate(nonpiv):
                v = (red >> (2*np)) & 3
                if v: p0 |= v << (2*qi)
            for s in (1, 2, 3):
                mat_basis[k][s] = scale_gen(base_mat, s)
                proj_basis[k][s] = scale_gen(p0, s)

        for wn in w_nibbles:
            mat = 0; proj = 0
            for k, wk in enumerate(wn):
                if wk:
                    mat ^= mat_basis[k][wk]
                    proj ^= proj_basis[k][wk]
            if proj == 0:
                zspan.append(mat)
            else:
                buckets.setdefault(can_q(proj), []).append(mat)

    zb, zpivs = rref_gen(zspan, ncols)
    zd = len(zb)
    if zd == rho: return rho
    zset = set(zpivs)
    wpivs = [p for p in pivs if p not in zset]
    m = len(wpivs)
    assert m == rho - zd

    def to_wvec(mat):
        for zp, zr in zip(zpivs, zb):
            f = (mat >> (2*zp)) & 3
            if f: mat ^= scale_gen(zr, f)
        w = 0
        for wi, wp in enumerate(wpivs):
            vv = (mat >> (2*wp)) & 3
            if vv: w |= vv << (2*wi)
        return w

    bks = []
    for k, mats in buckets.items():
        bas, _ = rref_gen(mats, ncols)
        sub_vecs = []
        g_mat = None
        for row in bas:
            red = row
            for p, vr in piv_v:
                f = (red >> (2*p)) & 3
                if f: red ^= scale_gen(vr, f)
            p0 = 0
            for qi, np in enumerate(nonpiv):
                vv = (red >> (2*np)) & 3
                if vv: p0 |= vv << (2*qi)
            if p0 == 0:
                w = to_wvec(row)
                if w: sub_vecs.append(w)
            else:
                for c in range(q):
                    xv = (p0 >> (2*c)) & 3
                    if xv:
                        row_n = scale_gen(row, INV4[xv])
                        break
                if g_mat is None:
                    g_mat = row_n
                else:
                    w = to_wvec(row_n ^ g_mat)
                    if w: sub_vecs.append(w)
        assert g_mat is not None
        sub_bas, _ = rref_gen(sub_vecs, m)
        bks.append((1 + len(sub_bas), k, to_wvec(g_mat), sub_bas))
    bks.sort(key=lambda x: -x[0])

    if max_e >= 1:
        for _, _, _, sub_bas in bks:
            if len(sub_bas) == m: return rho + 1

    if max_e >= 2:
        need = m + 2
        n_bks = len(bks)
        b_d = [b[0] for b in bks]
        b_k = [b[1] for b in bks]
        b_gw = [b[2] for b in bks]
        b_sub = [b[3] for b in bks]
        if q > 9:
            k2i_map = {b_k[idx]: idx for idx in range(n_bks)}
            for i in range(n_bks):
                d1 = b_d[i]
                if d1 * 5 < need: break
                ki = b_k[i]; gw1 = b_gw[i]; sub1 = b_sub[i]
                min_d2 = max(1, (need - d1 + 3) // 4)
                for j in range(i + 1, n_bks):
                    d2 = b_d[j]
                    if d2 < min_d2: break
                    kj = b_k[j]
                    idxs = []; leads = []; pot = d1 + d2; skip = False
                    for sc in (1, 2, 3):
                        xv = ki ^ scale_gen(kj, sc)
                        pt = canon_gen(xv, q)
                        idx = k2i_map.get(pt, -1)
                        if 0 <= idx < j: skip = True; break
                        if idx >= 0:
                            ld = 1
                            for c in range(q):
                                ch = (xv >> (2*c)) & 3
                                if ch: ld = ch; break
                            idxs.append((idx, sc, ld)); pot += b_d[idx]
                    if skip or pot < need: continue
                    vecs = sub1 + b_sub[j]
                    for idx, sc, ld in idxs:
                        vecs = vecs + b_sub[idx] + [scale_gen(b_gw[idx], ld) ^ gw1 ^ scale_gen(b_gw[j], sc)]
                    if len(rref_gen(vecs, m)[0]) == m:
                        return rho + 2
            return max_test_r + 1

        k2i = [-1] * (1 << (2*q))
        for idx, (_, ki, _, _) in enumerate(bks):
            k2i[ki] = idx; k2i[SC_Q2[ki]] = idx; k2i[SC_Q3[ki]] = idx
        b_k2 = [SC_Q2[k] for k in b_k]
        b_k3 = [SC_Q3[k] for k in b_k]
        use_mask = (m == 3)
        if use_mask:
            def bas_to_mask(bas):
                sp = [0]
                for b in bas:
                    sp = [y ^ scale_gen(b, s) for y in sp for s in (0, 1, 2, 3)]
                mk = 0
                for y in sp: mk |= 1 << y
                return mk
            b_mask = [bas_to_mask(sb_i) for sb_i in b_sub]
        for i in range(n_bks):
            d1 = b_d[i]
            if d1 * 5 < need: break
            ki = b_k[i]; gw1 = b_gw[i]; sub1 = b_sub[i]
            min_d2 = max(1, (need - d1 + 3) // 4)
            for j in range(i + 1, n_bks):
                d2 = b_d[j]
                if d2 < min_d2: break
                kj = b_k[j]
                i1 = k2i[ki ^ kj]
                if i1 >= 0:
                    if i1 < j: continue
                elif d1 + 3 * d2 < need:
                    continue
                i2 = k2i[ki ^ b_k2[j]]
                if 0 <= i2 < j: continue
                i3 = k2i[ki ^ b_k3[j]]
                if 0 <= i3 < j: continue
                pot = d1 + d2
                if i1 >= 0: pot += b_d[i1]
                if i2 >= 0: pot += b_d[i2]
                if i3 >= 0: pot += b_d[i3]
                if pot < need: continue
                if use_mask and i1 < 0 and i2 < 0 and i3 < 0:
                    if d1 == 3 and d2 == 3 and b_mask[i] == b_mask[j]: continue
                    if d1 == 3 and d2 == 2 and (b_mask[i] & b_mask[j]) == b_mask[j]: continue
                vecs = sub1 + b_sub[j]
                if i1 >= 0: vecs = vecs + b_sub[i1] + [scale_gen(b_gw[i1], LEAD_Q[ki ^ kj]) ^ gw1 ^ b_gw[j]]
                if i2 >= 0: vecs = vecs + b_sub[i2] + [scale_gen(b_gw[i2], LEAD_Q[ki ^ b_k2[j]]) ^ gw1 ^ scale_gen(b_gw[j], 2)]
                if i3 >= 0: vecs = vecs + b_sub[i3] + [scale_gen(b_gw[i3], LEAD_Q[ki ^ b_k3[j]]) ^ gw1 ^ scale_gen(b_gw[j], 3)]
                if len(rref_gen(vecs, m)[0]) == m:
                    return rho + 2
    return max_test_r + 1

def modeB_233(rows, max_test_r: int) -> int:
    d = len(rows); ncols = d * 6; V = []
    for r in range(3):
        for c in range(3):
            mat = 0
            for s in range(d):
                for i in range(2):
                    val = (rows[s] >> (2*(i*3+r))) & 3
                    if val: mat |= val << (2*(s*6 + 3*i + c))
            if mat: V.append(mat)
    V, pivs = rref_gen(V, ncols)
    return modeB_generic(V, pivs, ncols, d, 6, max_test_r)

def modeB_223(Yrows, test_r: int) -> int:
    h = len(Yrows); ncols = 4 * h; V = []
    for i in range(2):
        for k in range(3):
            mat = 0
            for j in range(2):
                for hh in range(h):
                    val = (Yrows[hh] >> (2*(j*3+k))) & 3
                    if val: mat |= val << (2*((i*2+j)*h + hh))
            if mat: V.append(mat)
    V, pivs = rref_gen(V, ncols)
    return modeB_generic(V, pivs, ncols, 4, h, test_r)

def verify_hk15(wpath: str):
    with open(wpath) as f: data = json.load(f)
    terms = data["hk15_terms"]; assert len(terms) == 15
    for a in range(6):
        i, j = a // 3, a % 3
        for b in range(9):
            j2, k = b // 3, b % 3
            for c in range(6):
                i2, k2 = c // 3, c % 3
                want = 1 if (i == i2 and j == j2 and k == k2) else 0
                acc = 0
                for u, v, w in terms:
                    acc ^= MUL4[MUL4[(u >> a) & 1][(v >> b) & 1]][(w >> c) & 1]
                assert acc == want
    basis = data["d4_oi5_rk1_basis"]; assert len(basis) == 4
    rows12 = []
    for m in basis:
        r12 = 0
        for idx, val in enumerate(m): r12 |= val << (2*idx)
        assert mat_rank4(r12) == 1
        rows12.append(r12)
    assert len(rref6_fast(rows12)[0]) == 4
    return True

def build_orbits_and_L():
    lines = [m for m in range(1, 4096) if CANON12[m] == m]
    assert len(lines) == 1365
    orbs = [ [[0]] ]; reps = [ [[]] ]; L = {0: 0}
    G0, G1, G2, G3, G4, G5, G6 = GEN12
    for d in range(1, 6):
        seeds = set()
        for rep in reps[d-1]:
            for l in lines:
                k = rref6_key_only(rep + [l])
                if (k & 15) == d: seeds.add(k)
        vis = {}
        d_orbs, d_reps = [], []
        for sk in sorted(seeds):
            if sk in vis: continue
            oid = len(d_orbs)
            orb = [sk]; vis[sk] = oid
            q = deque([sk])
            while q:
                cur = unpack12(q.popleft())
                for gt in GEN12:
                    nk = rref6_key_only([gt[row] for row in cur])
                    if nk not in vis:
                        vis[nk] = oid; orb.append(nk); q.append(nk)
            d_orbs.append(orb); d_reps.append(unpack12(sk))
        orbs.append(d_orbs); reps.append(d_reps)
    assert [len(orbs[d]) for d in range(1, 6)] == [2, 7, 11, 7, 2]
    assert [sum(len(o) for o in orbs[d]) for d in range(1, 6)] == [1365, 93093, 376805, 93093, 1365]

    for oi, rep in enumerate(reps[1]):
        v = 3 if mat_rank4(rep[0]) == 1 else 6
        for k in orbs[1][oi]: L[k] = v

    def hyper_bounds(rep, d):
        p4d = 1 << (2*d)
        c_list = [m for m in range(1, p4d) if canon_gen(m, d) == m]
        # Precompute x_vec for all x in 1..p4d-1!
        x_vecs = [0] * p4d
        for x in range(1, p4d):
            vec = 0
            for i in range(d):
                xi = (x>>(2*i))&3
                if xi: vec ^= SCALE12[xi][rep[i]]
            x_vecs[x] = vec
        mx, mn = 0, 100
        for c in c_list:
            sub = []
            c_nibs = [(c>>(2*i))&3 for i in range(d)]
            for x in range(1, p4d):
                dot = 0
                for i in range(d): dot ^= MUL4[c_nibs[i]][(x>>(2*i))&3]
                if dot == 0:
                    sub.append(x_vecs[x])
                    if len(sub) >= d - 1:
                        k = rref6_key_only(sub)
                        if (k & 15) == d - 1:
                            val = L[k]
                            if val > mx: mx = val
                            if val < mn: mn = val
                            break
        return mx, mn

    for oi, rep in enumerate(reps[2]):
        rd, cd = row_col_dims4(rep)
        mx, mn = hyper_bounds(rep, 2)
        lb = max(2, 3*rd, 3*cd, mx, 1+mn)
        if rd == 2 and cd == 2 and lb < 9:
            lb = max(lb, modeB_233(rep, 8))
        for k in orbs[2][oi]: L[k] = lb

    for oi, rep in enumerate(reps[3]):
        rd, cd = row_col_dims4(rep)
        mx, mn = hyper_bounds(rep, 3)
        lb = max(3, 3*rd, 3*cd, mx, 1+mn)
        if rd == 3 and cd == 2 and lb < 12:
            lb = max(lb, modeB_233(rep, 11))
        for k in orbs[3][oi]: L[k] = lb

    for oi, rep in enumerate(reps[4]):
        mx, mn = hyper_bounds(rep, 4)
        lb = max(mx, 1 + mn)
        if lb == 12 and len(orbs[4][oi]) == 1575:
            act = 0
            for c in [m for m in range(1, 256) if canon_gen(m, 4) == m]:
                sub = []
                for x in range(1, 256):
                    dot = 0
                    for i in range(4): dot ^= MUL4[(c>>(2*i))&3][(x>>(2*i))&3]
                    if dot == 0:
                        vec = 0
                        for i in range(4):
                            xi = (x>>(2*i))&3
                            if xi: vec ^= SCALE12[xi][rep[i]]
                        sub.append(vec)
                        if len(sub) >= 3:
                            k = rref6_key_only(sub)
                            if (k & 15) == 3:
                                if 12 - L[k] > 0: act += 1
                                break
            assert act <= 1
            lb = 13
        for k in orbs[4][oi]: L[k] = lb

    for oi, rep in enumerate(reps[5]):
        mx, mn = hyper_bounds(rep, 5)
        lb = max(mx, 1 + mn)
        for k in orbs[5][oi]: L[k] = lb

    for oi, rep in enumerate(reps[4]): assert modeB_223(rep, 6) >= 7
    for oi, rep in enumerate(reps[5]): assert modeB_223(rep, 7) >= 8

    def dist(d):
        m = {}
        for o in orbs[d]: v = L[o[0]]; m[v] = m.get(v, 0) + len(o)
        return m
    assert dist(1) == {3: 105, 6: 1260}
    assert dist(2) == {6: 4326, 9: 88767}
    assert dist(3) == {9: 75710, 12: 301095}
    assert dist(4) == {10: 21, 12: 89985, 13: 3087}
    assert dist(5) == {13: 1365}
    return L

def replay_traces(root: str, L: dict):
    meta_path = os.path.join(root, "certificates", "gf4_pts_meta.txt")
    pts12 = [0] * 1365; row12_to_id = {}; cs = [None] * 21
    with open(meta_path) as f:
        for line in f:
            parts = line.split()
            if parts[0] == "P":
                pid, r12 = int(parts[1]), int(parts[2])
                pts12[pid] = r12; row12_to_id[r12] = pid
            elif parts[0] == "Z":
                cs[int(parts[1])] = (int(parts[2]), int(parts[3]), int(parts[4]))

    kills = [0] * 1365
    for pid, r12 in enumerate(pts12):
        U = [(r12 >> (2*k)) & 3 for k in range(6)]
        mask = 0
        for zi, z in enumerate(cs):
            if (MUL4[U[0]][z[0]]^MUL4[U[1]][z[1]]^MUL4[U[2]][z[2]]) == 0 and \
               (MUL4[U[3]][z[0]]^MUL4[U[4]][z[1]]^MUL4[U[5]][z[2]]) == 0:
                mask |= 1 << zi
        kills[pid] = mask

    def verify_sym(P, Q, sel_ids):
        assert (MUL4[P[0]][P[3]] ^ MUL4[P[1]][P[2]]) != 0
        q_det = (MUL4[Q[0]][MUL4[Q[4]][Q[8]] ^ MUL4[Q[5]][Q[7]]]
               ^ MUL4[Q[1]][MUL4[Q[3]][Q[8]] ^ MUL4[Q[5]][Q[6]]]
               ^ MUL4[Q[2]][MUL4[Q[3]][Q[7]] ^ MUL4[Q[4]][Q[6]]])
        assert q_det != 0
        imgs = []
        for pid in sel_ids:
            r12 = pts12[pid]
            u0=(r12>>0)&3; u1=(r12>>2)&3; u2=(r12>>4)&3; u3=(r12>>6)&3; u4=(r12>>8)&3; u5=(r12>>10)&3
            pu0=MUL4[P[0]][u0]^MUL4[P[1]][u3]; pu1=MUL4[P[0]][u1]^MUL4[P[1]][u4]; pu2=MUL4[P[0]][u2]^MUL4[P[1]][u5]
            pu3=MUL4[P[2]][u0]^MUL4[P[3]][u3]; pu4=MUL4[P[2]][u1]^MUL4[P[3]][u4]; pu5=MUL4[P[2]][u2]^MUL4[P[3]][u5]
            out = (
                (MUL4[pu0][Q[0]]^MUL4[pu1][Q[3]]^MUL4[pu2][Q[6]])
              | ((MUL4[pu0][Q[1]]^MUL4[pu1][Q[4]]^MUL4[pu2][Q[7]]) << 2)
              | ((MUL4[pu0][Q[2]]^MUL4[pu1][Q[5]]^MUL4[pu2][Q[8]]) << 4)
              | ((MUL4[pu3][Q[0]]^MUL4[pu4][Q[3]]^MUL4[pu5][Q[6]]) << 6)
              | ((MUL4[pu3][Q[1]]^MUL4[pu4][Q[4]]^MUL4[pu5][Q[7]]) << 8)
              | ((MUL4[pu3][Q[2]]^MUL4[pu4][Q[5]]^MUL4[pu5][Q[8]]) << 10)
            )
            imgs.append(row12_to_id[CANON12[out]])
        return imgs

    def check_cap_witness(E_rows, lval, members):
        rr, _ = rref6_fast(E_rows)
        assert len(rr) == len(E_rows) and L[perp_key12(rr)] == lval
        cap = 14 - lval; sd = len(rr); occ = 0
        for uid in members:
            if (rref6_key_only(rr + [pts12[uid]]) & 15) == sd: occ += 1
        return cap, occ

    def replay_one(tr_path, is_rk2: bool):
        nodes = {}; order_rk1 = []; ord_pos = {}; d2_checked = set()
        stats = {"nodes": 0, "sym": 0, "az9": 0, "cap": 0, "drop": 0, "short": 0, "tail": 0, "sol": 0}
        with gzip.open(tr_path, "rt") as f:
            for line in f:
                toks = line.split(); op = toks[0]
                if op == "ORDER":
                    order_rk1 = [int(x) for x in toks[1:]]
                    assert len(order_rk1) == 105 and len(set(order_rk1)) == 105
                    ord_pos = {pid: i for i, pid in enumerate(order_rk1)}
                    nodes[0] = {"sel": [], "cands": list(order_rk1), "handled": set(), "closed": False, "dropped": set()}
                    stats["nodes"] += 1
                elif op == "D2CAP":
                    p1, lval = int(toks[1]), int(toks[2])
                    cap, occ = check_cap_witness([pts12[0], pts12[p1]], lval, [0, p1])
                    assert occ > cap; d2_checked.add(p1)
                elif op == "D2SYM":
                    p1 = int(toks[1]); P = [int(x) for x in toks[2:6]]; Q = [int(x) for x in toks[6:15]]
                    assert sorted(verify_sym(P, Q, [0, p1])) < [0, p1]; d2_checked.add(p1)
                elif op == "ROOT2":
                    nid, p1 = int(toks[1]), int(toks[2]); d2_checked.add(p1)
                    nodes[nid] = {"sel": [0, p1], "cands": list(range(p1 + 1, 1365)), "handled": set(), "closed": False, "dropped": set()}
                    stats["nodes"] += 1
                elif op == "DROP":
                    nid, q, sd, lval = int(toks[1]), int(toks[2]), int(toks[3]), int(toks[4])
                    E_rows = [int(x) for x in toks[5:5+sd]]
                    nd = nodes[nid]
                    rr, _ = rref6_fast(E_rows)
                    assert len(rr) == sd and L[perp_key12(rr)] == lval
                    cap = 14 - lval
                    occ = sum(1 for u in nd["sel"] if (rref6_key_only(rr + [pts12[u]]) & 15) == sd)
                    assert (rref6_key_only(rr + [pts12[q]]) & 15) == sd and occ + 1 > cap
                    nd["dropped"].add(q); stats["drop"] += 1
                elif op == "AZ9":
                    nid, p, zi = int(toks[1]), int(toks[2]), int(toks[3])
                    nd = nodes[nid]
                    assert sum(1 for u in (nd["sel"] + [p]) if (kills[u] >> zi) & 1) > 5
                    nd["handled"].add(p); stats["az9"] += 1
                elif op == "SYM":
                    nid, p = int(toks[1]), int(toks[2])
                    P = [int(x) for x in toks[3:7]]; Q = [int(x) for x in toks[7:16]]
                    nd = nodes[nid]; cand_sel = nd["sel"] + [p]
                    imgs = verify_sym(P, Q, cand_sel)
                    if is_rk2: assert sorted(imgs) < cand_sel
                    else:
                        rk1_key = lambda seq: (sorted(ord_pos[x]//5 for x in seq), sorted(ord_pos[x] for x in seq))
                        assert rk1_key(imgs) < rk1_key(cand_sel)
                    nd["handled"].add(p); stats["sym"] += 1
                elif op == "CAP":
                    nid, p, sd, lval = int(toks[1]), int(toks[2]), int(toks[3]), int(toks[4])
                    E_rows = [int(x) for x in toks[5:5+sd]]
                    nd = nodes[nid]; cap, occ = check_cap_witness(E_rows, lval, nd["sel"] + [p])
                    assert occ > cap; nd["handled"].add(p); stats["cap"] += 1
                elif op == "NODE":
                    cid, pid, p = int(toks[1]), int(toks[2]), int(toks[3])
                    pnd = nodes[pid]; pnd["handled"].add(p)
                    pidx = pnd["cands"].index(p)
                    nodes[cid] = {"sel": pnd["sel"] + [p], "cands": [q for q in pnd["cands"][pidx+1:] if q not in pnd["dropped"]], "handled": set(), "closed": False, "dropped": set()}
                    stats["nodes"] += 1
                elif op == "SHORT":
                    nid, s_sz, c_sz = int(toks[1]), int(toks[2]), int(toks[3])
                    nd = nodes[nid]; eff_cands = [q for q in nd["cands"] if q not in nd["dropped"]]
                    assert len(nd["sel"]) == s_sz and len(eff_cands) == c_sz and s_sz + c_sz < 14
                    nd["closed"] = True; stats["short"] += 1
                elif op == "TAIL":
                    nid, ci = int(toks[1]), int(toks[2])
                    nd = nodes[nid]; eff_cands = [q for q in nd["cands"] if q not in nd["dropped"]]
                    assert len(nd["sel"]) + (len(eff_cands) - ci) < 14 and all(q in nd["handled"] for q in eff_cands[:ci])
                    nd["closed"] = True; stats["tail"] += 1
                elif op == "SOL":
                    stats["sol"] += 1
                else:
                    raise ValueError(op)
        if is_rk2: assert d2_checked == set(range(1, 1365))
        for nid, nd in nodes.items():
            if not nd["closed"]:
                eff_cands = [q for q in nd["cands"] if q not in nd["dropped"]]
                assert all(q in nd["handled"] for q in eff_cands), f"Unclosed node {nid}"
        assert stats["sol"] == 0
        return stats

    s1 = replay_one(os.path.join(root, "certificates", "gf4_trace_rk1.txt.gz"), False)
    s2 = replay_one(os.path.join(root, "certificates", "gf4_trace_rk2.txt.gz"), True)
    return s1, s2

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--all", action="store_true")
    args = ap.parse_args()
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    t0 = time.time()
    assert verify_hk15(os.path.join(root, "witnesses", "gf4_15term_witness.json"))
    L = build_orbits_and_L()
    s1, s2 = replay_traces(root, L)
    dt = time.time() - t0
    print(f"elapsed={dt:.2f}s")
    print(f"TENSOR_RANK_233_GF4_VERIFIED rk15=1 orbits=29 subspaces=565722 "
          f"rk1_nodes={s1['nodes']-1} rk2_nodes={s2['nodes']} rk1_sol=0 rk2_sol=0")

if __name__ == "__main__":
    main()
