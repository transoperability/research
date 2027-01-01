#!/usr/bin/env python3
"""Independent verifier for comparison selection (`INFORMATICA-v8-16-selection`, arXiv:2610.18740v1).
Verifies:
1. Cremer Sec. 5 empty-order calibration: (E_16, 8) Phi*=4,473,040 (ceil_log2=23),
   (E_16, 7) Phi*=4,752,176 (ceil_log2=23), (E_n, 1) = 2^{n-1}.
2. Exact k-ply horizon potential Phi*_k and budget-guarded Upsilon_k strictly surpassing
   Proposition 8 on E(5,3), E(6,3), and certifying Upsilon_4(E_7, 4; 9) = INFEASIBLE (V_4(7) >= 10).
3. Exact R_{16} (781 down-sets) accounting for i=7 (Figure 1(c) branches) and i=8
   free root reduction (w_A, d_D dropped -> (14, 7) with 63/73 down-sets & isolated b_A),
   plus exact k=1,2 Upsilon bounds.
"""

import itertools
import json
import math
import pathlib
import sys


def close(adj):
    s = list(adj)
    for k in range(len(s)):
        for u in range(len(s)):
            if (s[u] >> k) & 1:
                s[u] |= s[k]
    return s


def gen_downsets(n, succ):
    pred = [0] * n
    for u in range(n):
        m = succ[u]
        while m:
            v = (m & -m).bit_length() - 1
            pred[v] |= 1 << u
            m &= m - 1
    seen = {0}
    queue = [0]
    for mask in queue:
        for v in range(n):
            if not ((mask >> v) & 1) and ((pred[v] & mask) == pred[v]):
                nm = mask | (1 << v)
                if nm not in seen:
                    seen.add(nm)
                    queue.append(nm)
    by_sz = {sz: [] for sz in range(n + 1)}
    for m in seen:
        by_sz[m.bit_count()].append(m)
    return by_sz


def reduce_poset(n, succ, i, ds_m1, ds_i):
    pred = [0] * n
    for u in range(n):
        m = succ[u]
        while m:
            v = (m & -m).bit_length() - 1
            pred[v] |= 1 << u
            m &= m - 1
    keep = []
    drop_below = 0
    for u in range(n):
        if succ[u].bit_count() >= n - i + 1:
            drop_below += 1
        elif pred[u].bit_count() >= i:
            pass
        else:
            keep.append(u)
    if len(keep) == n:
        return n, succ, i, ds_m1, ds_i
    idx = {u: j for j, u in enumerate(keep)}
    nn = len(keep)
    ni = i - drop_below
    nsucc = [0] * nn
    for u in keep:
        nu = idx[u]
        m = succ[u]
        while m:
            v = (m & -m).bit_length() - 1
            if v in idx:
                nsucc[nu] |= 1 << idx[v]
            m &= m - 1

    def remap_ds(ds_list, target_sz):
        seen = set()
        out = []
        for m in ds_list:
            nm = 0
            for j, u in enumerate(keep):
                if (m >> u) & 1:
                    nm |= 1 << j
            if nm.bit_count() == target_sz and nm not in seen:
                seen.add(nm)
                out.append(nm)
        return out

    return reduce_poset(nn, nsucc, ni, remap_ds(ds_m1, ni - 1), remap_ds(ds_i, ni))


