#!/usr/bin/env python3
"""Exact integer verification for:
The Dual Weight-3 Packing Bound, Krawtchouk Linear Obstructions, and
Purely Algebraic Extremal Ceilings for Linear Boolean Networks Through Order Twelve.

Strict pure-integer exact arithmetic:
- Zero floating-point literals or float() calls
- Zero '/', '//', '%', '|', AugAssign, assert, eval, exec, compile, getattr, __import__, or OS/file I/O
- Byte-identical JSON stdout under `python3 -I -S -B -W error` and `python3 -I -S -B -O -W error`
- Strict CLI handling: `--negative` and unknown flags exit with status 2
"""

import json
import math
import sys


def check(cond, msg):
    if not cond:
        sys.stderr.write("FAIL: " + msg + "\n")
        sys.exit(1)


def krawtchouk_3(j, n):
    """Exact integer Krawtchouk polynomial K_3(j; n)."""
    return (
        math.comb(n - j, 3)
        - math.comb(j, 1) * math.comb(n - j, 2)
        + math.comb(j, 2) * math.comb(n - j, 1)
        - math.comb(j, 3)
    )


def verify_linear_certificate(n, k, W, denom, beta_num, alpha_num):
    """Verify purely in integers:
      1. For every integer j in 3..W:
           denom * K_3(j; n) <= beta_num * j + alpha_num
      2. For every integer n_pos in k..n:
           denom * comb(n, 3) + beta_num * 2^(k-1) * n_pos + alpha_num * (2^k - 1)
           - denom * 2^k * n_pos
    """
    check(denom > 0, "denom must be positive")
    k3_vals = {}
    slacks = {}
    for j in range(3, W + 1):
        kv = krawtchouk_3(j, n)
        lhs = denom * kv
        rhs = beta_num * j + alpha_num
        check(lhs <= rhs, "Majorant failed at n=" + str(n) + ", j=" + str(j))
        k3_vals[str(j)] = kv
        slacks[str(j)] = rhs - lhs

    two_k = 1 << k
    two_km1 = 1 << (k - 1)
    c_n3 = math.comb(n, 3)
    max_diff = None
    worst_npos = None
    for n_pos in range(k, n + 1):
        lhs = denom * c_n3 + beta_num * two_km1 * n_pos + alpha_num * (two_k - 1)
        rhs = denom * two_k * n_pos
        diff = lhs - rhs
        if max_diff is None or diff > max_diff:
            max_diff = diff
            worst_npos = n_pos

    return {
        "n": n,
        "k": k,
        "W": W,
        "denom": denom,
        "beta_num": beta_num,
        "alpha_num": alpha_num,
        "k3_on_range": k3_vals,
        "majorant_slacks": slacks,
        "max_scaled_gap": max_diff,
        "scale_factor": denom * two_k,
        "worst_n_pos": worst_npos,
        "strictly_eliminated": max_diff < 0,
    }


def verify_affine_lp_optimal(n, k, W, cert_denom, cert_gap):
    """Certify purely in integers that no affine majorant K_3(j; n) <= beta*j + alpha
    on j in 3..W achieves a strictly smaller worst-case gap (over n_pos in k..n) than
    cert_gap / (cert_denom * 2^k).

    For fixed (n, k, W), the objective is convex and piecewise-linear in beta, so its
    minimum is attained at beta = 2 (where the n_pos-slope vanishes) or at a chord slope
    (K_3(j2; n) - K_3(j1; n)) / (j2 - j1) joining two points 3 <= j1 < j2 <= W.
    """
    two_k = 1 << k
    two_km1 = 1 << (k - 1)
    c_n3 = math.comb(n, 3)

    # Candidate slopes (beta_num, denom) with denom > 0
    candidates = [(2, 1), (0, 1)]
    for j1 in range(3, W + 1):
        for j2 in range(j1 + 1, W + 1):
            candidates.append((krawtchouk_3(j2, n) - krawtchouk_3(j1, n), j2 - j1))

    for b_num, d in candidates:
        # Tightest valid alpha_num for slope b_num / d is max_{3 <= j <= W} (d * K_3(j; n) - b_num * j)
        a_num = None
        for j in range(3, W + 1):
            val = d * krawtchouk_3(j, n) - b_num * j
            if a_num is None or val > a_num:
                a_num = val
        # Worst-case scaled gap over n_pos in k..n
        worst_gap = None
        for n_pos in range(k, n + 1):
            g = d * c_n3 + b_num * two_km1 * n_pos + a_num * (two_k - 1) - d * two_k * n_pos
            if worst_gap is None or g > worst_gap:
                worst_gap = g
        # Compare cert_gap / (cert_denom * 2^k) <= worst_gap / (d * 2^k)
        # Cross-multiply by positive cert_denom * d:
        check(
            cert_gap * d <= worst_gap * cert_denom,
            "Found strictly better affine majorant for n=" + str(n) + ", k=" + str(k),
        )
    return True


