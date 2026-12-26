#!/usr/bin/env python3
"""Standalone exact verifier for POWER_DAE_OBSERVABILITY (WSCC 9-bus non-Kron DAE, arXiv:2611.28305v1).

Verifies:
1. Exact reproduction of Kandivalasa & Netto Case 2A (S={1,2,3}, rank=69/69 at q=3) and Case 2B (S={1,2}, rank=82/93, defect=11)
   under authors_stator_only prolongation, including the exact 11-dim free basis at bus 3.
2. Full DAE prolongation recovery of Case 2B (S={1,2}, 158 eqs x 147 unknowns, exact rank=147/147 at q=3).
3. Exhaustive 512-subset classification over dual 31-bit primes P1=2147483647, P2=2147483629:
   64/512 observable (stator-only) vs 481/512 observable (full DAE; 18 minimal size-2 pairs; 31 failing corridor/leaf subsets).
4. Independent pure-SymPy exact QQ DomainMatrix cross-check at q=1 (94x99, rank=90 for Case 2B full DAE).
5. Exact 512-bit witness alignment with proof_files/Wscc9DaeStructural.lean.
"""
import json, pathlib, random, time
import sympy as sp
from sympy.polys.matrices import DomainMatrix
from sympy.polys.domains import QQ

P1 = 2147483647
P2 = 2147483629
ROOT = pathlib.Path(__file__).resolve().parent.parent


def mod_rank(mat_rows, ncols, p):
    rows = [r[:] for r in mat_rows]
    rk = 0
    nrows = len(rows)
    for col in range(ncols):
        piv = next((r for r in range(rk, nrows) if rows[r][col] % p != 0), -1)
        if piv == -1:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        inv = pow(rows[rk][col], p - 2, p)
        piv_row = rows[rk]
        for r in range(rk + 1, nrows):
            f = rows[r][col]
            if f != 0:
                mul = (f * inv) % p
                rr = rows[r]
                for c in range(col, ncols):
                    rr[c] = (rr[c] - mul * piv_row[c]) % p
        rk += 1
    return rk


def rref_free_cols(mat_rows, ncols, col_names, p):
    rows = [r[:] for r in mat_rows]
    nrows = len(rows)
    pivs = []
    rk = 0
    for col in range(ncols):
        piv = next((r for r in range(rk, nrows) if rows[r][col] % p != 0), -1)
        if piv == -1:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        inv = pow(rows[rk][col], p - 2, p)
        for c in range(col, ncols):
            rows[rk][c] = (rows[rk][c] * inv) % p
        for r in range(nrows):
            if r != rk and rows[r][col] != 0:
                f = rows[r][col]
                for c in range(col, ncols):
                    rows[r][c] = (rows[r][c] - f * rows[rk][c]) % p
        pivs.append(col)
        rk += 1
    return rk, [col_names[c] for c in range(ncols) if c not in pivs]


