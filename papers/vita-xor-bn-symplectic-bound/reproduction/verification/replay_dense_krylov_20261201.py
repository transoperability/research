"""Verify the twenty directed witnesses with dense row elimination over F_2."""
import argparse
import json
from pathlib import Path


def rank_over_f2(matrix):
    rows = [row[:] for row in matrix]
    pivot = 0
    for col in range(len(rows[0])):
        found = next((r for r in range(pivot, len(rows)) if rows[r][col]), None)
        if found is None:
            continue
        rows[pivot], rows[found] = rows[found], rows[pivot]
        for r in range(pivot + 1, len(rows)):
            if rows[r][col]:
                rows[r] = [a ^ b for a, b in zip(rows[r], rows[pivot])]
        pivot += 1
        if pivot == len(rows):
            break
    return pivot


def check(records):
    if [rec['n'] for rec in records] != list(range(6, 26)):
        raise ValueError('Expected one witness for every order from 6 through 25')
    for rec in records:
        n, driver, matrix = rec['n'], rec['driver_node'], rec['matrix']
        if len(matrix) != n or any(len(row) != n for row in matrix) or not 0 <= driver < n:
            raise ValueError((n, 'dimension or driver'))
        if any(v not in (0, 1) for row in matrix for v in row):
            raise ValueError((n, 'nonbinary entry'))
        if any(sum(row) != 5 for row in matrix) or any(sum(col) != 5 for col in zip(*matrix)):
            raise ValueError((n, 'row or column weight'))
        vector = [int(i == driver) for i in range(n)]
        columns = []
        for _ in range(n):
            columns.append(vector)
            vector = [sum(a * v for a, v in zip(row, vector)) % 2 for row in matrix]
        actual = rank_over_f2([list(row) for row in zip(*columns)])
        if actual != n:
            raise ValueError((n, actual))
    print('VITA_DENSE_PASS: 20 orders, exact full Krylov rank over F_2')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    default = Path(__file__).resolve().parents[1] / 'witnesses' / 'vita_5_5_witnesses.json'
    parser.add_argument('input', type=Path, nargs='?', default=default)
    args = parser.parse_args()
    check(json.loads(args.input.read_text()))
