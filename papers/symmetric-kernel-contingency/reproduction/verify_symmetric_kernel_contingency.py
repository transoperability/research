#!/usr/bin/env python3
"""
Exact pure-integer verifier for SELF-25065147-H8 (1.0.0-rc1):
Symmetric-Kernel (Mutual-Accessibility) Non-Contingency Logic
over R^{cap} = R cap R^{-1} (dual interior operator to H5's R^{leftrightarrow}).

Zero external dependencies; pure integer arithmetic only (no float/random).
Deterministic across python3 -I -B and python3 -I -B -O.
"""

import sys

EXPECTED = {
    1: {
        "frames": 2,
        "distinct_kernels": 2,
        "distinct_ops": 1,
        "d1_triv": 2,
        "d1_coll": 2,
        "d2_triv": 2,
        "pos_intro": 2,
        "b_interdef": 1,
        "bmp": 2,
        "coinc_delta": 2,
        "coinc_sym": 2,
    },
    2: {
        "frames": 16,
        "distinct_kernels": 8,
        "distinct_ops": 4,
        "d1_triv": 13,
        "d1_coll": 15,
        "d2_triv": 14,
        "pos_intro": 16,
        "b_interdef": 4,
        "bmp": 16,
        "coinc_delta": 12,
        "coinc_sym": 10,
    },
    3: {
        "frames": 512,
        "distinct_kernels": 64,
        "distinct_ops": 42,
        "d1_triv": 270,
        "d1_coll": 388,
        "d2_triv": 334,
        "pos_intro": 458,
        "b_interdef": 64,
        "bmp": 512,
        "coinc_delta": 132,
        "coinc_sym": 76,
    },
    4: {
        "frames": 65536,
        "distinct_kernels": 1024,
        "distinct_ops": 782,
        "d1_triv": 17739,
        "d1_coll": 33939,
        "d2_triv": 26596,
        "pos_intro": 44827,
        "b_interdef": 4096,
        "bmp": 65536,
        "coinc_delta": 2350,
        "coinc_sym": 1132,
    },
}


def fail(msg):
    sys.stderr.write("VERIFICATION FAILURE: " + msg + "\n")
    sys.exit(1)


def popcount(x):
    c = 0
    while x:
        c += x & 1
        x >>= 1
    return c


def frame_adj_from_int(fid, n):
    mask_n = (1 << n) - 1
    return tuple((fid >> (w * n)) & mask_n for w in range(n))


def sym_kernel(r_adj, n):
    res = [0] * n
    for u in range(n):
        ru = r_adj[u]
        for v in range(n):
            if ((ru >> v) & 1) and ((r_adj[v] >> u) & 1):
                res[u] |= (1 << v)
    return tuple(res)


def sym_closure(r_adj, n):
    res = list(r_adj)
    for u in range(n):
        ru = r_adj[u]
        for v in range(n):
            if (ru >> v) & 1:
                res[v] |= (1 << u)
    return tuple(res)


def count_offdiag_edges(sym_adj, n):
    e = 0
    for u in range(n):
        for v in range(u + 1, n):
            if (sym_adj[u] >> v) & 1:
                e += 1
    return e


def eval_delta(adj, n, s_mask):
    res = 0
    for w in range(n):
        nb = adj[w]
        inter = nb & s_mask
        if inter == nb or inter == 0:
            res |= (1 << w)
    return res


def eval_box(adj, n, s_mask):
    res = 0
    for w in range(n):
        nb = adj[w]
        if (nb & s_mask) == nb:
            res |= (1 << w)
    return res


def analyze_sym_relation(ker, n):
    full = (1 << n) - 1
    num_s = 1 << n
    d1_tab = [eval_delta(ker, n, s) for s in range(num_s)]

    d1_triv = True
    d1_coll = True
    d2_triv = True
    pos_intro = True
    b_interdef = True

    for s in range(num_s):
        d1 = d1_tab[s]
        bx = eval_box(ker, n, s)
        if bx != (s & d1):
            b_interdef = False
        if d1 != full:
            d1_triv = False
        d2 = d1_tab[d1]
        if d2 != full:
            d2_triv = False
        if d1 & (~d2) & full:
            pos_intro = False
        if d2 & (~d1) & full:
            d1_coll = False

    # Full 2-variable Brouwer-MP check
    bmp_ok = True
    for p in range(num_s):
        dp = d1_tab[p]
        for q in range(num_s):
            imp_pq = ((~p) | q) & full
            d_imp = d1_tab[imp_pq]
            dq = d1_tab[q]
            ant = dp & d_imp
            inner = ((~ant) | dq) & full
            d_inner = d1_tab[inner]
            if p & (~d_inner) & full:
                bmp_ok = False
                break
        if not bmp_ok:
            break

    is_refl = all(((ker[w] >> w) & 1) == 1 for w in range(n))
    if b_interdef != is_refl:
        fail(f"Interdefinability vs reflexivity mismatch at n={n}: ker={ker}")

    return {
        "op_sig": tuple(d1_tab),
        "d1_triv": d1_triv,
        "d1_coll": d1_coll,
        "d2_triv": d2_triv,
        "pos_intro": pos_intro,
        "b_interdef": b_interdef,
        "bmp": bmp_ok,
    }


