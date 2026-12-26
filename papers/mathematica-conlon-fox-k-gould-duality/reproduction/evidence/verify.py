#!/usr/bin/env python3
"""
Exact integer-only independent verifier for research Olympus #5:
1. All-k Closed-Form Theorem: M(k) = gouldSum(k) = sum_{j=0}^{k-1} 2^popcount(j).
2. Universal Minimax Duality: beta(N) <= k  iff  N <= gouldSum(k) for all (N, k).
3. Minimal 3-component non-IT obstruction H_3 & Fano deletion threshold (= 2).
4. Conlon-Fox Thm 3.1 5-rule coloring on K_6^(3) yielding exact H_3.
5. POSITIVE_CONTROL (4/4) and NEGATIVE_CONTROL (4/4) self-tests.

Pure integer arithmetic only, zero external dependencies, 5-ZERO compliant.
"""

from itertools import combinations, product


def popcount(n: int) -> int:
    c = 0
    while n > 0:
        c += n & 1
        n >>= 1
    return c


def gould_sum(k: int) -> int:
    total = 0
    for j in range(k):
        total += 1 << popcount(j)
    return total


def eval_max_verts_dp(limit: int) -> list:
    m_vals = [0] * (limit + 1)
    if limit >= 1:
        m_vals[1] = 1
    for k in range(2, limit + 1):
        best = 0
        for x in range(1, k // 2 + 1):
            cand = 2 * m_vals[x] + m_vals[k - x]
            if cand > best:
                best = cand
        m_vals[k] = best
    return m_vals


def eval_beta_dp(limit: int) -> list:
    b_vals = [0] * (limit + 1)
    if limit >= 1:
        b_vals[1] = 1
    if limit >= 2:
        b_vals[2] = 2
    for n in range(3, limit + 1):
        best = n
        for a in range(1, n // 3 + 1):
            for b in range(a, (n - a) // 2 + 1):
                c = n - a - b
                cand = b_vals[b] + b_vals[c]
                if cand < best:
                    best = cand
        b_vals[n] = best
    return b_vals


def is_iterated_tripartite(edges: tuple, n_verts: int) -> bool:
    edge_set = tuple(sorted(tuple(sorted(e)) for e in edges))
    memo = {}

    def solve(cur_edges: tuple) -> bool:
        if len(cur_edges) <= 1:
            return True
        if cur_edges in memo:
            return memo[cur_edges]
        verts = sorted({v for e in cur_edges for v in e})
        v0 = verts[0]
        rest = verts[1:]
        for assign in product((0, 1, 2), repeat=len(rest)):
            col = {v0: 0}
            for v, c in zip(rest, assign):
                col[v] = c
            parts = ([], [], [])
            valid = True
            for e in cur_edges:
                ca, cb, cc = col[e[0]], col[e[1]], col[e[2]]
                if ca == cb == cc:
                    parts[ca].append(e)
                elif ca != cb and cb != cc and ca != cc:
                    continue
                else:
                    valid = False
                    break
            if not valid:
                continue
            if any(len(p) == len(cur_edges) for p in parts):
                continue
            if all(solve(tuple(p)) for p in parts):
                memo[cur_edges] = True
                return True
        memo[cur_edges] = False
        return False

    res = solve(edge_set)
    _ = n_verts
    return res


def thm31_coloring_red(override_f1_02=None) -> list:
    phi = {}
    g_map = {}
    f1 = {}
    f2 = {}
    f3 = {}

    phi[(0, 1)], g_map[(0, 1)] = 10, 1
    f1[(0, 1)], f2[(0, 1)], f3[(0, 1)] = 0, 11, 12
    for p in ((1, 2), (1, 3)):
        phi[p], g_map[p] = 11, 2
        f1[p], f2[p], f3[p] = 10, 0, 12
    for p in ((0, 2), (0, 3)):
        phi[p], g_map[p] = 12, 3
        f1[p], f2[p], f3[p] = 10, 11, 0

    phi[(2, 3)], g_map[(2, 3)] = 20, 1
    f1[(2, 3)], f2[(2, 3)], f3[(2, 3)] = 0, 21, 22
    for p in ((3, 4), (3, 5)):
        phi[p], g_map[p] = 21, 2
        f1[p], f2[p], f3[p] = 20, 0, 22
    for p in ((2, 4), (2, 5)):
        phi[p], g_map[p] = 22, 3
        f1[p], f2[p], f3[p] = 20, 21, 0

    for p in ((0, 4), (1, 4)):
        phi[p], g_map[p] = 30, 1
        f1[p], f2[p], f3[p] = 0, 31, 32
    phi[(4, 5)], g_map[(4, 5)] = 31, 2
    f1[(4, 5)], f2[(4, 5)], f3[(4, 5)] = 30, 0, 32
    for p in ((0, 5), (1, 5)):
        phi[p], g_map[p] = 32, 3
        f1[p], f2[p], f3[p] = 30, 31, 0

    if override_f1_02 is not None:
        f1[(0, 2)] = override_f1_02

    red = []
    for u, v, w in combinations(range(6), 3):
        cuv, cvw, cuw = phi[(u, v)], phi[(v, w)], phi[(u, w)]
        if len({cuv, cvw, cuw}) == 3:
            if g_map[(u, v)] == 1 and g_map[(v, w)] == 2 and g_map[(u, w)] == 3:
                if (
                    f1[(u, w)] == cuv
                    and f1[(v, w)] == cuv
                    and f2[(u, v)] == cvw
                    and f2[(u, w)] == cvw
                    and f3[(u, v)] == cuw
                    and f3[(v, w)] == cuw
                ):
                    red.append((u, v, w))
    return sorted(red)


def main() -> int:
    errors = []

    # 1. Exact Closed-Form M(k) == gouldSum(k) for k = 1..128 + pow2 identity
    max_k = 128
    m_dp = eval_max_verts_dp(max_k)
    gould_mismatches = 0
    for k in range(1, max_k + 1):
        if m_dp[k] != gould_sum(k):
            gould_mismatches += 1
    if gould_mismatches != 0:
        errors.append(f"gould_mismatches={gould_mismatches}")

    pow2_mismatches = 0
    for d in range(8):
        if m_dp[1 << d] != 3 ** d:
            pow2_mismatches += 1
    if pow2_mismatches != 0:
        errors.append(f"pow2_mismatches={pow2_mismatches}")

    # 2. Universal Duality: beta(N) <= k iff N <= gouldSum(k) for k <= 10 (M(10) = 85)
    max_n = gould_sum(10) + 2
    b_dp = eval_beta_dp(max_n)
    duality_mismatches = 0
    for k in range(1, 11):
        gk = gould_sum(k)
        if b_dp[gk] != k or b_dp[gk + 1] != k + 1:
            duality_mismatches += 1
        for n in range(1, max_n + 1):
            lhs = b_dp[n] <= k
            rhs = n <= gk
            if lhs != rhs:
                duality_mismatches += 1
    if duality_mismatches != 0:
        errors.append(f"duality_mismatches={duality_mismatches}")

    # Subadditivity strict gap beta(5)=3 < 4=beta(2)+beta(2) + non-pow2 exponent k=3..128
    if not (b_dp[5] == 3 and b_dp[2] + b_dp[2] == 4):
        errors.append("beta(5) gap check failed")

    non_pow2_fails = 0
    for k in range(3, max_k + 1):
        if k & (k - 1) == 0:
            continue
        if not (m_dp[k] ** 53 < k ** 84):
            non_pow2_fails += 1
    if non_pow2_fails != 0:
        errors.append(f"non_pow2_fails={non_pow2_fails}")

    # 3. Hypergraph obstructions: K_4^(3)-, H_2, H_3, C_3^(3), Fano deletion threshold
    k4_minus = ((0, 1, 2), (0, 1, 3), (0, 2, 3))
    h2 = ((0, 1, 2), (0, 1, 3), (2, 3, 4), (3, 4, 5), (0, 4, 5))
    h3_comps = (
        ((0, 1, 2), (0, 1, 3)),
        ((2, 3, 4), (2, 3, 5)),
        ((0, 4, 5), (1, 4, 5)),
    )
    h3 = tuple(sorted(e for comp in h3_comps for e in comp))
    c3_lin = ((0, 1, 2), (2, 3, 4), (4, 5, 0))
    fano = ((0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (1, 4, 6), (2, 3, 6), (2, 4, 5))

    if is_iterated_tripartite(k4_minus, 4):
        errors.append("K_4^(3)- wrongly IT")
    if is_iterated_tripartite(h2, 6):
        errors.append("H_2 wrongly IT")
    if is_iterated_tripartite(h3, 6):
        errors.append("H_3 wrongly IT")
    for i, j in ((0, 1), (0, 2), (1, 2)):
        if not is_iterated_tripartite(h3_comps[i] + h3_comps[j], 6):
            errors.append(f"H_3 2-comp ({i},{j}) not IT")
    if not is_iterated_tripartite(c3_lin, 6):
        errors.append("C_3^(3) not IT")
    if is_iterated_tripartite(fano, 7):
        errors.append("Fano wrongly IT")
    fano_1del_non_it = sum(
        1 for drop in range(7)
        if not is_iterated_tripartite(tuple(e for idx, e in enumerate(fano) if idx != drop), 7)
    )
    fano_2del_it = sum(
        1 for i, j in combinations(range(7), 2)
        if is_iterated_tripartite(tuple(e for idx, e in enumerate(fano) if idx not in (i, j)), 7)
    )
    if fano_1del_non_it != 7 or fano_2del_it != 21:
        errors.append(f"Fano threshold mismatch: 1del={fano_1del_non_it}, 2del={fano_2del_it}")

    # 4. Thm 3.1 coloring
    red0 = tuple(thm31_coloring_red())
    red_pert = tuple(thm31_coloring_red(override_f1_02=99))
    if red0 != h3:
        errors.append(f"Thm 3.1 red0 != H_3: {red0}")
    if len(red_pert) != 5 or (0, 1, 2) in red_pert:
        errors.append(f"Thm 3.1 pert mismatch: {red_pert}")

    # 5. POSITIVE_CONTROL (4/4) & NEGATIVE_CONTROL (4/4)
    pos_pass = 0
    if m_dp[3] == 5 and m_dp[5] == 11 and m_dp[6] == 15 and m_dp[7] == 19 and m_dp[8] == 27:
        pos_pass += 1
    if b_dp[5] == 3 and b_dp[11] == 5 and b_dp[19] == 7 and b_dp[27] == 8 and b_dp[28] == 9:
        pos_pass += 1
    if not is_iterated_tripartite(h3, 6) and is_iterated_tripartite(h3_comps[0] + h3_comps[1], 6):
        pos_pass += 1
    if thm31_coloring_red() == list(h3):
        pos_pass += 1

    neg_pass = 0
    # NEGATIVE_CONTROL 1: False linear formula 2*k - 1 fails M(4)=9
    if (2 * 4 - 1) != m_dp[4]:
        neg_pass += 1
    # NEGATIVE_CONTROL 2: Naive superadditive conjecture beta(2a) <= 2*beta(a) violated at N=5 vs 2+2
    if b_dp[5] < b_dp[2] + b_dp[2]:
        neg_pass += 1
    # NEGATIVE_CONTROL 3: Adding edges (0,1,3), (0,2,3) to IT C_3^(3) embeds K_4^(3)- and breaks IT
    if not is_iterated_tripartite(c3_lin + ((0, 1, 3), (0, 2, 3)), 6):
        neg_pass += 1
    # NEGATIVE_CONTROL 4: Perturbed f1(0,2)=99 destroys exact 6-edge H_3
    if tuple(thm31_coloring_red(99)) != h3:
        neg_pass += 1

    if pos_pass != 4 or neg_pass != 4 or errors:
        print(f"FAIL errors={errors} POSITIVE_CONTROL={pos_pass}/4 NEGATIVE_CONTROL={neg_pass}/4")
        return 1

    print(
        "PASS: OLYMPUS #5 Gould-Sum Duality + Obstructions + Thm 3.1\n"
        f"  M(k)==gouldSum(k) k=1..128: 128/128 exact (mismatches={gould_mismatches})\n"
        f"  M(2^d)==3^d d=0..7: 8/8 exact\n"
        f"  beta(N)<=k <-> N<=gouldSum(k) k=1..10, N=1..{max_n}: exact (mismatches={duality_mismatches})\n"
        f"  non-pow2 M(k)^53 < k^84 k=3..128: exact (fails={non_pow2_fails})\n"
        f"  H3={len(h3)} edges non-IT (3/3 pairs IT); Fano 1-del non-IT={fano_1del_non_it}/7, 2-del IT={fano_2del_it}/21\n"
        f"  Thm 3.1 K_6^(3)->H_3 exact ({len(red0)} edges), pert={len(red_pert)} edges\n"
        f"  POSITIVE_CONTROL={pos_pass}/4 NEGATIVE_CONTROL={neg_pass}/4"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
