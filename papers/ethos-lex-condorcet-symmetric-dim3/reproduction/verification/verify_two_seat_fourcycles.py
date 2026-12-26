#!/usr/bin/env python3
"""Exact integer verification of the two-seat analysis for 2 x Z_4 on 8 candidates.

Uses only the Python 3 standard library and exact integer arithmetic (zero floats,
zero asserts, zero true division, zero dynamic evaluation). Checks:
  1. Full pair-orbit and ranking-orbit reconstruction under G = 2 x Z_4
     (8 pair orbits, 42 stabilizer-reduced rows, 10,080 ranking orbits,
     4,422 unique columns).
  2. Elementary two-orbit upper bound min(rho_p({0,1}), rho_p({4,6})) <= 1/2:
     - within-block rows have max <= 2 across all 10,080 ranking orbits;
     - all 16 cross-block pairs (a, b) in {4,5,6,7} x {0,1,2,3} admit a unique
       shift d in {0,1,2,3} pairing translates into 4 mutually exclusive pairs,
       and satisfy M_({0,1},a) + M_({4,6},b) <= 4 across all 10,080 orbits.
  3. Explicit eight-ballot counterexample to two-seat sufficiency (Example 2):
     G-invariant, all 28 pairs have opposition exactly 4/8 = 1/2 (hence no
     1/2-undominated pair exists), and triples have opposition counts
     [(2, 8), (3, 40), (4, 8)] (so Condorcet dimension is exactly 3).
  4. Separation from the three-seat extremal profile (Example 1):
     triples have opposition counts [(3, 52), (4, 4)] (minimum 3/8), whereas
     pairs have opposition counts [(3, 14), (4, 14)] (minimum 3/8 < 1/2,
     so Example 1 has Condorcet dimension 2).
  5. Built-in AST self-audit and control perturbation check.
"""
import ast
from collections import Counter
from itertools import combinations, permutations
from pathlib import Path
import sys


def fail(msg):
    sys.stderr.write("VERIFICATION_FAILED: " + msg + "\n")
    sys.exit(1)


def ast_self_audit(script_path):
    source = Path(script_path).read_text(encoding="utf-8")
    tree = ast.parse(source)
    bad_assert = 0
    bad_div = 0
    bad_float = 0
    bad_dyn = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            bad_assert += 1
        elif isinstance(node, ast.Div):
            bad_div += 1
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            bad_float += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "eval", "exec", "compile"):
                bad_dyn += 1
    if bad_assert or bad_div or bad_float or bad_dyn:
        fail(
            f"AST audit failed: assert={bad_assert} div={bad_div} "
            f"float={bad_float} dyn={bad_dyn}"
        )


