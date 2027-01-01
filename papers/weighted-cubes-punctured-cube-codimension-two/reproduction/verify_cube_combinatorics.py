r"""Finite combinatorial checks for full m-cubes (m = 3..7). No claim to formalize the geometric lemmas."""
from itertools import combinations as comb
from fractions import Fraction as Q
import sys


def check(c):
    if not c:
        raise ArithmeticError


def parse_args(argv):
    if len(argv) == 1:
        return False
    if len(argv) == 2 and argv[1] in ("--control-failure", "--negative"):
        return True
    sys.stderr.write("Usage: verify_cube_combinatorics.py [--control-failure|--negative]\n")
    sys.exit(2)


def rank(rows):
    piv = {}
    for r in rows:
        while r:
            i = min(r)
            if i not in piv:
                piv[i] = {j: Q(x, r[i]) for j, x in r.items()}
                break
            q = r[i]
            for j, x in piv[i].items():
                r[j] = r.get(j, 0) - q * x
                if r[j] == 0:
                    del r[j]
    return len(piv)


def main():
    neg = parse_args(sys.argv)
    for m in range(3, 8):
        n = 2 ** m
        B = set(range(n))
        facets = [{x for x in B if x >> k & 1 == c} for k in range(m) for c in range(2)]

        def square(x, a, b):
            return {x, x ^ (1 << a), x ^ (1 << b), x ^ (1 << a) ^ (1 << b)}

        squares = {tuple(sorted(square(x, a, b))) for x in B for a, b in comb(range(m), 2)}
        ker_rank = rank([{x: (-1) ** bin(x).count("1") for x in s} for s in squares])
        check(ker_rank == n - m - 1)
        for s in squares:
            check(set.union(*(F for F in facets if F.isdisjoint(s))) == B - set(s))
        edge_count = 0
        for x in B:
            for k in range(m):
                y = x ^ (1 << k)
                if x < y:
                    edge_count += 1
                common = [F for F in facets if x not in F and y not in F]
                check(len(common) == m - 1 and set.union(*common) == B - {x, y})
                A, = [F for F in facets if x in F and y not in F]
                C, = [F for F in facets if y in F and x not in F]
                check(A.isdisjoint(C))
                for a, b in comb([i for i in range(m) if i != k], 2):
                    check(A & square(x, a, k) == {x, x ^ (1 << a)})
                    check(A & square(x, b, k) == {x, x ^ (1 << b)})
        pairs = list(comb(range(m), 2))
        links = [{i: 1, j: -1} for i, j in comb(range(len(pairs)), 2) if set(pairs[i]) & set(pairs[j])]
        if neg:
            links = [r for r in links if 0 not in r]
        if rank(links) != len(pairs) - 1:
            sys.exit(2)
        print('m', m, 'n', n, 'edges', edge_count, 'squares', len(squares), 'kernel', ker_rank, 'PASS')


if __name__ == "__main__":
    main()
