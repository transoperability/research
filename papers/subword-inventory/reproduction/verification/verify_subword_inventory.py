#!/usr/bin/env python3
"""Exact rational and exhaustive bipartite edge-cover verifier for stem-affix inventories.

Standard library only (fractions.Fraction, itertools, ast, pathlib, sys).
Zero floating-point literals, zero assert statements, zero ast.Div nodes.
"""

import ast
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path
import sys


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(msg)


def is_connected_bipartite(s: int, a: int, edges: set) -> bool:
    if s + a == 0:
        return True
    reached = {0}
    expanding = True
    while expanding:
        before = len(reached)
        for u, v in edges:
            if u in reached or v in reached:
                reached.add(u)
                reached.add(v)
        expanding = len(reached) > before
    return len(reached) == s + a


def check_modeled_200_20() -> None:
    s, a = 200, 20
    surface = s * a
    compositional = s + a
    ratio = Fraction(surface, compositional)
    conn_cov = Fraction(s + a - 1, surface)
    min_cov = Fraction(max(s, a), surface)
    hangul_blocks = 19 * 21 * 28
    hangul_with_empty = Fraction(hangul_blocks, 19 + 21 + 28)

    require(surface == 4000 and compositional == 220, "200x20 count mismatch")
    require(ratio == Fraction(200, 11), f"ratio mismatch: {ratio}")
    require(conn_cov == Fraction(219, 4000), f"conn_cov mismatch: {conn_cov}")
    require(min_cov == Fraction(1, 20), f"min_cov mismatch: {min_cov}")
    require(hangul_blocks == 11172, "Hangul block count mismatch")
    require(hangul_with_empty == Fraction(2793, 17), "Hangul ratio mismatch")
    print("POSITIVE_CONTROL_1_modeled_200_20 PASS")


def check_complete_16_pairs() -> None:
    checked = 0
    for s, a in product(range(1, 5), repeat=2):
        universe = tuple(product(range(s), range(s, s + a)))
        subsets = [set(e) for n in range(1, len(universe) + 1) for e in combinations(universe, n)]
        cover = min(
            len(e)
            for e in subsets
            if len({u for u, _ in e}) == s and len({v for _, v in e}) == a
        )
        tree = min(len(e) for e in subsets if is_connected_bipartite(s, a, e))
        require(cover == max(s, a), f"complete cover mismatch for {(s, a)}: {cover}")
        require(tree == s + a - 1, f"complete tree mismatch for {(s, a)}: {tree}")
        checked += 1
    require(checked == 16, "expected 16 pairs")
    print("POSITIVE_CONTROL_2_complete_16_pairs PASS")


def check_gallai_327_bipartite() -> None:
    count = 0
    for s, a in product(range(1, 4), repeat=2):
        edges = list(product(range(s), range(s, s + a)))
        subsets = [set(e) for n in range(len(edges) + 1) for e in combinations(edges, n)]
        covers = [d for d in subsets if len({x for pair in d for x in pair}) == s + a]
        matchings = [d for d in subsets if len({x for pair in d for x in pair}) == 2 * len(d)]
        for g in covers:
            c = min(len(d) for d in covers if d <= g)
            nu = max(len(d) for d in matchings if d <= g)
            require(c == s + a - nu, f"Gallai mismatch on {(s, a)} {g}: c={c}, nu={nu}")
            count += 1
    require(count == 327, f"expected 327 bipartite graphs, got {count}")
    print("POSITIVE_CONTROL_3_gallai_327_bipartite PASS")


def check_three_by_three_counterexample() -> None:
    s, a = 3, 3
    # Disjoint union of K_{1,2} on {0}x{3,4} and K_{2,1} on {1,2}x{5}
    g_star_union = {(0, 3), (0, 4), (1, 5), (2, 5)}
    subsets = [set(e) for n in range(len(g_star_union) + 1) for e in combinations(g_star_union, n)]
    covers = [d for d in subsets if len({x for pair in d for x in pair}) == s + a]
    matchings = [d for d in subsets if len({x for pair in d for x in pair}) == 2 * len(d)]
    min_cover = min(len(d) for d in covers)
    nu = max(len(d) for d in matchings)
    require(nu == 2 and min_cover == 4, f"3x3 star union mismatch: nu={nu}, c={min_cover}")
    require(not is_connected_bipartite(s, a, g_star_union), "star union must be disconnected")
    print("POSITIVE_CONTROL_4_three_by_three_star_disjoint PASS")

    # NEGATIVE_CONTROL 1: Observing every unit in D = g_star_union does not identify G vs K_{3,3}
    k33 = set(product(range(s), range(s, s + a)))
    require(g_star_union < k33, "g_star_union must be a proper subgraph of K_{3,3}")
    require(len({x for pair in g_star_union for x in pair}) == s + a, "D must expose all 6 units")
    print("NEGATIVE_CONTROL_1_non_identifiability_of_unknown_graph PASS")

    # NEGATIVE_CONTROL 2: Complete K_{3,3} needs only 3 edges whereas g_star_union needs 4
    k33_matchings = [
        set(e)
        for n in range(1, 4)
        for e in combinations(k33, n)
        if len({x for pair in e for x in pair}) == 2 * n
    ]
    nu_k33 = max(len(m) for m in k33_matchings)
    require(s + a - nu_k33 == 3 and min_cover == 4, "3x3 gap check failed")
    print("NEGATIVE_CONTROL_2_complete_versus_partial_gap PASS")

    # NEGATIVE_CONTROL 3: No connected edge cover exists inside g_star_union
    require(not any(is_connected_bipartite(s, a, d) for d in covers), "connected cover impossible")
    print("NEGATIVE_CONTROL_3_non_connected_cover_failure PASS")


def check_hygiene_ast() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        require(not isinstance(node, ast.Assert), "assert statement forbidden")
        require(not isinstance(node, ast.Div), "float division forbidden")
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise RuntimeError(f"float literal forbidden: {node.value}")
    print("HYGIENE_AST_AUDIT PASS")


def main() -> None:
    check_modeled_200_20()
    check_complete_16_pairs()
    check_gallai_327_bipartite()
    check_three_by_three_counterexample()
    check_hygiene_ast()
    print("SUBWORD_INVENTORY_PASS checks=8")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        raise RuntimeError("unexpected CLI arguments")
    main()
