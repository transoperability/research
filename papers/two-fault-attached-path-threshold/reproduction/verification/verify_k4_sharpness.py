"""Verify the 10-vertex, 11-edge k=4 sharpness witness (e''=17600861462598, Z_4(G_8'')=15, Z_4(G_9'')=Z_4(G_10'')=16)."""
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from indep_check import fort_opt, graph, is_fort


EXTERIOR_N = 10
EXTERIOR_E = 17600861462598
EXPECTED_EDGES = (
    (0, 2), (0, 3), (0, 7),
    (1, 6), (1, 7),
    (2, 5), (2, 6),
    (3, 4), (3, 6),
    (4, 8), (8, 9),
)
WITNESS_R8_MASK = 262012
WITNESS_R9_MASK = 524156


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


def verify_disjoint_fort_partition_r9():
    a9 = graph(EXTERIOR_N, EXTERIOR_E, 9)
    parts = ({2, 3, 4, 5, 8, 9}, {7, 10, 12, 14, 16, 18}, {0, 1, 6, 11, 13, 15, 17})
    masks = [sum(1 << v for v in s) for s in parts]
    if (masks[0] & masks[1]) or (masks[0] & masks[2]) or (masks[1] & masks[2]):
        sys.exit("Disjointness check failed for G''_9 fort partition")
    if (masks[0] | masks[1] | masks[2]) != ((1 << 19) - 1):
        sys.exit("Coverage check failed for G''_9 fort partition")
    for idx, m in enumerate(masks, 1):
        if not is_fort(a9, m):
            sys.exit(f"Partition piece F''_{idx} is not a fort in G''_9")


def main():
    edges = tuple(pair for i, pair in enumerate(combinations(range(EXTERIOR_N), 2)) if (EXTERIOR_E >> i) & 1)
    if edges != EXPECTED_EDGES:
        sys.exit(f"Unexpected edge set for e={EXTERIOR_E}: {edges}")
    if (0, 1) in edges:
        sys.exit("Attachment edge (0,1) should be absent in Q''")

    verify_disjoint_fort_partition_r9()

    a8 = graph(EXTERIOR_N, EXTERIOR_E, 8)
    a9 = graph(EXTERIOR_N, EXTERIOR_E, 9)
    a10 = graph(EXTERIOR_N, EXTERIOR_E, 10)

    if bin(WITNESS_R8_MASK).count("1") != 15 or not survives_k_losses(a8, WITNESS_R8_MASK, 4):
        sys.exit("S''_8 witness failed 4-loss survival")
    if bin(WITNESS_R9_MASK).count("1") != 16 or not survives_k_losses(a9, WITNESS_R9_MASK, 4):
        sys.exit("S''_9 witness failed 4-loss survival at r=9")
    if not survives_k_losses(a10, WITNESS_R9_MASK, 4):
        sys.exit("S''_9 witness failed 4-loss survival at r=10")

    # Negative controls: dropping one seed from optimal witnesses must fail 4-loss survival
    neg_r8 = WITNESS_R8_MASK & ~(1 << 2)
    neg_r9 = WITNESS_R9_MASK & ~(1 << 2)
    if survives_k_losses(a8, neg_r8, 4):
        sys.exit("Negative control failed: 14-seed subset of S''_8 should not survive 4 losses")
    if survives_k_losses(a9, neg_r9, 4):
        sys.exit("Negative control failed: 15-seed subset of S''_9 should not survive 4 losses")

    expected = ((8, 15, 85), (9, 16, 111), (10, 16, 147))
    for r, exp_z, exp_mf in expected:
        adj = graph(EXTERIOR_N, EXTERIOR_E, r)
        fort_z, nmf = fort_opt(adj, 5)
        print(f"k=4 r={r}: forts=({fort_z}, #minimal={nmf})")
        if fort_z != exp_z or nmf != exp_mf:
            sys.exit(f"Mismatch at r={r}: got ({fort_z}, {nmf}), expected ({exp_z}, {exp_mf})")

    print("K4_SHARPNESS_PASS")


if __name__ == "__main__":
    main()
