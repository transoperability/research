#!/usr/bin/env python3
"""
Pure-stdlib verification of the 30-word |D_4|>=21 prefilter and 3-orbit classification
of all 15 extremal (n=7, t=4, d_L>=2) ternary pairs (2026-12-01).
"""
import sys
import time
from collections import Counter
from itertools import combinations, permutations, product


def main():
    t0 = time.time()
    alpha = "012"
    words = ["".join(p) for p in product(alpha, repeat=7)]
    short = ["".join(p) for p in product(alpha, repeat=3)]

    def sub(s, w):
        it = iter(w)
        return all(c in it for c in s)

    def d1(w):
        return {w[:i] + w[i + 1 :] for i in range(7)}

    def d4(w):
        return {s for s in short if sub(s, w)}

    balls = {w: d4(w) for w in words}
    heavy = [w for w in words if len(balls[w]) >= 21]
    if len(heavy) != 30 or Counter(len(balls[w]) for w in heavy) != {21: 6, 22: 18, 23: 6}:
        raise SystemExit("FAIL 30-word |D_4|>=21 prefilter")
    elig = [(x, y) for x, y in combinations(heavy, 2) if d1(x).isdisjoint(d1(y))]
    if len(elig) != 291:
        raise SystemExit(f"FAIL eligible count {len(elig)} != 291")
    mx = max(len(balls[x] & balls[y]) for x, y in elig)
    if mx != 21:
        raise SystemExit(f"FAIL max={mx} != 21")
    ext = [(x, y) for x, y in elig if len(balls[x] & balls[y]) == 21]
    if len(ext) != 15:
        raise SystemExit(f"FAIL extremal count {len(ext)} != 15")

    def canon(x, y):
        out = []
        for p in permutations(alpha):
            tab = str.maketrans(alpha, "".join(p))
            a, b = x.translate(tab), y.translate(tab)
            out.append(tuple(sorted((a, b))))
            out.append(tuple(sorted((a[::-1], b[::-1]))))
        return min(out)

    orbits = Counter(canon(*pair) for pair in ext)
    expected = {
        ("0120120", "0210210"): 3,
        ("0120120", "1020102"): 6,
        ("0120102", "1020120"): 6,
    }
    if dict(orbits) != expected:
        raise SystemExit(f"FAIL orbits={dict(orbits)}")
    print("PASS WLF_7_4_ORBITS: 30-word prefilter, max=21, 15 extremal pairs in 3 orbits (3,6,6)")
    if "--timing" in sys.argv:
        print(f"TIMING elapsed={time.time()-t0:.3f}s", file=sys.stderr)


if __name__ == "__main__":
    main()
