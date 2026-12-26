#!/usr/bin/env python3
"""
Independent Pure-Integer Minimax Verifier (two-peg and no-repeat Mastermind):
  1. Independent second unbounded minimax solver matching all 17/17 reference runs
     (15 no-repeat run names covering 13 distinct games + 2 color-repeat controls b(3,3)=5, f(2,4)=4).
  2. Computes permutation black-peg (5,5) (120 codes) -> exact unbounded minimax opt = 6.
  3. Verifies AB black-white (2, c) = ceil(c/2) + 1 (c = 2..7) and
     AB black-peg (2, c) = c (c = 2..7).
  4. Simulates the stateless size-one memory rule stepBP(c, x, y, b) across ALL
     c = 3..15 (13/13 exact worst = c, zero lookup table, matching Lean 4 proof).
  5. Negative control: verifies budget c - 1 is impossible for AB bp (2, 3..6).
  Pure stdlib integer arithmetic: zero IEEE-754 arithmetic, zero runtime traps.
"""

import itertools
import sys


def fail(msg):
    sys.stderr.write("FAIL: " + msg + "\n")
    sys.exit(1)


def popcnt(x):
    return bin(x).count("1")


def make_codes(p, c, repeat=False):
    if repeat:
        return list(itertools.product(range(c), repeat=p))
    return list(itertools.permutations(range(c), p))


def fb_bw(secret, guess):
    b = sum(1 for x, y in zip(secret, guess) if x == y)
    if len(set(secret)) == len(secret) and len(set(guess)) == len(guess):
        w = len(set(secret) & set(guess)) - b
    else:
        cs = {}
        for x in secret:
            cs[x] = cs.get(x, 0) + 1
        tot = 0
        for y in guess:
            if cs.get(y, 0) > 0:
                tot += 1
                cs[y] -= 1
        w = tot - b
    return (b, w)


def fb_bp(secret, guess):
    return sum(1 for x, y in zip(secret, guess) if x == y)


def solve_minimax(p, c, mode="bw", repeat=False, max_b=9):
    codes = make_codes(p, c, repeat)
    n = len(codes)
    fb_fn = fb_bw if mode == "bw" else fb_bp
    win_fb = (p, 0) if mode == "bw" else p
    fb_masks = []
    for gi, g in enumerate(codes):
        buckets = {}
        for si, s in enumerate(codes):
            f = fb_fn(s, g)
            buckets[f] = buckets.get(f, 0) | (1 << si)
        fb_masks.append((1 << gi, tuple((f == win_fb, m) for f, m in buckets.items())))

    full_mask = (1 << n) - 1
    memo = {}

    def solve(mask, budget):
        cnt = popcnt(mask)
        if cnt == 1:
            return 1
        if budget <= 1:
            return 999
        key = (mask, budget)
        if key in memo:
            return memo[key]
        best = budget + 1
        cands = []
        for gbit, bkts in fb_masks:
            mx = 0
            for is_win, bm in bkts:
                sub = mask & bm
                if sub and not is_win:
                    sz = popcnt(sub)
                    if sz > mx:
                        mx = sz
            if mx == 1:
                memo[key] = 2
                return 2
            cands.append((mx, gbit, bkts))
        cands.sort(key=lambda x: x[0])
        for mx, gbit, bkts in cands:
            if mx == cnt:
                continue
            worst = 1
            pruned = False
            for is_win, bm in bkts:
                if is_win:
                    continue
                sub = mask & bm
                if not sub:
                    continue
                val = 1 + solve(sub, min(best, budget) - 1)
                if val > worst:
                    worst = val
                if worst >= best:
                    pruned = True
                    break
            if not pruned and worst < best:
                best = worst
                if best == 2:
                    break
        memo[key] = best
        return best

    for b in range(1, max_b + 1):
        if not repeat:
            _, bkts0 = fb_masks[0]
            worst = 1
            for is_win, bm in bkts0:
                if not is_win and bm:
                    worst = max(worst, 1 + solve(bm, b - 1))
            if worst <= b:
                return n, worst
        else:
            if solve(full_mask, b) <= b:
                return n, b
    return n, -1


