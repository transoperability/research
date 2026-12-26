"""Replay the normalized search by checking newly formed xor subsets."""
from itertools import combinations

from pathlib import Path
from runpy import run_path

valid_cycle = run_path(str(Path(__file__).with_name("verify.py")))["valid_cycle"]


def count_prefixes(redundancy, target):
    counts = [0] * (target + 1)
    accepted = [0] * (target + 1)

    def walk(columns, span_size):
        n = len(columns)
        counts[n] += 1
        if n >= 4 and valid_cycle(columns):
            accepted[n] += 1
        if n == target:
            return
        forbidden = set(columns)
        forbidden.update(x ^ y for x, y in combinations(columns, 2))
        for i, j, k in combinations(range(n), 3):
            if j == i + 1 or k == j + 1 or k == n - 1:
                forbidden.add(columns[i] ^ columns[j] ^ columns[k])
        ceiling = min(span_size, (1 << redundancy) - 1)
        for value in range(1, ceiling + 1):
            if value not in forbidden:
                new_span = 2 * span_size if value == span_size else span_size
                walk((*columns, value), new_span)

    walk((1, 2, 4, 8), 16)
    return counts, accepted


def main():
    witness = (1, 2, 4, 8, 15, 16, 32, 26, 37, 51, 46, 57)
    if not valid_cycle(witness):
        raise ValueError("length-12 witness rejected")
    counts, accepted = count_prefixes(6, 13)
    if counts[4:] != [1, 2, 8, 33, 378, 1709, 3726, 1208, 900, 0]:
        raise ValueError(f"path counts diverged: {counts[4:]}")
    if accepted[12] != 900:
        raise ValueError(f"length-12 cycle count diverged: {accepted[12]}")
    print("r=6: length-12 witness PASS; no path prefix of length 13")
    print("lengths 4..13, path counts:", counts[4:])
    print("lengths 4..13, cycle counts:", accepted[4:])


if __name__ == "__main__":
    main()
