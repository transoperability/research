#!/usr/bin/env python3
"""
Exact pure-integer verifier for SELF-25065147-H6 (v1.0.0):
Reflexive-Symmetric (Tolerance / Closed-Neighborhood) Non-Contingency Logic
over R^{odot}(w) = {w} U R(w) U R^{-1}(w).

Zero external dependencies; pure integer arithmetic only (no float/random).
Deterministic across python3 -I -S -B and python3 -I -S -B -O.
"""

import sys

EXPECTED_COUNTS = {
    1: {
        "frames": 2,
        "distinct_closures": 1,
        "distinct_ops": 1,
        "p3_free_frames": 2,
        "p3_free_graphs": 1,
        "pos_intro_frames": 2,
        "d2_triv_frames": 2,
        "d2_collapse_frames": 2,
        "d2_equiv_frames": 2,
        "d1_collapse_frames": 2,
        "d1_triv_frames": 2,
        "coincide_delta_frames": 2,
        "b_interdef_frames": 2,
        "bmp_frames": 2,
    },
    2: {
        "frames": 16,
        "distinct_closures": 2,
        "distinct_ops": 2,
        "p3_free_frames": 16,
        "p3_free_graphs": 2,
        "pos_intro_frames": 16,
        "d2_triv_frames": 16,
        "d2_collapse_frames": 16,
        "d2_equiv_frames": 16,
        "d1_collapse_frames": 4,
        "d1_triv_frames": 4,
        "coincide_delta_frames": 5,
        "b_interdef_frames": 16,
        "bmp_frames": 16,
    },
    3: {
        "frames": 512,
        "distinct_closures": 8,
        "distinct_ops": 8,
        "p3_free_frames": 296,
        "p3_free_graphs": 5,
        "pos_intro_frames": 296,
        "d2_triv_frames": 296,
        "d2_collapse_frames": 296,
        "d2_equiv_frames": 296,
        "d1_collapse_frames": 8,
        "d1_triv_frames": 8,
        "coincide_delta_frames": 18,
        "b_interdef_frames": 512,
        "bmp_frames": 512,
    },
    4: {
        "frames": 65536,
        "distinct_closures": 64,
        "distinct_ops": 64,
        "p3_free_frames": 14128,
        "p3_free_graphs": 15,
        "pos_intro_frames": 14128,
        "d2_triv_frames": 14128,
        "d2_collapse_frames": 14128,
        "d2_equiv_frames": 14128,
        "d1_collapse_frames": 16,
        "d1_triv_frames": 16,
        "coincide_delta_frames": 113,
        "b_interdef_frames": 65536,
        "bmp_frames": 65536,
    },
}

EXPECTED_BELL_GRAPHS = {1: 1, 2: 2, 3: 5, 4: 15, 5: 52, 6: 203}


def fail(msg):
    sys.stderr.write("VERIFICATION FAILURE: " + msg + "\n")
    sys.exit(1)


def frame_adj_from_int(frame_id, n):
    """Decode directed adjacency bitmasks R(w) for w in 0..n-1."""
    mask_n = (1 << n) - 1
    return tuple((frame_id >> (w * n)) & mask_n for w in range(n))


def tolerance_closure(r_adj, n):
    """Compute R^{odot}(w) = {w} U R(w) U R^{-1}(w) as bitmask tuple."""
    tol = [r_adj[w] | (1 << w) for w in range(n)]
    for u in range(n):
        ru = r_adj[u]
        for v in range(n):
            if (ru >> v) & 1:
                tol[v] |= (1 << u)
    return tuple(tol)


def eval_delta(adj, n, s_mask):
    """Evaluate [[Delta p]] for V(p) = s_mask on adjacency bitmasks adj."""
    res = 0
    for w in range(n):
        nb = adj[w]
        inter = nb & s_mask
        if inter == nb or inter == 0:
            res |= (1 << w)
    return res


def eval_box(adj, n, s_mask):
    """Evaluate [[Box p]] for V(p) = s_mask on adjacency bitmasks adj."""
    res = 0
    for w in range(n):
        nb = adj[w]
        if (nb & s_mask) == nb:
            res |= (1 << w)
    return res