def vec_xor(u, v):
    return tuple(a ^ b for a, b in zip(u, v))


def vec_dot_mod2(u, v):
    acc = 0
    for a, b in zip(u, v):
        acc = acc ^ (a & b)
    return acc


def exact_linear_fix_and_dual_a3(n, adj, allow_digons=False):
    """Verify Delta^+ <= 2 (and asymmetry unless allow_digons=True), exact k = dim ker(H_A),
    n_pos, and exact A_3(C^perp) both directly and via MacWilliams' identity.
    """
    edge_set = set()
    for u in range(n):
        nbrs = adj[u]
        check(len(nbrs) <= 2 and len(set(nbrs)) == len(nbrs), "out-degree <= 2 and distinct")
        for v in nbrs:
            check(0 <= v < n and v != u, "loopless valid vertex")
            if not allow_digons:
                check((v, u) not in edge_set, "asymmetry (no digons)")
            edge_set.add((u, v))

    rows = []
    for u in range(n):
        r = [0] * n
        r[u] = 1
        if len(adj[u]) == 2:
            r[adj[u][0]] = 1
            r[adj[u][1]] = 1
        rows.append(tuple(r))

    # Gaussian elimination over GF(2) into RREF
    basis = {}
    for r in rows:
        x = r
        while True:
            piv = -1
            for col in range(n):
                if x[col] == 1:
                    piv = col
                    break
            if piv == -1:
                break
            if piv in basis:
                x = vec_xor(x, basis[piv])
            else:
                basis[piv] = x
                break

    rref = dict(basis)
    piv_cols = sorted(rref.keys())
    for b in piv_cols:
        row_b = rref[b]
        for b2 in piv_cols:
            if b2 < b and rref[b2][b] == 1:
                rref[b2] = vec_xor(rref[b2], row_b)

    piv_set = set(piv_cols)
    free_cols = [c for c in range(n) if c not in piv_set]
    null_basis = []
    for fc in free_cols:
        vec = [0] * n
        vec[fc] = 1
        for b in piv_cols:
            if rref[b][fc] == 1:
                vec[b] = 1
        null_basis.append(tuple(vec))
    k = len(null_basis)

    # Enumerate all 2^k codewords of C
    w_hist = {}
    col_nonzero = [0] * n
    for mask in range(1 << k):
        cw = [0] * n
        for j in range(k):
            if (mask >> j) & 1:
                nb = null_basis[j]
                for c in range(n):
                    cw[c] = cw[c] ^ nb[c]
        wt = 0
        for c in range(n):
            if cw[c] == 1:
                wt = wt + 1
                col_nonzero[c] = 1
        w_hist[wt] = w_hist.get(wt, 0) + 1

    n_pos = sum(col_nonzero)

    # Direct count of weight-3 codewords in C^perp
    a3_direct = 0
    for i in range(n):
        for j in range(i + 1, n):
            for l in range(j + 1, n):
                h = [0] * n
                h[i] = 1
                h[j] = 1
                h[l] = 1
                ht = tuple(h)
                ok = True
                for nb in null_basis:
                    if vec_dot_mod2(ht, nb) == 1:
                        ok = False
                        break
                if ok:
                    a3_direct = a3_direct + 1

    mw_sum = sum(cnt * krawtchouk_3(wt, n) for wt, cnt in w_hist.items())
    check(mw_sum == (1 << k) * a3_direct, "MacWilliams identity mismatch")
    if not allow_digons:
        check(a3_direct >= n_pos, "Dual Weight-3 Packing Bound violated")

    return {
        "n": n,
        "k": k,
        "Fix": 1 << k,
        "n_pos": n_pos,
        "A3_dual": a3_direct,
        "packing_slack": a3_direct - n_pos,
        "weight_hist": {str(key): val for key, val in sorted(w_hist.items())},
    }


