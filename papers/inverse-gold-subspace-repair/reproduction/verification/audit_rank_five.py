"""Enumerate binary rank-five spaces in F4^4 using reduced row-echelon bases."""

from collections import Counter
from itertools import combinations


def binary_bases(columns, rank):
    for pivots in combinations(range(columns), rank):
        base = [1 << p for p in pivots]
        free = [c for c in range(columns) if c not in pivots]
        slots = [(i, 1 << c) for i, p in enumerate(pivots) for c in free if c > p]
        for mask in range(1 << len(slots)):
            rows = base.copy()
            for j, (row, bit) in enumerate(slots):
                if mask >> j & 1:
                    rows[row] |= bit
            yield rows


def main():
    times_omega = (0, 2, 3, 1)
    omega = [
        sum(times_omega[(word >> i) & 3] << i for i in range(0, 8, 2))
        for word in range(256)
    ]
    cores = Counter()
    for basis in binary_bases(8, 5):
        points = [0]
        for vector in basis:
            points += [point ^ vector for point in points]
        membership = set(points)
        cores[sum(omega[point] in membership for point in points)] += 1
    if cores != {4: 91_800, 16: 5_355}:
        raise SystemExit(f"Unexpected core-size counts: {cores}")
    print("RREF_PASS: 97155 spaces; core size 4: 91800; core size 16: 5355")


if __name__ == "__main__":
    main()
