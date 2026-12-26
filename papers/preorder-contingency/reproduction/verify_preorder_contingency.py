#!/usr/bin/env python3
"""Exact integer verifier for reflexive-transitive (preorder) non-contingency on finite Kripke frames.

Exhaustively verifies all theorems on all labeled Kripke frames of cardinality
n in {1, 2, 3, 4} (66,066 frames total), plus three negative controls.
"""

import sys


def popcount(mask):
    cnt = 0
    x = mask
    while x:
        x = x & (x - 1)
        cnt = cnt + 1
    return cnt


def transitive_closure(adj, n):
    tc = list(adj)
    for k in range(n):
        bit_k = 1 << k
        for i in range(n):
            if tc[i] & bit_k:
                tc[i] = tc[i] | tc[k]
    return tuple(tc)


def reflexive_transitive_closure(adj, n):
    rt = [adj[i] | (1 << i) for i in range(n)]
    for k in range(n):
        bit_k = 1 << k
        for i in range(n):
            if rt[i] & bit_k:
                rt[i] = rt[i] | rt[k]
    return tuple(rt)


def eval_delta(nbr, val_mask, n):
    res = 0
    for w in range(n):
        nw = nbr[w]
        inter = nw & val_mask
        if inter == 0 or inter == nw:
            res = res | (1 << w)
    return res


def eval_box(nbr, val_mask, n):
    res = 0
    for w in range(n):
        nw = nbr[w]
        if (nw & val_mask) == nw:
            res = res | (1 << w)
    return res


def is_symmetric_preorder(rt, n):
    for w in range(n):
        nw = rt[w]
        for v in range(n):
            if (nw >> v) & 1:
                if rt[v] != nw:
                    return False
    return True


def fo_depth1_collapse(rt, n):
    """Exact FO criterion for F |= Delta*^2 p <-> Delta* p on finite frames:
    every world w with |R*(w)| >= 2 can reach a singleton sink u (|R*(u)| == 1).
    """
    for w in range(n):
        nw = rt[w]
        if popcount(nw) >= 2:
            found_sink = False
            for u in range(n):
                if ((nw >> u) & 1) and popcount(rt[u]) == 1:
                    found_sink = True
                    break
            if not found_sink:
                return False
    return True


