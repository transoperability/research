"""Finite support, determinant, and signed-coefficient checks for Case IV (no active squares)."""
from itertools import combinations, product


def check(x):
    if not x:
        raise ArithmeticError


def det(a, b, c):
    return sum(a[i] * (b[(i + 1) % 3] * c[(i + 2) % 3] - b[(i + 2) % 3] * c[(i + 1) % 3]) for i in range(3))


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def mul(k, a):
    return tuple(k * x for x in a)


H = [(0, -1, -1), (-1, 0, -1), (-1, -1, 0)]
E = (1, 1, 1)
L = 'oabcdef'
F = ['obcd', 'oace', 'oabf', 'aef', 'bdf', 'cde', 'def']
faces = F[3:] + list(L) + [a + b for a, b in combinations(L, 2) if sum(a in g and b in g for g in F) >= 2]
check(len(faces) == 23)
check(all(len(set(g) & set('abc')) <= 1 for g in faces))
check(all(not ('o' in g and set(g) & set('def')) for g in faces))

sets = [set(j) for i in (2, 3) for j in combinations(range(3), i)]
for I, J in product(sets, repeat=2):
    check(I & J and (len(I & J) > 1 or len(I) == 2))

for i, j in combinations(range(3), 2):
    check(abs(det(E, H[i], H[j])) == 1)
    for w in product(range(-2, 3), repeat=3):
        for a, b in product(range(1, 5), repeat=2):
            check(det(w, add(w, mul(2 * a, H[i])), add(w, mul(2 * b, H[j]))) == 4 * a * b * det(w, H[i], H[j]))

for h in H:
    for a, b in product([i for i in range(-8, 9) if i], repeat=2):
        rhs = add(mul(2 * b, E), mul(b * abs(a) - a * abs(b), h))
        check(any(rhs))
        if a + b:
            lhs = add(mul(b, add(mul(2 * (a + b), E), mul(-1, rhs))), mul(b * abs(a) * (a + b), h))
            check(lhs == mul(a, add(rhs, mul(abs(b) * (a + b), h))))

print('23 supports, 16 partner pairs, 6000 determinant tests, 768 signed coefficient tests passed')
