"""Finite support checks for Case III (one active square) of the punctured cube."""
from itertools import product, combinations

L = 'oabcdef'
F = ['obcd', 'oace', 'oabf', 'aef', 'bdf', 'cde', 'def']
faces = [F[0]] + F[3:] + list(L) + [a + b for a, b in combinations(L, 2) if sum(a in f and b in f for f in F) >= 2]


def check(x):
    if not x:
        raise ArithmeticError


R = []
for g in faces:
    for s in product('+-', repeat=len(g)):
        if len(g) == 4 and '-' in s:
            continue
        n = {i for i, j in zip(g, s) if j == '-' and i in F[0]}
        if n and not (n & set('od') and n & set('bc')):
            continue
        R.append(''.join(j + i for i, j in zip(g, s)))

print('faces and signs', len(faces), len(R))


def table(i, s, T):
    t = sorted(r for r in R if i not in r and s in r)
    check(t == sorted(T.split()))
    print(i, s, t)


table('c', '-o', '-o-b')
table('b', '-o', '-o-c')
table('o', '-b', '-b-d -b-d+f -b-d-f')
table('o', '-c', '-c-d -c-d+e -c-d-e')
table('a', '+o', '+o +o+b +o+c +o+b+c+d')
table('b', '+o', '+o +o+a +o-a +o+c')
table('e', '+c', '+o+b+c+d +o+c +c +c+d')
check(all(len(set(r) & set('abc')) <= 1 for r in R if 'o' not in r))
print('conditional product support passed')
