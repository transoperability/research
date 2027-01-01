r"""Finite sign-orbit and forced-direction checks for Case I (three active squares) of the punctured cube."""
from itertools import product, combinations
import sys

L = 'oabcdef'
F = ['obcd', 'oace', 'oabf', 'aef', 'bdf', 'cde', 'def']
faces = list(F) + list(L) + [a + b for a, b in combinations(L, 2) if sum(a in f and b in f for f in F) >= 2]


def parse_args(argv):
    if len(argv) == 1:
        return False
    if len(argv) == 2 and argv[1] in ("--control-failure", "--negative"):
        return True
    sys.stderr.write("Usage: verify_punctured_cube_signs.py [--control-failure|--negative]\n")
    sys.exit(2)


def check(t):
    if not t:
        raise ValueError("failed")


def rays(S):
    for f in faces:
        for bits in product((1, -1), repeat=len(f)):
            s = dict(zip(f, bits))
            if len(f) == 4 and s != S[F.index(f)]:
                continue
            eq = [{i for i in f if i in g and s[i] != g[i]} for g in S]
            if all(not a or (a & set('odef') and a & set('abc')) for a in eq):
                yield ''.join(('+' if s[i] > 0 else '-') + i for i in f)


def normalize(S):
    t = {i: next(g[i] for g in S if i in g) for i in L}
    return tuple(tuple(g[i] * t[i] for i in f) for g, f in zip(S, F))


def main():
    neg = parse_args(sys.argv)
    alltypes = set()
    survive = set()
    assignment_count = 0
    for bits in product((1, -1), repeat=12):
        assignment_count += 1
        S = [dict(zip(f, bits[4 * j:4 * j + 4])) for j, f in enumerate(F[:3])]
        t = normalize(S)
        alltypes.add(t)
        if all((g['o'] == h['o']) == (g[i] == h[i]) for g, h in combinations(S, 2) for i in set(g) & set(h) - {'o'}):
            survive.add(t)

    if neg:
        # Negative control: test the all-positive-origin orbit expecting both signs on all coordinates (must fail)
        all_pos = [dict.fromkeys(f, 1) for f in F[:3]]
        R_pos = list(rays(all_pos))
        if not all(any(s + i in r for r in R_pos) for i in L for s in '+-'):
            sys.exit(2)
        raise ValueError("negative control unexpectedly passed")

    check((len(faces), assignment_count, len(alltypes), len(survive)) == (26, 4096, 32, 4))
    print(f'{assignment_count} assignments, {len(alltypes)} flip orbits, {len(survive)} pass overlaps')
    for t in sorted(survive):
        S = [dict(zip(f, row)) for f, row in zip(F, t)]
        R = list(rays(S))
        ok = all(any(s + i in r for r in R) for i in L for s in '+-')
        check(ok == (len({g['o'] for g in S}) == 2))
        print(t, 'both signs', ok)

    S = [dict.fromkeys(f, 1) for f in F[:2]] + [dict(zip(F[2], [-1, -1, -1, 1]))]
    R = list(rays(S))
    check(len(R) == 26)
    print('patterns', len(R), R)
    for i, j, r in [
        ('o', 'c', '-c-d-e'),
        ('a', 'o', '-o-c'),
        ('a', 'e', '-c-d-e'),
        ('b', 'd', '-c-d-e'),
        ('c', 'o', '-o-a-b+f'),
        ('d', 'c', '-o-c'),
        ('f', 'o', '-o-c'),
        ('f', 'a', '-a-e'),
        ('f', 'b', '-b-d'),
    ]:
        check([t for t in R if i not in t and '-' + j in t] == [r])
        print('omit', i, 'negative', j, 'requires', r)


if __name__ == "__main__":
    main()
