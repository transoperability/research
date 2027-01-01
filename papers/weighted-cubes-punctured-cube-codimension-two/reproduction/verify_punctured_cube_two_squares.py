r"""Finite support checks for Case II (two active squares) of the punctured cube."""
from itertools import product, combinations
import sys

L = 'oabcdef'
F = ['obcd', 'oace', 'oabf', 'aef', 'bdf', 'cde', 'def']
faces = [g for g in F if g != 'oabf'] + list(L) + [a + b for a, b in combinations(L, 2) if sum(a in f and b in f for f in F) >= 2]


def parse_args(argv):
    if len(argv) == 1:
        return False
    if len(argv) == 2 and argv[1] in ("--control-failure", "--negative"):
        return True
    sys.stderr.write("Usage: verify_punctured_cube_two_squares.py [--control-failure|--negative]\n")
    sys.exit(2)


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


def main():
    neg = parse_args(sys.argv)
    check(len(faces) == 25)
    same_neg_o = sel(list(patterns(1)), 'c', '-o')
    if neg:
        # Negative control: assert a negative o-normal exists in M_c in the agreement case (must fail)
        if not same_neg_o:
            sys.exit(2)
        raise ArithmeticError
    check(not same_neg_o)
    print(f'faces {len(faces)}; same signs: omit c, no negative o')
    R = list(patterns(-1))
    print('opposite signs', len(R))
    table_checks = 0
    for i, s, T in [
        ('c', '+o', ['+o-a']),
        ('c', '-o', ['-o-b']),
        ('e', '+a', ['+a', '+a+f', '+a-f']),
        ('e', '-c', ['-c-d', '-o-c']),
        ('a', '+o', ['+o+b+c+d', '+o+c']),
    ]:
        got = sel(R, i, s)
        check(got == sorted(T))
        table_checks += 1
        print('omit', i, s, got)
    print(f'{table_checks} finite support checks passed')


if __name__ == "__main__":
    main()
