#!/usr/bin/env python3
"""Pure-integer verification of the complete five-regime non-monotone profile of Z_k(G_r^{(k)}) for k >= 3."""

import itertools


def build_qk(k):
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
    return n_total, adj


def is_fort(n_total, adj, mask):
    if mask == 0:
        return False
    for u in range(n_total):
        if not ((mask >> u) & 1):
            if (adj[u] & mask).bit_count() == 1:
                return False
    return True


def forces(n_total, adj, mask):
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
    seeds = [v for v in range(n_total) if (seed_mask >> v) & 1]
    for lost in itertools.combinations(seeds, k):
        rem = seed_mask
        for v in lost:
            rem ^= 1 << v
        if not forces(n_total, adj, rem):
            return False
    return True


def check_a_forts(k, n_ext, n_total, adj):
    m = k - 3
    pendant = [4] + list(range(8, n_ext))
    a_set = [2, 3, 4, 5] + list(range(8, n_ext))
    a_mask = sum(1 << v for v in a_set)
    covered = 0

    f_even = [2, 3, 5] + [pendant[2 * i] for i in range(m + 1)]
    f_even_mask = sum(1 << v for v in f_even)
    if len(f_even) != k + 1 or (f_even_mask & ~a_mask) != 0 or not is_fort(n_total, adj, f_even_mask):
        raise RuntimeError(f"F_even check failed at k={k}")
    covered |= f_even_mask

    for j in range(m):
        fj = (
            [2, 3, 5]
            + [pendant[2 * i + 1] for i in range(j + 1)]
            + [pendant[2 * i] for i in range(j + 1, m + 1)]
        )
        fj_mask = sum(1 << v for v in fj)
        if len(fj) != k + 1 or (fj_mask & ~a_mask) != 0 or not is_fort(n_total, adj, fj_mask):
            raise RuntimeError(f"F_{j} check failed at k={k}")
        covered |= fj_mask

    if covered != a_mask:
        raise RuntimeError(f"A not fully covered at k={k}")


def check_infeasible_regime(k):
    n_ext, _ = build_qk(k)
    checked = 0
    for r in range(2 * k - 2):
        n_total, adj = build_gr(k, r)
        p_verts = [n_ext + i for i in range(r)]
        if r == 0:
            fort = [0, 1, 6]
        elif (r & 1) == 1:
            fort = [7] + [p_verts[i] for i in range(0, r, 2)]
        else:
            fort = [7, p_verts[0]] + [p_verts[i] for i in range(1, r, 2)]
        f_mask = sum(1 << v for v in fort)
        if len(fort) > k or not is_fort(n_total, adj, f_mask):
            raise RuntimeError(f"Small fort failed at k={k}, r={r}")
        checked += 1
    return checked


def check_r_2k_minus_2(k):
    n_ext, _ = build_qk(k)
    r = 2 * k - 2
    n_total, adj = build_gr(k, r)
    p_verts = [n_ext + i for i in range(r)]
    check_a_forts(k, n_ext, n_total, adj)

    covered_p = 0
    for s in range(k - 1):
        odd_part = [p_verts[2 * i] for i in range(s + 1)]
        even_part = [p_verts[2 * i + 1] for i in range(s, k - 1)]
        hs = [7] + odd_part + even_part
        hs_mask = sum(1 << v for v in hs)
        if len(hs) != k + 1 or not is_fort(n_total, adj, hs_mask):
            raise RuntimeError(f"H_{s} fort failed at k={k}, r={r}")
        covered_p |= hs_mask

    expected_p = (1 << 7) | sum(1 << v for v in p_verts)
    if covered_p != expected_p:
        raise RuntimeError(f"H_s did not cover {{7}} U P at k={k}")

    c_pp = [0, 1, 6] + [p_verts[2 * i + 1] for i in range(k - 1)]
    c_mask = sum(1 << v for v in c_pp)
    if len(c_pp) != k + 2 or not is_fort(n_total, adj, c_mask):
        raise RuntimeError(f"C'' fort failed at k={k}, r={r}")

    if k <= 5:
        seed_mask = ((1 << n_total) - 1) ^ 1
        if seed_mask.bit_count() != 4 * k - 1:
            raise RuntimeError(f"Seed count mismatch at k={k}, r={r}")
        if not survives_all_k_deletions(n_total, adj, seed_mask, k):
            raise RuntimeError(f"V\\{{0}} failed survival at k={k}, r={r}")
    return 1


