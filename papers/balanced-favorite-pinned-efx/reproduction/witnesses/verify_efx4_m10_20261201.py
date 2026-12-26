#!/usr/bin/env python3
"""
Standalone pure-stdlib verifier for ETHOS-LEX-efx-goods-4agents-m10:
  - n = 4 additive agents, m = 10 indivisible goods (EFX_0).
  - Pure stdlib only (/usr/bin/python3 -I -B -O compatible); no assert; explicit require().
"""

from __future__ import annotations

import itertools
import json
import os
import random
import time


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(f"VERIFICATION FAILURE: {msg}")


def is_efx0_bundles(val: list[list[int]], bundles: list[list[int]]) -> bool:
    """Direct O(n^2 * m) check of EFX_0 from the definition."""
    n = len(val)
    require(len(bundles) == n, "bundle count mismatch")
    seen = []
    for b in bundles:
        seen.extend(b)
    m = len(val[0])
    require(sorted(seen) == list(range(m)), f"invalid partition: {bundles}")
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


def full_efx0_histogram(val: list[list[int]], m: int) -> tuple[int, dict[int, int]]:
    """Exact bitmask enumeration over all 4^m partitions, tracking good 0 bundle size."""
    M = 1 << m
    full = M - 1
    popcnt = [bin(x).count("1") for x in range(M)]
    sums = [[0] * M for _ in range(4)]
    reqs = [[-1] * M for _ in range(4)]
    for i in range(4):
        vi = val[i]
        min_el = [10**18] * M
        for mask in range(1, M):
            lsb = (mask & -mask).bit_length() - 1
            rest = mask & (mask - 1)
            sums[i][mask] = sums[i][rest] + vi[lsb]
            mv = vi[lsb] if (rest == 0 or vi[lsb] < min_el[rest]) else min_el[rest]
            min_el[mask] = mv
            reqs[i][mask] = sums[i][mask] - mv
    cnt = 0
    hist: dict[int, int] = {}
    for m0 in range(M):
        rem0 = full ^ m0
        v0 = sums[0][m0]
        m1 = rem0
        while True:
            if v0 >= reqs[0][m1] and sums[1][m1] >= reqs[1][m0]:
                rem1 = rem0 ^ m1
                v1 = sums[1][m1]
                m2 = rem1
                while True:
                    m3 = rem1 ^ m2
                    v2, v3 = sums[2][m2], sums[3][m3]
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
                        cnt += 1
                        g0 = m0 if (m0 & 1) else (m1 if (m1 & 1) else (m2 if (m2 & 1) else m3))
                        sz = popcnt[g0]
                        hist[sz] = hist.get(sz, 0) + 1
                    if m2 == 0:
                        break
                    m2 = (m2 - 1) & rem1
            if m1 == 0:
                break
            m1 = (m1 - 1) & rem0
    return cnt, hist


def enumerate_canonical_census(m: int) -> tuple[int, int, int, int]:
    r"""
    Count canonical Lemma-4/§4 favorite-good branches and (b, s) cubes:
      b0 = 0 <= b1 <= b2 <= b3 < m
      for each i in {1,2,3}, s_i in {0..m-1} \ {b_i}; if b_i == b_j, break tie s_i <= s_j.
    """
    branches = 0
    distinct_nz = 0
    cubes = 0
    for b1 in range(m):
        for b2 in range(b1, m):
            for b3 in range(b2, m):
                branches += 1
                if 0 < b1 < b2 < b3:
                    distinct_nz += 1
                else:
                    s_opts = [[g for g in range(m) if g != b] for b in (b1, b2, b3)]
                    for s1 in s_opts[0]:
                        for s2 in s_opts[1]:
                            if b1 == b2 and s2 < s1:
                                continue
                            for s3 in s_opts[2]:
                                if b2 == b3 and s3 < s2:
                                    continue
                                cubes += 1
    rem_branches = branches - distinct_nz
    return branches, distinct_nz, rem_branches, cubes


