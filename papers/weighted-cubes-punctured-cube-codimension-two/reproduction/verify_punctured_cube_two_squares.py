"""Finite support checks for Case II (two active squares) of the punctured cube."""
from itertools import product, combinations

L = 'oabcdef'
F = ['obcd', 'oace', 'oabf', 'aef', 'bdf', 'cde', 'def']
faces = [g for g in F if g != 'oabf'] + list(L) + [a + b for a, b in combinations(L, 2) if sum(a in f and b in f for f in F) >= 2]


def check(p):
    if not p:
        raise ArithmeticError


def patterns(sign):
    S = [dict.fromkeys(F[0], 1), dict(zip(F[1], [sign, 1, sign, 1]))]
    for f in faces:
        for bits in product((1, -1), repeat=len(f)):
            v = dict(zip(f, bits))
            if len(f) == 4 and v != S[F.index(f)]:
                continue
            eq = [{i for i in f if i in g and v[i] != g[i]} for g in S]
            if all(not a or (a & set('odef') and a & set('abc')) for a in eq):
                yield ''.join(('+' if v[i] > 0 else '-') + i for i in f)


def sel(R, i, s):
    return sorted(r for r in R if i not in r and s in r)


check(len(faces) == 25)
check(not sel(list(patterns(1)), 'c', '-o'))
print('same signs: omit c, no negative o')
R = list(patterns(-1))
print('opposite signs', len(R))
for i, s, T in [
    ('c', '+o', ['+o-a']),
    ('c', '-o', ['-o-b']),
    ('e', '+a', ['+a', '+a+f', '+a-f']),
    ('e', '-c', ['-c-d', '-o-c']),
    ('a', '+o', ['+o+b+c+d', '+o+c']),
]:
    check(sel(R, i, s) == sorted(T))
    print('omit', i, s, sel(R, i, s))
print('finite support checks passed')
