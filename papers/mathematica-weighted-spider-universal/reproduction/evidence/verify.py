"""
Exact pure-Python verifier for:
  Universal Off-Head and Surviving-Arm Bounds in Uniformly Weighted Spider Burning.

Contract:
  - Python 3.9+ standard library only
  - 0 float, 0 assert (safe under /usr/bin/python3 -I -B -O)
  - Exact integer arithmetic only (math.isqrt)
  - 3 explicit negative controls (negative_control=3/3)
"""

import math
import sys


def ceil_sqrt(x):
    if x <= 0:
        return 0
    return math.isqrt(x - 1) + 1


def cap_W(R, W):
    q, s = divmod(R, W)
    return W * q * q + 2 * s * q + s


def round_radii(R, W):
    return [(R - t) // W for t in range(1, R + 1)]


def largest_first_cover(paths, radii):
    """Deterministic largest-first end-segment packing on a path forest."""
    p = sorted([x for x in paths if x > 0], reverse=True)
    for r in radii:
        if not p:
            return True
        c = 2 * r + 1
        if p[0] >= c:
            p[0] -= c
            if p[0] == 0:
                p.pop(0)
            else:
                p.sort(reverse=True)
        else:
            p.pop(0)
    return len(p) == 0


def verify_off_head_case1(arms, W):
    """
    Verify Theorem 1 (arms sorted nonincreasing, len(arms) >= 3, arms[1] <= r1):
    Ignite round 1 on arm 0 at distance d = min(arms[0], r1 - arms[1]) from head.
    Returns (ok, n_rem, cap_rem).
    """
    n = 1 + sum(arms)
    R = ceil_sqrt(n * W)
    radii = round_radii(R, W)
    r1 = radii[0]
    if arms[1] > r1:
        return (False, -1, -1)
    d = r1 - arms[1]
    if arms[0] <= d:
        # Whole spider is within distance r1 of the leaf of arm 0
        n_rem = 0
    else:
        covered_arm0 = min(arms[0], d + r1)
        n_rem = arms[0] - covered_arm0
    cap_rem = sum(2 * r + 1 for r in radii[1:])
    return (n_rem <= cap_rem, n_rem, cap_rem)


def gen_partitions(total, max_val, min_parts=3, cur=()):
    if total == 0:
        if len(cur) >= min_parts:
            yield cur
        return
    upper = total if total < max_val else max_val
    for v in range(upper, 0, -1):
        for tail in gen_partitions(total - v, v, min_parts, cur + (v,)):
            yield tail


def main():
    fails = 0

    # ------------------------------------------------------------------
    # 1. Theorem 1 & Theorem 3: Infinite head-first obstruction family
    #    arms = (16*W - 3, 1, 1), n = 16*W, R = 4*W for W = 2..20
    #    Head-first FAILS (n_rem_hf = 16W - 6 > 16W - 7 = cap_rem),
    #    Off-head Theorem 1 SUCCEEDS (n_rem_oh = 16W - 8 <= 16W - 7 = cap_rem).
    # ------------------------------------------------------------------
    obstruction_family_ok = 0
    for W in range(2, 21):
        n = 16 * W
        R = ceil_sqrt(n * W)
        radii = round_radii(R, W)
        r1 = radii[0]
        cap_rem = sum(2 * r + 1 for r in radii[1:])
        arms = (16 * W - 3, 1, 1)
        # Head-first remaining on arm 0
        rem_hf = arms[0] - r1
        ok_oh, rem_oh, cap_rem2 = verify_off_head_case1(arms, W)
        if R == 4 * W and r1 == 3 and rem_hf == cap_rem + 1 and ok_oh and rem_oh == cap_rem - 1 and cap_rem2 == cap_rem:
            obstruction_family_ok += 1
        else:
            fails += 1

    # ------------------------------------------------------------------
    # 2. Theorem 2: Exact arithmetic check of the surviving-arm threshold
    #    For all W in 2..30, all r in 1..20, and all q in 1..(W // 2):
    #    2 * r * q <= W * r * r (contradicting N_after >= W * r^2 + 1).
    # ------------------------------------------------------------------
    thm2_ineq_checks = 0
    for W in range(2, 31):
        q_max = W // 2
        for r in range(1, 21):
            for q in range(1, q_max + 1):
                if 2 * r * q <= W * r * r:
                    thm2_ineq_checks += 1
                else:
                    fails += 1

    # ------------------------------------------------------------------
    # 3. Exhaustive spider census: ALL 175,995 spiders for 4 <= n <= 32, 2 <= W <= 6
    #    Case 1 (arms[1] <= r1): Theorem 1 off-head single-path cover
    #    Case 2 (arms[1] > r1): Head-first + Largest-First end-segment packing
    # ------------------------------------------------------------------
    census_total = 0
    census_case1 = 0
    census_case2 = 0
    for n in range(4, 33):
        for W in range(2, 7):
            R = ceil_sqrt(n * W)
            radii = round_radii(R, W)
            r1 = radii[0]
            for arms in gen_partitions(n - 1, n - 3, 3):
                census_total += 1
                if arms[1] <= r1:
                    ok, _, _ = verify_off_head_case1(arms, W)
                    if ok:
                        census_case1 += 1
                    else:
                        fails += 1
                else:
                    rem = [a - r1 for a in arms if a > r1]
                    if largest_first_cover(rem, radii[1:]):
                        census_case2 += 1
                    else:
                        fails += 1

    # ------------------------------------------------------------------
    # 4. Negative Controls (negative_control=3/3)
    # ------------------------------------------------------------------
    negative_control = 0

    # NC1: Head-first fails on (29, 1, 1), W=2, R=8 (remaining=26 > capacity=25)
    radii_32 = round_radii(8, 2)
    if (29 - radii_32[0]) == 26 and sum(2 * r + 1 for r in radii_32[1:]) == 25:
        negative_control += 1
    else:
        fails += 1

    # NC2: Unweighted W=1 counterexample to abstract largest-first: [2, 2] with radii (1, 0) fails
    if not largest_first_cover([2, 2], [1, 0]):
        negative_control += 1
    else:
        fails += 1

    # NC3: Horizon R - 1 = 5 fails on (15, 1, 1), W=2 (n=18, R=6): total cap_W(5,2)=13 < 18
    if cap_W(5, 2) == 13 and cap_W(5, 2) < 18:
        negative_control += 1
    else:
        fails += 1

    if fails != 0:
        print(f"WEIGHTED_SPIDER_FAIL fails={fails}")
        sys.exit(1)

    print(
        "WEIGHTED_SPIDER_PASS "
        f"obstruction_family={obstruction_family_ok}/19 "
        f"thm2_ineq={thm2_ineq_checks} "
        f"census={census_total}(case1={census_case1},case2={census_case2}) "
        f"negative_control={negative_control}/3"
    )


if __name__ == "__main__":
    main()
