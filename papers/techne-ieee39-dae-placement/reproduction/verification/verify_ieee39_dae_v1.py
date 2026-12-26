#!/usr/bin/env python3
"""Independent dual-prime verifier for IEEE 39-bus (Case 3 / Case 3B / min PMUs) DAE observability."""
import argparse, json, pathlib, random, re, time
from fractions import Fraction
from itertools import combinations

P1 = 2147483647
P2 = 2147483629
ROOT = pathlib.Path(__file__).resolve().parent.parent


def parse_case39(path):
    txt = pathlib.Path(path).read_text(encoding="utf-8")
    m_br = re.search(r"mpc\.branch\s*=\s*\[(.*?)\];", txt, re.S)
    branches = []
    for line in m_br.group(1).splitlines():
        line = line.split("%")[0].strip().rstrip(";")
        if not line:
            continue
        vals = line.split()
        f, t = int(vals[0]), int(vals[1])
        r, x, b = float(vals[2]), float(vals[3]), float(vals[4])
        ratio = float(vals[8]) if float(vals[8]) != 0 else 1.0
        status = int(vals[10])
        if status != 0:
            branches.append((f, t, r, x, b, ratio))
    return branches


def sparse_mod_rank(rows_dict, p):
    """Exact sparse Gaussian elimination over F_p (sorted by row length)."""
    pivots = {}
    rk = 0
    for r in sorted(rows_dict, key=len):
        cur = {c: v % p for c, v in r.items() if v % p != 0}
        while cur:
            col = min(cur.keys())
            if col in pivots:
                pr = pivots[col]
                factor = cur[col]
                del cur[col]
                for pc, pv in pr.items():
                    if pc == col:
                        continue
                    nv = (cur.get(pc, 0) - factor * pv) % p
                    if nv:
                        cur[pc] = nv
                    elif pc in cur:
                        del cur[pc]
            else:
                inv = pow(cur[col], p - 2, p)
                if inv != 1:
                    for pc in cur:
                        cur[pc] = (cur[pc] * inv) % p
                pivots[col] = cur
                rk += 1
                break
    return rk


