"""Replay graph entropy lower bounds and ideal decompositions in exact arithmetic."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import json
import math


def verify(record):
    n = record['n']
    edges = {tuple(sorted(edge)) for edge in record['edges']}
    low, high = Fraction(record['lower']), Fraction(record['own_upper'])
    coefficients = defaultdict(Fraction)
    bound = Fraction()

    def qualified(a):
        return int(any(a >> i & 1 and a >> j & 1 for i,j in edges))

    for (kind, *args), value in record['dual']:
        w = Fraction(value)
        if w <= 0:
            raise ValueError('invalid dual multiplier')
        if kind == 'cap':
            i, = args
            if not 0 <= i < n:
                raise ValueError('invalid singleton index')
            coefficients['t'] += w
            coefficients[1 << i] -= w
            continue
        base, i, *rest = args
        if not 0 <= i < n or not 0 <= base < (1 << n) or base >> i & 1:
            raise ValueError('invalid index')
        a = base | (1 << i)
        if kind == 'mono':
            coefficients[a] += w
            coefficients[base] -= w
            bound += w * (qualified(a) - qualified(base))
        elif kind == 'submod':
            j, = rest
            if not i < j < n or base >> j & 1:
                raise ValueError('invalid second index')
            b = base | (1 << j)
            coefficients[a] += w
            coefficients[b] += w
            coefficients[base] -= w
            coefficients[a | b] -= w
            bound += w * max(0, qualified(a) + qualified(b) - qualified(base) - qualified(a | b))
        else:
            raise ValueError('unknown dual row')
    coefficients.pop(0, None)
    if {a:w for a,w in coefficients.items() if w} != {'t':1} or bound != low:
        raise ValueError('wrong dual sum')

    edge_load = defaultdict(Fraction)
    vertex_load = defaultdict(Fraction)
    for mask, raw_edges, value in record['cover']:
        w = Fraction(value)
        block_edges = {tuple(edge) for edge in raw_edges}
        vertices = [i for i in range(n) if mask >> i & 1]
        possible = set(combinations(vertices,2))
        if w <= 0 or not block_edges or not block_edges <= edges & possible:
            raise ValueError('invalid block')
        if any(sum(edge in block_edges for edge in combinations(triple,2)) == 1
               for triple in combinations(vertices,3)):
            raise ValueError('block is not complete multipartite')
        for edge in block_edges:
            edge_load[edge] += w
        for i in vertices:
            vertex_load[i] += w
    if any(edge_load[edge] < 1 for edge in edges) or max(vertex_load.values()) > high:
        raise ValueError('decomposition does not attain the bound')
    if low > high:
        raise ValueError('inconsistent result')
    print(record['id'], low, high, 'PASS')


def check_lean_inputs(record):
    proof = (Path(__file__).resolve().parents[1] / 'certificates/GraphEntropyDual.lean').read_text()
    label = record['id'].split('-')[1]
    scale = math.lcm(*(Fraction(w).denominator for _, w in record['dual']))
    edges = ', '.join(f'({i}, {j})' for i, j in record['edges'])
    rows = []
    for (kind, *args), weight in record['dual']:
        scaled = int(scale * Fraction(weight))
        indices = ' '.join(map(str, args))
        rows.append(f'  .{kind} {indices} {scaled}')
    expected_edges = f'def edges{label} : List (Nat × Nat) := [{edges}]'
    expected_rows = f'def rows{label} : List Inequality := [\n' + ',\n'.join(rows) + ']'
    expected_theorem = f'theorem dual{label} : check edges{label} rows{label} {scale} {int(scale * Fraction(record["lower"]))} = true'
    if not all(proof.count(part) == 1 for part in (expected_edges, expected_rows, expected_theorem)):
        raise ValueError(f'{label}: Lean inputs differ from the JSON certificate')


if __name__ == '__main__':
    data = json.loads(Path(__file__).with_name('certificates.json').read_text())
    expected = {
        'DS-62': 'ab af ag bc cd cf ef fg',
        'DS-68': 'ab af ag bc be cd df ef',
    }
    if len(data) != len(expected) or set(expected) != {r['id'] for r in data}:
        raise ValueError('wrong graph roster')
    for record in data:
        edges = {tuple(ord(c)-ord('a') for c in edge) for edge in expected[record['id']].split()}
        if record['n'] != 7 or {tuple(e) for e in record['edges']} != edges:
            raise ValueError('incorrect graph')
        if record['lower'] != '7/4' or record['own_upper'] != '7/4':
            raise ValueError('incorrect endpoint')
    for record in data:
        verify(record)
        check_lean_inputs(record)
    print("GraphEntropyDual inputs match both JSON certificates PASS")
