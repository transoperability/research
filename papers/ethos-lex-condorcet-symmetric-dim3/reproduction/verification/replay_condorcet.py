"""Rebuild the two-cycle opposition matrix and certify the 3/8 bound exactly."""
import argparse
import json
from itertools import combinations, permutations
from pathlib import Path

import numpy as np


def opposition_matrix():
    shifts = [tuple(a // 4 * 4 + (a + k) % 4 for a in range(8)) for k in range(4)]
    triples = list(combinations(range(8), 3))
    reps = [t for t in triples if min(tuple(sorted(g[a] for a in t)) for g in shifts) == t]
    choices = [(t, a) for t in reps for a in range(8) if a not in t]
    rankings = [(lead, *tail) for lead in (0, 4)
                for tail in permutations([a for a in range(8) if a != lead])]
    pos = np.argsort(np.array(rankings), axis=1)
    row = []
    for triple, outsider in choices:
        count = np.zeros(len(rankings), dtype=np.int16)
        for g in shifts:
            count += (pos[:, g[outsider], None] < pos[:, [g[a] for a in triple]]).all(axis=1)
        row.append(count)
    matrix = np.unique(np.array(row).T, axis=0).T
    if (len(reps), matrix.shape) != (14, (70, 1490)):
        raise ValueError((len(reps), matrix.shape))
    return matrix


def mask(rows):
    return sum(1 << int(r) for r in rows)


def assignments(matrix):
    # A row, pair or triple with low enough column sum is already a certificate.
    single_ok = matrix.max(axis=1) >= 2
    pairs_bad, triples_bad = [0] * 70, {}
    for i, j in combinations(range(70), 2):
        pair = matrix[i] + matrix[j]
        if pair.max() <= 3:
            pairs_bad[i] |= 1 << j
            pairs_bad[j] |= 1 << i
        else:
            triples_bad[i, j] = mask(np.flatnonzero((matrix + pair).max(axis=1) <= 4))

    def visit(depth, prefix, available):
        if depth == 14:
            yield prefix
            return
        positions = available & (31 << (depth * 5))
        while positions:
            bit = positions & -positions
            positions ^= bit
            row = bit.bit_length() - 1
            banned = pairs_bad[row]
            for prior in prefix:
                banned |= triples_bad[prior, row]
            yield from visit(depth + 1, (*prefix, row), available & ~banned)

    return visit(0, (), mask(np.flatnonzero(single_ok)))


def certifies(weights, rows):
    weights = np.array(weights, dtype=np.int64)
    return (weights.shape == (len(rows),) and weights.min() >= 0 and weights.sum() > 0
            and 2 * (weights @ rows).max() <= 3 * weights.sum())


def build_weights(rows):
    from scipy.optimize import linprog

    dim = len(rows)
    result = linprog(np.zeros(dim), A_ub=rows.T, b_ub=np.full(rows.shape[1], 1.5),
                     A_eq=np.ones((1, dim)), b_eq=[1], bounds=(0, None), method='highs',
                     options={'threads': 1})
    if not result.success:
        raise RuntimeError(result.message)
    for scale in range(1, 129):
        weights = np.rint(result.x * scale).astype(int).tolist()
        if certifies(weights, rows):
            return weights
    raise ValueError(result.x)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--generate', action='store_true')
    args = parser.parse_args()
    matrix = opposition_matrix()
    path = Path(__file__).with_name('condorcet_weights.json')
    if not args.generate and not path.exists():
        path = Path(__file__).resolve().parent.parent / 'certificates' / 'condorcet_weights.json'
    if args.generate:
        data = [{'rows': list(rows), 'weights': build_weights(matrix[list(rows)])}
                for rows in assignments(matrix)]
        with path.open('x') as out:
            json.dump(data, out, separators=(',', ':'))
            out.write('\n')
    data = json.loads(path.read_text())
    exact = {tuple(rec['rows']): rec['weights'] for rec in data}
    count = 0
    for rows in assignments(matrix):
        if rows not in exact or not certifies(exact.pop(rows), matrix[list(rows)]):
            raise ValueError(('independent exact check failed', rows))
        count += 1
    if exact or count != len(data):
        raise ValueError(('unused or duplicate certificates', len(exact), count))
    print(f'14 triple orbits, 70 rows, 1,490 columns, {count} surviving assignments certified')
    print('Every assignment has a nonnegative weighted opposition bound of 3/8')


if __name__ == '__main__':
    main()