def build_ieee39_blocks(branches, p):
    rng = random.Random(2026112831)
    def rint():
        return rng.randint(5, 50000) % p

    nGen, nBus = 10, 39
    gen_buses = list(range(30, 40))
    adj = {b: {b} for b in range(1, nBus + 1)}
    G = [[0] * nBus for _ in range(nBus)]
    B = [[0] * nBus for _ in range(nBus)]

    def to_mod(val):
        fr = Fraction(str(round(val, 10))).limit_denominator(10**7)
        return (fr.numerator % p) * pow(fr.denominator % p, p - 2, p) % p

    Y = [[complex(0.0, 0.0) for _ in range(nBus)] for _ in range(nBus)]
    for f, t, r, x, b_ch, ratio in branches:
        adj[f].add(t); adj[t].add(f)
        y = 1.0 / complex(r, x)
        ysh = complex(0.0, b_ch / 2.0)
        bi, ki = f - 1, t - 1
        Y[bi][bi] += (y + ysh) / (ratio * ratio)
        Y[bi][ki] -= y / ratio
        Y[ki][bi] -= y / ratio
        Y[ki][ki] += (y + ysh)
    for bi in range(nBus):
        for ki in range(nBus):
            if Y[bi][ki] != 0j:
                G[bi][ki] = to_mod(Y[bi][ki].real)
                B[bi][ki] = to_mod(Y[bi][ki].imag)

    TM = [[rint() for _ in range(4)] for _ in range(nGen)]
    Vref = [[rint(), 0, 0, 0] for _ in range(nGen)]
    Tdo = [rint() for _ in range(nGen)]; Tqo = [rint() for _ in range(nGen)]
    Xd = [rint() for _ in range(nGen)]; Xq = [rint() for _ in range(nGen)]
    Xdp = [rint() for _ in range(nGen)]; Xqp = [rint() for _ in range(nGen)]
    Rs = [rint() for _ in range(nGen)]; H = [rint() for _ in range(nGen)]
    D = [rint() for _ in range(nGen)]; TE = [rint() for _ in range(nGen)]
    TF = [rint() for _ in range(nGen)]; TA = [rint() for _ in range(nGen)]
    KE = [rint() for _ in range(nGen)]; SE = [rint() for _ in range(nGen)]
    KF = [rint() for _ in range(nGen)]; KA = [rint() for _ in range(nGen)]
    omega_s = rint()
    PL = [rint() for _ in range(nBus)]; QL = [rint() for _ in range(nBus)]

    n_mach = 17 * nGen
    n_bus_cols = 12 * nBus
    n_cols = n_mach + n_bus_cols + 12 * nGen
    base_vals = [rint() for _ in range(n_cols)]
    pyth = [(3,4,5),(5,12,13),(8,15,17),(7,24,25),(20,21,29),(9,40,41),(12,35,37),(11,60,61),(13,84,85),(16,63,65),(33,56,65),(36,77,85),(39,80,89)]
    idx_p = 0
    for i in range(nGen):
        a, bp, c = pyth[idx_p % len(pyth)]; idx_p += 1
        cinv = pow(c, p - 2, p)
        base_vals[17*i + 13] = (a * cinv) % p
        base_vals[17*i + 14] = (bp * cinv) % p
    for bi in range(nBus):
        a, bp, c = pyth[idx_p % len(pyth)]; idx_p += 1
        cinv = pow(c, p - 2, p)
        base_vals[n_mach + 12*bi + 1] = (a * cinv) % p
        base_vals[n_mach + 12*bi + 2] = (bp * cinv) % p
    for gi in range(nGen):
        a, bp, c = pyth[idx_p % len(pyth)]; idx_p += 1
        cinv = pow(c, p - 2, p)
        base_vals[n_mach + n_bus_cols + 12*gi + 1] = (a * cinv) % p
        base_vals[n_mach + n_bus_cols + 12*gi + 2] = (bp * cinv) % p

    def eval_with_col(col_pert):
        def gv(idx): return base_vals[idx], (1 if idx == col_pert else 0)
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

        Vb_j = [tuple(gv(n_mach + 12*bi + 3*q) for q in range(4)) for bi in range(nBus)]
        St_j = [tuple(gv(n_mach + 12*bi + 3*q + 1) for q in range(4)) for bi in range(nBus)]
        Ct_j = [tuple(gv(n_mach + 12*bi + 3*q + 2) for q in range(4)) for bi in range(nBus)]
        I_j  = [tuple(gv(n_mach + n_bus_cols + 12*gi + 3*q) for q in range(4)) for gi in range(nGen)]
        Sp_j = [tuple(gv(n_mach + n_bus_cols + 12*gi + 3*q + 1) for q in range(4)) for gi in range(nGen)]
        Cp_j = [tuple(gv(n_mach + n_bus_cols + 12*gi + 3*q + 2) for q in range(4)) for gi in range(nGen)]
        TM_j = [tuple((TM[g][q], 0) for q in range(4)) for g in range(nGen)]
        Vref_j = [tuple((Vref[g][q], 0) for q in range(4)) for g in range(nGen)]

        base_gen_res = []
        stator_res = [[], [], [], []]
        for i in range(nGen):
            bi = gen_buses[i] - 1
            off = 17 * i
            om0, Eq0, Ed0, Ef0 = gv(off+0), gv(off+1), gv(off+2), gv(off+3)
            VR0, RF0, dd0, dom0 = gv(off+4), gv(off+5), gv(off+6), gv(off+7)
            dEq0, dEd0, dEf0, dVR0 = gv(off+8), gv(off+9), gv(off+10), gv(off+11)
            dRF0, Sd0, Cd0, dSd0, dCd0 = gv(off+12), gv(off+13), gv(off+14), gv(off+15), gv(off+16)

            Id0 = d_mul(I_j[i][0], d_sub(d_mul(Sd0, Cp_j[i][0]), d_mul(Cd0, Sp_j[i][0])))
            Iq0 = d_mul(I_j[i][0], d_add(d_mul(Cd0, Cp_j[i][0]), d_mul(Sd0, Sp_j[i][0])))
            Vd0 = d_mul(Vb_j[bi][0], d_sub(d_mul(Sd0, Ct_j[bi][0]), d_mul(Cd0, St_j[bi][0])))
            Vq0 = d_mul(Vb_j[bi][0], d_add(d_mul(Cd0, Ct_j[bi][0]), d_mul(Sd0, St_j[bi][0])))

            p1 = d_add(d_add(d_sc(Tdo[i], dEq0), d_sub(Eq0, Ef0)), d_sc((Xd[i]-Xdp[i])%p, Id0))
            p2 = d_add(d_add(d_sc(Tqo[i], dEd0), Ed0), d_sc((Xqp[i]-Xq[i])%p, Iq0))
            p3 = d_add(d_sub(dd0, om0), (omega_s, 0))
            c_h = (2 * H[i] * pow(omega_s, p - 2, p)) % p
            p4 = d_add(d_sub(d_sc(c_h, dom0), (TM[i][0], 0)), d_add(d_sc(D[i], d_sub(om0, (omega_s, 0))), d_add(d_add(d_mul(Ed0, Id0), d_mul(Eq0, Iq0)), d_sc((Xqp[i]-Xdp[i])%p, d_mul(Id0, Iq0)))))
            p5 = d_sub(d_add(d_sc(TE[i], dEf0), d_sc((KE[i]+SE[i])%p, Ef0)), VR0)
            kf_tf = (KF[i] * pow(TF[i], p - 2, p)) % p
            p6 = d_sub(d_add(d_sc(TF[i], dRF0), RF0), d_sc(kf_tf, Ef0))
            ka_kf_tf = (KA[i] * kf_tf) % p
            p7 = d_sub(d_add(d_sub(d_add(d_sc(TA[i], dVR0), VR0), d_sc(KA[i], RF0)), d_sc(ka_kf_tf, Ef0)), d_sc(KA[i], d_sub(Vref_j[i][0], Vb_j[bi][0])))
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
                fVR_k = d_sc(invTA, d_add(d_sub(d_sub(z, VR_j[k]), d_sc(ka_kf_tf, Ef_j[k])), d_add(d_sc(KA[i], RF_j[k]), d_sc(KA[i], d_sub(Vref_j[i][k], Vb_j[bi][k])))))
                fRF_k = d_sc(invTF, d_sub(d_sc(kf_tf, Ef_j[k]), RF_j[k]))
                fSd_k = dj_mul(Cd_j, dj_sub(om_j, om_s_j))[k]
                fCd_k = d_sub(z, dj_mul(Sd_j, dj_sub(om_j, om_s_j))[k])
                om_j[k+1] = fom_k; Eq_j[k+1] = fEq_k; Ed_j[k+1] = fEd_k; Ef_j[k+1] = fEf_k
                VR_j[k+1] = fVR_k; RF_j[k+1] = fRF_k; Sd_j[k+1] = fSd_k; Cd_j[k+1] = fCd_k

            Id_j = dj_mul(I_j[i], dj_sub(dj_mul(Sd_j, Cp_j[i]), dj_mul(Cd_j, Sp_j[i])))
            Iq_j = dj_mul(I_j[i], dj_add(dj_mul(Cd_j, Cp_j[i]), dj_mul(Sd_j, Sp_j[i])))
            Vd_j = dj_mul(Vb_j[bi], dj_sub(dj_mul(Sd_j, Ct_j[bi]), dj_mul(Cd_j, St_j[bi])))
            Vq_j = dj_mul(Vb_j[bi], dj_add(dj_mul(Cd_j, Ct_j[bi]), dj_mul(Sd_j, St_j[bi])))
            p8_j = dj_add(dj_sub(dj_sub(Ed_j, Vd_j), dj_sc(Rs[i], Id_j)), dj_sc(Xqp[i], Iq_j))
            p9_j = dj_sub(dj_sub(dj_sub(Eq_j, Vq_j), dj_sc(Rs[i], Iq_j)), dj_sc(Xdp[i], Id_j))
            for q in range(4):
                stator_res[q].extend([p8_j[q], p9_j[q]])

        net_res = [[], [], [], []]
        for b in range(1, nBus + 1):
            bi = b - 1
            z = (0, 0)
            sumP_j = (z, z, z, z); sumQ_j = (z, z, z, z)
            for k in sorted(adj[b]):
                ki = k - 1
                dot = dj_add(dj_mul(Ct_j[bi], Ct_j[ki]), dj_mul(St_j[bi], St_j[ki]))
                cross = dj_sub(dj_mul(St_j[bi], Ct_j[ki]), dj_mul(Ct_j[bi], St_j[ki]))
                vv = dj_mul(Vb_j[bi], Vb_j[ki])
                termP = dj_mul(vv, dj_add(dj_sc(G[bi][ki], dot), dj_sc(B[bi][ki], cross)))
                termQ = dj_mul(vv, dj_sub(dj_sc(G[bi][ki], cross), dj_sc(B[bi][ki], dot)))
                sumP_j = dj_add(sumP_j, termP)
                sumQ_j = dj_add(sumQ_j, termQ)
            if b >= 30:
                gi = b - 30
                vi = dj_mul(Vb_j[bi], I_j[gi])
                cos_t_p = dj_add(dj_mul(Ct_j[bi], Cp_j[gi]), dj_mul(St_j[bi], Sp_j[gi]))
                sin_t_p = dj_sub(dj_mul(St_j[bi], Cp_j[gi]), dj_mul(Ct_j[bi], Sp_j[gi]))
                pinj = dj_mul(vi, cos_t_p)
                qinj = dj_mul(vi, sin_t_p)
                P_full = [d_sub(d_add(pinj[q], (PL[bi] if q==0 else 0, 0)), sumP_j[q]) for q in range(4)]
                Q_full = [d_sub(d_add(qinj[q], (QL[bi] if q==0 else 0, 0)), sumQ_j[q]) for q in range(4)]
            else:
                P_full = [d_sub((PL[bi] if q==0 else 0, 0), sumP_j[q]) for q in range(4)]
                Q_full = [d_sub((QL[bi] if q==0 else 0, 0), sumQ_j[q]) for q in range(4)]
            for q in range(4):
                net_res[q].extend([P_full[q], Q_full[q]])

        bus_circ = [[d_sub(d_add(dj_mul(St_j[bi], St_j[bi])[q], dj_mul(Ct_j[bi], Ct_j[bi])[q]), (1 if q==0 else 0, 0)) for q in range(4)] for bi in range(nBus)]
        gen_circ = [[d_sub(d_add(dj_mul(Sp_j[gi], Sp_j[gi])[q], dj_mul(Cp_j[gi], Cp_j[gi])[q]), (1 if q==0 else 0, 0)) for q in range(4)] for gi in range(nGen)]
        return base_gen_res, stator_res, net_res, bus_circ, gen_circ

    b0, s0, n0, bc0, gc0 = eval_with_col(-1)
    def init_rows(template): return [{} for _ in range(len(template))]
    J_base = init_rows(b0)
    J_stat = [init_rows(s0[q]) for q in range(4)]
    J_net  = [init_rows(n0[q]) for q in range(4)]
    J_bc   = [[{} for _ in range(4)] for _ in range(nBus)]
    J_gc   = [[{} for _ in range(4)] for _ in range(nGen)]

    for col in range(n_cols):
        b_c, s_c, n_c, bc_c, gc_c = eval_with_col(col)
        for i, v in enumerate(b_c):
            if v[1]: J_base[i][col] = v[1]
        for q in range(4):
            for i, v in enumerate(s_c[q]):
                if v[1]: J_stat[q][i][col] = v[1]
            for i, v in enumerate(n_c[q]):
                if v[1]: J_net[q][i][col] = v[1]
            for bi in range(nBus):
                if bc_c[bi][q][1]: J_bc[bi][q][col] = bc_c[bi][q][1]
            for gi in range(nGen):
                if gc_c[gi][q][1]: J_gc[gi][q][col] = gc_c[gi][q][1]

    return J_base, J_stat, J_net, J_bc, J_gc


