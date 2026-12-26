#!/usr/bin/env python3
"""Check a shifted-family branching certificate using only exact integers."""

from functools import lru_cache
from itertools import combinations
from math import comb
from pathlib import Path
import sys


def vertex_mask(vertices):
    return sum(1 << (v - 1) for v in vertices)


def check(path, expected):
    with Path(path).open(encoding="ascii") as stream:
        header = tuple(map(int, stream.readline().split()))
        if header != expected:
            raise ValueError(f"Wrong problem in {path}")
        n, k, quota, bound, *forced = header
        candidates = [
            edge for edge in combinations(range(1, n + 1), k)
            if any(v < quota * j for j, v in enumerate(edge, 1))
        ]
        ids = {vertex_mask(edge): i for i, edge in enumerate(candidates)}
        board_mask = (1 << (quota * k)) - 1
        parsed = 0

        # A cone is an intersection of cumulative masks, one per coordinate.
        # Required edges are only consulted on the partition ground set.
        width = (len(candidates) + 7) // 8
        positions = [[bytearray(width) for _ in range(n + 1)] for _ in range(k)]
        on_board = bytearray(width)
        for index, edge in enumerate(candidates):
            byte, bit = divmod(index, 8)
            flag = 1 << bit
            for coordinate, value in enumerate(edge):
                positions[coordinate][value][byte] |= flag
            if edge[-1] <= quota * k:
                on_board[byte] |= flag
        all_edges = (1 << len(candidates)) - 1
        board_edges = int.from_bytes(on_board, "little")
        lower_masks = []
        upper_masks = []
        for groups in positions:
            exact = [int.from_bytes(group, "little") for group in groups]
            lower = [0] * (n + 2)
            upper = [0] * (n + 2)
            for value in range(1, n + 1):
                lower[value] = lower[value - 1] | exact[value]
            for value in range(n, 0, -1):
                upper[value] = upper[value + 1] | exact[value]
            lower_masks.append(lower)
            upper_masks.append(upper)

        @lru_cache(maxsize=None)
        def cones(edge_id):
            higher = all_edges
            lower = board_edges
            for coordinate, value in enumerate(candidates[edge_id]):
                higher &= upper_masks[coordinate][value]
                lower &= lower_masks[coordinate][value]
            return higher, lower

        def visit(allowed, required):
            nonlocal parsed
            size = bin(allowed).count("1")
            if size <= bound:
                return
            line = stream.readline()
            if not line:
                raise ValueError(f"Missing partition after witness {parsed}")
            parsed += 1
            matching = list(map(int, line.split()))
            if len(matching) != quota:
                raise ValueError(f"Wrong matching size at witness {parsed}")
            union = 0
            for edge in matching:
                if edge not in ids or edge & union or edge & ~board_mask:
                    raise ValueError(f"Invalid partition at witness {parsed}")
                if not (allowed & (1 << ids[edge])):
                    raise ValueError(f"Unavailable member at witness {parsed}")
                union |= edge
            if union != board_mask:
                raise ValueError(f"Not a partition at witness {parsed}")
            for edge in matching:
                higher, lower = cones(ids[edge])
                if not (required & higher):
                    visit(allowed & ~higher, required)
                required |= lower

        required = 0
        for edge in forced:
            if edge not in ids or edge & ~board_mask:
                raise ValueError("Invalid forced edge")
            required |= cones(ids[edge])[1]
        visit(all_edges, required)
        if stream.read().strip():
            raise ValueError("Unused certificate records")
        return parsed


def verify_all(root):
    for rank, bound in ((2, 57), (3, 514), (4, 2925), (5, 11781)):
        expected = comb(21, rank) - comb(18, rank)
        if bound != expected:
            raise ValueError("Example count mismatch")
        nodes = check(root / f"rank{rank}.cert", (21, rank, 4, bound))
        print(f"EXACT_SHIFTED_CERT_PASS n=21 rank={rank} quota=4 bound={bound} witnesses={nodes}")
    edge = vertex_mask(range(4, 9))
    nodes = check(root / "rank5_equality.cert", (21, 5, 4, 11780, edge))
    print(f"EXACT_EQUALITY_CERT_PASS n=21 rank=5 quota=4 forced={edge} bound=11780 witnesses={nodes}")


if __name__ == "__main__":
    verify_all(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1] / "certificates/unit")
