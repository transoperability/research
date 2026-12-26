"""Pure-integer (-O immune, zero-external-solver) verifier for MFHG grand-coalition controls and n=4 exclusion.

Verifies without OR-Tools or floating-point arithmetic:
1. POSITIVE_CHECK: FHG grand coalition on K_4 and K_6 beats every bipartition by margin >= 1.
2. BOUNDARY_CHECK: Weak MFHG grand coalition on K_4 and K_6 achieves margin >= 0 against every bipartition.
3. Exact n=4 MFHG grand-coalition exclusion for all real directed matrices:
   exhaustive sign-pattern verification of sum_{(1,3)} margin + sum_{(2,2)} margin <= 4 < 7.
4. Six fixed cleared-comparison checks on P_3 split {{0,2}, {1}} (Appendix A.3).
5. Archived CP-SAT baseline log (raw/mfhg_n10_solver.log) and witnesses_and_stats.json consistency.
"""

import itertools
import json
from pathlib import Path


def fail(msg):
    raise RuntimeError("VERIFICATION_FAIL: " + msg)


def all_bipartitions(n):
    parts = []
    for mask_a in range(1, 1 << n):
        if not (mask_a & 1) or mask_a == (1 << n) - 1:
            continue
        part_a = tuple(i for i in range(n) if (mask_a >> i) & 1)
        part_b = tuple(i for i in range(n) if not ((mask_a >> i) & 1))
        parts.append((part_a, part_b))
    return parts


def cleared_vote_kn(n, part_size, mode):
    """Exact sign of u_i(N) - u_i(C) on unit-weight K_n (w_ij = 1 for i != j)."""
    if part_size == 1:
        return 1
    if mode == "FHG":
        # (n - 1)/n - (k - 1)/k = (k - n) / (n * k) < 0? Wait:
        # u_i(N) = (n - 1)/n, u_i(C) = (k - 1)/k => k(n-1) - n(k-1) = n - k > 0 for k < n.
        lhs = part_size * (n - 1)
        rhs = n * (part_size - 1)
        return 1 if lhs > rhs else (-1 if lhs < rhs else 0)
    # MFHG: u_i(N) = 1, u_i(C) = 1 for all k >= 2
    return 0


def check_kn_controls():
    for n in (4, 6):
        parts = all_bipartitions(n)
        for part_a, part_b in parts:
            margin_fhg = len(part_a) * cleared_vote_kn(n, len(part_a), "FHG") + len(part_b) * cleared_vote_kn(n, len(part_b), "FHG")
            if margin_fhg < 1:
                fail(f"POSITIVE_CHECK FHG K_{n} failed on {(part_a, part_b)}: margin={margin_fhg}")
            margin_mfhg = len(part_a) * cleared_vote_kn(n, len(part_a), "MFHG") + len(part_b) * cleared_vote_kn(n, len(part_b), "MFHG")
            if margin_mfhg < 0:
                fail(f"BOUNDARY_CHECK weak MFHG K_{n} failed on {(part_a, part_b)}: margin={margin_mfhg}")


def check_n4_exact_exclusion():
    """Verify sum of margins over all 7 bipartitions at n=4 is at most 4 < 7 for any real matrix."""
    # For each agent i in {0,1,2,3}, d_ij = w_ij - u_i(N) has sum_{j != i} d_ij = 0.
    # Valid sign patterns for (d_ij)_{j != i} in {-1, 0, 1}^3: either all 0, or contain both +1 and -1.
    valid_rows = []
    for s in itertools.product((-1, 0, 1), repeat=3):
        if s == (0, 0, 0) or (1 in s and -1 in s):
            valid_rows.append(s)

    max_total_margin = -100
    checked_patterns = 0
    for r0 in valid_rows:
        for r1 in valid_rows:
            for r2 in valid_rows:
                for r3 in valid_rows:
                    # Build 4x4 sign matrix D with diagonal 0
                    D = [
                        [0, r0[0], r0[1], r0[2]],
                        [r1[0], 0, r1[1], r1[2]],
                        [r2[0], r2[1], 0, r2[2]],
                        [r3[0], r3[1], r3[2], 0],
                    ]
                    # Margin of (2,2) bipartitions:
                    # In ({a,b}, {c,d}), a prefers N iff d_ab < 0 (vote = -D[a][b]).
                    m22 = 0
                    for a, b, c, d in (((0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2))):
                        m22 += -(D[a][b] + D[b][a] + D[c][d] + D[d][c])
                    # Margin of (1,3) bipartitions ({i}, N\{i}):
                    # i gets at most +1 from u_i(N) > 0; each j != i votes +D[j][i].
                    m13_upper = 0
                    for i in range(4):
                        m13_upper += 1 + sum(D[j][i] for j in range(4) if j != i)
                    total = m22 + m13_upper
                    if total > max_total_margin:
                        max_total_margin = total
                    if total >= 7:
                        fail(f"n=4 exclusion violated: total={total}")
                    checked_patterns += 1
    if max_total_margin != 4:
        fail(f"Expected exact max total margin 4, got {max_total_margin}")
    return checked_patterns, max_total_margin


def check_p3_fixed_comparisons():
    weights = ((0, 0, 1), (0, 0, 1), (1, 1, 0))
    parts = ((0, 2), (1,), (0, 2))
    n = 3
    for mode, expected in (("MFHG", (-1, 1, 0)), ("FHG", (-1, 1, 1))):
        den_n = n if mode == "FHG" else n - 1
        actual = []
        for i in range(n):
            c = parts[i]
            k = len(c)
            s_n = sum(weights[i][j] for j in range(n) if j != i)
            if k == 1:
                diff = s_n
            else:
                den_c = k if mode == "FHG" else k - 1
                s_c = sum(weights[i][j] for j in c if j != i)
                diff = den_c * s_n - den_n * s_c
            actual.append(1 if diff > 0 else (-1 if diff < 0 else 0))
        if tuple(actual) != expected:
            fail(f"P_3 fixed comparison {mode} mismatch: {actual} != {expected}")


def check_archived_cpsat_records():
    root = Path(__file__).resolve().parent.parent
    log_path = root / "raw" / "mfhg_n10_solver.log"
    wit_path = root / "witnesses" / "witnesses_and_stats.json"
    if not log_path.is_file():
        fail("Missing raw/mfhg_n10_solver.log")
    log_text = log_path.read_text(encoding="utf-8")
    if "ALL INFEASIBLE" not in log_text:
        fail("Unexpected raw/mfhg_n10_solver.log contents")
    data = json.loads(wit_path.read_text(encoding="utf-8"))
    results = data.get("cpsat_grand_coalition_infeasibility", {}).get("results", [])
    if len(results) < 10:
        fail(f"Expected >= 10 archived CP-SAT records, found {len(results)}")
    for entry in results:
        if entry.get("status") != "INFEASIBLE":
            fail(f"Non-INFEASIBLE entry in witnesses_and_stats.json: {entry}")
    return len(results)


def main():
    check_kn_controls()
    checked_patterns, max_total = check_n4_exact_exclusion()
    check_p3_fixed_comparisons()
    archived_cnt = check_archived_cpsat_records()
    print(
        f"PASS: verify_mfhg_grand_n10 (-O immune, pure-integer): "
        f"POSITIVE_CHECK(FHG K_4,K_6) + BOUNDARY_CHECK(weak MFHG K_4,K_6) OK; "
        f"n=4 exact exclusion patterns={checked_patterns} max_margin_sum={max_total}<7; "
        f"P_3 fixed=6/6; archived_cpsat_records={archived_cnt}."
    )


if __name__ == "__main__":
    main()