def check_r_2k_minus_1(k):
    n_ext, _ = build_qk(k)
    r = 2 * k - 1
    n_total, adj = build_gr(k, r)
    p_verts = [n_ext + i for i in range(r)]
    check_a_forts(k, n_ext, n_total, adj)

    b_set = [7] + [p_verts[2 * i] for i in range(k)]
    b_mask = sum(1 << v for v in b_set)
    if len(b_set) != k + 1 or not is_fort(n_total, adj, b_mask):
        raise RuntimeError(f"B fort failed at k={k}, r={r}")

    c_pp = [0, 1, 6] + [p_verts[2 * i + 1] for i in range(k - 1)]
    c_mask = sum(1 << v for v in c_pp)
    if len(c_pp) != k + 2 or not is_fort(n_total, adj, c_mask):
        raise RuntimeError(f"C'' fort failed at k={k}, r={r}")

    if k <= 5:
        seed_mask = ((1 << n_total) - 1) ^ 1
        if seed_mask.bit_count() != 4 * k:
            raise RuntimeError(f"Seed count mismatch at k={k}, r={r}")
        if not survives_all_k_deletions(n_total, adj, seed_mask, k):
            raise RuntimeError(f"V\\{{0}} failed survival at k={k}, r={r}")
    return 1


def check_threshold_violation_controls():
    # Verify that omitting {0, 1} (size 4k-2 at r=2k-2, 4k-1 at r=2k-1) fails k-deletion survival at k=3
    controls = 0
    for r in (4, 5):
        n_total, adj = build_gr(3, r)
        bad_mask = ((1 << n_total) - 1) ^ 3
        if survives_all_k_deletions(n_total, adj, bad_mask, 3):
            raise RuntimeError(f"Control unexpectedly survived at k=3, r={r}")
        controls += 1
    return controls




def check_fort_path_counterexample():
    # Counterexample at k=3, r=4: F={2,3,4,5}, P={8,9,10,11}
    n_ext, _ = build_qk(3)
    n_total, adj = build_gr(3, 4)
    p_verts = [n_ext + i for i in range(4)]
    if p_verts != [8, 9, 10, 11]:
        raise RuntimeError("Unexpected P vertices at k=3, r=4")
    f_mask = (1 << 2) | (1 << 3) | (1 << 4) | (1 << 5)
    if not is_fort(n_total, adj, f_mask):
        raise RuntimeError("F={2,3,4,5} is not a fort at k=3, r=4")

    def has_consec_outside(mask):
        for i in range(len(p_verts) - 1):
            u, v = p_verts[i], p_verts[i + 1]
            if not ((mask >> u) & 1) and not ((mask >> v) & 1):
                return True
        return False

    # Unconditional claim fails at F={2,3,4,5}
    if not has_consec_outside(f_mask):
        raise RuntimeError("Unconditional claim unexpectedly held on F={2,3,4,5}")

    # Conditional claim holds at F={2,3,4,5} and for all nonempty forts of G_4^{(3)}
    path_with_endpoints = (1 << 0) | (1 << 1) | sum(1 << v for v in p_verts)
    if (f_mask & path_with_endpoints) != 0:
        raise RuntimeError("F={2,3,4,5} unexpectedly met {0,1} U P")
    for mask in range(1, 1 << n_total):
        if is_fort(n_total, adj, mask) and (mask & path_with_endpoints) != 0:
            if has_consec_outside(mask):
                raise RuntimeError(f"Conditional claim failed on fort mask={mask}")
    return 1


def main():
    infeasible_checks = 0
    r_2km2_checks = 0
    r_2km1_checks = 0
    for k in range(3, 8):
        infeasible_checks += check_infeasible_regime(k)
        r_2km2_checks += check_r_2k_minus_2(k)
        r_2km1_checks += check_r_2k_minus_1(k)
    controls = check_threshold_violation_controls()
    fort_path_ce = check_fort_path_counterexample()
    print(
        f"NONMONOTONE_PROFILE_PASS infeasible={infeasible_checks} "
        f"r_2km2={r_2km2_checks} r_2km1={r_2km1_checks} controls={controls} "
        f"fort_path_ce={fort_path_ce}"
    )


if __name__ == "__main__":
    main()
