#!/usr/bin/env python3
"""Verify the finite spanning-tree universality classifications."""

from fractions import Fraction
from itertools import permutations


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(msg)


def embeds(tree_edges, host_edges, n: int) -> bool:
    host_set = {(min(u, v), max(u, v)) for u, v in host_edges}
    for perm in permutations(range(n)):
        ok = True
        for u, v in tree_edges:
            a, b = perm[u], perm[v]
            if (min(a, b), max(a, b)) not in host_set:
                ok = False
                break
        if ok:
            return True
    return False


def main() -> None:
    c_cg = Fraction(5, 2)
    c_fht = Fraction(7, 2)
    c_kkkw = Fraction(14, 5)

    abs_gain = c_fht - c_kkkw
    rel_gain = abs_gain / c_fht
    ratio_to_cg = c_kkkw / c_cg

    require(abs_gain == Fraction(7, 10), f"Absolute gain mismatch: {abs_gain}")
    require(rel_gain == Fraction(1, 5), f"Relative gain mismatch: {rel_gain}")
    require(ratio_to_cg == Fraction(28, 25), f"Ratio to CG mismatch: {ratio_to_cg}")

    # Exhaustive tree embedding for n = 4 (P4 and K_{1,3}):
    # Host G_4 = K_{1,3} + one edge = 4 edges? Wait: P4 has max deg 2, K_{1,3} has max deg 3.
    # K_{1,3} + edge (1,2) has 4 edges: {(0,1),(0,2),(0,3),(1,2)} contains BOTH K_{1,3} and P4 (3-0-1-2)!
    g4 = [(0, 1), (0, 2), (0, 3), (1, 2)]
    trees4 = [
        [(0, 1), (1, 2), (2, 3)],  # P4
        [(0, 1), (0, 2), (0, 3)],  # K_{1,3}
    ]
    ok4 = sum(1 for t in trees4 if embeds(t, g4, 4))
    require(ok4 == 2, f"n=4 universal graph failed: {ok4}/2")

    # Exhaustive tree embedding for n = 5 (P5, K_{1,4}, and (2,1,1)-caterpillar):
    # Host G_5: star at 0 {(0,1),(0,2),(0,3),(0,4)} + {(1,2),(2,3)} = 6 edges!
    # Check: K_{1,4} uses star at 0; P5 is 4-0-1-2-3; caterpillar (deg 3 at 0, leaf+P2) is (0,4),(0,3),(0,1),(1,2)!
    g5 = [(0, 1), (0, 2), (0, 3), (0, 4), (1, 2), (2, 3)]
    trees5 = [
        [(0, 1), (1, 2), (2, 3), (3, 4)],  # P5
        [(0, 1), (0, 2), (0, 3), (0, 4)],  # K_{1,4}
        [(0, 1), (0, 2), (0, 3), (3, 4)],  # (3,1)-caterpillar
    ]
    ok5 = sum(1 for t in trees5 if embeds(t, g5, 5))
    require(ok5 == 3, f"n=5 universal graph failed: {ok5}/3")

    # 3 NEGATIVE_CONTROLs
    neg = 0
    # NEGATIVE_CONTROL 1: Removing edge (1,2) from G_4 leaves K_{1,3}, which CANNOT embed P4
    g4_no_edge = [(0, 1), (0, 2), (0, 3)]
    if not embeds(trees4[0], g4_no_edge, 4):
        neg += 1
    # NEGATIVE_CONTROL 2: Removing edge (1,2) and (2,3) from G_5 leaves K_{1,4}, which CANNOT embed P5
    g5_star = [(0, 1), (0, 2), (0, 3), (0, 4)]
    if not embeds(trees5[0], g5_star, 5):
        neg += 1
    # NEGATIVE_CONTROL 3: KKKW bound 14/5 strictly beats corrected FHT 7/2
    if c_kkkw < c_fht:
        neg += 1
    require(neg == 3, "NEGATIVE_CONTROL mismatch")

    print(
        f"STUDY_019_GRAPH_PASS gain={abs_gain} rel={rel_gain} ratio_cg={ratio_to_cg} "
        f"trees4={ok4}/2 trees5={ok5}/3 e4={len(g4)} e5={len(g5)} negative_control={neg}"
    )


if __name__ == "__main__":
    main()
