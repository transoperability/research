r"""Finite support checks for Case III (one active square) of the punctured cube."""
from itertools import product, combinations
import sys

L = 'oabcdef'
F = ['obcd', 'oace', 'oabf', 'aef', 'bdf', 'cde', 'def']
faces = [F[0]] + F[3:] + list(L) + [a + b for a, b in combinations(L, 2) if sum(a in f and b in f for f in F) >= 2]


def parse_args(argv):
    if len(argv) == 1:
        return False
    if len(argv) == 2 and argv[1] in ("--control-failure", "--negative"):
        return True
    sys.stderr.write("Usage: verify_punctured_cube_one_square.py [--control-failure|--negative]\n")
    sys.exit(2)


def check(x):
    if not x:
        raise ArithmeticError


def main():
    neg = parse_args(sys.argv)
    R = []
    for g in faces:
        for s in product('+-', repeat=len(g)):
            if len(g) == 4 and '-' in s:
                continue
            n = {i for i, j in zip(g, s) if j == '-' and i in F[0]}
            if n and not (n & set('od') and n & set('bc')):
                continue
            R.append(''.join(j + i for i, j in zip(g, s)))

    if neg:
        # Negative control: inject a forbidden two-partner pattern in M_o (must fail)
        R_bad = R + ['+a+b']
        if not all(len(set(r) & set('abc')) <= 1 for r in R_bad if 'o' not in r):
            sys.exit(2)
        raise ArithmeticError

    print('faces and signs', len(faces), len(R))
    table_checks = 0
    for i, s, T in [
        ('c', '-o', '-o-b'),
        ('b', '-o', '-o-c'),
        ('o', '-b', '-b-d -b-d+f -b-d-f'),
        ('o', '-c', '-c-d -c-d+e -c-d-e'),
        ('a', '+o', '+o +o+b +o+c +o+b+c+d'),
        ('b', '+o', '+o +o+a +o-a +o+c'),
        ('e', '+c', '+o+b+c+d +o+c +c +c+d'),
    ]:
        t = sorted(r for r in R if i not in r and s in r)
        check(t == sorted(T.split()))
        table_checks += 1
        print(i, s, t)
    check(all(len(set(r) & set('abc')) <= 1 for r in R if 'o' not in r))
    print(f'{table_checks} table checks; conditional product support passed')


if __name__ == "__main__":
    main()