def is_p3_free_tolerance(tol, n):
    """
    A reflexive symmetric relation tol is P3-free (cluster graph / equivalence
    relation) iff for all u, v, v in tol[u] implies tol[u] == tol[v].
    """
    for u in range(n):
        tu = tol[u]
        for v in range(u + 1, n):
            if (tu >> v) & 1:
                if tol[v] != tu:
                    return False
    return True


def is_diagonal_only(r_adj, n):
    """True iff R subseteq id_W (no off-diagonal edges)."""
    for w in range(n):
        if r_adj[w] & ~(1 << w):
            return False
    return True


def satisfies_coincidence_criterion(r_adj, tol, n):
    """True iff for every w, |tol[w]| == 1 or r_adj[w] == tol[w]."""
    for w in range(n):
        tw = tol[w]
        if tw != (1 << w) and r_adj[w] != tw:
            return False
    return True


def analyze_tolerance_graph(tol, n):
    """Compute all operator-level properties of a tolerance closure tol."""
    full = (1 << n) - 1
    num_s = 1 << n

    d1_table = [eval_delta(tol, n, s) for s in range(num_s)]
    b_interdef = True
    pos_intro = True
    d2_triv = True
    d2_collapse = True
    d2_equiv = True
    d1_collapse = True
    d1_triv = True

    for s in range(num_s):
        d1 = d1_table[s]
        bx = eval_box(tol, n, s)
        if bx != (s & d1):
            b_interdef = False
        if d1 != full:
            d1_triv = False
        d2 = d1_table[d1]
        if d2 != full:
            d2_triv = False
        if d1 & (~d2) & full:
            pos_intro = False
        if d2 & (~d1) & full:
            d1_collapse = False
        d3 = d1_table[d2]
        if d3 & (~d2) & full:
            d2_collapse = False
        if d3 != d2:
            d2_equiv = False

    # Full 2-variable check of Brouwer-MP:
    # p -> Delta((Delta p & Delta(p -> q)) -> Delta q)
    bmp_ok = True
    for p in range(num_s):
        dp = d1_table[p]
        for q in range(num_s):
            imp_pq = ((~p) | q) & full
            d_imp = d1_table[imp_pq]
            dq = d1_table[q]
            ant = dp & d_imp
            inner = ((~ant) | dq) & full
            d_inner = d1_table[inner]
            if p & (~d_inner) & full:
                bmp_ok = False
                break
        if not bmp_ok:
            break

    return {
        "op_sig": tuple(d1_table),
        "p3_free": is_p3_free_tolerance(tol, n),
        "b_interdef": b_interdef,
        "bmp_ok": bmp_ok,
        "pos_intro": pos_intro,
        "d2_triv": d2_triv,
        "d2_collapse": d2_collapse,
        "d2_equiv": d2_equiv,
        "d1_collapse": d1_collapse,
        "d1_triv": d1_triv,
    }