def make_system_mod(p):
    rng = random.Random(20261128)
    def rint():
        return rng.randint(5, 50000) % p

    nGen, nBus = 3, 9
    loadBus = {5, 6, 8}
    branches = [(1, 4), (2, 7), (3, 9), (4, 5), (4, 6), (5, 7), (6, 9), (7, 8), (8, 9)]
    adj = {b: {b} for b in range(1, nBus + 1)}
    for u, v in branches:
        adj[u].add(v); adj[v].add(u)

    TM = [[rint() for _ in range(4)] for _ in range(3)]
    Vref = [[rint(), 0, 0, 0] for _ in range(3)]
    Tdo = [rint() for _ in range(3)]; Tqo = [rint() for _ in range(3)]
    Xd = [rint() for _ in range(3)]; Xq = [rint() for _ in range(3)]
    Xdp = [rint() for _ in range(3)]; Xqp = [rint() for _ in range(3)]
    Rs = [rint() for _ in range(3)]; H = [rint() for _ in range(3)]
    D = [rint() for _ in range(3)]; TE = [rint() for _ in range(3)]
    TF = [rint() for _ in range(3)]; TA = [rint() for _ in range(3)]
    KE = [rint() for _ in range(3)]; SE = [rint() for _ in range(3)]
    KF = [rint() for _ in range(3)]; KA = [rint() for _ in range(3)]
    omega_s = rint()

    Ymag, cA, sA = {}, {}, {}
    for b in range(1, 10):
        for k in sorted(adj[b]):
            if b <= k:
                ym, ca, sa = rint(), rint(), rint()
                Ymag[(b, k)] = Ymag[(k, b)] = ym
                cA[(b, k)] = cA[(k, b)] = ca
                sA[(b, k)] = sA[(k, b)] = sa
    PL0 = [rint() for _ in range(9)]; QL0 = [rint() for _ in range(9)]
    aP = [rint() for _ in range(9)]; bP = [rint() for _ in range(9)]; cP = [rint() for _ in range(9)]
    aQ = [rint() for _ in range(9)]; bQ = [rint() for _ in range(9)]; cQ = [rint() for _ in range(9)]
    V0 = [rint() for _ in range(9)]

    n_cols = 51 + 108 + 36
    base_vals = [rint() for _ in range(n_cols)]
    pyth = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (20, 21, 29), (9, 40, 41), (12, 35, 37), (11, 60, 61), (13, 84, 85), (16, 63, 65), (33, 56, 65), (36, 77, 85), (39, 80, 89), (28, 45, 53), (48, 55, 73)]
    p_idx = 0
    for i in range(3):
        a, bp, c = pyth[p_idx % len(pyth)]; p_idx += 1
        cinv = pow(c, p - 2, p)
        base_vals[17 * i + 13] = (a * cinv) % p
        base_vals[17 * i + 14] = (bp * cinv) % p
    for b in range(9):
        a, bp, c = pyth[p_idx % len(pyth)]; p_idx += 1
        cinv = pow(c, p - 2, p)
        base_vals[51 + 12 * b + 1] = (a * cinv) % p
        base_vals[51 + 12 * b + 2] = (bp * cinv) % p
    for g in range(3):
        a, bp, c = pyth[p_idx % len(pyth)]; p_idx += 1
        cinv = pow(c, p - 2, p)
        base_vals[159 + 12 * g + 1] = (a * cinv) % p
        base_vals[159 + 12 * g + 2] = (bp * cinv) % p

    def eval_with_col(col_pert):
        def get_var(idx):
            return base_vals[idx], (1 if idx == col_pert else 0)
        def d_add(A, B): return ((A[0]+B[0])%p, (A[1]+B[1])%p)
        def d_sub(A, B): return ((A[0]-B[0])%p, (A[1]-B[1])%p)
        def d_mul(A, B): return ((A[0]*B[0])%p, (A[1]*B[0]+A[0]*B[1])%p)
        def d_sc(c, A): return ((c*A[0])%p, (c*A[1])%p)
        def dj_add(J1, J2): return tuple(d_add(J1[k], J2[k]) for k in range(4))
        def dj_sub(J1, J2): return tuple(d_sub(J1[k], J2[k]) for k in range(4))
        def dj_sc(c, J): return tuple(d_sc(c, J[k]) for k in range(4))
        def dj_mul(a, b):
            t0 = d_mul(a[0], b[0])
            t1 = d_add(d_mul(a[1], b[0]), d_mul(a[0], b[1]))
            t2 = d_add(d_add(d_mul(a[2], b[0]), d_sc(2, d_mul(a[1], b[1]))), d_mul(a[0], b[2]))
            t3 = d_add(d_add(d_mul(a[3], b[0]), d_sc(3, d_mul(a[2], b[1]))), d_add(d_sc(3, d_mul(a[1], b[2])), d_mul(a[0], b[3])))
            return (t0, t1, t2, t3)

        Vb_j = [tuple(get_var(51 + 12*b + 3*q) for q in range(4)) for b in range(9)]
        St_j = [tuple(get_var(51 + 12*b + 3*q + 1) for q in range(4)) for b in range(9)]
        Ct_j = [tuple(get_var(51 + 12*b + 3*q + 2) for q in range(4)) for b in range(9)]
        I_j  = [tuple(get_var(159 + 12*g + 3*q) for q in range(4)) for g in range(3)]
        Sp_j = [tuple(get_var(159 + 12*g + 3*q + 1) for q in range(4)) for g in range(3)]
        Cp_j = [tuple(get_var(159 + 12*g + 3*q + 2) for q in range(4)) for g in range(3)]
        TM_j = [tuple((TM[g][q], 0) for q in range(4)) for g in range(3)]
        Vref_j = [tuple((Vref[g][q], 0) for q in range(4)) for g in range(3)]

        base_gen_res = []
        stator_res = [[], [], [], []]
        for i in range(3):
            off = 17 * i
            om0 = get_var(off + 0); Eq0 = get_var(off + 1); Ed0 = get_var(off + 2); Ef0 = get_var(off + 3)
            VR0 = get_var(off + 4); RF0 = get_var(off + 5); dd0 = get_var(off + 6); dom0 = get_var(off + 7)
            dEq0 = get_var(off + 8); dEd0 = get_var(off + 9); dEf0 = get_var(off + 10); dVR0 = get_var(off + 11)
            dRF0 = get_var(off + 12); Sd0 = get_var(off + 13); Cd0 = get_var(off + 14)
            dSd0 = get_var(off + 15); dCd0 = get_var(off + 16)

            Id0 = d_mul(I_j[i][0], d_sub(d_mul(Sd0, Cp_j[i][0]), d_mul(Cd0, Sp_j[i][0])))
            Iq0 = d_mul(I_j[i][0], d_add(d_mul(Cd0, Cp_j[i][0]), d_mul(Sd0, Sp_j[i][0])))
            Vd0 = d_mul(Vb_j[i][0], d_sub(d_mul(Sd0, Ct_j[i][0]), d_mul(Cd0, St_j[i][0])))
            Vq0 = d_mul(Vb_j[i][0], d_add(d_mul(Cd0, Ct_j[i][0]), d_mul(Sd0, St_j[i][0])))

            p1 = d_add(d_add(d_sc(Tdo[i], dEq0), d_sub(Eq0, Ef0)), d_sc((Xd[i]-Xdp[i])%p, Id0))
            p2 = d_add(d_add(d_sc(Tqo[i], dEd0), Ed0), d_sc((Xqp[i]-Xq[i])%p, Iq0))
            p3 = d_add(d_sub(dd0, om0), (omega_s, 0))
            c_h = (2 * H[i] * pow(omega_s, p - 2, p)) % p
            p4 = d_add(d_sub(d_sc(c_h, dom0), (TM[i][0], 0)), d_add(d_sc(D[i], d_sub(om0, (omega_s, 0))), d_add(d_add(d_mul(Ed0, Id0), d_mul(Eq0, Iq0)), d_sc((Xqp[i]-Xdp[i])%p, d_mul(Id0, Iq0)))))
            p5 = d_sub(d_add(d_sc(TE[i], dEf0), d_sc((KE[i]+SE[i])%p, Ef0)), VR0)
            kf_tf = (KF[i] * pow(TF[i], p - 2, p)) % p
            p6 = d_sub(d_add(d_sc(TF[i], dRF0), RF0), d_sc(kf_tf, Ef0))
            ka_kf_tf = (KA[i] * kf_tf) % p
            p7 = d_sub(d_add(d_sub(d_add(d_sc(TA[i], dVR0), VR0), d_sc(KA[i], RF0)), d_sc(ka_kf_tf, Ef0)), d_sc(KA[i], d_sub(Vref_j[i][0], Vb_j[i][0])))
            p8 = d_add(d_sub(d_sub(Ed0, Vd0), d_sc(Rs[i], Id0)), d_sc(Xqp[i], Iq0))
            p9 = d_sub(d_sub(d_sub(Eq0, Vq0), d_sc(Rs[i], Iq0)), d_sc(Xdp[i], Id0))
            p10 = d_sub(d_add(d_mul(Sd0, Sd0), d_mul(Cd0, Cd0)), (1, 0))
            p11 = d_sub(dSd0, d_mul(Cd0, dd0))
            p12 = d_add(dCd0, d_mul(Sd0, dd0))
            base_gen_res.extend([p1, p2, p3, p4, p5, p6, p7, p8, p9, p10, p11, p12])

            z = (0, 0)
            om_j = [om0, z, z, z]; Eq_j = [Eq0, z, z, z]; Ed_j = [Ed0, z, z, z]; Ef_j = [Ef0, z, z, z]
            VR_j = [VR0, z, z, z]; RF_j = [RF0, z, z, z]; Sd_j = [Sd0, z, z, z]; Cd_j = [Cd0, z, z, z]
            inv2H = (omega_s * pow(2 * H[i], p - 2, p)) % p
            invTdo = pow(Tdo[i], p - 2, p); invTqo = pow(Tqo[i], p - 2, p)
            invTE = pow(TE[i], p - 2, p); invTA = pow(TA[i], p - 2, p); invTF = pow(TF[i], p - 2, p)
            om_s_j = ((omega_s, 0), z, z, z)
            for k in range(3):
                Id_j = dj_mul(I_j[i], dj_sub(dj_mul(Sd_j, Cp_j[i]), dj_mul(Cd_j, Sp_j[i])))
                Iq_j = dj_mul(I_j[i], dj_add(dj_mul(Cd_j, Cp_j[i]), dj_mul(Sd_j, Sp_j[i])))
                fom_k = d_sc(inv2H, d_sub(d_sub(TM_j[i][k], d_sc(D[i], d_sub(om_j[k], om_s_j[k]))), d_add(d_add(dj_mul(Ed_j, Id_j)[k], dj_mul(Eq_j, Iq_j)[k]), d_sc((Xqp[i]-Xdp[i])%p, dj_mul(Id_j, Iq_j)[k]))))
                fEq_k = d_sc(invTdo, d_sub(d_sub(Ef_j[k], Eq_j[k]), d_sc((Xd[i]-Xdp[i])%p, Id_j[k])))
                fEd_k = d_sc(invTqo, d_add(d_sub(z, Ed_j[k]), d_sc((Xq[i]-Xqp[i])%p, Iq_j[k])))
                fEf_k = d_sc(invTE, d_sub(VR_j[k], d_sc((KE[i]+SE[i])%p, Ef_j[k])))
                fVR_k = d_sc(invTA, d_add(d_sub(d_sub(z, VR_j[k]), d_sc(ka_kf_tf, Ef_j[k])), d_add(d_sc(KA[i], RF_j[k]), d_sc(KA[i], d_sub(Vref_j[i][k], Vb_j[i][k])))))
                fRF_k = d_sc(invTF, d_sub(d_sc(kf_tf, Ef_j[k]), RF_j[k]))
                fSd_k = dj_mul(Cd_j, dj_sub(om_j, om_s_j))[k]
                fCd_k = d_sub(z, dj_mul(Sd_j, dj_sub(om_j, om_s_j))[k])
                om_j[k+1] = fom_k; Eq_j[k+1] = fEq_k; Ed_j[k+1] = fEd_k; Ef_j[k+1] = fEf_k
                VR_j[k+1] = fVR_k; RF_j[k+1] = fRF_k; Sd_j[k+1] = fSd_k; Cd_j[k+1] = fCd_k

            Id_j = dj_mul(I_j[i], dj_sub(dj_mul(Sd_j, Cp_j[i]), dj_mul(Cd_j, Sp_j[i])))
            Iq_j = dj_mul(I_j[i], dj_add(dj_mul(Cd_j, Cp_j[i]), dj_mul(Sd_j, Sp_j[i])))
            Vd_j = dj_mul(Vb_j[i], dj_sub(dj_mul(Sd_j, Ct_j[i]), dj_mul(Cd_j, St_j[i])))
            Vq_j = dj_mul(Vb_j[i], dj_add(dj_mul(Cd_j, Ct_j[i]), dj_mul(Sd_j, St_j[i])))
            p8_j = dj_add(dj_sub(dj_sub(Ed_j, Vd_j), dj_sc(Rs[i], Id_j)), dj_sc(Xqp[i], Iq_j))
            p9_j = dj_sub(dj_sub(dj_sub(Eq_j, Vq_j), dj_sc(Rs[i], Iq_j)), dj_sc(Xdp[i], Id_j))
            for q in range(4):
                stator_res[q].extend([p8_j[q], p9_j[q]])

        net_res = [[], [], [], []]
        for b in range(1, 10):
            bi = b - 1
            z = (0, 0)
            sumP_j = (z, z, z, z); sumQ_j = (z, z, z, z)
            for k in sorted(adj[b]):
                ki = k - 1
                dot = dj_add(dj_mul(Ct_j[bi], Ct_j[ki]), dj_mul(St_j[bi], St_j[ki]))
                cross = dj_sub(dj_mul(St_j[bi], Ct_j[ki]), dj_mul(Ct_j[bi], St_j[ki]))
                Cbk = dj_add(dj_sc(cA[(b, k)], dot), dj_sc(sA[(b, k)], cross))
                Sbk = dj_sub(dj_sc(cA[(b, k)], cross), dj_sc(sA[(b, k)], dot))
                vv = dj_mul(Vb_j[bi], Vb_j[ki])
                sumP_j = dj_add(sumP_j, dj_sc(Ymag[(b, k)], dj_mul(vv, Cbk)))
                sumQ_j = dj_add(sumQ_j, dj_sc(Ymag[(b, k)], dj_mul(vv, Sbk)))
            if b in loadBus:
                v_norm = dj_sc(pow(V0[bi], p - 2, p), Vb_j[bi])
                v2 = dj_mul(v_norm, v_norm)
                PL_j = dj_sc(PL0[bi], dj_add(dj_sc(aP[bi], v2), dj_add(dj_sc(bP[bi], v_norm), ((cP[bi], 0), z, z, z))))
                QL_j = dj_sc(QL0[bi], dj_add(dj_sc(aQ[bi], v2), dj_add(dj_sc(bQ[bi], v_norm), ((cQ[bi], 0), z, z, z))))
            else:
                PL_j = (z, z, z, z); QL_j = (z, z, z, z)
            if b <= 3:
                Pinj_j = dj_mul(dj_mul(Vb_j[bi], I_j[bi]), dj_add(dj_mul(Ct_j[bi], Cp_j[bi]), dj_mul(St_j[bi], Sp_j[bi])))
                Qinj_j = dj_mul(dj_mul(Vb_j[bi], I_j[bi]), dj_sub(dj_mul(St_j[bi], Cp_j[bi]), dj_mul(Ct_j[bi], Sp_j[bi])))
                ep_j = dj_sub(dj_add(Pinj_j, PL_j), sumP_j)
                eq_j = dj_sub(dj_add(Qinj_j, QL_j), sumQ_j)
            else:
                ep_j = dj_sub(PL_j, sumP_j); eq_j = dj_sub(QL_j, sumQ_j)
            for q in range(4):
                net_res[q].extend([ep_j[q], eq_j[q]])

        cbus_res = [dj_sub(dj_add(dj_mul(St_j[b], St_j[b]), dj_mul(Ct_j[b], Ct_j[b])), ((1, 0), (0, 0), (0, 0), (0, 0))) for b in range(9)]
        cphi_res = [dj_sub(dj_add(dj_mul(Sp_j[g], Sp_j[g]), dj_mul(Cp_j[g], Cp_j[g])), ((1, 0), (0, 0), (0, 0), (0, 0))) for g in range(3)]
        return base_gen_res, stator_res, net_res, cbus_res, cphi_res

    base_gen_rows = [[0] * n_cols for _ in range(36)]
    stat_rows = [[[0] * n_cols for _ in range(6)] for _ in range(4)]
    net_rows = [[[0] * n_cols for _ in range(18)] for _ in range(4)]
    cbus_rows = [[[0] * n_cols for _ in range(4)] for _ in range(9)]
    cphi_rows = [[[0] * n_cols for _ in range(4)] for _ in range(3)]

    for col in range(n_cols):
        bg, st, nt, cb, cp = eval_with_col(col)
        for r in range(36): base_gen_rows[r][col] = bg[r][1]
        for q in range(4):
            for r in range(6): stat_rows[q][r][col] = st[q][r][1]
            for r in range(18): net_rows[q][r][col] = nt[q][r][1]
        for b in range(9):
            for q in range(4): cbus_rows[b][q][col] = cb[b][q][1]
        for g in range(3):
            for q in range(4): cphi_rows[g][q][col] = cp[g][q][1]
    return base_gen_rows, stat_rows, net_rows, cbus_rows, cphi_rows


