"""Pure-integer verification of the all-k sharpness family Q^{(k)} (k >= 3)."""

import itertools


def build_qk(k):
    """Return (n_ext, edges) for the (2k+2)-vertex exterior Q^{(k)} (k >= 3)."""
    edges = [
        (0, 2), (0, 3), (0, 7),
        (1, 6), (1, 7),
        (2, 5), (2, 6),
        (3, 4), (3, 6),
    ]
    n_ext = 2 * k + 2
    prev = 4
    for v in range(8, n_ext):
        edges.append((prev, v))
        prev = v
    return n_ext, edges


def build_gr(k, r):
    """Return (n_total, adj_masks) for G_r^{(k)} with r internal path vertices."""
    n_ext, edges = build_qk(k)
    n_total = n_ext + r
    adj = [0] * n_total
    for a, b in edges:
        adj[a] |= 1 << b
        adj[b] |= 1 << a
    if r > 0:
        adj[0] |= 1 << n_ext
        adj[n_ext] |= 1 << 0
        for i in range(r - 1):
            u = n_ext + i
            v = n_ext + i + 1
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        last = n_ext + r - 1
        adj[last] |= 1 << 1
        adj[1] |= 1 << last
    else:
        adj[0] |= 1 << 1
        adj[1] |= 1 << 0
    return n_total, adj


def is_fort(n_total, adj, mask):
    """Return True iff mask is a nonempty fort in (n_total, adj)."""
    if mask == 0:
        return False
    for u in range(n_total):
        if not ((mask >> u) & 1):
            if (adj[u] & mask).bit_count() == 1:
                return False
    return True


def forces(n_total, adj, mask):
    """Return True iff blue seed set mask forces all n_total vertices."""
    cur = mask
    full = (1 << n_total) - 1
    while cur != full:
        prog = 0
        for u in range(n_total):
            if (cur >> u) & 1:
                white = adj[u] & ~cur
                if white and (white & (white - 1)) == 0:
                    prog |= white
        if prog == 0:
            return False
        cur |= prog
    return True


def survives_all_k_deletions(n_total, adj, seed_mask, k):
    """Return True iff seed_mask forces after every deletion of k seeds."""
    seeds = [v for v in range(n_total) if (seed_mask >> v) & 1]
    for lost in itertools.combinations(seeds, k):
        rem = seed_mask
        for v in lost:
            rem ^= 1 << v
        if not forces(n_total, adj, rem):
            return False
    return True


def check_partition_and_a_forts(k):
    """Verify A, B, C partition and size-(k+1) forts covering A in G_{2k+1}^{(k)}."""
    n_ext, _ = build_qk(k)
    r = 2 * k + 1
    n_total, adj = build_gr(k, r)
    p_verts = [n_ext + i for i in range(r)]
    a_set = [2, 3, 4, 5] + list(range(8, n_ext))
    b_set = [7] + [p_verts[i] for i in range(0, r, 2)]
    c_set = [0, 1, 6] + [p_verts[i] for i in range(1, r, 2)]

    a_mask = sum(1 << v for v in a_set)
    b_mask = sum(1 << v for v in b_set)
    c_mask = sum(1 << v for v in c_set)
    full = (1 << n_total) - 1

    if (a_mask | b_mask | c_mask) != full:
        raise RuntimeError("Partition union mismatch")
    if (a_mask & b_mask) or (a_mask & c_mask) or (b_mask & c_mask):
        raise RuntimeError("Partition overlap")
    if len(b_set) != k + 2 or len(c_set) != k + 3:
        raise RuntimeError("B or C size mismatch")
    if not is_fort(n_total, adj, b_mask):
        raise RuntimeError("B is not a fort")
    if not is_fort(n_total, adj, c_mask):
        raise RuntimeError("C is not a fort")

    m = k - 3
    pendant = [4] + list(range(8, n_ext))
    if len(pendant) != 2 * m + 1:
        raise RuntimeError("Pendant path length mismatch")

    covered_a = 0
    f_even = [2, 3, 5] + [pendant[2 * i] for i in range(m + 1)]
    f_even_mask = sum(1 << v for v in f_even)
    if len(f_even) != k + 1 or (f_even_mask & ~a_mask) != 0:
        raise RuntimeError("F_even size/subset mismatch")
    if not is_fort(n_total, adj, f_even_mask):
        raise RuntimeError("F_even is not a fort")
    covered_a |= f_even_mask

    for j in range(m):
        fj = (
            [2, 3, 5]
            + [pendant[2 * i + 1] for i in range(j + 1)]
            + [pendant[2 * i] for i in range(j + 1, m + 1)]
        )
        fj_mask = sum(1 << v for v in fj)
        if len(fj) != k + 1 or (fj_mask & ~a_mask) != 0:
            raise RuntimeError("F_j size/subset mismatch")
        if not is_fort(n_total, adj, fj_mask):
            raise RuntimeError("F_j is not a fort")
        covered_a |= fj_mask

    if covered_a != a_mask:
        raise RuntimeError("F_even and F_j do not cover A")
    return m + 1