def verify_all_frames():
    total_frames = 0
    for n in (1, 2, 3, 4):
        num_frames = 1 << (n * n)
        total_frames += num_frames
        num_s = 1 << n
        max_edges = n * (n - 1) // 2

        ker_cache = {}
        ker_fibers = {}
        sc_fibers = {}
        op_sigs = set()

        d1_triv = 0
        d1_coll = 0
        d2_triv = 0
        pos_intro = 0
        b_interdef = 0
        bmp = 0
        coinc_delta = 0
        coinc_sym = 0

        for fid in range(num_frames):
            r = frame_adj_from_int(fid, n)
            ker = sym_kernel(r, n)
            sc = sym_closure(r, n)

            info = ker_cache.get(ker)
            if info is None:
                info = analyze_sym_relation(ker, n)
                ker_cache[ker] = info
                op_sigs.add(info["op_sig"])

            ker_fibers[ker] = ker_fibers.get(ker, 0) + 1
            sc_fibers[sc] = sc_fibers.get(sc, 0) + 1

            if info["d1_triv"]:
                d1_triv += 1
            if info["d1_coll"]:
                d1_coll += 1
            if info["d2_triv"]:
                d2_triv += 1
            if info["pos_intro"]:
                pos_intro += 1
            if info["b_interdef"]:
                b_interdef += 1
            if info["bmp"]:
                bmp += 1

            # Classical coincidence check
            op_r = tuple(eval_delta(r, n, s) for s in range(num_s))
            c_delta = (op_r == info["op_sig"])
            crit_d = all(popcount(r[w]) <= 1 or r[w] == ker[w] for w in range(n))
            if c_delta != crit_d:
                fail(f"Classical coincidence mismatch at n={n}, fid={fid}")
            if c_delta:
                coinc_delta += 1

            # Closure-Kernel coincidence check
            op_sc = tuple(eval_delta(sc, n, s) for s in range(num_s))
            c_sym = (op_sc == info["op_sig"])
            crit_s = all(popcount(sc[w]) <= 1 or sc[w] == ker[w] for w in range(n))
            if c_sym != crit_s:
                fail(f"Closure-kernel coincidence mismatch at n={n}, fid={fid}")
            if c_sym:
                coinc_sym += 1

        # Verify exact complementary fiber duality:
        # |Fib_cap(S)| == 3^{C(n,2) - e(S)} and |Fib_leftrightarrow(S)| == 3^{e(S)}
        for s_rel, cnt in ker_fibers.items():
            e = count_offdiag_edges(s_rel, n)
            exp_cap = 3 ** (max_edges - e)
            exp_sc = 3 ** e
            if cnt != exp_cap:
                fail(f"Kernel fiber law mismatch at n={n}: got {cnt}, expected {exp_cap}")
            if sc_fibers.get(s_rel, 0) != exp_sc:
                fail(f"Closure fiber law mismatch at n={n}: got {sc_fibers.get(s_rel, 0)}, expected {exp_sc}")

        got = {
            "frames": num_frames,
            "distinct_kernels": len(ker_cache),
            "distinct_ops": len(op_sigs),
            "d1_triv": d1_triv,
            "d1_coll": d1_coll,
            "d2_triv": d2_triv,
            "pos_intro": pos_intro,
            "b_interdef": b_interdef,
            "bmp": bmp,
            "coinc_delta": coinc_delta,
            "coinc_sym": coinc_sym,
        }
        for k, v in EXPECTED[n].items():
            if got[k] != v:
                fail(f"n={n} mismatch for {k}: got {got[k]}, expected {v}")

        print(
            f"n={n}: frames={num_frames} Q_cap={got['distinct_ops']} d1_triv={d1_triv} "
            f"d1_coll={d1_coll} d2_triv={d2_triv} pos_intro={pos_intro} "
            f"B_interdef={b_interdef} BMP={bmp} coinc_delta={coinc_delta} coinc_sym={coinc_sym} OK"
        )

    if total_frames != 66066:
        fail(f"Total frames {total_frames} != 66066")
    print(f"TOTAL_DIRECTED_FRAMES_VERIFIED={total_frames}")


def verify_negative_controls():
    # NC1: 2-world frame R={(0,0),(0,1),(1,0)} has R^{cap}=R; separates depth-1 collapse from depth-1 triviality.
    r_nc1 = (0b11, 0b01)
    ker_nc1 = sym_kernel(r_nc1, 2)
    info1 = analyze_sym_relation(ker_nc1, 2)
    if not (info1["d1_coll"] and not info1["d1_triv"]):
        fail("NC1 failed to separate depth-1 collapse from depth-1 triviality")
    print("NC1 (R={(0,0),(0,1),(1,0)} separates depth-1 collapse from depth-1 triviality): PASS")

    # NC2: 2-world symmetric loopless K2 R={(0,1),(1,0)} refutes Box^{cap} p <-> (p & Delta^{cap} p) under S={1}.
    r_nc2 = (0b10, 0b01)
    bx = eval_box(r_nc2, 2, 0b10)      # {0} = 0b01
    d1 = eval_delta(r_nc2, 2, 0b10)    # {0,1} = 0b11
    if bx == (0b10 & d1):
        fail("NC2 failed to refute modal interdefinability on loopless K2")
    print("NC2 (loopless K2 refutes Box^{cap} p <-> (p & Delta^{cap} p)): PASS")

    # NC3: 3-world frame 0->1, 0->2 (no back edges) separates Delta^{cap} from classical Delta under S={1}.
    r_nc3 = (0b110, 0b000, 0b000)
    ker_nc3 = sym_kernel(r_nc3, 3)  # empty
    d_r = eval_delta(r_nc3, 3, 0b010)    # {1,2} = 0b110
    d_k = eval_delta(ker_nc3, 3, 0b010)  # {0,1,2} = 0b111
    if d_r == d_k:
        fail("NC3 failed to separate Delta^{cap} from classical Delta")
    print("NC3 (asymmetric fork 0->1, 0->2 separates Delta^{cap} from Delta): PASS")


def main():
    verify_all_frames()
    verify_negative_controls()
    print("ALL_CHECKS_PASSED=TRUE")


if __name__ == "__main__":
    main()
