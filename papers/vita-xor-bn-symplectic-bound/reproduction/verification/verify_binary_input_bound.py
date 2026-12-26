"""Exhaustive GF(2) verification of the arbitrary binary-input Krylov rank bound.

Verifies Proposition 1 (extended from coordinate vectors e_i to arbitrary binary
input vectors b in F_2^n) over all labeled simple undirected graphs on n = 3..6
vertices whose degrees share a common parity c in {0, 1}:
1. Direct Gram-matrix check K(A, b)^T K(A, b) for every (graph, nonzero b) pair:
   - even Hamming weight (1^T b = 0): K^T K = 0 (totally isotropic Krylov subspace),
     rank K(A, b) <= floor(n / 2);
   - odd Hamming weight (1^T b = 1), c = 0: (K^T K)_{r,s} = 1 iff r = s = 0,
     rank K(A, b) <= floor((n + 1) / 2);
   - odd Hamming weight (1^T b = 1), c = 1: (K^T K)_{r,s} = 1 iff r == s (mod 2),
     rank K(A, b) <= floor(n / 2) + 1.
2. Exact pair and attainment counts for n = 3..5 (1,078 even-weight pairs) and
   n = 3..6 (64,566 even-weight pairs; 131,262 total nonzero-input pairs).
3. Concrete contrast between a single broadcast input b u(t) (rank < n for every
   b in F_2^n) and two independent scalar inputs B u(t) on K_3 (n=3) and C_4 (n=4).
"""

import itertools


def require(condition, message):
    if not condition:
        raise ValueError(message)


def gf2_rank(vectors):
    pivots = {}
    rank = 0
    for v in vectors:
        while v:
            h = v.bit_length() - 1
            if h in pivots:
                v ^= pivots[h]
            else:
                pivots[h] = v
                rank += 1
                break
    return rank


def matvec(rows, v):
    out = 0
    for i, row in enumerate(rows):
        if (row & v).bit_count() & 1:
            out |= 1 << i
    return out


def krylov_columns(rows, b, steps):
    cols = []
    v = b
    for _ in range(steps):
        cols.append(v)
        v = matvec(rows, v)
    return cols


def verify_gram_and_rank(rows, n, c, b):
    cols = krylov_columns(rows, b, n)
    w = b.bit_count() & 1
    for r in range(n):
        cr = cols[r]
        for s in range(r, n):
            inner = (cr & cols[s]).bit_count() & 1
            if w == 0:
                expected = 0
            elif (r + s) & 1:
                expected = 0
            elif c == 0:
                expected = 1 if (r == 0 and s == 0) else 0
            else:
                expected = 1
            require(
                inner == expected,
                f"Gram mismatch n={n} c={c} b={b} (r={r},s={s}): {inner} != {expected}",
            )
    rk = gf2_rank(cols)
    if w == 0:
        bound = n // 2
    elif c == 0:
        bound = (n + 1) // 2
    else:
        bound = n // 2 + 1
    require(rk <= bound and rk < n, f"Rank bound violation n={n} c={c} b={b}: rk={rk} > {bound}")
    return w, rk == bound


def sweep_orders(max_n):
    graphs = 0
    even_pairs = 0
    even_attained = 0
    odd_c0_pairs = 0
    odd_c0_attained = 0
    odd_c1_pairs = 0
    odd_c1_attained = 0

    for n in range(3, max_n + 1):
        edges = list(itertools.combinations(range(n), 2))
        for mask in range(1 << len(edges)):
            rows = [0] * n
            for k, (a, b_node) in enumerate(edges):
                if (mask >> k) & 1:
                    rows[a] |= 1 << b_node
                    rows[b_node] |= 1 << a
            parities = {row.bit_count() & 1 for row in rows}
            if len(parities) != 1:
                continue
            c = parities.pop()
            graphs += 1
            for b in range(1, 1 << n):
                w, hit = verify_gram_and_rank(rows, n, c, b)
                if w == 0:
                    even_pairs += 1
                    even_attained += int(hit)
                elif c == 0:
                    odd_c0_pairs += 1
                    odd_c0_attained += int(hit)
                else:
                    odd_c1_pairs += 1
                    odd_c1_attained += int(hit)

    return {
        "graphs": graphs,
        "even_pairs": even_pairs,
        "even_attained": even_attained,
        "odd_c0_pairs": odd_c0_pairs,
        "odd_c0_attained": odd_c0_attained,
        "odd_c1_pairs": odd_c1_pairs,
        "odd_c1_attained": odd_c1_attained,
    }


