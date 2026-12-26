#!/usr/bin/env python3
"""
Standalone pure-stdlib exhaustive verification of Wang-Li-Fu (arXiv:2509.24237v1) Theorem 4
ternary boundary cells n >= max(6, floor(3t/2) + 1) for t in {2, 3, 4, 5}.
Verifies:
  (n=6,t=2)=6, (7,2)=6, (6,3)=14, (7,3)=20, (7,4)=21 (!= M_1(7,4)=20), (8,4)=40, (8,5)=26.
"""
import sys
import time
from itertools import combinations, product


def d_ball(s, t):
    n = len(s)
    if t > n:
        return set()
    return {"".join(s[i] for i in idxs) for idxs in combinations(range(n), n - t)}


def exact_n3(n, t):
    strs = ["".join(map(str, p)) for p in product("012", repeat=n)]
    d1 = [d_ball(s, 1) for s in strs]
    dt = [d_ball(s, t) for s in strs]
    best = -1
    wit = None
    for i, x in enumerate(strs):
        if x[0] != "0":
            continue
        for j in range(i + 1, len(strs)):
            if d1[i].isdisjoint(d1[j]):
                inter = len(dt[i] & dt[j])
                if inter > best:
                    best = inter
                    wit = (x, strs[j])
    return best, wit


def m1_formula(n, t):
    if t == 2:
        return 6
    if t == 3:
        return 6 * n - 22
    if t == 4:
        return 3 * n * n - 25 * n + 48
    if t == 5:
        return n**3 - 14 * n**2 + 55 * n - 30
    raise ValueError(t)


def main():
    t0 = time.time()
    cells = [(6, 2), (7, 2), (6, 3), (7, 3), (7, 4), (8, 4), (8, 5)]
    expected = {(6, 2): 6, (7, 2): 6, (6, 3): 14, (7, 3): 20, (7, 4): 21, (8, 4): 40, (8, 5): 26}
    for n, t in cells:
        ex, wit = exact_n3(n, t)
        m1 = m1_formula(n, t)
        if ex != expected[(n, t)]:
            raise SystemExit(f"FAIL mismatch at (n={n},t={t}): got {ex}, expected {expected[(n,t)]}")
        print(f"CELL n={n} t={t}: exact_N3={ex} M1={m1} match={ex==m1} wit={wit}")

    # Direct witness verification for (7,4): (0120102, 1020120)
    x, y = "0120102", "1020120"
    if not d_ball(x, 1).isdisjoint(d_ball(y, 1)):
        raise SystemExit("FAIL witness d_L>=2")
    if len(d_ball(x, 4) & d_ball(y, 4)) != 21:
        raise SystemExit("FAIL witness |D_4 cap D_4| != 21")
    print("PASS WLF_BOUNDARY_21: exact N_3(7,2,4)=21 != M_1(7,4)=20; other 6 boundary cells match M_1")
    print("WLF_BOUNDARY_PASS")
    if "--timing" in sys.argv:
        print(f"TIMING elapsed={time.time()-t0:.2f}s", file=sys.stderr)


if __name__ == "__main__":
    main()
