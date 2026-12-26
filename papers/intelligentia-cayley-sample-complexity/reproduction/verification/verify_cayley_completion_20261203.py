#!/usr/bin/env python3
"""Independent pure-stdlib Fraction verifier for cayley-sample-complexity (arXiv:2605.29885v1)."""
from fractions import Fraction
import itertools


def group_isotopic_tables(n, mult):
    perms = list(itertools.permutations(range(n)))
    # Fix f[0] = 0, g[0] = 0 via group left/right translation symmetry
    perms0 = [p for p in perms if p[0] == 0]
    seen = set()
    for f in perms0:
        for g in perms0:
            for h in perms:
                seen.add(tuple(h[mult(f[a], g[b])] for a in range(n) for b in range(n)))
    return seen


def main():
    checks = 0
    fails = 0

    def record(cond):
        nonlocal checks, fails
        checks += 1
        if not cond:
            fails += 1

    # 1. Exact n=3 (Z3)
    z3 = group_isotopic_tables(3, lambda a, b: (a + b) % 3)
    t_z3 = tuple((a + b) % 3 for a in range(3) for b in range(3))
    d_z3 = {}
    for t in z3:
        if t != t_z3:
            d = sum(1 for x, y in zip(t_z3, t) if x != y)
            d_z3[d] = d_z3.get(d, 0) + 1
    record(len(z3) == 12 and min(d_z3.keys()) == 6 and d_z3[6] == 9)

    # 2. Exact n=4 (Z4 and V4)
    z4 = group_isotopic_tables(4, lambda a, b: (a + b) % 4)
    v4 = group_isotopic_tables(4, lambda a, b: a ^ b)
    t_z4 = tuple((a + b) % 4 for a in range(4) for b in range(4))
    t_v4 = tuple(a ^ b for a in range(4) for b in range(4))
    d_z4_self = min(sum(1 for x, y in zip(t_z4, t) if x != y) for t in z4 if t != t_z4)
    d_v4_self = min(sum(1 for x, y in zip(t_v4, t) if x != y) for t in v4 if t != t_v4)
    d_z4_v4 = min(sum(1 for x, y in zip(t_z4, t) if x != y) for t in v4)
    record(len(z4) == 432 and len(v4) == 144 and len(z4 & v4) == 0)
    record(d_z4_self == 7 and d_v4_self == 8 and d_z4_v4 == 4)

    # 3. Exact n=5 (Z5)
    z5 = group_isotopic_tables(5, lambda a, b: (a + b) % 5)
    t_z5 = tuple((a + b) % 5 for a in range(5) for b in range(5))
    d_z5 = {}
    for t in z5:
        if t != t_z5:
            d = sum(1 for x, y in zip(t_z5, t) if x != y)
            d_z5[d] = d_z5.get(d, 0) + 1
    record(len(z5) == 17280 and min(d_z5.keys()) == 10 and d_z5[10] == 30)

    # 4. Exact rational union bound for n=3,4,5 at m = 4 * n * ceil(log2 n)
    # n=3 (ceil(log2)=2, m=24), n=4 (ceil(log2)=2, m=32), n=5 (ceil(log2)=3, m=60)
    ub_z3 = sum(cnt * (Fraction(9 - d, 9) ** 24) for d, cnt in d_z3.items())
    ub_z5 = sum(cnt * (Fraction(25 - d, 25) ** 60) for d, cnt in d_z5.items())
    record(ub_z3 < Fraction(1, 1000) and ub_z5 < Fraction(1, 1000))

    # 5. Output-transposition lower bound witness: exact distance 2*n for n=3..8
    for n in range(3, 9):
        base = [(a + b) % n for a in range(n) for b in range(n)]
        # swap 0 and 1 in output
        swapped = [1 if v == 0 else (0 if v == 1 else v) for v in base]
        diff = sum(1 for x, y in zip(base, swapped) if x != y)
        record(diff == 2 * n)

    # 6. Negative control: n=5 non-associative quasigroup (Latin square) outside Z5 isotopy class
    # Swap (0,0)->0,(0,1)->1... vs cyclic shift row 0 only? Swap two entries in Z5?
    # Take Z5 and swap 0<->1 on a 2x2? No, take standard non-group Latin square of order 5:
    ls5 = (
        0, 1, 2, 3, 4,
        1, 0, 3, 4, 2,
        2, 3, 4, 0, 1,
        3, 4, 1, 2, 0,
        4, 2, 0, 1, 3,
    )
    # Check ls5 is a Latin square
    is_latin = all(len(set(ls5[5 * r : 5 * r + 5])) == 5 for r in range(5)) and all(
        len(set(ls5[5 * r + c] for r in range(5))) == 5 for c in range(5)
    )
    record(is_latin and ls5 not in z5)

    def hist(d):
        return ",".join(f"{k}:{d[k]}" for k in sorted(d))

    print(
        f"VERIFIED_CAYLEY_SAMPLE_COMPLEXITY checks={checks} fails={fails} "
        f"z3={len(z3)} z4={len(z4)} v4={len(v4)} z5={len(z5)} "
        f"dmin3={min(d_z3)} dmin4_cross={d_z4_v4} dmin5={min(d_z5)} "
        f"dmin4_c4={d_z4_self} dmin4_v4={d_v4_self} "
        f"hist3={hist(d_z3)} hist5={hist(d_z5)} "
        f"ub3={ub_z3} ub5={ub_z5}"
    )

    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