def step_bp_stateless(c, q, b):
    x, y = q
    if y == x + 1 and x + 3 <= c:
        if b == 0:
            return (x + 1, x + 2) if x + 3 < c else (c - 2, c - 1)
        return (x, x + 2)
    if x + 2 == c and y + 1 == c:
        return (c - 2, 0) if b == 1 else (c - 1, 0)
    if y > x + 1:
        if y == x + 2 and b == 0:
            return (x + 2, x + 1)
        if b == 1:
            return (x, y + 1) if y + 1 < c else (x, 0)
        return None
    if x > y and y >= 1:
        return (x + 1, y) if b == 1 else None
    return None


def main():
    # 1. Cross-check all 17/17 independent V12 cells
    cases_17 = [
        ("AB_bw", 2, 3, "bw", False, 3),
        ("AB_bw", 2, 4, "bw", False, 3),
        ("AB_bw", 2, 5, "bw", False, 4),
        ("AB_bw", 3, 3, "bw", False, 4),
        ("AB_bw", 3, 4, "bw", False, 4),
        ("AB_bw", 4, 4, "bw", False, 5),
        ("AB_bw", 3, 5, "bw", False, 4),
        ("AB_bw", 3, 6, "bw", False, 5),
        ("AB_bp", 2, 3, "bp", False, 3),
        ("AB_bp", 2, 4, "bp", False, 4),
        ("AB_bp", 2, 5, "bp", False, 5),
        ("AB_bp", 3, 3, "bp", False, 4),
        ("AB_bp", 3, 4, "bp", False, 5),
        ("AB_bp", 3, 5, "bp", False, 6),
        ("perm_bp", 4, 4, "bp", False, 5),
        ("ctrl_bp_rep", 3, 3, "bp", True, 5),
        ("ctrl_bw_rep", 2, 4, "bw", True, 4),
    ]
    for name, p, c, mode, rep, exp in cases_17:
        n, val = solve_minimax(p, c, mode, rep)
        if val != exp:
            fail(f"Mismatch on {name} ({p},{c}): got {val}, expected {exp}")

    # 2. Unsettled cell: permutation black-peg (5,5)
    n5, opt5 = solve_minimax(5, 5, "bp", False, max_b=7)
    if (n5, opt5) != (120, 6):
        fail(f"perm_bp (5,5) expected (120, 6), got {(n5, opt5)}")

    # 3. Verify AB (2, c) laws for c = 2..7
    for c in range(2, 8):
        _, v_bw = solve_minimax(2, c, "bw", False)
        if v_bw != (c + 3) // 2:
            fail(f"AB bw (2,{c}) expected {(c + 3) // 2}, got {v_bw}")
        _, v_bp = solve_minimax(2, c, "bp", False)
        if v_bp != c:
            fail(f"AB bp (2,{c}) expected {c}, got {v_bp}")

    # 4. Simulate stateless step_bp across ALL c = 3..15
    stateless_ok = 0
    for c in range(3, 16):
        codes = make_codes(2, c, False)
        worst = 0
        for s in codes:
            q = (0, 1)
            steps = 0
            while True:
                steps += 1
                b = fb_bp(s, q)
                if b == 2:
                    break
                q = step_bp_stateless(c, q, b)
                if q is None or q not in codes or steps > c:
                    fail(f"Stateless step_bp failed at c={c}, s={s}, steps={steps}")
            worst = max(worst, steps)
        if worst != c:
            fail(f"Stateless worst {worst} != {c}")
        stateless_ok += 1

    # 5. Negative control: verify budget c - 1 fails for AB bp (2, 3..6)
    neg_ok = 0
    for c in range(3, 7):
        _, v = solve_minimax(2, c, "bp", False, max_b=c - 1)
        if v != -1:
            fail(f"Negative control failed: AB bp (2,{c}) unexpectedly solved in {c-1}")
        neg_ok += 1

    sys.stdout.write(
        f"INDEPENDENT_MINIMAX_PASS reference_cells=17/17 perm55=(120,opt={opt5}) "
        f"ab2_bw_bp_2_7=6/6 stateless_bp_3_15={stateless_ok}/13 negative_control={neg_ok}/4\n"
    )


if __name__ == "__main__":
    main()