def poset_stats(n, succ, i, ds_m1, ds_i):
    pred = [0] * n
    for u in range(n):
        m = succ[u]
        while m:
            v = (m & -m).bit_length() - 1
            pred[v] |= 1 << u
            m &= m - 1
    fg = 0
    c_cnt = 0
    b_map = {}
    full = (1 << n) - 1
    for L in ds_m1:
        M = full ^ L
        min_cnt = 0
        mm = M
        mins = 0
        while mm:
            v = (mm & -mm).bit_length() - 1
            if (pred[v] & M) == 0:
                min_cnt += 1
                mins |= 1 << v
            mm &= mm - 1
        b = min_cnt - 1
        b_map[L] = (b, mins)
        fg += 1 << b
        c_cnt += min_cnt
    fgd = 0
    a_map = {}
    for A in ds_i:
        max_cnt = 0
        aa = A
        while aa:
            u = (aa & -aa).bit_length() - 1
            if (succ[u] & A) == 0:
                max_cnt += 1
            aa &= aa - 1
        a = max_cnt - 1
        a_map[A] = a
        fgd += 1 << a
    key_val = 0
    for L, (b, mins) in b_map.items():
        mm = mins
        while mm:
            e = (mm & -mm).bit_length() - 1
            val = b + a_map[L | (1 << e)]
            if val > key_val:
                key_val = val
            mm &= mm - 1
    phi = fg + fgd - c_cnt
    lb_phi = (phi - 1).bit_length() if phi > 1 else 0
    return phi, lb_phi, key_val, max(lb_phi, key_val), c_cnt


INF = 10 ** 18


def check_upsilon(n, succ, i, ds_m1, ds_i, b, k, memo):
    key = (n, i, tuple(succ), b, k)
    if key in memo:
        return memo[key]
    phi, _, _, lb, c_cnt = poset_stats(n, succ, i, ds_m1, ds_i)
    if lb > b:
        memo[key] = INF
        return INF
    if c_cnt == 1:
        res = 1 << k
        memo[key] = res
        return res
    if k == 0 or b == 0:
        memo[key] = phi
        return phi
    pred = [0] * n
    for u in range(n):
        m = succ[u]
        while m:
            v = (m & -m).bit_length() - 1
            pred[v] |= 1 << u
            m &= m - 1
    isos = [u for u in range(n) if succ[u] == 0 and pred[u] == 0]
    first_iso = isos[0] if isos else -1
    second_iso = isos[1] if len(isos) > 1 else -1
    cands = []
    for x in range(n):
        if x in isos and x != first_iso and x != second_iso:
            continue
        for y in range(x + 1, n):
            if y in isos and y != first_iso and y != second_iso:
                continue
            if ((succ[x] >> y) & 1) or ((succ[y] >> x) & 1):
                continue
            s1 = list(succ)
            s1[x] |= 1 << y
            s1 = close(s1)
            s2 = list(succ)
            s2[y] |= 1 << x
            s2 = close(s2)
            m1_m1 = [m for m in ds_m1 if not (((m >> y) & 1) and not ((m >> x) & 1))]
            m1_i = [m for m in ds_i if not (((m >> y) & 1) and not ((m >> x) & 1))]
            m2_m1 = [m for m in ds_m1 if not (((m >> x) & 1) and not ((m >> y) & 1))]
            m2_i = [m for m in ds_i if not (((m >> x) & 1) and not ((m >> y) & 1))]
            nn1, ns1, ni1, nm1_m1, nm1_i = reduce_poset(n, s1, i, m1_m1, m1_i)
            nn2, ns2, ni2, nm2_m1, nm2_i = reduce_poset(n, s2, i, m2_m1, m2_i)
            r1 = poset_stats(nn1, ns1, ni1, nm1_m1, nm1_i)
            r2 = poset_stats(nn2, ns2, ni2, nm2_m1, nm2_i)
            if r1[3] <= b - 1 and r2[3] <= b - 1:
                cands.append((max(r1[0], r2[0]), r1[0] + r2[0], nn1, ns1, ni1, nm1_m1, nm1_i, nn2, ns2, ni2, nm2_m1, nm2_i))
    cands.sort(key=lambda t: (t[0], t[1]))
    best = INF
    max_allowed = 1 << b
    for _, _, nn1, ns1, ni1, nm1_m1, nm1_i, nn2, ns2, ni2, nm2_m1, nm2_i in cands:
        v1 = check_upsilon(nn1, ns1, ni1, nm1_m1, nm1_i, b - 1, k - 1, memo)
        if v1 >= best or v1 > max_allowed:
            continue
        v2 = check_upsilon(nn2, ns2, ni2, nm2_m1, nm2_i, b - 1, k - 1, memo)
        if v1 + v2 < best and v1 + v2 <= max_allowed:
            best = v1 + v2
    memo[key] = best
    return best