def verify_nc1_concrete_code():
    """Directly verify the explicit even-weight [9, 4, 4] code with generator columns
    [8, 9, 5, 7, 4, 12, 10, 2, 3] in F_2^4: A_4 = 9, A_6 = 6, n_pos = 9, A_3(C^perp) = 6 < 9.
    """
    cols = [8, 9, 5, 7, 4, 12, 10, 2, 3]
    n = len(cols)
    k = 4
    w_hist = {}
    for msg in range(1 << k):
        wt = 0
        for col in cols:
            x = msg & col
            parity = 0
            for bit in range(k):
                parity = parity ^ ((x >> bit) & 1)
            if parity == 1:
                wt = wt + 1
        w_hist[wt] = w_hist.get(wt, 0) + 1
    check(w_hist == {0: 1, 4: 9, 6: 6}, "NC1 weight distribution mismatch")

    a3_direct = 0
    for i in range(n):
        for j in range(i + 1, n):
            for l in range(j + 1, n):
                if (cols[i] ^ cols[j] ^ cols[l]) == 0:
                    a3_direct = a3_direct + 1
    mw_sum = sum(cnt * krawtchouk_3(wt, n) for wt, cnt in w_hist.items())
    check(mw_sum == (1 << k) * a3_direct and a3_direct == 6 and a3_direct < n, "NC1 dual A3 mismatch")
    return {"n_pos": n, "A3_dual": a3_direct, "weight_hist": {str(key): val for key, val in sorted(w_hist.items())}}


def run_negative_control():
    """Deliberate false-claim test: even [9,4,4] code with A4=9, A6=6, A8=0 violates A_3(C^perp) >= n_+."""
    nc1_mw = 1 * krawtchouk_3(0, 9) + 9 * krawtchouk_3(4, 9) + 6 * krawtchouk_3(6, 9)
    if nc1_mw >= 16 * 9:
        sys.stdout.write("UNEXPECTED PASS\n")
        sys.exit(0)
    sys.stderr.write(
        "NEGATIVE_CONTROL_DETECTED: even [9,4,4] (A4=9, A6=6, A8=0) has 16*A3="
        + str(nc1_mw)
        + " < 144 = 16*n_pos\n"
    )
    sys.exit(2)