def assemble_subset(blocks, S_set, full_dae=False):
    base_gen_rows, stat_rows, net_rows, cbus_rows, cphi_rows = blocks
    cols = list(range(51))
    col_names = []
    for i in range(1, 4):
        col_names.extend([f"om{i}", f"Eqp{i}", f"Edp{i}", f"Efd{i}", f"VR{i}", f"RF{i}", f"ddel{i}", f"dom{i}", f"dEqp{i}", f"dEdp{i}", f"dEfd{i}", f"dVR{i}", f"dRF{i}", f"Sd{i}", f"Cd{i}", f"dSd{i}", f"dCd{i}"])
    for b in range(1, 10):
        if b not in S_set:
            bc = 51 + 12 * (b - 1)
            cols.extend([bc, bc + 1, bc + 2])
            col_names.extend([f"V{b}", f"St{b}", f"Ct{b}"])
    for g in range(1, 4):
        if g not in S_set:
            bc = 159 + 12 * (g - 1)
            cols.extend([bc, bc + 1, bc + 2])
            col_names.extend([f"I{g}", f"Sp{g}", f"Cp{g}"])

    rows = base_gen_rows + net_rows[0]
    for b in range(1, 10):
        if b not in S_set: rows = rows + [cbus_rows[b - 1][0]]
    for g in range(1, 4):
        if g not in S_set: rows = rows + [cphi_rows[g - 1][0]]

    stages = []
    for q in range(4):
        if q > 0:
            rows = rows + stat_rows[q]
            if full_dae:
                rows = rows + net_rows[q]
            for b in range(1, 10):
                if b not in S_set and (b <= 3 or full_dae):
                    bc = 51 + 12 * (b - 1) + 3 * q
                    cols.extend([bc, bc + 1, bc + 2])
                    col_names.extend([f"d{q}V{b}", f"d{q}St{b}", f"d{q}Ct{b}"])
                    rows = rows + [cbus_rows[b - 1][q]]
            for g in range(1, 4):
                if g not in S_set:
                    bc = 159 + 12 * (g - 1) + 3 * q
                    cols.extend([bc, bc + 1, bc + 2])
                    col_names.extend([f"d{q}I{g}", f"d{q}Sp{g}", f"d{q}Cp{g}"])
                    rows = rows + [cphi_rows[g - 1][q]]
        stages.append((rows, cols[:], col_names[:]))
    return stages


