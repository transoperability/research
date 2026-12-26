#!/usr/bin/env python3
"""Standalone exact verifier for sequence reconstruction under deletion channels (arXiv:2509.24237v1).

Verifies:
1. Positive controls q=3 (n=5..7, t=2,3) matching M1(n,t) and exhaustive d_L >= 2 max.
2. Exhaustive DNA (q=4) maximum N_4(n,2,t) over all 4^n pairs with D_1(x)&D_1(y)=empty for n=5,6,7 (t=2..min(5,n-1)).
3. Conjecture 1 refutation across ALL q=4 (n=6..15, t=2..7) and q=5 (n=10,12, t=4..6):
   verifies D_1 disjointness (d_L >= 2) and exact intersection cardinalities matching witnesses/vita_seq_recon_witnesses.json.
"""
from collections import Counter
from itertools import combinations, product
import json
import pathlib
import sys
import time


def require(cond, msg):
    if not cond:
        raise RuntimeError(msg)

ROOT = pathlib.Path(__file__).resolve().parent.parent


def del_ball(word, t):
    n = len(word)
    if t == 0:
        return (word,)
    if t > n or t < 0:
        return ()
    seen = set()
    for idxs in combinations(range(n), n - t):
        seen.add(tuple(word[i] for i in idxs))
    return tuple(seen)


def common_cnt(x, y, t):
    # Verify d_L(x, y) >= 2 via empty 1-deletion intersection
    require(not (set(del_ball(x, 1)) & set(del_ball(y, 1))), f"d_L < 2 for {x} vs {y}")
    return len(set(del_ball(x, t)) & set(del_ball(y, t)))


def is_canonical(word):
    nxt = 0
    for c in word:
        if c > nxt:
            return False
        if c == nxt:
            nxt += 1
    return True


def exhaustive_max(q, n, t_list):
    words = list(product(range(q), repeat=n))
    d1 = [frozenset(del_ball(w, 1)) for w in words]
    canons = [i for i, w in enumerate(words) if is_canonical(w)]
    out = {}
    for t in t_list:
        owners = {}
        dt = [del_ball(w, t) for w in words]
        for i, subs in enumerate(dt):
            for s in subs:
                owners.setdefault(s, []).append(i)
        best = -1
        for xi in canons:
            cnt = Counter()
            for s in dt[xi]:
                for yi in owners[s]:
                    if yi > xi or not is_canonical(words[yi]):
                        cnt[yi] += 1
            for yi, val in cnt.items():
                if val > best and not (d1[xi] & d1[yi]):
                    best = val
        out[t] = best
    return out


def conj1_pair(q, n):
    w = tuple((i + 1) % q for i in range(1, n - 4))
    return (0, 1, 2, 0, 1) + w, (1, 0, 2, 1, 0) + w


def rev_pair(q, n):
    w = tuple((q - 1 - (i % q)) for i in range(n - 5))
    return (0, 1, 2, 0, 1) + w, (1, 0, 2, 1, 0) + w


def double_swap_q4_pair(n):
    w = tuple((i + 2) % 4 for i in range(n - 4))
    u, uu = (w[-1] + 1) % 4, (w[-1] + 2) % 4
    return (0, 1) + w + (u, uu), (1, 0) + w + (uu, u)


def main():
    t0 = time.time()
    # 1. Positive controls q=3
    require(exhaustive_max(3, 5, [2, 3]) == {2: 6, 3: 8}, "q=3 n=5 mismatch")
    require(exhaustive_max(3, 6, [2, 3]) == {2: 6, 3: 14}, "q=3 n=6 mismatch")
    require(exhaustive_max(3, 7, [2, 3]) == {2: 6, 3: 20}, "q=3 n=7 mismatch")

    # 2. Exhaustive DNA q=4 n=5..7 (including t=4,5 counterexamples!)
    require(exhaustive_max(4, 5, [2, 3, 4]) == {2: 6, 3: 8, 4: 4}, "q=4 n=5 mismatch")
    require(exhaustive_max(4, 6, [2, 3, 4, 5]) == {2: 6, 3: 14, 4: 13, 5: 4}, "q=4 n=6 mismatch")
    require(exhaustive_max(4, 7, [2, 3, 4, 5]) == {2: 6, 3: 20, 4: 27, 5: 15}, "q=4 n=7 mismatch")

    # 3. Verify all witness records against exact set intersections
    wit_path = ROOT / "witnesses" / "vita_seq_recon_witnesses.json"
    wit = json.loads(wit_path.read_text(encoding="utf-8"))
    for rec in wit["q4_table"]:
        n, t = rec["n"], rec["t"]
        c1 = common_cnt(*conj1_pair(4, n), t)
        m1r = common_cnt(*rev_pair(4, n), t)
        m0 = common_cnt(*double_swap_q4_pair(n), t)
        require((c1, m1r, m0) == (rec["conj1"], rec["m1_3210"], rec["m0_4"]), f"q=4 witness mismatch at n={n}, t={t}")
        if t >= 4:
            require(m1r > c1, f"Expected M1_3210 > Conj1 at n={n}, t={t}")
        if t == 4 and n >= 7:
            require(m1r - c1 == 2, f"t=4 gap mismatch at n={n}")
        elif t == 5 and n >= 7:
            require(m1r - c1 == 2 * n - 13, f"t=5 gap mismatch at n={n}")
        elif t == 6 and n >= 8:
            require(m1r - c1 == (n - 7) ** 2, f"t=6 gap mismatch at n={n}")
        elif t == 7 and n >= 9:
            require(m1r - c1 == sum(j * j for j in range(1, n - 7)), f"t=7 gap mismatch at n={n}")

    for rec in wit["q5_table"]:
        n, t = rec["n"], rec["t"]
        c1 = common_cnt(*conj1_pair(5, n), t)
        m1r = common_cnt(*rev_pair(5, n), t)
        require((c1, m1r) == (rec["conj1_q5"], rec["m1_rev_q5"]) and m1r > c1, f"q=5 witness mismatch at n={n}, t={t}")

    print(f"VITA_SEQ_RECON_PASS q3_ctrl=3 q4_exh=5..7 q4_wit={len(wit['q4_table'])} q5_wit={len(wit['q5_table'])}")
    if "--timing" in sys.argv:
        print(f"TIMING dt={time.time()-t0:.2f}s", file=sys.stderr)


if __name__ == "__main__":
    main()