def verify_calibration() -> dict:
    def phi_empty(n, i):
        c = math.comb(n, i - 1) * (n - i + 1)
        fg = math.comb(n, i - 1) * (2 ** (n - i))
        fgd = math.comb(n, i) * (2 ** (i - 1))
        return fg + fgd - c, c

    p16_8, c16_8 = phi_empty(16, 8)
    p16_7, c16_7 = phi_empty(16, 7)
    p4_1, _ = phi_empty(4, 1)
    if not (p16_8 == 4473040 and (p16_8 - 1).bit_length() == 23): raise AssertionError('check at line 231')
    if not (p16_7 == 4752176 and (p16_7 - 1).bit_length() == 23): raise AssertionError('check at line 232')
    if not (p4_1 == 8): raise AssertionError('check at line 233')
    return {
        "E_16_8": {"C": c16_8, "Phi_star": p16_8, "ceil_log2": 23},
        "E_16_7": {"C": c16_7, "Phi_star": p16_7, "ceil_log2": 23},
        "E_4_1": {"Phi_star": p4_1},
    }


def verify_small_escape() -> dict:
    # E(5,3) (V=6), E(6,3) (V=8), E(7,4) (V=10)
    out = {}
    for n, i, b, vals_exp in [
        (5, 3, 6, [50, 52]),
        (6, 3, 8, [140, 148, 152]),
        (7, 4, 9, [420, 460, 488, 504, INF]),
    ]:
        succ = [0] * n
        ds = gen_downsets(n, succ)
        ph0, _, kv0, _, _ = poset_stats(n, succ, i, ds[i - 1], ds[i])
        seq = [ph0]
        memo = {}
        for k in range(1, len(vals_exp)):
            seq.append(check_upsilon(n, succ, i, ds[i - 1], ds[i], b, k, memo))
        if not (seq == vals_exp): raise AssertionError(f'Mismatch for E({n},{i}): {seq} vs {vals_exp}')
        out[f"E_{n}_{i}"] = {"KEY": kv0, "upsilon_seq": ["INF" if v == INF else v for v in seq]}
    return out


