#!/usr/bin/env python3
"""
Independent solver-free verifier for the permutation game with p = c = 5 (120 codes):
  1. Replays the 163-entry size-one map in perm55_table.csv against all 120 secrets,
     recomputing each black-peg answer directly from secret and question (establishes s <= 6).
  2. Runs an exhaustive bitmask decision-tree search up to depth 5 (by colour-relabelling
     symmetry, the opening question is 01234 without loss of generality) and confirms no
     unlimited-memory strategy wins within 5 questions (establishes u >= 6, hence s = u = 6).
Pure Python standard library integer arithmetic; zero assert statements.
"""

from collections import Counter
from functools import lru_cache
from itertools import permutations
import os
import sys


def popcnt(x):
    return bin(x).count("1")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    csv_path = os.path.join(here, "perm55_table.csv")

    codes = ["".join(p) for p in permutations("01234")]
    code_set = set(codes)
    table = {}

    with open(csv_path, encoding="ascii") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            parts = line.split(",")
            if len(parts) != 3:
                raise ValueError(f"Malformed CSV row: {line}")
            q, k_str, nxt = parts
            k = int(k_str)
            if q not in code_set or nxt not in code_set or k not in (0, 1, 2, 3):
                raise ValueError(f"Illegal entry in CSV row: {line}")
            if (q, k) in table:
                raise ValueError(f"Duplicate (question, answer) key: {(q, k)}")
            table[(q, k)] = nxt

    hist = Counter()
    seen = set()
    for secret in codes:
        q = "01234"
        solved = False
        for depth in range(1, 7):
            k = sum(x == y for x, y in zip(q, secret))
            if k == 5:
                hist[depth] += 1
                solved = True
                break
            if (q, k) not in table:
                raise ValueError(f"Unmapped state ({q}, {k}) for secret {secret}")
            seen.add((q, k))
            q = table[(q, k)]
        if not solved:
            raise ValueError(f"Secret {secret} not solved within 6 questions")

    expected_hist = Counter({1: 1, 2: 1, 3: 5, 4: 19, 5: 70, 6: 24})
    if len(table) != 163 or seen != set(table) or hist != expected_hist:
        raise ValueError(f"Certificate mismatch: len={len(table)}, seen={len(seen)}, hist={hist}")

    # Exhaustive decision-tree lower bound (depth 5 impossible -> u >= 6).
    # A winning guess consumes 1 question and leaves at most 4 nonterminal branches (k = 0..3).
    masks = [
        [sum(1 << j for j, s in enumerate(codes) if sum(a == b for a, b in zip(q, s)) == k)
         for k in range(4)]
        for q in codes
    ]
    cap = [0, 1, 5, 21, 85, 341, 1365]

    @lru_cache(None)
    def can_win(subset, depth):
        n = popcnt(subset)
        if n <= 1:
            return n == 0 or depth >= 1
        if depth <= 1 or n > cap[depth]:
            return False
        for ms in masks:
            parts = [subset & m for m in ms]
            if subset in parts or any(popcnt(t) > cap[depth - 1] for t in parts):
                continue
            if all(can_win(t, depth - 1) for t in sorted(parts, key=popcnt, reverse=True)):
                return True
        return False

    lower_branches = [(k, popcnt(t), can_win(t, 4)) for k, t in enumerate(masks[0])]
    expected_lower = [(0, 44, False), (1, 45, False), (2, 20, True), (3, 10, True)]
    if lower_branches != expected_lower:
        raise ValueError(f"Lower bound mismatch: {lower_branches}")

    sys.stdout.write(
        f"PERM55_PASS entries={len(table)} secrets={sum(hist.values())} "
        f"depth_hist={sorted(hist.items())} lower_4={lower_branches}\n"
    )


if __name__ == "__main__":
    main()
