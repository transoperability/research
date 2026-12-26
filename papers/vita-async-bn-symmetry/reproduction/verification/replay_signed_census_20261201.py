"""Exact comparisons of the three-node predicates and low-order Burnside weights."""
from collections import Counter, defaultdict
from itertools import permutations, product
from math import factorial, prod
import platform


def require(value, details):
    if not value:
        raise AssertionError(details)


def apply(n, perm, flips, state):
    return sum(((state >> perm[i] & 1) ^ (flips >> i & 1)) << i for i in range(n))


def cycle_type(perm, flips):
    todo = set(range(len(perm)))
    result = []
    while todo:
        i = j = min(todo)
        length = parity = 0
        while j in todo:
            todo.remove(j)
            length += 1
            parity ^= flips >> j & 1
            j = perm[j]
        require(j == i, perm)
        result.append((length, parity))
    return tuple(sorted(result))


def multiplicity(n, typ):
    denom = prod(length**count * factorial(count) for (length, _), count in Counter(typ).items())
    return factorial(n) * 2**(n-len(typ)) // denom


def burnside_controls():
    for n in range(1, 5):
        fixed_by_type = defaultdict(list)
        for perm in permutations(range(n)):
            for flips in range(1 << n):
                fixed = sum(apply(n, perm, flips, x) == x for x in range(1 << n))
                fixed_by_type[cycle_type(perm, flips)].append(fixed)
        for typ, fixed in fixed_by_type.items():
            require(len(set(fixed)) == 1 and len(fixed) == multiplicity(n, typ), (n, typ, fixed))
        numerator = sum(multiplicity(n, t)*v[0] for t, v in fixed_by_type.items())
        group = 2**n * factorial(n)
        require(numerator == group, (n, numerator, group))
        print(f'K=0, N={n}: {len(fixed_by_type)} types, weighted numerator {numerator}, one orbit')


def exact_law(weights, g):
    row = [weights[g[x]] for x in range(8)]
    total = sum(row)
    marginals = [sum(row[x] for x in range(8) if x >> i & 1) for i in range(3)]
    return all(row[x]*total**2 == prod(m if x >> i & 1 else total-m for i, m in enumerate(marginals))
               for x in range(8))


def product_controls():
    weights = (1, 2, 3, 6, 5, 10, 15, 30)
    minors = ((0, 3, 1, 2), (0, 5, 1, 4), (0, 6, 2, 4))
    laws = [tuple(prod(p if x >> i & 1 else 100-p for i, p in enumerate(ps)) for x in range(8))
            for ps in ((11, 23, 41), (37, 61, 19))]
    signed = {tuple(apply(3, perm, flips, x) for x in range(8))
              for perm in permutations(range(3)) for flips in range(8)}
    exact_minor, joint = set(), set()
    for g in permutations(range(8)):
        if all(weights[g[a]]*weights[g[b]] == weights[g[c]]*weights[g[d]] for a, b, c, d in minors):
            exact_minor.add(g)
        if all(exact_law(row, g) for row in laws):
            joint.add(g)
    require(exact_minor == joint == signed and len(signed) == 48, 'three survivor sets')
    print('Three-node permutation replay: the exact minor, exact two-law and signed-coordinate survivor sets coincide (48/40320)')


if __name__ == '__main__':
    burnside_controls()
    product_controls()
    print(f'VITA_SIGNED_CENSUS_PASS: {platform.python_implementation()} {platform.python_version()}')