def verify_broadcast_vs_independent():
    # K_3 (n=3, c=0): every single broadcast b has rank <= 2 (<= 1 if even weight),
    # while two independent inputs B = [e_0, e_1] achieve full rank 3.
    k3_rows = [0b110, 0b101, 0b011]
    max_even_k3 = max(
        gf2_rank(krylov_columns(k3_rows, b, 3))
        for b in range(1, 8)
        if (b.bit_count() & 1) == 0
    )
    max_odd_k3 = max(
        gf2_rank(krylov_columns(k3_rows, b, 3))
        for b in range(1, 8)
        if (b.bit_count() & 1) == 1
    )
    indep_k3 = gf2_rank(krylov_columns(k3_rows, 0b001, 3) + krylov_columns(k3_rows, 0b010, 3))
    require(max_even_k3 == 1 and max_odd_k3 == 2 and indep_k3 == 3, "K_3 contrast failed")

    # C_4 (n=4, c=0): every single broadcast b has rank <= 2, while B = [e_0, e_1] achieves rank 4.
    c4_rows = [0b1010, 0b0101, 0b1010, 0b0101]
    max_single_c4 = max(gf2_rank(krylov_columns(c4_rows, b, 4)) for b in range(1, 16))
    indep_c4 = gf2_rank(krylov_columns(c4_rows, 0b0001, 4) + krylov_columns(c4_rows, 0b0010, 4))
    require(max_single_c4 == 2 and indep_c4 == 4, "C_4 contrast failed")

    print(
        f"CONTRAST_OK: K3 single(even<={max_even_k3}, odd<={max_odd_k3}) vs 2-indep={indep_k3}; "
        f"C4 single<={max_single_c4} vs 2-indep={indep_c4}"
    )


def main():
    s5 = sweep_orders(5)
    require(s5["graphs"] == 82, f"Unexpected n=3..5 graph count: {s5['graphs']}")
    require(s5["even_pairs"] == 1078 and s5["even_attained"] == 774, f"Unexpected n=3..5 even stats: {s5}")
    require(s5["odd_c0_pairs"] == 1096 and s5["odd_c0_attained"] == 411, f"Unexpected n=3..5 odd c=0 stats: {s5}")
    require(s5["odd_c1_pairs"] == 64 and s5["odd_c1_attained"] == 24, f"Unexpected n=3..5 odd c=1 stats: {s5}")
    print(
        f"SWEEP_N3_5_OK: graphs={s5['graphs']} even={s5['even_pairs']}({s5['even_attained']} hit) "
        f"odd_c0={s5['odd_c0_pairs']}({s5['odd_c0_attained']} hit) "
        f"odd_c1={s5['odd_c1_pairs']}({s5['odd_c1_attained']} hit)"
    )

    s6 = sweep_orders(6)
    require(s6["graphs"] == 2130, f"Unexpected n=3..6 graph count: {s6['graphs']}")
    require(s6["even_pairs"] == 64566 and s6["even_attained"] == 23814, f"Unexpected n=3..6 even stats: {s6}")
    require(s6["odd_c0_pairs"] == 33864 and s6["odd_c0_attained"] == 23451, f"Unexpected n=3..6 odd c=0 stats: {s6}")
    require(s6["odd_c1_pairs"] == 32832 and s6["odd_c1_attained"] == 11544, f"Unexpected n=3..6 odd c=1 stats: {s6}")
    total6 = s6["even_pairs"] + s6["odd_c0_pairs"] + s6["odd_c1_pairs"]
    require(total6 == 131262, f"Unexpected n=3..6 total pair count: {total6}")
    print(
        f"SWEEP_N3_6_OK: graphs={s6['graphs']} total_pairs={total6} "
        f"even={s6['even_pairs']}({s6['even_attained']} hit) "
        f"odd_c0={s6['odd_c0_pairs']}({s6['odd_c0_attained']} hit) "
        f"odd_c1={s6['odd_c1_pairs']}({s6['odd_c1_attained']} hit)"
    )

    verify_broadcast_vs_independent()
    print("ALL_BINARY_INPUT_BOUNDS_VERIFIED")


if __name__ == "__main__":
    main()