def verify_r16_pilot() -> dict:
    n = 16
    adj = [0] * n
    for g in range(4):
        w, b0, r, d = 4 * g, 4 * g + 1, 4 * g + 2, 4 * g + 3
        adj[w] |= (1 << b0) | (1 << r) | (1 << d)
        adj[r] |= 1 << d
    for g in range(3):
        adj[4 * g + 2] |= 1 << (4 * (g + 1) + 2)
    succ_r16 = close(adj)
    r16_ds = []
    for k in range(5):
        opts = []
        for g in range(4):
            w, b0, r, d = 4 * g, 4 * g + 1, 4 * g + 2, 4 * g + 3
            if g < k:
                opts.append([(1 << w) | (1 << r), (1 << w) | (1 << r) | (1 << b0), (1 << w) | (1 << r) | (1 << d), (1 << w) | (1 << r) | (1 << b0) | (1 << d)])
            else:
                opts.append([0, (1 << w), (1 << w) | (1 << b0)])
        for comb in itertools.product(*opts):
            r16_ds.append(comb[0] | comb[1] | comb[2] | comb[3])
    if not (len(r16_ds) == 781): raise AssertionError('check at line 282')
    by_sz = {sz: [] for sz in range(17)}
    for m in r16_ds:
        by_sz[m.bit_count()].append(m)

    # Check Fig. 1(c) r_B vs b_C split on i=7: r_B = 6, b_C = 9
    # w_A and {r_D, d_D} all drop immediately leaving (13, 6) with identical Phi* = 652!
    s_rb_lt_bc = list(succ_r16); s_rb_lt_bc[6] |= 1 << 9; s_rb_lt_bc = close(s_rb_lt_bc)
    dm1_l = [m for m in by_sz[6] if not (((m >> 9) & 1) and not ((m >> 6) & 1))]
    di_l = [m for m in by_sz[7] if not (((m >> 9) & 1) and not ((m >> 6) & 1))]
    nnL, nsL, niL, dm1L, diL = reduce_poset(16, s_rb_lt_bc, 7, dm1_l, di_l)
    if not ((nnL, niL) == (13, 6)): raise AssertionError('check at line 293')
    fig1c_left = poset_stats(nnL, nsL, niL, dm1L, diL)
    if not (fig1c_left == poset_stats(16, s_rb_lt_bc, 7, dm1_l, di_l)): raise AssertionError('check at line 295')

    # Check R_16 root reduction on i=8 -> (14, 7) with 63/73 downsets
    nn8, ns8, ni8, dm1_8, di_8 = reduce_poset(16, succ_r16, 8, by_sz[7], by_sz[8])
    if not ((nn8, ni8) == (14, 7) and len(dm1_8) == 63 and (len(di_8) == 73)): raise AssertionError('check at line 299')

    st7 = poset_stats(16, succ_r16, 7, by_sz[6], by_sz[7])
    st8 = poset_stats(nn8, ns8, ni8, dm1_8, di_8)
    if not (st7 == (836, 10, 9, 10, 216)): raise AssertionError('check at line 303')
    if not (st8 == (1161, 11, 9, 11, 262)): raise AssertionError('check at line 304')

    memo7 = {}
    u7_1 = check_upsilon(16, succ_r16, 7, by_sz[6], by_sz[7], 13, 1, memo7)
    u7_2 = check_upsilon(16, succ_r16, 7, by_sz[6], by_sz[7], 13, 2, memo7)
    memo8 = {}
    u8_1 = check_upsilon(nn8, ns8, ni8, dm1_8, di_8, 13, 1, memo8)
    u8_2 = check_upsilon(nn8, ns8, ni8, dm1_8, di_8, 13, 2, memo8)
    if not ((u7_1, u7_2) == (880, 936)): raise AssertionError('check at line 312')
    if not ((u8_1, u8_2) == (1214, 1298)): raise AssertionError('check at line 313')
    return {
        "total_downsets": 781,
        "R16_i7": {"Phi0": 836, "KEY": 9, "C": 216, "Upsilon_1": u7_1, "Upsilon_2": u7_2, "fig1c_left_15_6_Phi": fig1c_left[0]},
        "R16_i8_reduced_14_7": {"downsets_6_7": [63, 73], "Phi0": 1161, "KEY": 9, "C": 262, "Upsilon_1": u8_1, "Upsilon_2": u8_2},
    }


def main() -> int:
    cal = verify_calibration()
    esc = verify_small_escape()
    r16 = verify_r16_pilot()
    report = {
        "round": 28,
        "card": "INFORMATICA-v8-16-selection",
        "arxiv": "2610.18740v1",
        "calibration": cal,
        "small_escape": esc,
        "R16_pilot": r16,
        "status": "ALL_CHECKS_PASSED",
    }
    script_dir = pathlib.Path(__file__).resolve().parent
    base_dir = script_dir.parent
    wpath = base_dir / "witnesses/v8_selection_depth_witnesses.json"
    if wpath.exists():
        if not (json.loads(wpath.read_text(encoding='utf-8')) == report): raise AssertionError('check at line 338')
    else:
        raise FileNotFoundError(wpath)
    print(f"VERIFIED_OK E16_8={cal['E_16_8']['Phi_star']} E7_4_k4=INF R16_8_red=({r16['R16_i8_reduced_14_7']['Phi0']},{r16['R16_i8_reduced_14_7']['Upsilon_1']},{r16['R16_i8_reduced_14_7']['Upsilon_2']})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
