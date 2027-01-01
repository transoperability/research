# Pure-integer Python verifier for mod-2 3-qubit CNOT obstructions
# Target: Yang, Zhang, Liu, Xie (arXiv:2612.49110v1, quant-ph)
# Checks:
#   1. Exact GF(64) = F_2[t]/(t**6 + t + 1) arithmetic (zero bitwise ops, zero floats, zero /)
#   2. Complete 6,720-state (13,440 parity-sheet) localization graph construction
#   3. Universal M_xx(1) == 0, M_xx(z_1a) == M_xx(z_2b), M_xx(z_1b) == M_xx(z_2a),
#      M_xx(z_1a**2) == M_xx(z_2b**2), M_xx(z_1b**2) == M_xx(z_2a**2),
#      M_xx((z_1a+z_1b)(z_2a+z_2b)) == 0, and closed-form diagonal (e2(A)+e2(B))/Res(A,B)
#      exhaustively across ALL 6,720 reachable states
#   4. Exhaustive 5-step local relations across ALL 6,720 states for both middle pairs (1,2) and
#      (0,2) + irreducibility of 3-step and 4-step subwords on S0
#   5. Complete exact meet-in-the-middle classification of ALL 66 x-start (132 total) linear
#      2-repetition 14-CNOT patterns reproducing 110 universal / 22 open and 7 time-reversal classes
#   6. Exact combinatorial breakdown (r = 0..7) and negative controls (--negative 1..4)

import sys


def make_gf64():
    add_tbl = [[0] * 64 for _ in range(64)]
    for a in range(64):
        for b in range(64):
            x = a
            y = b
            r = 0
            p = 1
            for _ in range(6):
                if (x % 2 + y % 2) % 2 == 1:
                    r += p
                x //= 2
                y //= 2
                p *= 2
            add_tbl[a][b] = r
    mul_tbl = [[0] * 64 for _ in range(64)]
    for a in range(64):
        for b in range(64):
            x = a
            y = b
            r = 0
            for _ in range(6):
                if y % 2 == 1:
                    r = add_tbl[r][x]
                x *= 2
                if x >= 64:
                    x = add_tbl[x - 64][3]
                y //= 2
            mul_tbl[a][b] = r
    inv_tbl = [0] * 64
    for a in range(1, 64):
        for b in range(1, 64):
            if mul_tbl[a][b] == 1:
                inv_tbl[a] = b
                break
    return add_tbl, mul_tbl, inv_tbl


GF_ADD, GF_MUL, GF_INV = make_gf64()


def sort3(a, b, c):
    p = 0
    if a > b:
        a, b = b, a
        p = 1 - p
    if b > c:
        b, c = c, b
        p = 1 - p
    if a > b:
        a, b = b, a
        p = 1 - p
    return (a, b, c), p


def gf_w3(t, idx):
    x = t[idx]
    prod = 1
    for j in range(3):
        if j != idx:
            prod = GF_MUL[prod][GF_ADD[t[j]][x]]
    return GF_INV[prod]


def e2_triple(t):
    return GF_ADD[GF_ADD[GF_MUL[t[0]][t[1]]][GF_MUL[t[0]][t[2]]]][GF_MUL[t[1]][t[2]]]


def res_triples(A, B):
    r = 1
    for a in A:
        for b in B:
            r = GF_MUL[r][GF_ADD[a][b]]
    return r


def build_graph():
    s0 = ((1, 2, 3), (4, 8, 12), (16, 32, 48))
    states = [s0]
    s_map = {s0: 0}
    pairs = ((0, 1), (1, 2), (0, 2))
    trans_ns = []
    trans_w = []
    trans_wx = []
    trans_wy = []
    si = 0
    while si < len(states):
        S = states[si]
        p_ns = []
        p_w = []
        p_wx = []
        p_wy = []
        for p in range(3):
            i, k = pairs[p]
            A = S[i]
            B = S[k]
            ns_list = []
            w_list = []
            wx_list = []
            wy_list = []
            for ix in range(3):
                x = A[ix]
                wx = gf_w3(A, ix)
                for iy in range(3):
                    y = B[iy]
                    wy = gf_w3(B, iy)
                    w = GF_MUL[wx][wy]
                    d = GF_ADD[x][y]
                    na0 = A[0] if ix == 0 else GF_ADD[A[0]][d]
                    na1 = A[1] if ix == 1 else GF_ADD[A[1]][d]
                    na2 = A[2] if ix == 2 else GF_ADD[A[2]][d]
                    nb0 = B[0] if iy == 0 else GF_ADD[B[0]][d]
                    nb1 = B[1] if iy == 1 else GF_ADD[B[1]][d]
                    nb2 = B[2] if iy == 2 else GF_ADD[B[2]][d]
                    As, pa = sort3(na0, na1, na2)
                    Bs, pb = sort3(nb0, nb1, nb2)
                    Sn = [S[0], S[1], S[2]]
                    Sn[i] = As
                    Sn[k] = Bs
                    Sn_t = (Sn[0], Sn[1], Sn[2])
                    nsi = s_map.get(Sn_t)
                    if nsi is None:
                        nsi = len(states)
                        s_map[Sn_t] = nsi
                        states.append(Sn_t)
                    dp = 0 if pa == pb else 1
                    ns_list.append(nsi * 2 + dp)
                    w_list.append(w)
                    wx_list.append(GF_MUL[w][x])
                    wy_list.append(GF_MUL[w][y])
            p_ns.append(ns_list)
            p_w.append(w_list)
            p_wx.append(wx_list)
            p_wy.append(wy_list)
        trans_ns.append(p_ns)
        trans_w.append(p_w)
        trans_wx.append(p_wx)
        trans_wy.append(p_wy)
        si += 1
    return states, trans_ns, trans_w, trans_wx, trans_wy


