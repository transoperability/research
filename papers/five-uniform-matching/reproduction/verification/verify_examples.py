#!/usr/bin/env python3
"""Recount the introductory examples and enumerate small projection fibers."""

from collections import Counter
from itertools import combinations
from math import comb

TRIPLE = {1, 2, 3}
EXCEPTION = {4, 5, 6, 7, 8}


def five_sets(n):
    return combinations(range(1, n + 1), 5)


def check_cover(family, n):
    members = [set(edge) for edge in family]
    for triple in combinations(range(1, n + 1), 3):
        if not any(edge.isdisjoint(triple) for edge in members):
            raise ValueError(f"{triple} covers the constructed family on {n} points")


def check_examples():
    for n, ordinary_size, covering_size in (
        (20, 11628, 11628),
        (21, 11781, 11628),
        (22, 14706, 13776),
        (23, 18145, 16781),
    ):
        clique = [edge for edge in five_sets(n) if edge[-1] <= 19]
        triple_cover = [edge for edge in five_sets(n) if not TRIPLE.isdisjoint(edge)]
        if max(len(clique), len(triple_cover)) != ordinary_size:
            raise ValueError(f"Wrong ordinary construction count on {n} points")
        if n <= 21:
            family = clique
            witness = [range(1, 6), range(6, 11), range(11, 16)]
        elif n == 22:
            family = [edge for edge in five_sets(n) if edge[1] <= 7]
            witness = [(1, 2, 8, 9, 10), (3, 4, 11, 12, 13), (5, 6, 14, 15, 16)]
        else:
            family = [edge for edge in triple_cover
                      if TRIPLE.intersection(edge) != {3} or not EXCEPTION.isdisjoint(edge)]
            family.append(tuple(sorted(EXCEPTION)))
            witness = [EXCEPTION, (1, 9, 10, 11, 12), (2, 13, 14, 15, 16)]
        if len(family) != covering_size:
            raise ValueError(f"Wrong covering construction count on {n} points")
        if len(set().union(*witness)) != 15 or any(tuple(sorted(edge)) not in family for edge in witness):
            raise ValueError(f"Missing matching witness on {n} points")
        check_cover(family, n)
        print(f"CONSTRUCTIONS_PASS n={n} ordinary={ordinary_size} without_triple={covering_size}")


def check_fibers():
    board = tuple(five_sets(20))
    checked = 0
    for n in range(20, 25):
        actual = Counter(tuple(min(v, 16 + j) for j, v in enumerate(edge)) for edge in five_sets(n))
        expected = {}
        for edge in board:
            suffix = next((j for j in range(5) if edge[-1-j] != 20-j), 5)
            expected[edge] = comb(n - 20 + suffix, suffix)
        if actual != expected:
            raise ValueError(f"Incorrect projection fiber count on {n} points")
        checked += len(board)
    print(f"FIBERS_PASS boards=5 fibers={checked}")


if __name__ == "__main__":
    check_examples()
    check_fibers()