def main() -> None:
    t0 = time.time()
    here = os.path.dirname(os.path.abspath(__file__))
    wpath = os.path.join(here, "witnesses_efx4_m10.json")
    with open(wpath, "r", encoding="utf-8") as f:
        data = json.load(f)

    # [CHECK 1] Positive Controls (m=9 vA, vB from arXiv:2608.08590v1 §7) & Negative Controls
    pos9 = data["positive_controls_m9"]
    for key in ("vA_9", "vB_9"):
        entry = pos9[key]
        vec = entry["vector"]
        cnt, hist = full_efx0_histogram([vec] * 4, 9)
        exp_hist = {int(k): v for k, v in entry["expected_good0_hist"].items()}
        require(cnt == entry["expected_total"], f"{key} total {cnt} != {entry['expected_total']}")
        require(hist == exp_hist, f"{key} hist {hist} != {exp_hist}")
    require(
        not is_efx0_bundles([pos9["vA_9"]["vector"]] * 4, [[0, 1], [2, 3], [4, 5], [6, 7, 8]]),
        "Negative control failed on vA_9 {0,1} pair",
    )
    print(f"[CHECK 1] PASS: Positive control m=9 v^A={pos9['vA_9']['expected_total']} (size 1), v^B={pos9['vB_9']['expected_total']} (size 2) & Negative control")

    # [CHECK 2] Exact m=9 vs m=10 branch & cube census
    b9, d9, r9, c9 = enumerate_canonical_census(9)
    b10, d10, r10, c10 = enumerate_canonical_census(10)
    require((b9, d9, r9, c9) == (165, 56, 109, 36152), f"m=9 census mismatch: {(b9, d9, r9, c9)}")
    require((b10, d10, r10, c10) == (220, 84, 136, 64344), f"m=10 census mismatch: {(b10, d10, r10, c10)}")
    print(
        f"[CHECK 2] PASS: Census m=9 (165=56+109, 36152 cubes) -> m=10 (220=84+136, 64344 cubes, {c10/c9:.4f}x)"
    )

    # [CHECK 3] Lemma 5 (2,2,3,3) structural breakdown at m=10
    l5 = data["lemma5_m10_breakdown"]
    val_l5 = l5["valuation_matrix"]
    for i in range(4):
        for g in range(10):
            require(val_l5[i][i] >= val_l5[i][g], f"Lemma 5 favorite violated at i={i}, g={g}")
    rem_goods = list(range(4, 10))
    cand_2233 = []
    for pair_3 in itertools.combinations(range(4), 2):
        rem_agents = [x for x in range(4) if x not in pair_3]
        for g_a in rem_goods:
            for g_b in rem_goods:
                if g_b == g_a:
                    continue
                left4 = [g for g in rem_goods if g != g_a and g != g_b]
                for c_pair in itertools.combinations(left4, 2):
                    d_pair = [g for g in left4 if g not in c_pair]
                    b = [None] * 4
                    b[rem_agents[0]] = [rem_agents[0], g_a]
                    b[rem_agents[1]] = [rem_agents[1], g_b]
                    b[pair_3[0]] = [pair_3[0], c_pair[0], c_pair[1]]
                    b[pair_3[1]] = [pair_3[1], d_pair[0], d_pair[1]]
                    cand_2233.append(b)
    require(len(cand_2233) == l5["expected_top_pinned_2233_count"], f"2233 candidate count {len(cand_2233)}")
    efx_2233 = sum(1 for b in cand_2233 if is_efx0_bundles(val_l5, b))
    require(efx_2233 == 0, f"expected 0/1080 EFX_0 in top-pinned (2,2,3,3), got {efx_2233}")
    win_l5 = l5["surviving_asymmetric_1225_witness_bundles"]
    require(sorted(len(x) for x in win_l5) == [1, 2, 2, 5], "witness shape not (1,2,2,5)")
    require(is_efx0_bundles(val_l5, win_l5), "Lemma 5 asymmetric (1,2,2,5) witness not EFX_0")
    masks_computed = [sum(1 << g for g in b) for b in win_l5]
    require(masks_computed == l5["surviving_asymmetric_1225_masks"], f"mask mismatch: {masks_computed}")
    cnt_l5, hist_l5 = full_efx0_histogram(val_l5, 10)
    require(cnt_l5 == 4404 and hist_l5 == {1: 48, 2: 3684, 3: 312, 4: 342, 5: 18},
            f"unexpected full count or histogram: {cnt_l5}, {hist_l5}")
    strict_values = [[2 * value + int(i == g) for g, value in enumerate(row)]
                     for i, row in enumerate(val_l5)]
    require(all(strict_values[i][i] > strict_values[i][g]
                for i in range(4) for g in range(10) if i != g), "favourite is not unique")
    require(not any(is_efx0_bundles(strict_values, b) for b in cand_2233),
            "strict profile admits a balanced pinned allocation")
    strict_witness = [[0, 4, 7, 8], [1, 5], [2, 6], [3, 9]]
    require(is_efx0_bundles(strict_values, strict_witness), "strict unbalanced witness failed")
    strict_count, _ = full_efx0_histogram(strict_values, 10)
    require(strict_count == 1316, f"unexpected strict total: {strict_count}")
    print("[CHECK 3a] Strict favourites: 0 balanced pinned; unbalanced witness PASS; 1316 complete")
    print(
        f"[CHECK 3] PASS: Lemma 5 m=10 (2,2,3,3) top-pinned = 0/1080 EFX_0; asymmetric (1,2,2,5) PASS; full 4^10 EFX_0 = {cnt_l5} (hist={hist_l5})"
    )

    # [CHECK 4] Diagonal m=10 probes (vA_10, vB_10, sparse diag_m10_sparse_cegis) & negative control
    diag = data["diagonal_m10_probes"]
    for key in ("vA_10_tail94", "vB_10_tail1097", "vA_10_tail0"):
        entry = diag[key]
        cnt, hist = full_efx0_histogram([entry["vector"]] * 4, 10)
        exp_hist = {int(k): v for k, v in entry["expected_good0_hist"].items()}
        require(cnt == entry["expected_total"], f"{key} total {cnt} != {entry['expected_total']}")
        require(hist == exp_hist, f"{key} hist {hist} != {exp_hist}")
    require(
        not is_efx0_bundles([diag["vA_10_tail0"]["vector"]] * 4, [[0, 9], [1, 2, 3], [4, 5, 6], [7, 8]]),
        "Negative control failed on vA_10_tail0 {0,9} pair",
    )

    sp = diag["diag_m10_sparse_cegis"]
    vsp = sp["valuation_matrix"]
    for i in range(4):
        for g in range(9):
            require(vsp[i][g] >= vsp[i][g + 1], f"diag_m10 not monotone at {i},{g}")
    for i in (1, 2, 3):
        require(vsp[i][1] > vsp[i][2], f"diag_m10 strict (1,1,1) violated at {i}")
    require(is_efx0_bundles(vsp, sp["sample_bundles"]), "sparse m=10 sample_bundles failed is_efx0")
    require([sum(1 << g for g in b) for b in sp["sample_bundles"]] == sp["sample_masks"], "sparse masks mismatch")
    cnt_sp, hist_sp = full_efx0_histogram(vsp, 10)
    exp_sp_hist = {int(k): v for k, v in sp["expected_good0_hist"].items()}
    require(cnt_sp == sp["expected_total"], f"sparse total {cnt_sp} != {sp['expected_total']}")
    require(hist_sp == exp_sp_hist, f"sparse hist {hist_sp} != {exp_sp_hist}")
    print(
        f"[CHECK 4] PASS: Diagonal m=10 vA_tail94={diag['vA_10_tail94']['expected_total']} (size 1), "
        f"vB_tail1097={diag['vB_10_tail1097']['expected_total']} (size 2), "
        f"vA_tail0={diag['vA_10_tail0']['expected_total']}, sparse_diag_m10={cnt_sp}/1048576 (size 1: 100%)"
    )

    # [CHECK 5] Diagonal m=6 12-allocation hitting set validation on partitions & 200 deterministic probes
    hs = data["diag_m6_cegis_hitting_set"]["allocations"]
    require(len(hs) == 12, f"hitting set size {len(hs)} != 12")
    for b in hs:
        flat = [g for part in b for g in part]
        require(len(b) == 4 and sorted(flat) == list(range(6)), f"invalid partition in hitting set: {b}")
    rng = random.Random(20261201)
    for trial in range(200):
        mat = []
        for i in range(4):
            vec = sorted([rng.randint(0, 400) for _ in range(6)], reverse=True)
            if i > 0 and vec[1] == vec[2]:
                vec[0] += 1
                vec[1] += 1
            mat.append(vec)
        hit = any(is_efx0_bundles(mat, b) for b in hs)
        require(hit, f"diag_m6 hitting set missed trial {trial}: {mat}")
    print("[CHECK 5] PASS: diag_m6 12-allocation hitting set valid partitions & 200/200 deterministic probes hit")

    dt = time.time() - t0
    print(f"ALL STANDALONE VERIFICATIONS PASSED in {dt:.2f}s")


if __name__ == "__main__":
    main()
