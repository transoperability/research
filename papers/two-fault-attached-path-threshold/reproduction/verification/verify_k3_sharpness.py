"""Verify the 8-vertex, 9-edge k=3 sharpness witness (e=1415238, Z_3(G_6)=11, Z_3(G_7)=Z_3(G_8)=12)."""
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from indep_check import fort_opt, graph, is_fort, levels


EXTERIOR_N = 8
EXTERIOR_E = 1415238
EXPECTED_EDGES = ((0, 2), (0, 3), (0, 7), (1, 6), (1, 7), (2, 5), (2, 6), (3, 4), (3, 6))
WITNESS_R6_MASK = 16252
WITNESS_R7_MASK = 8127


def forces(adj, blue_mask):
    full = (1 << len(adj)) - 1
    b = blue_mask
    while True:
        old = b
        for idx, nb in enumerate(adj):
            if (b >> idx) & 1:
                w = nb & ~b
                if w and not (w & (w - 1)):
                    b |= w
        if b == old:
            return b == full


def survives_k_losses(adj, seed_mask, k):
    n_verts = len(adj)
    seeds = [i for i in range(n_verts) if (seed_mask >> i) & 1]
    for lost in combinations(seeds, k):
        drop = 0
        for v in lost:
            drop |= 1 << v
        if not forces(adj, seed_mask & ~drop):
            return False
    return True


def verify_disjoint_fort_partition_r7():
    a7 = graph(EXTERIOR_N, EXTERIOR_E, 7)
    parts = ({2, 3, 4, 5}, {7, 8, 10, 12, 14}, {0, 1, 6, 9, 11, 13})
    masks = [sum(1 << v for v in s) for s in parts]
    if (masks[0] & masks[1]) or (masks[0] & masks[2]) or (masks[1] & masks[2]):
        sys.exit("Disjointness check failed for G'_7 fort partition")
    if (masks[0] | masks[1] | masks[2]) != ((1 << 15) - 1):
        sys.exit("Coverage check failed for G'_7 fort partition")
    for idx, m in enumerate(masks, 1):
        if not is_fort(a7, m):
            sys.exit(f"Partition piece F'_{idx} is not a fort in G'_7")


def main():
    edges = tuple(pair for i, pair in enumerate(combinations(range(EXTERIOR_N), 2)) if (EXTERIOR_E >> i) & 1)
    if edges != EXPECTED_EDGES:
        sys.exit(f"Unexpected edge set for e={EXTERIOR_E}: {edges}")
    if (0, 1) in edges:
        sys.exit("Attachment edge (0,1) should be absent in Q'")

    verify_disjoint_fort_partition_r7()

    a6 = graph(EXTERIOR_N, EXTERIOR_E, 6)
    a7 = graph(EXTERIOR_N, EXTERIOR_E, 7)
    a8 = graph(EXTERIOR_N, EXTERIOR_E, 8)

    if bin(WITNESS_R6_MASK).count("1") != 11 or not survives_k_losses(a6, WITNESS_R6_MASK, 3):
        sys.exit("S'_6 witness failed 3-loss survival")
    if bin(WITNESS_R7_MASK).count("1") != 12 or not survives_k_losses(a7, WITNESS_R7_MASK, 3):
        sys.exit("S'_7 witness failed 3-loss survival at r=7")
    if not survives_k_losses(a8, WITNESS_R7_MASK, 3):
        sys.exit("S'_7 witness failed 3-loss survival at r=8")

    expected = ((6, 11, 37), (7, 12, 51), (8, 12, 65))
    for r, exp_z, exp_mf in expected:
        adj = graph(EXTERIOR_N, EXTERIOR_E, r)
        direct_z, wit = levels(adj, 4)
        fort_z, nmf = fort_opt(adj, 4)
        print(f"k=3 r={r}: direct=({direct_z}, wit={wit}) forts=({fort_z}, #minimal={nmf})")
        if direct_z != exp_z or fort_z != exp_z or nmf != exp_mf:
            sys.exit(f"Mismatch at r={r}: got ({direct_z}, {fort_z}, {nmf}), expected ({exp_z}, {exp_z}, {exp_mf})")

    print("K3_SHARPNESS_PASS")


if __name__ == "__main__":
    main()