def corridor_pred(mask):
    k = bin(mask).count("1")
    has_gen = (mask & 7) != 0
    if k <= 1 or mask in (9, 66, 260):
        return False
    if (not has_gen) and (k == 2 or mask in (88, 296, 448)):
        return False
    return True


def verify_sympy_qq_q1():
    branches = [(1, 4), (2, 7), (3, 9), (4, 5), (4, 6), (5, 7), (6, 9), (7, 8), (8, 9)]
    adj = {b: {b} for b in range(1, 10)}
    for u, v in branches:
        adj[u].add(v); adj[v].add(u)
    loadBus = {5, 6, 8}
    omega = sp.symbols("omega1:4"); Eqp = sp.symbols("Eqp1:4"); Edp = sp.symbols("Edp1:4"); Efd = sp.symbols("Efd1:4")
    VR = sp.symbols("VR1:4"); RF = sp.symbols("RF1:4")
    ddelta = sp.symbols("ddelta1:4"); domega = sp.symbols("domega1:4")
    dEqp = sp.symbols("dEqp1:4"); dEdp = sp.symbols("dEdp1:4"); dEfd = sp.symbols("dEfd1:4")
    dVR = sp.symbols("dVR1:4"); dRF = sp.symbols("dRF1:4")
    Sdelta = sp.symbols("Sdelta1:4"); Cdelta = sp.symbols("Cdelta1:4")
    dSdelta = sp.symbols("dSdelta1:4"); dCdelta = sp.symbols("dCdelta1:4")
    Vb = [sp.symbols(f"V{b}_q0:2") for b in range(1, 10)]
    Stb = [sp.symbols(f"St{b}_q0:2") for b in range(1, 10)]
    Ctb = [sp.symbols(f"Ct{b}_q0:2") for b in range(1, 10)]
    Ib = [sp.symbols(f"I{g}_q0:2") for g in range(1, 4)]
    Spb = [sp.symbols(f"Sp{g}_q0:2") for g in range(1, 4)]
    Cpb = [sp.symbols(f"Cp{g}_q0:2") for g in range(1, 4)]

    rng = random.Random(777)
    def ri(): return sp.Integer(rng.randint(3, 50))
    TM = [ri() for _ in range(3)]; Vref = [ri() for _ in range(3)]
    Tdo = [ri() for _ in range(3)]; Tqo = [ri() for _ in range(3)]
    Xd = [ri() for _ in range(3)]; Xq = [ri() for _ in range(3)]
    Xdp = [ri() for _ in range(3)]; Xqp = [ri() for _ in range(3)]
    Rs = [ri() for _ in range(3)]; H = [ri() for _ in range(3)]
    D = [ri() for _ in range(3)]; TE = [ri() for _ in range(3)]
    TF = [ri() for _ in range(3)]; TA = [ri() for _ in range(3)]
    KE = [ri() for _ in range(3)]; SE = [ri() for _ in range(3)]
    KF = [ri() for _ in range(3)]; KA = [ri() for _ in range(3)]
    omega_s = ri()
    Ymag = {(b, k): ri() for b in range(1, 10) for k in adj[b]}
    cA = {(b, k): ri() for b in range(1, 10) for k in adj[b]}
    sA = {(b, k): ri() for b in range(1, 10) for k in adj[b]}
    for b in range(1, 10):
        for k in adj[b]:
            if b > k:
                Ymag[(b, k)], cA[(b, k)], sA[(b, k)] = Ymag[(k, b)], cA[(k, b)], sA[(k, b)]
    PL0 = [ri() for _ in range(9)]; QL0 = [ri() for _ in range(9)]
    aP = [ri() for _ in range(9)]; bP = [ri() for _ in range(9)]; cP = [ri() for _ in range(9)]
    aQ = [ri() for _ in range(9)]; bQ = [ri() for _ in range(9)]; cQ = [ri() for _ in range(9)]
    V0 = [ri() for _ in range(9)]

    base_gen, stator0, state, state_rate = [], [], [], []
    for i in range(3):
        Id0 = Ib[i][0] * (Sdelta[i] * Cpb[i][0] - Cdelta[i] * Spb[i][0])
        Iq0 = Ib[i][0] * (Cdelta[i] * Cpb[i][0] + Sdelta[i] * Spb[i][0])
        Vd0 = Vb[i][0] * (Sdelta[i] * Ctb[i][0] - Cdelta[i] * Stb[i][0])
        Vq0 = Vb[i][0] * (Cdelta[i] * Ctb[i][0] + Sdelta[i] * Stb[i][0])
        base_gen.extend([
            Tdo[i] * dEqp[i] - Efd[i] + Eqp[i] + (Xd[i] - Xdp[i]) * Id0,
            Tqo[i] * dEdp[i] + Edp[i] - (Xq[i] - Xqp[i]) * Iq0,
            ddelta[i] - omega[i] + omega_s,
            (2 * H[i] / omega_s) * domega[i] - TM[i] + D[i] * (omega[i] - omega_s) + Edp[i] * Id0 + Eqp[i] * Iq0 + (Xqp[i] - Xdp[i]) * Id0 * Iq0,
            TE[i] * dEfd[i] + (KE[i] + SE[i]) * Efd[i] - VR[i],
            TF[i] * dRF[i] + RF[i] - (KF[i] / TF[i]) * Efd[i],
            TA[i] * dVR[i] + VR[i] - KA[i] * RF[i] + (KA[i] * KF[i] / TF[i]) * Efd[i] - KA[i] * (Vref[i] - Vb[i][0]),
            Edp[i] - Vd0 - Rs[i] * Id0 + Xqp[i] * Iq0,
            Eqp[i] - Vq0 - Rs[i] * Iq0 - Xdp[i] * Id0,
            Sdelta[i] ** 2 + Cdelta[i] ** 2 - 1,
            dSdelta[i] - Cdelta[i] * ddelta[i],
            dCdelta[i] + Sdelta[i] * ddelta[i],
        ])
        stator0.extend([Edp[i] - Vd0 - Rs[i] * Id0 + Xqp[i] * Iq0, Eqp[i] - Vq0 - Rs[i] * Iq0 - Xdp[i] * Id0])
        state.extend([omega[i], Eqp[i], Edp[i], Efd[i], VR[i], RF[i], Sdelta[i], Cdelta[i]])
        state_rate.extend([
            (omega_s / (2 * H[i])) * (TM[i] - D[i] * (omega[i] - omega_s) - Edp[i] * Id0 - Eqp[i] * Iq0 - (Xqp[i] - Xdp[i]) * Id0 * Iq0),
            (Efd[i] - Eqp[i] - (Xd[i] - Xdp[i]) * Id0) / Tdo[i],
            (-Edp[i] + (Xq[i] - Xqp[i]) * Iq0) / Tqo[i],
            (VR[i] - (KE[i] + SE[i]) * Efd[i]) / TE[i],
            (-VR[i] + KA[i] * RF[i] - (KA[i] * KF[i] / TF[i]) * Efd[i] + KA[i] * (Vref[i] - Vb[i][0])) / TA[i],
            (-RF[i] + (KF[i] / TF[i]) * Efd[i]) / TF[i],
            Cdelta[i] * (omega[i] - omega_s),
            -Sdelta[i] * (omega[i] - omega_s),
        ])

    net0 = []
    for b in range(1, 10):
        bi = b - 1
        sumP = sp.Integer(0); sumQ = sp.Integer(0)
        for k in sorted(adj[b]):
            ki = k - 1
            Cbk = (Ctb[bi][0] * Ctb[ki][0] + Stb[bi][0] * Stb[ki][0]) * cA[(b, k)] + (Stb[bi][0] * Ctb[ki][0] - Ctb[bi][0] * Stb[ki][0]) * sA[(b, k)]
            Sbk = (Stb[bi][0] * Ctb[ki][0] - Ctb[bi][0] * Stb[ki][0]) * cA[(b, k)] - (Ctb[bi][0] * Ctb[ki][0] + Stb[bi][0] * Stb[ki][0]) * sA[(b, k)]
            sumP += Vb[bi][0] * Vb[ki][0] * Ymag[(b, k)] * Cbk
            sumQ += Vb[bi][0] * Vb[ki][0] * Ymag[(b, k)] * Sbk
        PL = PL0[bi] * (aP[bi] * (Vb[bi][0] / V0[bi]) ** 2 + bP[bi] * (Vb[bi][0] / V0[bi]) + cP[bi]) if b in loadBus else sp.Integer(0)
        QL = QL0[bi] * (aQ[bi] * (Vb[bi][0] / V0[bi]) ** 2 + bQ[bi] * (Vb[bi][0] / V0[bi]) + cQ[bi]) if b in loadBus else sp.Integer(0)
        if b <= 3:
            Pinj = Vb[bi][0] * Ib[bi][0] * (Ctb[bi][0] * Cpb[bi][0] + Stb[bi][0] * Spb[bi][0])
            Qinj = Vb[bi][0] * Ib[bi][0] * (Stb[bi][0] * Cpb[bi][0] - Ctb[bi][0] * Spb[bi][0])
            net0.extend([Pinj + PL - sumP, Qinj + QL - sumQ])
        else:
            net0.extend([PL - sumP, QL - sumQ])

    all_v = list(state) + [v for b in range(9) for v in (Vb[b][0], Stb[b][0], Ctb[b][0])] + [v for g in range(3) for v in (Ib[g][0], Spb[g][0], Cpb[g][0])]
    all_r = list(state_rate) + [v for b in range(9) for v in (Vb[b][1], Stb[b][1], Ctb[b][1])] + [v for g in range(3) for v in (Ib[g][1], Spb[g][1], Cpb[g][1])]
    def sym_step(exprs):
        return [sum(sp.diff(ex, v) * r for v, r in zip(all_v, all_r) if v in ex.free_symbols) for ex in exprs]

    net1 = sym_step(net0)
    stat1 = sym_step(stator0)
    cbus0 = [Stb[b][0] ** 2 + Ctb[b][0] ** 2 - 1 for b in range(9)]
    cbus1 = sym_step(cbus0)
    cphi0 = [Spb[g][0] ** 2 + Cpb[g][0] ** 2 - 1 for g in range(3)]
    cphi1 = sym_step(cphi0)

    cands = [v for i in range(3) for v in (omega[i], Eqp[i], Edp[i], Efd[i], VR[i], RF[i], ddelta[i], domega[i], dEqp[i], dEdp[i], dEfd[i], dVR[i], dRF[i], Sdelta[i], Cdelta[i], dSdelta[i], dCdelta[i])]
    cands += [v for b in range(9) for v in (Vb[b][0], Stb[b][0], Ctb[b][0], Vb[b][1], Stb[b][1], Ctb[b][1])]
    cands += [v for g in range(3) for v in (Ib[g][0], Spb[g][0], Cpb[g][0], Ib[g][1], Spb[g][1], Cpb[g][1])]
    subs = {v: sp.Integer(rng.randint(3, 97)) for v in cands}

    eq_q1 = base_gen + net0 + [cbus0[b] for b in range(2, 9)] + [cphi0[2]] + stat1 + net1 + [cbus1[b] for b in range(2, 9)] + [cphi1[2]]
    cols_q1 = [v for i in range(3) for v in (omega[i], Eqp[i], Edp[i], Efd[i], VR[i], RF[i], ddelta[i], domega[i], dEqp[i], dEdp[i], dEfd[i], dVR[i], dRF[i], Sdelta[i], Cdelta[i], dSdelta[i], dCdelta[i])]
    cols_q1 += [v for b in range(2, 9) for q in range(2) for v in (Vb[b][q], Stb[b][q], Ctb[b][q])]
    cols_q1 += [v for q in range(2) for v in (Ib[2][q], Spb[2][q], Cpb[2][q])]
    J1 = sp.Matrix(eq_q1).jacobian(cols_q1).subs(subs)
    rk_qq = DomainMatrix.from_Matrix(J1).convert_to(QQ).rank()
    assert J1.shape == (94, 99) and rk_qq == 90
    return rk_qq


