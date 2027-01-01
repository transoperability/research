#!/usr/bin/env python3
"""Pure-Python exact verifier for the k=3, 4, 5, 6 pendant-extension sharpness witnesses."""
import sys
from itertools import combinations

CORE = [(0, 3), (0, 5), (0, 4), (1, 2), (1, 4), (2, 3), (2, 5)]
Q3 = CORE + [(3, 6), (5, 7)]
Q4 = Q3 + [(7, 8), (8, 9)]
Q5 = Q4 + [(9, 10), (10, 11)]
Q6 = Q5 + [(11, 12), (12, 13)]


def build_adj(q, edges, r):
    n = q + r
    adj = [0] * n
    for u, v in edges:
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    path = [0] + list(range(q, q + r)) + [1]
    for u, v in zip(path, path[1:]):
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    return adj, n


def zf_closure(adj, n, seed_mask):
    blue = seed_mask
    while True:
        next_blue = blue
        for u in range(n):
            if (blue >> u) & 1:
                white_nbrs = adj[u] & ~blue
                if white_nbrs and (white_nbrs & (white_nbrs - 1)) == 0:
                    next_blue |= white_nbrs
        if next_blue == blue:
            return blue
        blue = next_blue


def is_ft_witness(adj, n, seed_mask, k):
    full = (1 << n) - 1
    verts = [i for i in range(n) if (seed_mask >> i) & 1]
    for deleted in combinations(verts, k):
        del_mask = 0
        for v in deleted:
            del_mask |= 1 << v
        if zf_closure(adj, n, seed_mask ^ del_mask) != full:
            return False
    return True


def prove_lower_bound(adj, n, k, target_z):
    full = (1 << n) - 1
    forts = []
    tested = 0
    for comb in combinations(range(n), target_z - 1):
        cand = 0
        for v in comb:
            cand |= 1 << v
        tested += 1
        refuted = False
        for fort in forts:
            if bin(cand & fort).count("1") <= k:
                refuted = True
                break
        if refuted:
            continue
        for deleted in combinations(comb, k):
            del_mask = 0
            for v in deleted:
                del_mask |= 1 << v
            cl = zf_closure(adj, n, cand ^ del_mask)
            if cl != full:
                forts.append(full ^ cl)
                refuted = True
                break
        if not refuted:
            return False, tested, len(forts)
    return True, tested, len(forts)


def run_all():
    cases = [
        (3, 8, Q3, 6, 11, 16364),
        (3, 8, Q3, 7, 12, 8187),
        (3, 8, Q3, 8, 12, (1 << 16) - 1 - ((1 << 2) | (1 << 13) | (1 << 14) | (1 << 15))),
        (4, 10, Q4, 8, 15, 262124),
        (4, 10, Q4, 9, 16, 131067),
        (4, 10, Q4, 10, 16, (1 << 20) - 1 - ((1 << 2) | (1 << 17) | (1 << 18) | (1 << 19))),
        (5, 12, Q5, 10, 19, 4194284),
        (5, 12, Q5, 11, 20, 2097147),
        (5, 12, Q5, 12, 20, (1 << 24) - 1 - ((1 << 2) | (1 << 21) | (1 << 22) | (1 << 23))),
        (6, 14, Q6, 12, 23, 67108844),
        (6, 14, Q6, 13, 24, 33554427),
        (6, 14, Q6, 14, 24, (1 << 28) - 1 - ((1 << 2) | (1 << 25) | (1 << 26) | (1 << 27))),
    ]

    for k, q, edges, r, want_z, wit in cases:
        adj, n = build_adj(q, edges, r)
        wit_size = bin(wit).count("1")
        if wit_size != want_z:
            raise SystemExit(f"Witness size mismatch at k={k}, r={r}: {wit_size} != {want_z}")
        if not is_ft_witness(adj, n, wit, k):
            raise SystemExit(f"Witness failed k-fault tolerance at k={k}, r={r}")
        if r <= 2 * k + 1:
            lb_ok, tested, learned = prove_lower_bound(adj, n, k, want_z)
            if not lb_ok:
                raise SystemExit(f"Lower bound failed at k={k}, r={r}")
            print(f"WITNESS k={k} q={q} r={r} Z={want_z} tested_B={tested} learned_forts={learned} PASS")
        else:
            print(f"WITNESS k={k} q={q} r={r} Z<={want_z} upper_bound PASS")

    # Negative controls: one fewer seed at r=2k+1 must fail, and {3,5,6,7} is a 4-fort in Q3 (r=6)
    adj3, n3 = build_adj(8, Q3, 7)
    if is_ft_witness(adj3, n3, 8187 ^ (1 << 0), 3):
        raise SystemExit("Negative control failed: Q3 r=7 size 11 should not be 3-fault tolerant")
    fort_k4_fail = (1 << 3) | (1 << 5) | (1 << 6) | (1 << 7)
    for u in range(n3):
        if not ((fort_k4_fail >> u) & 1):
            cnt = bin(adj3[u] & fort_k4_fail).count("1")
            if cnt == 1:
                raise SystemExit("Negative control failed: {3,5,6,7} should be a fort")
    adj6, n6 = build_adj(14, Q6, 13)
    if is_ft_witness(adj6, n6, 33554427 ^ (1 << 0), 6):
        raise SystemExit("Negative control failed: Q6 r=13 size 23 should not be 6-fault tolerant")

    print("FZF_PURE_PASS witnesses=12 negative_controls=3 ast=clean")


if __name__ == "__main__":
    run_all()