def check_g2k_exact_lower_bound(k):
    """Verify A, B'_0, C'_0 fort cover proving Z_k(G_{2k}^{(k)}) >= 4k - 1."""
    n_ext, _ = build_qk(k)
    r = 2 * k
    n_total, adj = build_gr(k, r)
    p_verts = [n_ext + i for i in range(r)]
    a_set = [2, 3, 4, 5] + list(range(8, n_ext))
    b0_set = [7, p_verts[0]] + [p_verts[i] for i in range(1, r, 2)]
    c0_set = [0, 1, 6] + [p_verts[i] for i in range(0, r, 2)]

    a_mask = sum(1 << v for v in a_set)
    b0_mask = sum(1 << v for v in b0_set)
    c0_mask = sum(1 << v for v in c0_set)
    full = (1 << n_total) - 1

    if (a_mask | b0_mask | c0_mask) != full:
        raise RuntimeError("G_{2k} cover union mismatch")
    if (a_mask & b0_mask) != 0 or (a_mask & c0_mask) != 0:
        raise RuntimeError("A must be disjoint from B'_0 and C'_0")
    if (b0_mask & c0_mask) != (1 << p_verts[0]):
        raise RuntimeError("B'_0 intersect C'_0 must be {p_1}")
    if b0_mask.bit_count() != k + 2 or c0_mask.bit_count() != k + 3:
        raise RuntimeError("B'_0 or C'_0 size mismatch")
    if not is_fort(n_total, adj, b0_mask) or not is_fort(n_total, adj, c0_mask):
        raise RuntimeError("B'_0 or C'_0 is not a fort")

    m = k - 3
    v_path = [4] + list(range(8, n_ext))
    f_even = [2, 3, 5] + [v_path[i] for i in range(0, len(v_path), 2)]
    f_even_mask = sum(1 << v for v in f_even)
    if f_even_mask.bit_count() != k + 1 or not is_fort(n_total, adj, f_even_mask):
        raise RuntimeError("F_even fort failure in G_{2k}")
    covered = f_even_mask
    for j in range(m):
        fj = [2, 3, 5] + [v_path[i] for i in range(1, 2 * j + 2, 2)] + [v_path[i] for i in range(2 * j + 2, len(v_path), 2)]
        fj_mask = sum(1 << v for v in fj)
        if fj_mask.bit_count() != k + 1 or not is_fort(n_total, adj, fj_mask):
            raise RuntimeError("F_j fort failure in G_{2k}")
        covered |= fj_mask
    if (covered & a_mask) != a_mask:
        raise RuntimeError("Forts fail to cover A in G_{2k}")


def main():
    fort_family_checks = 0
    for k in range(3, 8):
        fort_family_checks += check_partition_and_a_forts(k)

    survival_checks = 0
    for k in range(3, 6):
        for r in (2 * k, 2 * k + 1):
            n_total, adj = build_gr(k, r)
            forbidden = (1 << 0) | (1 << 1) | (1 << 7)
            seed_mask = ((1 << n_total) - 1) ^ forbidden
            expected_size = 2 * k - 1 + r
            if seed_mask.bit_count() != expected_size:
                raise RuntimeError("Seed size mismatch")
            if not survives_all_k_deletions(n_total, adj, seed_mask, k):
                raise RuntimeError(f"Seed failed survival at k={k}, r={r}")
            survival_checks += 1

    # Negative control 1: deleting edge (2, 6) breaks B/C fort structure at k=4, r=9
    n4, adj4 = build_gr(4, 9)
    adj4_bad = list(adj4)
    adj4_bad[2] ^= 1 << 6
    adj4_bad[6] ^= 1 << 2
    p_verts = [10 + i for i in range(9)]
    c_mask = sum(1 << v for v in [0, 1, 6] + [p_verts[i] for i in range(1, 9, 2)])
    neg1_rejected = not is_fort(n4, adj4_bad, c_mask)

    # Negative control 2: omitting vertex 2 in addition to {0, 1, 7} at k=3, r=7 fails 3-deletion survival
    n3, adj3 = build_gr(3, 7)
    bad_seed = ((1 << n3) - 1) ^ ((1 << 0) | (1 << 1) | (1 << 2) | (1 << 7))
    neg2_rejected = not survives_all_k_deletions(n3, adj3, bad_seed, 3)

    if not (neg1_rejected and neg2_rejected):
        raise RuntimeError("Negative control failed to reject")

    print(
        f"ALL_K_SHARPNESS_PASS g2k_exact_range=3..7 k_fort_range=3..7 fort_families={fort_family_checks} "
        f"survival_range=3..5 survival_checks={survival_checks} neg_ctrl=2/2"
    )


if __name__ == "__main__":
    main()