def verify_size(n):
    all_w = (1 << n) - 1
    total = 1 << (n * n)

    cnt_preorder = 0
    cnt_coin_cl = 0
    cnt_coin_tr = 0
    cnt_box_def = 0
    cnt_pos_intro = 0
    cnt_c2 = 0
    cnt_c1 = 0
    cnt_c1_fo = 0
    cnt_c1_mismatch = 0
    cnt_s5 = 0
    cnt_s5_fo = 0
    cnt_s5_mismatch = 0
    cnt_deg1 = 0
    cnt_both_s5_c1 = 0

    distinct_rt = set()
    distinct_ops = set()
    rt_cache = {}

    for code in range(total):
        adj = tuple((code >> (i * n)) & all_w for i in range(n))
        tc = transitive_closure(adj, n)
        rt = reflexive_transitive_closure(adj, n)
        distinct_rt.add(rt)

        op_sig = tuple(rt[w] if popcount(rt[w]) >= 2 else 0 for w in range(n))
        distinct_ops.add(op_sig)

        if adj == rt:
            cnt_preorder = cnt_preorder + 1

        # Exact pointwise coincidence with classical Delta
        coin_cl = True
        for w in range(n):
            if popcount(rt[w]) >= 2 and adj[w] != rt[w]:
                coin_cl = False
                break
        if coin_cl:
            cnt_coin_cl = cnt_coin_cl + 1

        # Exact pointwise coincidence with transitive-closure Delta^tr
        coin_tr = True
        for w in range(n):
            if popcount(rt[w]) >= 2 and tc[w] != rt[w]:
                coin_tr = False
                break
        if coin_tr:
            cnt_coin_tr = cnt_coin_tr + 1

        # Direct semantic check of coincidences on n <= 3
        if n <= 3:
            sem_cl = True
            sem_tr = True
            for p in range(1 << n):
                drt = eval_delta(rt, p, n)
                if eval_delta(adj, p, n) != drt:
                    sem_cl = False
                if eval_delta(tc, p, n) != drt:
                    sem_tr = False
            if sem_cl != coin_cl or sem_tr != coin_tr:
                return {"error": "coincidence semantic mismatch"}

        if rt not in rt_cache:
            ok_box = True
            ok_pos = True
            ok_c2 = True
            ok_c1 = True
            ok_s5 = True
            ok_deg1 = True
            for w in range(n):
                if popcount(rt[w]) > 1:
                    ok_deg1 = False
                    break

            for p in range(1 << n):
                d1 = eval_delta(rt, p, n)
                d2 = eval_delta(rt, d1, n)
                d3 = eval_delta(rt, d2, n)
                bx = eval_box(rt, p, n)
                if bx != (p & d1):
                    ok_box = False
                if (d1 & (~d2)) & all_w:
                    ok_pos = False
                if d3 != d2:
                    ok_c2 = False
                if d2 != d1:
                    ok_c1 = False
                if d2 != all_w:
                    ok_s5 = False

            fo_c1 = fo_depth1_collapse(rt, n)
            fo_s5 = is_symmetric_preorder(rt, n)
            rt_cache[rt] = (ok_box, ok_pos, ok_c2, ok_c1, fo_c1, ok_s5, fo_s5, ok_deg1)

        ok_box, ok_pos, ok_c2, ok_c1, fo_c1, ok_s5, fo_s5, ok_deg1 = rt_cache[rt]
        if ok_box:
            cnt_box_def = cnt_box_def + 1
        if ok_pos:
            cnt_pos_intro = cnt_pos_intro + 1
        if ok_c2:
            cnt_c2 = cnt_c2 + 1
        if ok_c1:
            cnt_c1 = cnt_c1 + 1
        if fo_c1:
            cnt_c1_fo = cnt_c1_fo + 1
        if ok_c1 != fo_c1:
            cnt_c1_mismatch = cnt_c1_mismatch + 1
        if ok_s5:
            cnt_s5 = cnt_s5 + 1
        if fo_s5:
            cnt_s5_fo = cnt_s5_fo + 1
        if ok_s5 != fo_s5:
            cnt_s5_mismatch = cnt_s5_mismatch + 1
        if ok_deg1:
            cnt_deg1 = cnt_deg1 + 1
        if ok_s5 and ok_c1:
            cnt_both_s5_c1 = cnt_both_s5_c1 + 1

    rt_s5_cnt = 0
    rt_c1_cnt = 0
    for rt_key, vals in rt_cache.items():
        if vals[5]:
            rt_s5_cnt = rt_s5_cnt + 1
        if vals[3]:
            rt_c1_cnt = rt_c1_cnt + 1

    return {
        "n": n,
        "total": total,
        "preorders": len(distinct_rt),
        "ops": len(distinct_ops),
        "is_preorder": cnt_preorder,
        "coin_cl": cnt_coin_cl,
        "coin_tr": cnt_coin_tr,
        "box_def": cnt_box_def,
        "pos_intro": cnt_pos_intro,
        "c2": cnt_c2,
        "c1": cnt_c1,
        "c1_fo": cnt_c1_fo,
        "c1_mismatch": cnt_c1_mismatch,
        "c1_preorders": rt_c1_cnt,
        "s5": cnt_s5,
        "s5_fo": cnt_s5_fo,
        "s5_mismatch": cnt_s5_mismatch,
        "s5_preorders": rt_s5_cnt,
        "deg1": cnt_deg1,
        "both_s5_c1": cnt_both_s5_c1,
    }


