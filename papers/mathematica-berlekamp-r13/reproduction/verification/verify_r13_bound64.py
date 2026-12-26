from fractions import Fraction
from itertools import combinations, product
from math import comb
from pathlib import Path
import json

def check(condition, detail):
    if not condition:
        raise ValueError(detail)

def walsh(n, order):
    return Fraction(sum(
        comb(n-order, negatives) *
        sum(comb(order, fixed_negatives) * (-1)**fixed_negatives *
            abs(n-2*(fixed_negatives+negatives))
            for fixed_negatives in range(order+1))
        for negatives in range(n-order+1)
    ), 2**n)

for n in range(9, 102, 4):
    b = Fraction(comb(n-1, (n-1)//2), 2**(n-1))
    check(walsh(n, 0) == n*b, f'constant n={n}')
    check(walsh(n, 2) == b, f'pair n={n}')
    check(walsh(n, 4) == -b/(n-2), f'quartic n={n}')

four_pairs = list(combinations(range(4), 2))
even_graphs = [
    tuple(i in included for i in range(6))
    for size in range(0, 7, 2)
    for included in combinations(range(6), size)
]
for graph in even_graphs:
    optimum = max(sum((1-4*edge) * s[i]*s[j]
                      for (i, j), edge in zip(four_pairs, graph))
                  for s in product((-1, 1), repeat=4))
    check(optimum >= 6, graph)
print(f'Four-coordinate cut score at least 6 on {len(even_graphs)} graphs')

six_pairs = list(combinations(range(6), 2))
four_masks = [sum(1 << j for j, (a,b) in enumerate(six_pairs) if a in s and b in s)
              for s in combinations(range(6),4)]
for graph in range(1 << len(six_pairs)):
    check(any(bin(graph & s).count('1') % 2 == 0 for s in four_masks), graph)
print('Six-coordinate parity check passed on all 32768 graphs')

b = walsh(13, 2)
mean = 13*walsh(13, 0)
pair = mean + 5*b
quartet = mean + 6*b - 13*abs(walsh(13, 4))
check(min(pair, quartet) > 39, 'both branches cross 39')
check((pair, quartet) == (Fraction(40194, 1024), Fraction(40152, 1024)),
      'exact conditional numerators')
print(f'R13 upper certificate: pair={pair}; quartet={quartet}; G13>=41; R13<=64')

_here = Path(__file__).resolve().parent
_cand = [_here / 'alpha_witness_r13.json', _here.parent / 'witnesses' / 'alpha_witness_r13.json']
witness_path = next((q for q in _cand if q.exists()), _cand[0])
witness = json.loads(witness_path.read_text())
rows = [[1 if bit == '0' else -1 for bit in text] for text in witness['matrix']]
check(len(rows) == 13 and all(len(row) == 13 for row in rows), 'shape')
def objective(matrix, y):
    return sum(abs(sum(a*s for a,s in zip(row,y))) for row in matrix)
cube = tuple(product((-1, 1), repeat=13))
score = max(objective(rows, y) for y in cube)
check(score == 45 and (169-score)//2 == 62, 'prior lower witness')
print('Witness reproduced: 8192 sign choices, max 45, R13>=62')
