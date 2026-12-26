#!/usr/bin/env python3
"""Independent pure-stdlib check of the Klein-four intercalate census (Appendix C, order-4 bound).

Enumerates the twelve intercalates of the V4 table, switches their two symbols, confirms every
result is a Z4 isotope at distance 4, and counts the pairwise intersections of the changed-cell
supports. Prints a single summary line with the exact two-term inclusion-exclusion bound.
"""
import itertools
from fractions import Fraction

N = 4
BASE = [a ^ b for a in range(N) for b in range(N)]


def isotopes(n, mult):
    perms = list(itertools.permutations(range(n)))
    perms0 = [p for p in perms if p[0] == 0]
    seen = set()
    for f in perms0:
        for g in perms0:
            for h in perms:
                seen.add(tuple(h[mult(f[a], g[b])] for a in range(n) for b in range(n)))
    return seen


def main():
    z4 = isotopes(4, lambda a, b: (a + b) % 4)
    entries = []
    for delta in (1, 2, 3):
        pairs = [p for p in itertools.combinations(range(4), 2) if p[0] ^ p[1] == delta]
        for (r1, r2) in pairs:
            for (c1, c2) in pairs:
                cells = [r1 * 4 + c1, r1 * 4 + c2, r2 * 4 + c1, r2 * 4 + c2]
                values = {BASE[i] for i in cells}
                if len(values) != 2:
                    raise SystemExit("not an intercalate: %r" % (cells,))
                v1, v2 = sorted(values)
                table = list(BASE)
                for i in cells:
                    table[i] = v2 if BASE[i] == v1 else v1
                table = tuple(table)
                distance = sum(1 for x, y in zip(BASE, table) if x != y)
                changed = frozenset(i for i in range(16) if table[i] != BASE[i])
                entries.append((table, distance, changed))

    tables = {e[0] for e in entries}
    distances = {e[1] for e in entries}
    in_class = sum(1 for e in entries if e[0] in z4)
    intersections = [len(p[2] & q[2]) for p, q in itertools.combinations(entries, 2)]
    unions = [len(p[2] | q[2]) for p, q in itertools.combinations(entries, 2)]
    bound = 12 * Fraction(3, 4) ** 32 - 66 * Fraction(9, 16) ** 32
    tight = 12 * Fraction(3, 4) ** 32 - (
        18 * Fraction(1, 2) ** 32 + 48 * Fraction(9, 16) ** 32
    )
    checks = 0
    fails = 0

    def record(cond):
        nonlocal checks, fails
        checks += 1
        if not cond:
            fails += 1

    record(len(entries) == 12 and len(tables) == 12)
    record(distances == {4} and in_class == 12)
    record(intersections.count(0) == 18 and intersections.count(1) == 48 and intersections.count(2) == 0)
    record(min(unions) >= 7)
    record(bound > Fraction(1, 1000))

    print(
        "KLEIN_INTERCALATES checks=%d fails=%d count=%d distinct=%d dmin=%d z4_isotopes=%d "
        "pairs=%d disjoint=%d meet1=%d meet2=%d union_min=%d bound=%s tight=%s value=%.8f"
        % (
            checks,
            fails,
            len(entries),
            len(tables),
            min(distances) if distances else 0,
            in_class,
            len(intersections),
            intersections.count(0),
            intersections.count(1),
            intersections.count(2),
            min(unions),
            bound,
            tight,
            float(bound),
        )
    )

    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
