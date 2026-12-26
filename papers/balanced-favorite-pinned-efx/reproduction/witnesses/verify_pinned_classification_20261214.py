#!/usr/bin/env python3
"""
Standalone pure-integer verifier for the favorite-pinned EFX_0 classification
and m >= 10 threshold extension on M and M_strict (ETHOS-LEX-efx-goods-4agents-m10).
Pure stdlib only; compatible with python3 -I -B and python3 -I -B -O.
"""

from __future__ import annotations

import json
import os
import time


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(f"VERIFICATION FAILURE: {msg}")


def is_efx0_bundles(val: list[list[int]], bundles: list[list[int]]) -> bool:
    """Direct definition check for EFX_0 on 4 agents and m goods."""
    n = len(val)
    m = len(val[0])
    require(len(bundles) == n, "bundle count mismatch")
    seen: list[int] = []
    for b in bundles:
        seen.extend(b)
    require(sorted(seen) == list(range(m)), "invalid partition")
    for i in range(n):
        vi_own = sum(val[i][g] for g in bundles[i])
        for j in range(n):
            if i == j or not bundles[j]:
                continue
            for g in bundles[j]:
                vi_other_minus_g = sum(val[i][x] for x in bundles[j] if x != g)
                if vi_own < vi_other_minus_g:
                    return False
    return True


def full_shape_histogram(val: list[list[int]], m: int) -> dict[tuple[int, int, int, int], int]:
    """Exact bitmask enumeration over all 4^m complete allocations, grouped by sorted bundle-size shape."""
    total_masks = 1 << m
    full_mask = total_masks - 1
    popcnt = [bin(x).count("1") for x in range(total_masks)]
    sums = [[0] * total_masks for _ in range(4)]
    reqs = [[-1] * total_masks for _ in range(4)]
    for i in range(4):
        vi = val[i]
        min_el = [10**18] * total_masks
        for mask in range(1, total_masks):
            lsb = (mask & -mask).bit_length() - 1
            rest = mask & (mask - 1)
            sums[i][mask] = sums[i][rest] + vi[lsb]
            mv = vi[lsb] if (rest == 0 or vi[lsb] < min_el[rest]) else min_el[rest]
            min_el[mask] = mv
            reqs[i][mask] = sums[i][mask] - mv

    shape_hist: dict[tuple[int, int, int, int], int] = {}
    for m0 in range(total_masks):
        rem0 = full_mask ^ m0
        v0 = sums[0][m0]
        s0 = popcnt[m0]
        m1 = rem0
        while True:
            if v0 >= reqs[0][m1] and sums[1][m1] >= reqs[1][m0]:
                rem1 = rem0 ^ m1
                v1 = sums[1][m1]
                s1 = popcnt[m1]
                m2 = rem1
                while True:
                    m3 = rem1 ^ m2
                    v2 = sums[2][m2]
                    v3 = sums[3][m3]
                    if (
                        v0 >= reqs[0][m2]
                        and v0 >= reqs[0][m3]
                        and v1 >= reqs[1][m2]
                        and v1 >= reqs[1][m3]
                        and v2 >= reqs[2][m0]
                        and v2 >= reqs[2][m1]
                        and v2 >= reqs[2][m3]
                        and v3 >= reqs[3][m0]
                        and v3 >= reqs[3][m1]
                        and v3 >= reqs[3][m2]
                    ):
                        s2 = popcnt[m2]
                        s3 = popcnt[m3]
                        a, b, c, d = sorted((s0, s1, s2, s3))
                        sh = (a, b, c, d)
                        shape_hist[sh] = shape_hist.get(sh, 0) + 1
                    if m2 == 0:
                        break
                    m2 = (m2 - 1) & rem1
            if m1 == 0:
                break
            m1 = (m1 - 1) & rem0
    return shape_hist


def enumerate_pinned_efx0(val: list[list[int]]) -> list[list[list[int]]]:
    """Exhaustively enumerate all 4^(m-4) allocations with agent i holding good i."""
    m = len(val[0])
    extra = m - 4
    limit = 1 << (2 * extra)
    survivors: list[list[list[int]]] = []
    for code in range(limit):
        bundles = [[0], [1], [2], [3]]
        tmp = code
        for idx in range(extra):
            agent = tmp & 3
            tmp = tmp >> 2
            bundles[agent].append(4 + idx)
        if is_efx0_bundles(val, bundles):
            survivors.append(bundles)
    return survivors


def expected_18_family(m: int) -> list[list[list[int]]]:
    """Construct the exact 18-allocation family for M^(m) (m >= 9, good 8 dropped if m == 9)."""
    if m == 9:
        aux = [4, 7]
        s_goods = [5, 6, 8]
    else:
        aux = [4, 7, 8] + list(range(10, m))
        s_goods = [5, 6, 9]
    perms_3 = [
        (0, 1, 2),
        (0, 2, 1),
        (1, 0, 2),
        (1, 2, 0),
        (2, 0, 1),
        (2, 1, 0),
    ]
    out: list[list[list[int]]] = []
    for k in range(4):
        others = [a for a in range(4) if a != k]
        for p in perms_3:
            assign = {others[idx]: s_goods[p[idx]] for idx in range(3)}
            if k != 2 and assign[2] == 5:
                continue
            bundles = [[0], [1], [2], [3]]
            bundles[k].extend(aux)
            for a, g in assign.items():
                bundles[a].append(g)
            out.append([sorted(b) for b in bundles])
    return out