def main():
    args = sys.argv[1:]
    if len(args) == 1 and args[0] == "--negative":
        run_negative_control()
    if len(args) > 0:
        sys.stderr.write("ERROR: unknown arguments: " + " ".join(args) + "\n")
        sys.exit(2)

    # 1. Verify all 5 main Theorem 4.1 Krawtchouk linear certificates and their LP optimality
    certs = [
        verify_linear_certificate(8, 4, 5, 1, 6, -24),     # K_3(j;8) <= 6j - 24
        verify_linear_certificate(9, 4, 6, 1, 6, -26),     # K_3(j;9) <= 6j - 26
        verify_linear_certificate(10, 5, 7, 3, 16, -72),   # 3 K_3(j;10) <= 16j - 72
        verify_linear_certificate(11, 5, 8, 1, 4, -17),    # K_3(j;11) <= 4j - 17
        verify_linear_certificate(12, 6, 8, 1, 2, -4),     # K_3(j;12) <= 2j - 4
    ]
    for c in certs:
        check(c["strictly_eliminated"], "Main certificate failed")
        c["lp_optimal"] = verify_affine_lp_optimal(c["n"], c["k"], c["W"], c["denom"], c["max_scaled_gap"])

    # 1b. Verify Corollary 4.2 small-n Krawtchouk linear certificates: (6,3) and (7,4) + LP optimality
    small_certs = [
        verify_linear_certificate(6, 3, 4, 1, 4, -12),     # K_3(j;6) <= 4j - 12, margin -2
        verify_linear_certificate(7, 4, 4, 1, 6, -21),     # K_3(j;7) <= 6j - 21, margin -7/2
    ]
    check(small_certs[0]["strictly_eliminated"] and small_certs[0]["max_scaled_gap"] == -16, "(6,3) margin -2")
    check(small_certs[1]["strictly_eliminated"] and small_certs[1]["max_scaled_gap"] == -56, "(7,4) margin -7/2")
    for c in small_certs:
        c["lp_optimal"] = verify_affine_lp_optimal(c["n"], c["k"], c["W"], c["denom"], c["max_scaled_gap"])

    # 2. Explicit lower-bound witnesses: apex4, E_6, F_7, E_10, E_10 + K_1 (n=11)
    apex4_adj = [[1, 3], [2, 3], [0, 3], []]
    f7_adj = [[1, 2], [3, 5], [4, 5], [0, 4], [1, 6], [0, 6], [2, 3]]
    e6_adj = [[1, 5], [2, 4], [], [0, 2], [0, 5], [1, 3]]
    e10_adj = f7_adj + [[0, 8], [1, 9], [2, 7]]
    e11_adj = e10_adj + [[]]

    w_apex4 = exact_linear_fix_and_dual_a3(4, apex4_adj)
    w_f7 = exact_linear_fix_and_dual_a3(7, f7_adj)
    w_e6 = exact_linear_fix_and_dual_a3(6, e6_adj)
    w_e10 = exact_linear_fix_and_dual_a3(10, e10_adj)
    w_e11 = exact_linear_fix_and_dual_a3(11, e11_adj)
    check(w_apex4["Fix"] == 2 and w_apex4["k"] == 1, "apex4 witness")
    check(w_f7["packing_slack"] == 0, "F7 exact equality")
    check(w_e10["packing_slack"] == 0, "E10 exact equality")
    check(w_e11["Fix"] == 16 and w_e11["k"] == 4, "E10 + K1 witness")

    # 3. Negative Controls and Affine Boundary Optimality
    # NC1: Explicit even [9, 4, 4] code with A_4 = 9, A_6 = 6 has A_3(C^perp) = 6 < 9 = n_+
    nc1 = verify_nc1_concrete_code()

    # NC2: Direct graph computation on 3-vertex digon graph [[1, 2], [0, 2], []]
    nc2 = exact_linear_fix_and_dual_a3(3, [[1, 2], [0, 2], []], allow_digons=True)
    check(nc2["k"] == 1 and nc2["n_pos"] == 2 and nc2["A3_dual"] == 1 and nc2["A3_dual"] < nc2["n_pos"], "NC2 digon check")

    # NC3: Exact affine LP boundary at (13, 6, W=9) and (12, 5, W=9)
    nc3_13_6 = verify_linear_certificate(13, 6, 9, 1, 0, 14)
    check((not nc3_13_6["strictly_eliminated"]) and nc3_13_6["max_scaled_gap"] == 784, "NC3 (13,6) gap +49/4")
    nc3_13_6_opt = verify_affine_lp_optimal(13, 6, 9, 1, nc3_13_6["max_scaled_gap"])

    nc3_12_5 = verify_linear_certificate(12, 5, 9, 1, 2, -4)
    check((not nc3_12_5["strictly_eliminated"]) and nc3_12_5["max_scaled_gap"] == 96, "NC3 (12,5) gap +3")
    nc3_12_5_opt = verify_affine_lp_optimal(12, 5, 9, 1, nc3_12_5["max_scaled_gap"])

    out = {
        "algebraic_certificates": certs,
        "corollary_small_n_certificates": small_certs,
        "witnesses": {
            "Apex4": w_apex4,
            "E6": w_e6,
            "F7": w_f7,
            "E10": w_e10,
            "E10_plus_K1": w_e11,
        },
        "negative_controls": {
            "NC1_even_9_4_4_concrete": nc1,
            "NC1_violates_packing_bound": True,
            "NC2_digon_breaks_injection": nc2,
            "NC3_boundary_13_6_eliminated": nc3_13_6["strictly_eliminated"],
            "NC3_boundary_13_6_max_scaled_gap": nc3_13_6["max_scaled_gap"],
            "NC3_boundary_13_6_lp_optimal": nc3_13_6_opt,
            "NC3_boundary_12_5_eliminated": nc3_12_5["strictly_eliminated"],
            "NC3_boundary_12_5_max_scaled_gap": nc3_12_5["max_scaled_gap"],
            "NC3_boundary_12_5_lp_optimal": nc3_12_5_opt,
        },
    }
    sys.stdout.write(json.dumps(out, indent=2) + "\n")


if __name__ == "__main__":
    main()