def verify_negative_controls():
    # NC1: Dropping reflexivity breaks universal depth-2 collapse (4-world broom B_2 under Delta^tr)
    adj_nc1 = (1 << 1, (1 << 2) | (1 << 3), 0, 0)
    tc_nc1 = transitive_closure(adj_nc1, 4)
    p_nc1 = 1 << 2
    d1_nc1 = eval_delta(tc_nc1, p_nc1, 4)
    d2_nc1 = eval_delta(tc_nc1, d1_nc1, 4)
    d3_nc1 = eval_delta(tc_nc1, d2_nc1, 4)
    nc1_pass = (((d3_nc1 >> 0) & 1) == 1) and (((d2_nc1 >> 0) & 1) == 0)

    # NC2: Non-symmetric preorder (2-world chain 0 -> 1) breaks Delta*^2 p
    adj_nc2 = (1 << 1, 0)
    rt_nc2 = reflexive_transitive_closure(adj_nc2, 2)
    p_nc2 = 1 << 0
    d1_nc2 = eval_delta(rt_nc2, p_nc2, 2)
    d2_nc2 = eval_delta(rt_nc2, d1_nc2, 2)
    nc2_pass = ((d2_nc2 >> 0) & 1) == 0

    # NC3: Non-singleton sink (2-cycle 0 <-> 1) breaks depth-1 collapse Delta*^2 p -> Delta* p
    adj_nc3 = (1 << 1, 1 << 0)
    rt_nc3 = reflexive_transitive_closure(adj_nc3, 2)
    p_nc3 = 1 << 0
    d1_nc3 = eval_delta(rt_nc3, p_nc3, 2)
    d2_nc3 = eval_delta(rt_nc3, d1_nc3, 2)
    nc3_pass = (((d2_nc3 >> 0) & 1) == 1) and (((d1_nc3 >> 0) & 1) == 0)

    return {
        "nc1_drop_reflexivity_breaks_c2": nc1_pass,
        "nc2_nonsymmetric_breaks_dd": nc2_pass,
        "nc3_nonsingleton_sink_breaks_c1": nc3_pass,
    }


def main():
    total_frames = 0
    all_ok = True
    expected_bell = {1: 1, 2: 2, 3: 5, 4: 15}
    for n in (1, 2, 3, 4):
        r = verify_size(n)
        if "error" in r:
            print("ERROR:", r["error"])
            sys.exit(1)
        total_frames = total_frames + r["total"]
        print(
            "n={n} total={total} pre={preorders} ops={ops} is_pre={is_preorder} "
            "coin_cl={coin_cl} coin_tr={coin_tr} box={box_def} pos={pos_intro} "
            "c2={c2} c1={c1} c1_pre={c1_preorders} s5={s5} s5_pre={s5_preorders} "
            "deg1={deg1} both={both_s5_c1}".format(**r)
        )
        if r["preorders"] != r["ops"]:
            all_ok = False
        if r["box_def"] != r["total"] or r["pos_intro"] != r["total"] or r["c2"] != r["total"]:
            all_ok = False
        if r["c1_mismatch"] != 0 or r["s5_mismatch"] != 0:
            all_ok = False
        if r["s5_preorders"] != expected_bell[n]:
            all_ok = False
        if r["both_s5_c1"] != r["deg1"] or r["deg1"] != (1 << n):
            all_ok = False

    nc = verify_negative_controls()
    print(
        "negative_controls nc1={nc1_drop_reflexivity_breaks_c2} "
        "nc2={nc2_nonsymmetric_breaks_dd} "
        "nc3={nc3_nonsingleton_sink_breaks_c1}".format(**nc)
    )
    if not (
        nc["nc1_drop_reflexivity_breaks_c2"]
        and nc["nc2_nonsymmetric_breaks_dd"]
        and nc["nc3_nonsingleton_sink_breaks_c1"]
    ):
        all_ok = False

    print("TOTAL_FRAMES_VERIFIED={0} ALL_CHECKS_PASS={1}".format(total_frames, all_ok))
    if not all_ok:
        sys.exit(1)


if __name__ == "__main__":
    main()