def main() -> None:
    t0 = time.time()
    here = os.path.dirname(os.path.abspath(__file__))
    wpath = os.path.join(here, "witnesses_efx4_m10.json")
    with open(wpath, "r", encoding="utf-8") as f:
        data = json.load(f)

    m_mat = data["lemma5_m10_breakdown"]["valuation_matrix"]
    m_strict = [[2 * val + (1 if i == g else 0) for g, val in enumerate(row)] for i, row in enumerate(m_mat)]

    # 1. Exact favorite-pinned classification on M and M_strict (all 4^6 = 4096 allocations)
    pinned_m = enumerate_pinned_efx0(m_mat)
    pinned_strict = enumerate_pinned_efx0(m_strict)
    require(len(pinned_m) == 18, f"expected 18 pinned EFX0 on M, got {len(pinned_m)}")
    require(pinned_m == pinned_strict, "M and M_strict pinned EFX0 sets differ")

    family_10 = sorted(expected_18_family(10))
    require(sorted(pinned_m) == family_10, "pinned EFX0 on M does not match 18-allocation family")

    by_k = [0, 0, 0, 0]
    for b in pinned_m:
        shapes = tuple(sorted(len(x) for x in b))
        require(shapes == (2, 2, 2, 4), f"unexpected pinned shape: {shapes}")
        for k in range(4):
            if len(b[k]) == 4:
                by_k[k] += 1
    require(by_k == [4, 4, 6, 4], f"unexpected k-counts: {by_k}")

    # 2. Negative controls: (a) agent 2 receiving good 5 when k != 2; (b) moving good 8 to a size-2 bundle
    neg_a = [[0, 4, 7, 8], [1, 6], [2, 5], [3, 9]]
    require(not is_efx0_bundles(m_mat, neg_a), "negative control neg_a unexpectedly passed")
    neg_b = [[0, 4, 7], [1, 5, 8], [2, 6], [3, 9]]
    require(not is_efx0_bundles(m_mat, neg_b), "negative control neg_b unexpectedly passed")
    neg_c = [[0, 5, 8], [1, 6], [2, 4, 7], [3, 9]]
    require(not is_efx0_bundles(m_mat, neg_c), "negative control neg_c unexpectedly passed")

    # 3. Full 4^10 shape histograms for M and M_strict
    hist_m = full_shape_histogram(m_mat, 10)
    exp_hist_m = {(1, 2, 2, 5): 288, (2, 2, 2, 4): 2724, (2, 2, 3, 3): 1392}
    require(hist_m == exp_hist_m, f"M shape hist mismatch: {hist_m}")
    require(sum(hist_m.values()) == 4404, "M total mismatch")

    hist_s = full_shape_histogram(m_strict, 10)
    exp_hist_s = {(1, 2, 2, 5): 46, (2, 2, 2, 4): 790, (2, 2, 3, 3): 480}
    require(hist_s == exp_hist_s, f"M_strict shape hist mismatch: {hist_s}")
    require(sum(hist_s.values()) == 1316, "M_strict total mismatch")

    # 4. m = 9 (drop good 8 -> shape (2,2,2,3)) and m = 11 (append zero good 10 -> shape (2,2,2,5))
    m_9 = [row[:8] + row[9:] for row in m_mat]
    m_9_strict = [[2 * val + (1 if i == g else 0) for g, val in enumerate(row)] for i, row in enumerate(m_9)]
    pinned_9 = enumerate_pinned_efx0(m_9)
    pinned_9_s = enumerate_pinned_efx0(m_9_strict)
    require(len(pinned_9) == 18 and pinned_9 == pinned_9_s, f"m=9 pinned count mismatch: {len(pinned_9)}")
    require(sorted(pinned_9) == sorted(expected_18_family(9)), "m=9 family mismatch")
    require(all(tuple(sorted(len(x) for x in b)) == (2, 2, 2, 3) for b in pinned_9), "m=9 shape mismatch")

    m_11 = [row + [0] for row in m_mat]
    m_11_strict = [[2 * val + (1 if i == g else 0) for g, val in enumerate(row)] for i, row in enumerate(m_11)]
    pinned_11 = enumerate_pinned_efx0(m_11)
    pinned_11_s = enumerate_pinned_efx0(m_11_strict)
    require(len(pinned_11) == 18 and pinned_11 == pinned_11_s, f"m=11 pinned count mismatch: {len(pinned_11)}")
    require(sorted(pinned_11) == sorted(expected_18_family(11)), "m=11 family mismatch")
    require(all(tuple(sorted(len(x) for x in b)) == (2, 2, 2, 5) for b in pinned_11), "m=11 shape mismatch")

    # 5. Direct check of m = 12 extended family (18 positive witnesses + 2 negative controls)
    m_12 = [row + [0, 0] for row in m_mat]
    fam_12 = expected_18_family(12)
    require(len(fam_12) == 18, "m=12 family size mismatch")
    for b in fam_12:
        require(is_efx0_bundles(m_12, b), f"m=12 witness failed: {b}")
        require(tuple(sorted(len(x) for x in b)) == (2, 2, 2, 6), "m=12 shape mismatch")
    require(not is_efx0_bundles(m_12, [[0, 4, 7, 8, 10], [1, 5, 11], [2, 6], [3, 9]]), "m=12 neg control 1")
    require(not is_efx0_bundles(m_12, [[0, 5, 10], [1, 6, 11], [2, 4, 7, 8], [3, 9]]), "m=12 neg control 2")

    dt_ms = int((time.time() - t0) * 1000)
    _ = dt_ms
    print(
        "PINNED_CLASSIFICATION_PASS "
        "pinned_m10=18 pinned_strict=18 k_counts=4,4,6,4 "
        "m10_shapes=288,2724,1392 strict_shapes=46,790,480 "
        "m9_pinned=18 m11_pinned=18 m12_family=18 neg_controls=5/5"
    )


if __name__ == "__main__":
    main()