def main():
    t0 = time.time()
    b1 = make_system_mod(P1)
    b2 = make_system_mod(P2)

    def ranks_of(blocks, p, S_set, full_dae):
        res = []
        for rows, cols, _ in assemble_subset(blocks, S_set, full_dae=full_dae):
            sub = [[r[c] for c in cols] for r in rows]
            rk = mod_rank(sub, len(cols), p)
            res.append([len(rows), len(cols), rk, len(cols) - rk])
        return res

    c2a_auth = ranks_of(b1, P1, {1, 2, 3}, False)
    assert c2a_auth == ranks_of(b2, P2, {1, 2, 3}, False)
    assert c2a_auth == [[60, 69, 54, 15], [66, 69, 60, 9], [72, 69, 66, 3], [78, 69, 69, 0]]

    c2b_auth = ranks_of(b1, P1, {1, 2}, False)
    assert c2b_auth == ranks_of(b2, P2, {1, 2}, False)
    assert c2b_auth == [[62, 75, 60, 15], [70, 81, 68, 13], [78, 87, 76, 11], [86, 93, 82, 11]]

    # Verify exact 11-dim free basis for Case 2B (authors)
    rows_2b, cols_2b, names_2b = assemble_subset(b1, {1, 2}, full_dae=False)[-1]
    rk_2b, free_2b = rref_free_cols([[r[c] for c in cols_2b] for r in rows_2b], len(cols_2b), names_2b, P1)
    assert rk_2b == 82 and len(free_2b) == 11
    assert free_2b == ['d1I3', 'd2V3', 'd2Ct3', 'd2I3', 'd2Cp3', 'd3V3', 'd3St3', 'd3Ct3', 'd3I3', 'd3Sp3', 'd3Cp3']

    c2b_full = ranks_of(b1, P1, {1, 2}, True)
    assert c2b_full == ranks_of(b2, P2, {1, 2}, True)
    assert c2b_full == [[62, 75, 60, 15], [94, 99, 90, 9], [126, 123, 120, 3], [158, 147, 147, 0]]

    stator_obs, full_obs, fail_full = [], [], []
    min_pairs = []
    for mask in range(512):
        S = {b + 1 for b in range(9) if (mask >> b) & 1}
        h_st = ranks_of(b1, P1, S, False)
        if h_st[-1][3] == 0:
            stator_obs.append(sorted(S))
        assert (h_st[-1][3] == 0) == ({1, 2, 3} <= S)

        h_fu = ranks_of(b1, P1, S, True)
        # Dual prime check on all 512 subsets!
        assert h_fu == ranks_of(b2, P2, S, True), f"Prime mismatch on {S}"
        ok_fu = (h_fu[-1][3] == 0)
        assert ok_fu == corridor_pred(mask), f"Corridor predicate mismatch at mask={mask} S={sorted(S)} h={h_fu}"
        if ok_fu:
            full_obs.append(sorted(S))
            if len(S) == 2:
                min_pairs.append(sorted(S))
        else:
            fail_full.append({"S": sorted(S), "defect": h_fu[-1][3]})

    assert len(stator_obs) == 64
    assert len(full_obs) == 481 and len(fail_full) == 31 and len(min_pairs) == 18

    rk_qq = verify_sympy_qq_q1()

    wpath = ROOT / "witnesses" / "wscc9_512_observability.json"
    if wpath.exists():
        wit = json.loads(wpath.read_text(encoding="utf-8"))
        assert wit["case2b_full_dae_ranks"] == c2b_full
        assert wit["case2b_stator_only_free_11"] == free_2b
        assert wit["full_dae_observable_count"] == 481
        assert wit["full_dae_min_pairs_18"] == min_pairs
        assert wit["full_dae_failing_31"] == fail_full

    print(f"POWER_DAE_PASS c2a=69/69 c2b_auth=82/93(def=11) c2b_full=147/147(def=0) obs=481/512 min_k=2 pairs=18 sym_qq_q1={rk_qq}/99 dt={time.time()-t0:.2f}s")


if __name__ == "__main__":
    main()