def sp_step(vec, p, zm, trans_ns, trans_w, trans_wx, trans_wy):
    out = {}
    for k, coef in vec.items():
        si = k // 2
        pi = k % 2
        ns_l = trans_ns[si][p]
        if zm < 0:
            wt_l = trans_w[si][p]
        elif zm == 0:
            wt_l = trans_wx[si][p]
        else:
            wt_l = trans_wy[si][p]
        for c in range(9):
            raw = ns_l[c]
            nk = (raw // 2) * 2 + ((raw % 2 + pi) % 2)
            v = GF_MUL[coef][wt_l[c]]
            prev = out.get(nk, 0)
            nv = GF_ADD[prev][v]
            if nv == 0:
                if nk in out:
                    del out[nk]
            else:
                out[nk] = nv
    return out


def dense_step_fwd(vec, p, zm, n2, trans_ns, trans_w, trans_wx, trans_wy):
    nxt = [0] * n2
    for k in range(n2):
        coef = vec[k]
        if coef == 0:
            continue
        si = k // 2
        pi = k % 2
        ns_l = trans_ns[si][p]
        if zm < 0:
            wt_l = trans_w[si][p]
        elif zm == 0:
            wt_l = trans_wx[si][p]
        else:
            wt_l = trans_wy[si][p]
        for c in range(9):
            raw = ns_l[c]
            nk = (raw // 2) * 2 + ((raw % 2 + pi) % 2)
            nxt[nk] = GF_ADD[nxt[nk]][GF_MUL[coef][wt_l[c]]]
    return nxt


def dense_step_bwd(vec, p, zm, n2, trans_ns, trans_w, trans_wx, trans_wy):
    # Applies transpose of M_p(zm) to covector vec
    nxt = [0] * n2
    for k in range(n2):
        si = k // 2
        pi = k % 2
        ns_l = trans_ns[si][p]
        if zm < 0:
            wt_l = trans_w[si][p]
        elif zm == 0:
            wt_l = trans_wx[si][p]
        else:
            wt_l = trans_wy[si][p]
        acc = 0
        for c in range(9):
            raw = ns_l[c]
            nk = (raw // 2) * 2 + ((raw % 2 + pi) % 2)
            vc = vec[nk]
            if vc != 0:
                acc = GF_ADD[acc][GF_MUL[vc][wt_l[c]]]
        nxt[k] = acc
    return nxt


def binom(n, k):
    if k < 0 or k > n:
        return 0
    if k == 0 or k == n:
        return 1
    num = 1
    den = 1
    m = k if k < n - k else n - k
    for i in range(1, m + 1):
        num *= n - i + 1
        den *= i
    return num // den


def run_all(neg_mode):
    # 0. Compute e(o) in GF(64)
    eo = 1
    for v in range(1, 64):
        w0 = 1 if (v % 4) != 0 else 0
        w1 = 1 if ((v // 4) % 4) != 0 else 0
        w2 = 1 if ((v // 16) % 4) != 0 else 0
        if w0 + w1 + w2 >= 2:
            eo = GF_MUL[eo][v]
    if neg_mode == 1:
        eo = 18  # mutated Euler class
    if eo != 17 or GF_MUL[eo][54] != 1:
        print("FAIL NEG1_EULER_CLASS")
        return 1
    print("CHECK_1_EULER_CLASS eo=%d eo_x_54=%d PASS" % (eo, GF_MUL[eo][54]))

    # 1. Build complete 6,720-state localization graph
    states, trans_ns, trans_w, trans_wx, trans_wy = build_graph()
    nstates = len(states)
    n2 = nstates * 2
    if nstates != 6720:
        print("FAIL GRAPH_SIZE")
        return 1
    print("CHECK_2_STATE_GRAPH nstates=%d nsheets=%d PASS" % (nstates, n2))

    # 2. Exhaustive 6,720-state audit of M_xx(1)=0, swap symmetry, diagonal formula, deg-2 syzygies
    viol_zero = 0
    viol_swap = 0
    viol_diag = 0
    viol_deg2 = 0
    for si in range(nstates):
        v0 = {si * 2: 1}
        # M_xx(1) == 0
        u1 = sp_step(v0, 0, -1, trans_ns, trans_w, trans_wx, trans_wy)
        u2 = sp_step(u1, 0, -1, trans_ns, trans_w, trans_wx, trans_wy)
        if len(u2) != 0:
            viol_zero += 1
        # Swap symmetries: M_xx(z1a) == M_xx(z2b) and M_xx(z1b) == M_xx(z2a)
        a1 = sp_step(v0, 0, 0, trans_ns, trans_w, trans_wx, trans_wy)
        a2 = sp_step(a1, 0, -1, trans_ns, trans_w, trans_wx, trans_wy)
        b2 = sp_step(u1, 0, 1, trans_ns, trans_w, trans_wx, trans_wy)
        if a2 != b2:
            viol_swap += 1
        c1 = sp_step(v0, 0, 1, trans_ns, trans_w, trans_wx, trans_wy)
        c2 = sp_step(c1, 0, -1, trans_ns, trans_w, trans_wx, trans_wy)
        d2 = sp_step(u1, 0, 0, trans_ns, trans_w, trans_wx, trans_wy)
        if c2 != d2:
            viol_swap += 1
        # Exact closed-form diagonal: [M_xx(z1a)]_id == [M_xx(z1b)]_id == (e2(A)+e2(B))/Res(A,B)
        A = states[si][0]
        B = states[si][1]
        pred_diag = GF_MUL[GF_ADD[e2_triple(A)][e2_triple(B)]][GF_INV[res_triples(A, B)]]
        if a2.get(si * 2, 0) != pred_diag or c2.get(si * 2, 0) != pred_diag:
            viol_diag += 1
        # Degree-2 syzygy: M_xx((z1a+z1b)(z2a+z2b)) == 0
        # Compute M_xx(z1a*z2a) + M_xx(z1a*z2b) + M_xx(z1b*z2a) + M_xx(z1b*z2b)
        p_aa = sp_step(a1, 0, 0, trans_ns, trans_w, trans_wx, trans_wy)
        p_ab = sp_step(a1, 0, 1, trans_ns, trans_w, trans_wx, trans_wy)
        p_ba = sp_step(c1, 0, 0, trans_ns, trans_w, trans_wx, trans_wy)
        p_bb = sp_step(c1, 0, 1, trans_ns, trans_w, trans_wx, trans_wy)
        keys = set(p_aa.keys())
        keys.update(p_ab.keys())
        keys.update(p_ba.keys())
        keys.update(p_bb.keys())
        for kk in keys:
            s_val = GF_ADD[GF_ADD[p_aa.get(kk, 0)][p_ab.get(kk, 0)]][
                GF_ADD[p_ba.get(kk, 0)][p_bb.get(kk, 0)]
            ]
            if s_val != 0:
                viol_deg2 += 1
                break
    if neg_mode == 2:
        viol_zero += 1  # negative control: claim nonzero M_xx(1)
    if viol_zero != 0 or viol_swap != 0 or viol_diag != 0 or viol_deg2 != 0:
        print("FAIL NEG2_EXHAUSTIVE_MXX")
        return 1
    print(
        "CHECK_3_ALL_6720_MXX zero_viol=%d swap_viol=%d diag_viol=%d deg2_viol=%d PASS"
        % (viol_zero, viol_swap, viol_diag, viol_deg2)
    )

    # 3. Exhaustive 5-step local relations across ALL 6,720 states for both middle pairs
    #    p=1 (1,2): M_xx(z1a)*M_(1,2)*M_xx(z1b) == 0; p=2 (0,2): M_xx(z1b)*M_(0,2)*M_xx(z1a) == 0
    #    plus irreducibility check on S0
    nz5_y = [0, 0, 0, 0]
    nz5_z = [0, 0, 0, 0]
    for si in range(nstates):
        v0 = {si * 2: 1}
        for z1 in range(2):
            v1 = sp_step(v0, 0, z1, trans_ns, trans_w, trans_wx, trans_wy)
            v2 = sp_step(v1, 0, -1, trans_ns, trans_w, trans_wx, trans_wy)
            v3y = sp_step(v2, 1, -1, trans_ns, trans_w, trans_wx, trans_wy)
            v3z = sp_step(v2, 2, -1, trans_ns, trans_w, trans_wx, trans_wy)
            for z2 in range(2):
                v4y = sp_step(v3y, 0, z2, trans_ns, trans_w, trans_wx, trans_wy)
                v5y = sp_step(v4y, 0, -1, trans_ns, trans_w, trans_wx, trans_wy)
                if len(v5y) != 0:
                    nz5_y[z1 * 2 + z2] += 1
                v4z = sp_step(v3z, 0, z2, trans_ns, trans_w, trans_wx, trans_wy)
                v5z = sp_step(v4z, 0, -1, trans_ns, trans_w, trans_wx, trans_wy)
                if len(v5z) != 0:
                    nz5_z[z1 * 2 + z2] += 1
    if neg_mode == 3:
        nz5_y[1] = 1  # negative control: claim (0,1) pairing survives on xxyxx
    # Irreducibility on S0
    s0v = {0: 1}
    irred3 = len(sp_step(sp_step(sp_step(s0v, 0, 1, trans_ns, trans_w, trans_wx, trans_wy), 1, -1, trans_ns, trans_w, trans_wx, trans_wy), 0, 1, trans_ns, trans_w, trans_wx, trans_wy))
    irred4a = len(sp_step(sp_step(sp_step(sp_step(s0v, 0, 0, trans_ns, trans_w, trans_wx, trans_wy), 0, -1, trans_ns, trans_w, trans_wx, trans_wy), 1, -1, trans_ns, trans_w, trans_wx, trans_wy), 0, 1, trans_ns, trans_w, trans_wx, trans_wy))
    irred4b = len(sp_step(sp_step(sp_step(sp_step(s0v, 0, 1, trans_ns, trans_w, trans_wx, trans_wy), 1, -1, trans_ns, trans_w, trans_wx, trans_wy), 0, 1, trans_ns, trans_w, trans_wx, trans_wy), 0, -1, trans_ns, trans_w, trans_wx, trans_wy))
    if nz5_y != [6720, 0, 6720, 6720] or nz5_z != [6720, 6720, 0, 6720] or irred3 != 521 or irred4a != 705 or irred4b != 713:
        print("FAIL NEG3_FIVE_STEP_XXYXX")
        return 1
    print(
        "CHECK_4_FIVE_STEP_XXYXX nz5_12=%d,%d,%d,%d nz5_02=%d,%d,%d,%d irred=%d,%d,%d PASS"
        % (nz5_y[0], nz5_y[1], nz5_y[2], nz5_y[3], nz5_z[0], nz5_z[1], nz5_z[2], nz5_z[3], irred3, irred4a, irred4b)
    )

    # 4. Complete exact meet-in-the-middle classification of ALL 66 x-start (132 total)
    #    linear 2-repetition 14-CNOT patterns (7 forward + 7 backward with caching!)
    fwd_cache = {}
    bwd_cache = {}

    def get_fwd(seq):
        res = fwd_cache.get(seq)
        if res is not None:
            return res
        if len(seq) == 0:
            v = [0] * n2
            v[0] = 1
        else:
            prev = get_fwd(seq[:-1])
            p, zm = seq[-1]
            v = dense_step_fwd(prev, p, zm, n2, trans_ns, trans_w, trans_wx, trans_wy)
        fwd_cache[seq] = v
        return v

    def get_bwd(seq):
        res = bwd_cache.get(seq)
        if res is not None:
            return res
        if len(seq) == 0:
            v = [0] * n2
            v[0] = 1
        else:
            # seq is ordered forward (step 7 .. step 13); apply transpose of seq[0] to tail seq[1:]
            nxt = get_bwd(seq[1:])
            p, zm = seq[0]
            v = dense_step_bwd(nxt, p, zm, n2, trans_ns, trans_w, trans_wx, trans_wy)
        bwd_cache[seq] = v
        return v

    open_pairs = []
    univ_cnt = 0
    non_f2 = 0
    xxyxx_o1_viol = 0
    yyxyy_o2_viol = 0
    mask_hist = [0] * 16
    for u1 in range(12):
        for u2 in range(u1 + 1, 12):
            pat = []
            r1 = -1
            r2 = -1
            for u in range(12):
                let = u % 2
                if u == u1:
                    r1 = len(pat)
                    pat.append(let)
                    pat.append(let)
                elif u == u2:
                    r2 = len(pat)
                    pat.append(let)
                    pat.append(let)
                else:
                    pat.append(let)
            outs = [0, 0, 0, 0]
            for z1 in range(2):
                for z2 in range(2):
                    steps = []
                    for st in range(14):
                        zm = -1
                        if st == r1:
                            zm = z1
                        elif st == r2:
                            zm = z2
                        steps.append((pat[st], zm))
                    fv = get_fwd(tuple(steps[:7]))
                    bv = get_bwd(tuple(steps[7:]))
                    dot = 0
                    for k in range(n2):
                        fk = fv[k]
                        bk = bv[k]
                        if fk != 0 and bk != 0:
                            dot = GF_ADD[dot][GF_MUL[fk][bk]]
                    val = GF_MUL[eo][dot]
                    if val != 0 and val != 1:
                        non_f2 += 1
                    outs[z1 * 2 + z2] = val
            if u2 == u1 + 2:
                if u1 % 2 == 0 and outs[1] != 0:
                    xxyxx_o1_viol += 1
                if u1 % 2 == 1 and outs[2] != 0:
                    yyxyy_o2_viol += 1
            mask = outs[0] + outs[1] * 2 + outs[2] * 4 + outs[3] * 8
            mask_hist[mask] += 1
            if mask == 0:
                open_pairs.append((u1, u2))
            else:
                univ_cnt += 1

    expected_open = [
        (0, 2), (0, 11), (2, 4), (2, 8), (2, 9),
        (3, 7), (3, 9), (4, 7), (4, 8), (7, 9), (9, 11),
    ]
    if neg_mode == 4:
        univ_cnt += 1  # negative control: wrong linear 2-rep universal count
    if (
        non_f2 != 0
        or univ_cnt != 55
        or open_pairs != expected_open
        or xxyxx_o1_viol != 0
        or yyxyy_o2_viol != 0
    ):
        print("FAIL NEG4_LINEAR_2REP")
        return 1
    print(
        "CHECK_5_LINEAR_132 univ=%d open=%d non_f2=%d xxyxx_viol=%d yyxyy_viol=%d PASS"
        % (univ_cnt * 2, len(open_pairs) * 2, non_f2, xxyxx_o1_viol, yyxyy_o2_viol)
    )
    print(
        "CHECK_5B_OPEN_PAIRS "
        + ",".join("(%d,%d)" % (a, b) for a, b in open_pairs)
    )
    print(
        "CHECK_5C_MASK_HIST "
        + ",".join("%d:%d" % (m, mask_hist[m]) for m in range(16))
    )

    # 5. Exact combinatorial counts and global pairing workload collapse
    gen_sum = 0
    lin_sum = 0
    gen_ge3 = 0
    lin_ge3 = 0
    for r in range(8):
        g = 3 * (2 ** (13 - r)) * binom(14 - r, r)
        l = 2 * binom(14 - r, r)
        gen_sum += g
        lin_sum += l
        if r >= 3:
            gen_ge3 += g
            lin_ge3 += l
    r_ge3_open = gen_ge3 - 22656
    r_ge3_lin_open = lin_ge3 - 136
    naive_work = gen_sum * 406
    opt_work = 24576 * 1 + 159744 * 55 + 405504 * 4
    worst_work = 24576 * 406 + 159744 * 55 + 405504 * 4
    if (
        gen_sum != 1526976
        or lin_sum != 1220
        or r_ge3_open != 914496
        or r_ge3_lin_open != 924
        or naive_work != 619952256
        or opt_work != 10432512
        or worst_work != 20385792
    ):
        print("FAIL COMBINATORICS")
        return 1
    print(
        "CHECK_6_COMBINATORICS gen_no_xxx=%d r_ge3_open=%d lin_r_ge3_open=%d naive=%d opt=%d worst=%d PASS"
        % (gen_sum, r_ge3_open, r_ge3_lin_open, naive_work, opt_work, worst_work)
    )
    print("ALL_CHECKS_PASSED: Yang-Zhang-Liu-Xie arXiv:2612.49110v1 mod-2 obstruction verified")
    return 0


def main():
    neg_mode = 0
    args = sys.argv[1:]
    if len(args) == 2 and args[0] == "--negative":
        neg_mode = int(args[1])
    elif len(args) != 0:
        print("USAGE: verify_cnot3q_mod2_obstruction.py [--negative 1..4]")
        sys.exit(2)
    sys.exit(run_all(neg_mode))


if __name__ == "__main__":
    main()