def build_shifts():
    return [tuple(4 * (a // 4) + (a + k) % 4 for a in range(8)) for k in range(4)]


def orbit_profile_check(base_rankings, shifts):
    ballots = [tuple(g[a] for a in r) for r in base_rankings for g in shifts]
    ballot_counter = Counter(ballots)
    for g in shifts:
        relabeled = Counter(tuple(g[a] for a in b) for b in ballots)
        if relabeled != ballot_counter:
            fail("Profile is not G-invariant")
    positions = [{a: idx for idx, a in enumerate(b)} for b in ballots]
    pair_counts = Counter()
    for pair in combinations(range(8), 2):
        opp = max(
            sum(1 for pos in positions if all(pos[a] < pos[s] for s in pair))
            for a in range(8)
            if a not in pair
        )
        pair_counts[opp] += 1
    triple_counts = Counter()
    for triple in combinations(range(8), 3):
        opp = max(
            sum(1 for pos in positions if all(pos[a] < pos[s] for s in triple))
            for a in range(8)
            if a not in triple
        )
        triple_counts[opp] += 1
    return ballots, positions, sorted(pair_counts.items()), sorted(triple_counts.items())


def main():
    ast_self_audit(__file__)
    shifts = build_shifts()

    # 1. Reconstruct pair orbits and stabilizer-reduced outsider rows.
    pair_reps = []
    seen_pairs = set()
    for pair in combinations(range(8), 2):
        canon = min(tuple(sorted(g[a] for a in pair)) for g in shifts)
        if canon not in seen_pairs:
            seen_pairs.add(canon)
            pair_reps.append(canon)
    if len(pair_reps) != 8:
        fail(f"Expected 8 pair orbits, got {len(pair_reps)}")

    rows_meta = []
    for pair in pair_reps:
        stab = [g for g in shifts if tuple(sorted(g[a] for a in pair)) == pair]
        seen_out = set()
        for a in range(8):
            if a in pair:
                continue
            ca = min(g[a] for g in stab)
            if ca not in seen_out:
                seen_out.add(ca)
                rows_meta.append((pair, a))
    if len(rows_meta) != 42:
        fail(f"Expected 42 stabilizer-reduced rows, got {len(rows_meta)}")

    # 2. Reconstruct all 10,080 ranking orbits and build exact integer counts.
    rankings = [
        (lead,) + tail
        for lead in (0, 4)
        for tail in permutations([a for a in range(8) if a != lead])
    ]
    if len(rankings) != 10080:
        fail(f"Expected 10080 ranking orbits, got {len(rankings)}")

    # Precompute inverse positions for each ranking orbit representative.
    pos_list = []
    for rk in rankings:
        pos = [0] * 8
        for idx, cand in enumerate(rk):
            pos[cand] = idx
        pos_list.append(pos)

    # Precompute row vectors for all 42 rows and count unique columns.
    row_map = {}
    all_rows = []
    for pair, a in rows_meta:
        s0, s1 = pair
        vec = [0] * len(pos_list)
        for g in shifts:
            ga = g[a]
            gs0 = g[s0]
            gs1 = g[s1]
            for j, pos in enumerate(pos_list):
                pa = pos[ga]
                if pa < pos[gs0] and pa < pos[gs1]:
                    vec[j] += 1
        row_map[(pair, a)] = vec
        all_rows.append(vec)

    unique_cols = set(zip(*all_rows))
    if len(unique_cols) != 4422:
        fail(f"Expected 4422 unique columns, got {len(unique_cols)}")

    # 3. Verify elementary two-orbit upper bound on {0,1} and {4,6}.
    # Within-block rows: ({0,1}, 2), ({0,1}, 3), ({4,6}, 5) [and 7 by g^2].
    for key in (((0, 1), 2), ((0, 1), 3), ((4, 6), 5)):
        mx = max(row_map[key])
        if mx > 2:
            fail(f"Within-block row {key} exceeded 2: max={mx}")

    # Cross-block pairs: for every a in {4,5,6,7} and b in {0,1,2,3},
    # check the explicit bijection shift d and exhaustive column sum <= 4.
    # For {4,6}, stabilizer {1, g^2} identifies b with b+2 mod 4, so map b -> b % 2.
    cross_checked = 0
    for a in (4, 5, 6, 7):
        for b in (0, 1, 2, 3):
            valid_d = [
                d
                for d in range(4)
                if (b + d) % 4 in (0, 1) and (d % 2) == (a % 2)
            ]
            if len(valid_d) != 1:
                fail(f"Expected unique shift d for (a={a}, b={b}), got {valid_d}")
            d = valid_d[0]
            for k in range(4):
                j = (k + d) % 4
                gk_a = shifts[k][a]
                gk_01 = (shifts[k][0], shifts[k][1])
                gj_b = shifts[j][b]
                gj_46 = (shifts[j][4], shifts[j][6])
                if gj_b not in gk_01 or gk_a not in gj_46:
                    fail(f"Bijection pairing failed for (a={a}, b={b}, k={k}, j={j})")
            b_rep = b % 2
            vec_a = row_map[((0, 1), a)]
            vec_b = row_map[((4, 6), b_rep)]
            mx_sum = max(x + y for x, y in zip(vec_a, vec_b))
            if mx_sum != 4:
                fail(f"Expected max pair sum 4 for (a={a}, b={b}), got {mx_sum}")
            cross_checked += 1
    if cross_checked != 16:
        fail(f"Expected 16 cross-block pairs checked, got {cross_checked}")

    # 4. Verify Example 2 (8-ballot counterexample to two-seat sufficiency).
    base2 = [
        (0, 6, 2, 3, 4, 1, 5, 7),
        (4, 1, 6, 7, 3, 0, 2, 5),
    ]
    _, pos2, ex2_pairs, ex2_triples = orbit_profile_check(base2, shifts)
    if ex2_pairs != [(4, 28)]:
        fail(f"Example 2 pair opposition mismatch: {ex2_pairs}")
    if ex2_triples != [(2, 8), (3, 40), (4, 8)]:
        fail(f"Example 2 triple opposition mismatch: {ex2_triples}")

    witnesses = [
        ((0, 1), 4),
        ((0, 2), 1),
        ((0, 4), 7),
        ((0, 5), 3),
        ((0, 6), 7),
        ((0, 7), 1),
        ((4, 5), 3),
        ((4, 6), 0),
    ]
    for pair, a in witnesses:
        cnt = sum(1 for pos in pos2 if all(pos[a] < pos[s] for s in pair))
        if cnt != 4:
            fail(f"Example 2 witness {pair} <- {a} had count {cnt}, expected 4")

    # 5. Verify Example 1 separation (3/8 extremal for triples, but dim 2 on pairs).
    base1 = [
        (0, 1, 2, 3, 4, 5, 6, 7),
        (4, 5, 6, 3, 1, 0, 2, 7),
    ]
    _, _, ex1_pairs, ex1_triples = orbit_profile_check(base1, shifts)
    if ex1_triples != [(3, 52), (4, 4)]:
        fail(f"Example 1 triple opposition mismatch: {ex1_triples}")
    if ex1_pairs != [(3, 14), (4, 14)]:
        fail(f"Example 1 pair opposition mismatch: {ex1_pairs}")

    # 6. Control check: swapping candidates 0 and 6 in base2[0] drops a pair below 4/8.
    perturbed = [
        (6, 0, 2, 3, 4, 1, 5, 7),
        (4, 1, 6, 7, 3, 0, 2, 5),
    ]
    _, _, pert_pairs, _ = orbit_profile_check(perturbed, shifts)
    if pert_pairs[0][0] >= 4:
        fail(f"Control perturbation unexpectedly preserved >=4/8: {pert_pairs}")

    print(
        "TWO_SEAT_FOURCYCLES_PASS "
        f"pair_orbits={len(pair_reps)} rows={len(rows_meta)} "
        f"ranking_orbits={len(rankings)} unique_cols={len(unique_cols)} "
        f"cross_pairs={cross_checked} ex2_pairs={ex2_pairs} "
        f"ex2_triples={ex2_triples} ex1_pairs={ex1_pairs} "
        f"control_min_pair={pert_pairs[0][0]}/8 ast_audit=OK"
    )


if __name__ == "__main__":
    main()