def verify_all_frames_up_to_4():
    total_frames = 0
    for n in (1, 2, 3, 4):
        num_frames = 1 << (n * n)
        total_frames += num_frames
        tol_cache = {}
        op_sigs = set()
        p3_free_graphs = set()

        counts = {
            "frames": num_frames,
            "p3_free_frames": 0,
            "pos_intro_frames": 0,
            "d2_triv_frames": 0,
            "d2_collapse_frames": 0,
            "d2_equiv_frames": 0,
            "d1_collapse_frames": 0,
            "d1_triv_frames": 0,
            "coincide_delta_frames": 0,
            "b_interdef_frames": 0,
            "bmp_frames": 0,
        }

        num_s = 1 << n
        for fid in range(num_frames):
            r_adj = frame_adj_from_int(fid, n)
            tol = tolerance_closure(r_adj, n)
            info = tol_cache.get(tol)
            if info is None:
                info = analyze_tolerance_graph(tol, n)
                tol_cache[tol] = info
                op_sigs.add(info["op_sig"])
                if info["p3_free"]:
                    p3_free_graphs.add(tol)

            # Frame-level exact equivalence checks
            if info["p3_free"]:
                counts["p3_free_frames"] += 1
            if info["pos_intro"]:
                counts["pos_intro_frames"] += 1
            if info["d2_triv"]:
                counts["d2_triv_frames"] += 1
            if info["d2_collapse"]:
                counts["d2_collapse_frames"] += 1
            if info["d2_equiv"]:
                counts["d2_equiv_frames"] += 1
            if info["d1_collapse"]:
                counts["d1_collapse_frames"] += 1
            if info["d1_triv"]:
                counts["d1_triv_frames"] += 1
            if info["b_interdef"]:
                counts["b_interdef_frames"] += 1
            if info["bmp_ok"]:
                counts["bmp_frames"] += 1

            # Verify zero mismatch on 5-way P3-free equivalence
            five_vals = (
                info["p3_free"],
                info["pos_intro"],
                info["d2_triv"],
                info["d2_collapse"],
                info["d2_equiv"],
            )
            if len(set(five_vals)) != 1:
                fail(f"5-way P3-free mismatch at n={n}, fid={fid}: {five_vals}")

            # Verify zero mismatch on depth-1 collapse rigidity
            diag = is_diagonal_only(r_adj, n)
            if not (diag == info["d1_collapse"] == info["d1_triv"]):
                fail(f"Depth-1 rigidity mismatch at n={n}, fid={fid}")

            # Verify exact coincidence Delta^{odot} == Delta
            op_classical = tuple(eval_delta(r_adj, n, s) for s in range(num_s))
            coincides = (op_classical == info["op_sig"])
            crit = satisfies_coincidence_criterion(r_adj, tol, n)
            if coincides != crit:
                fail(f"Coincidence criterion mismatch at n={n}, fid={fid}")
            if coincides:
                counts["coincide_delta_frames"] += 1

        counts["distinct_closures"] = len(tol_cache)
        counts["distinct_ops"] = len(op_sigs)
        counts["p3_free_graphs"] = len(p3_free_graphs)

        # Verify simple-graph rigidity: Q^{odot}(n) == 2^{n(n-1)/2}
        expected_q = 1 << (n * (n - 1) // 2)
        if counts["distinct_closures"] != expected_q or counts["distinct_ops"] != expected_q:
            fail(f"Simple-graph rigidity failed at n={n}")

        exp = EXPECTED_COUNTS[n]
        for k, v in exp.items():
            if counts[k] != v:
                fail(f"n={n} mismatch for {k}: got {counts[k]}, expected {v}")

        print(
            f"n={n}: frames={counts['frames']} Q_odot={counts['distinct_ops']} "
            f"P3free_frames={counts['p3_free_frames']} Bell_graphs={counts['p3_free_graphs']} "
            f"d1_rigid={counts['d1_collapse_frames']} coincide={counts['coincide_delta_frames']} "
            f"B_interdef={counts['b_interdef_frames']} BMP={counts['bmp_frames']} OK"
        )

    if total_frames != 66066:
        fail(f"Total frames {total_frames} != 66066")
    print(f"TOTAL_DIRECTED_FRAMES_VERIFIED={total_frames}")


def verify_simple_graphs_n5_n6():
    """Exhaustive verification of 5-way P3-free equivalence on all simple graphs for n=5, 6."""
    for n in (5, 6):
        edges = [(i, j) for i in range(n) for j in range(i + 1, n)]
        num_graphs = 1 << len(edges)
        full = (1 << n) - 1
        p3_free_cnt = 0
        mismatches = 0

        for g in range(num_graphs):
            tol = [1 << i for i in range(n)]
            for bit, (u, v) in enumerate(edges):
                if (g >> bit) & 1:
                    tol[u] |= (1 << v)
                    tol[v] |= (1 << u)
            tol_t = tuple(tol)
            p3 = is_p3_free_tolerance(tol_t, n)
            if p3:
                p3_free_cnt += 1
                # Verify all 4 modal laws hold on every P3-free graph
                for s in range(1 << (n - 1)):
                    d1 = eval_delta(tol_t, n, s)
                    d2 = eval_delta(tol_t, n, d1)
                    if d2 != full:
                        mismatches += 1
                        break
            else:
                # Verify both positive introspection and depth-2 collapse fail
                refuted_pos = False
                refuted_d2c = False
                for s in range(1, 1 << (n - 1)):
                    d1 = eval_delta(tol_t, n, s)
                    d2 = eval_delta(tol_t, n, d1)
                    if d1 & (~d2) & full:
                        refuted_pos = True
                    d3 = eval_delta(tol_t, n, d2)
                    if d3 & (~d2) & full:
                        refuted_d2c = True
                    if refuted_pos and refuted_d2c:
                        break
                if not (refuted_pos and refuted_d2c):
                    mismatches += 1

        if p3_free_cnt != EXPECTED_BELL_GRAPHS[n] or mismatches != 0:
            fail(f"Simple-graph n={n} failed: p3_free={p3_free_cnt}, mismatches={mismatches}")
        print(
            f"SIMPLE_GRAPHS n={n}: total={num_graphs} P3free_Bell={p3_free_cnt} "
            f"mismatches={mismatches} OK"
        )


def verify_negative_controls():
    """Three explicit negative controls confirming sharpness of all main theorems."""
    # NC1: Induced P3 (0-1-2) with S = {2} refutes positive introspection,
    # depth-2 triviality, and depth-2 collapse simultaneously at world 0.
    tol_p3 = (0b011, 0b111, 0b110)
    s_nc1 = 0b100  # {2}
    d1 = eval_delta(tol_p3, 3, s_nc1)   # {0} = 0b001
    d2 = eval_delta(tol_p3, 3, d1)      # {2} = 0b100
    d3 = eval_delta(tol_p3, 3, d2)      # {0} = 0b001
    if not (d1 == 0b001 and d2 == 0b100 and d3 == 0b001):
        fail(f"NC1 unexpected evaluation: d1={d1}, d2={d2}, d3={d3}")
    if not ((d1 & (~d2)) == 0b001 and (d3 & (~d2)) == 0b001):
        fail("NC1 failed to refute positive introspection and depth-2 collapse at world 0")
    print("NC1 (P3 refutes Delta->Delta^2, Delta^2, Delta^3->Delta^2 at w=0): PASS")

    # NC2: K2 (0-1) with S = {0} refutes depth-1 collapse Delta^2 p -> Delta p at w=0.
    tol_k2 = (0b11, 0b11)
    s_nc2 = 0b01  # {0}
    d1_k2 = eval_delta(tol_k2, 2, s_nc2)  # empty = 0b00
    d2_k2 = eval_delta(tol_k2, 2, d1_k2)  # {0, 1} = 0b11
    if not (d1_k2 == 0b00 and d2_k2 == 0b11):
        fail(f"NC2 unexpected evaluation: d1={d1_k2}, d2={d2_k2}")
    print("NC2 (K2 refutes Delta^2 p -> Delta p at w=0,1): PASS")

    # NC3: 2-world asymmetric frame 0 -> 1 (no loops, no back-edge) separates Delta^{odot} from Delta.
    r_asym = (0b10, 0b00)
    tol_asym = tolerance_closure(r_asym, 2)  # (0b11, 0b11)
    s_nc3 = 0b01  # {0}
    d_classical = eval_delta(r_asym, 2, s_nc3)    # {0, 1} = 0b11
    d_tolerance = eval_delta(tol_asym, 2, s_nc3)  # empty = 0b00
    if d_classical == d_tolerance:
        fail("NC3 failed to separate Delta^{odot} from classical Delta")
    print("NC3 (2-world asymmetric 0->1 separates Delta^{odot} from Delta): PASS")


def main():
    verify_all_frames_up_to_4()
    verify_simple_graphs_n5_n6()
    verify_negative_controls()
    print("ALL_CHECKS_PASSED=TRUE")


if __name__ == "__main__":
    main()