def subset_ranks(blocks, S_set, p, full_dae=True, qmax_list=(0, 1, 2, 3)):
    J_base, J_stat, J_net, J_bc, J_gc = blocks
    nGen, nBus = 10, 39
    n_mach = 17 * nGen
    n_bus_cols = 12 * nBus
    res = []
    for qmax in qmax_list:
        cols = list(range(n_mach))
        for b in range(1, nBus + 1):
            if b not in S_set:
                bi = b - 1
                q_lim = qmax if full_dae else 0
                for q in range(q_lim + 1):
                    cols.extend(range(n_mach + 12*bi + 3*q, n_mach + 12*bi + 3*q + 3))
        for g in range(nGen):
            b = 30 + g
            if b not in S_set:
                for q in range(qmax + 1):
                    cols.extend(range(n_mach + n_bus_cols + 12*g + 3*q, n_mach + n_bus_cols + 12*g + 3*q + 3))
        col_set = set(cols)

        rows = []
        def add_block(blk):
            for r in blk:
                sub = {c: v for c, v in r.items() if c in col_set}
                if sub:
                    rows.append(sub)

        add_block(J_base)
        add_block(J_net[0])
        for b in range(1, nBus + 1):
            if b not in S_set:
                rows.append({c: v for c, v in J_bc[b-1][0].items() if c in col_set})
        for g in range(nGen):
            b = 30 + g
            if b not in S_set:
                rows.append({c: v for c, v in J_gc[g][0].items() if c in col_set})
        for q in range(1, qmax + 1):
            add_block(J_stat[q])
            if full_dae:
                add_block(J_net[q])
                for b in range(1, nBus + 1):
                    if b not in S_set:
                        rows.append({c: v for c, v in J_bc[b-1][q].items() if c in col_set})
            for g in range(nGen):
                b = 30 + g
                if b not in S_set:
                    rows.append({c: v for c, v in J_gc[g][q].items() if c in col_set})

        rk = sparse_mod_rank(rows, p)
        res.append([len(rows), len(cols), rk, len(cols) - rk])
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--full-sweep", action="store_true", help="Re-enumerate all C(10,4)=210 and C(10,5)=252 generator subsets")
    args = ap.parse_args()
    t0 = time.time()

    branches = parse_case39(ROOT / "inputs/case39.m")
    assert len(branches) == 46
    wit = json.loads((ROOT / "witnesses/ieee39_dae_observability.json").read_text(encoding="utf-8"))

    b1 = build_ieee39_blocks(branches, P1)
    b2 = build_ieee39_blocks(branches, P2)

    gen_all = set(range(30, 40))
    for p, bl in [(P1, b1), (P2, b2)]:
        c3 = subset_ranks(bl, gen_all, p, full_dae=False)
        assert c3 == [[227, 257, 207, 50], [247, 257, 227, 30], [267, 257, 247, 10], [287, 257, 257, 0]]
        c3b_st = subset_ranks(bl, gen_all - {39}, p, full_dae=False)
        assert c3b_st == [[229, 263, 213, 50], [250, 266, 234, 32], [271, 269, 255, 14], [292, 272, 267, 5]]
        c3b_full = subset_ranks(bl, gen_all - {39}, p, full_dae=True)
        assert c3b_full == [[229, 263, 213, 50], [358, 356, 326, 30], [487, 449, 439, 10], [616, 542, 542, 0]]
        r_empty = subset_ranks(bl, set(), p, full_dae=True, qmax_list=(3,))[-1]
        assert r_empty == [688, 758, 688, 70]
        r_gen4 = subset_ranks(bl, {30, 31, 32, 33}, p, full_dae=True, qmax_list=(3,))[-1]
        assert r_gen4[3] == 10

    # Verify ALL 72 generator-5 witnesses across both P1 and P2:
    gen5_list = wit["gen5_obs_subsets"]
    assert len(gen5_list) == 72 and wit["gen5_obs_count"] == 72
    for comb in gen5_list:
        assert len(comb) == 5 and all(30 <= x <= 39 for x in comb)
        rk1 = subset_ranks(b1, set(comb), P1, full_dae=True, qmax_list=(3,))[-1]
        rk2 = subset_ranks(b2, set(comb), P2, full_dae=True, qmax_list=(3,))[-1]
        assert rk1 == [648, 638, 638, 0] and rk2 == [648, 638, 638, 0]

    # Verify pure non-generator size-9 witness and its 9 drop-one failures across P1 and P2:
    ng9 = wit["nongen_min_witness"]
    assert len(ng9) == 9 and all(1 <= x <= 29 for x in ng9)
    for p, bl in [(P1, b1), (P2, b2)]:
        rk_ng = subset_ranks(bl, set(ng9), p, full_dae=True, qmax_list=(3,))[-1]
        assert rk_ng == [652, 650, 650, 0]
        for drop_b in ng9:
            rk_drop = subset_ranks(bl, set(ng9) - {drop_b}, p, full_dae=True, qmax_list=(3,))[-1]
            assert rk_drop[3] > 0

    if args.full_sweep:
        g4_zero = sum(1 for c in combinations(range(30, 40), 4)
                      if subset_ranks(b1, set(c), P1, True, (3,))[-1][3] == 0)
        assert g4_zero == 0
        g5_hits = [list(c) for c in combinations(range(30, 40), 5)
                   if subset_ranks(b1, set(c), P1, True, (3,))[-1][3] == 0]
        assert g5_hits == gen5_list

    dt = time.time() - t0
    print(f"TECHNE_IEEE39_DAE_PASS c3=257/257 c3b_st=267/272(def=5) c3b_full=542/542(def=0) empty_def=70 gen5_hits=72 nongen_min=9 dt={dt:.2f}s")


if __name__ == "__main__":
    main()
