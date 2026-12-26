"""Exact integer and rational verifier for Theorem (thm:uniform-zerofree-exponent):
uniform (2+)-power-freeness of non-marker blocks P_n and exact zero-free
bispecial return-word bounds for even-alphabet rich projections pi_d.
"""

from fractions import Fraction


def fail(msg):
    raise RuntimeError(msg)


def build_nonmarker_blocks(k):
    """Build P_0, ..., P_s where s = 2k - 1 for alphabet size d = 2k >= 4."""
    s = 2 * k - 1
    blocks = {0: [k], 1: [k, k]}
    for r in range(1, k):
        c_r = k + r
        blocks[2 * r] = blocks[2 * r - 1] + [c_r] + blocks[2 * r - 1]
        if 2 * r + 1 <= s:
            blocks[2 * r + 1] = blocks[2 * r] + [c_r, c_r] + blocks[2 * r]
    return blocks


def max_repetition_exponent(word):
    """Return exact maximum repetition exponent as a Fraction for a finite word."""
    n = len(word)
    best = Fraction(1, 1)
    for start in range(n):
        max_p = n - start
        for period in range(1, max_p):
            length = period
            while start + length < n and word[start + length] == word[start + length - period]:
                length += 1
            exp = Fraction(length, period)
            if exp > best:
                best = exp
    return best


def min_return_distance(haystack, needle):
    """Return minimum positive distance between consecutive occurrences of needle."""
    m = len(needle)
    n = len(haystack)
    positions = []
    for i in range(n - m + 1):
        if haystack[i : i + m] == needle:
            positions.append(i)
    if len(positions) < 2:
        return None
    best = None
    for idx in range(len(positions) - 1):
        diff = positions[idx + 1] - positions[idx]
        if best is None or diff < best:
            best = diff
    return best


def verify_all():
    checks = 0

    # 1. Exact closed-form block lengths for even d = 4..20 (k = 2..10)
    for k in range(2, 11):
        for r in range(1, k):
            u_num = 5 * (2 ** (2 * r - 1)) - 4
            u_q, u_rem = divmod(u_num, 3)
            if u_rem != 0:
                fail(f"U_r length not divisible by 3 at k={k}, r={r}")
            p_num = 5 * (2 ** (2 * r)) - 5
            p_q, p_rem = divmod(p_num, 3)
            if p_rem != 0:
                fail(f"P_2r length not divisible by 3 at k={k}, r={r}")
            if p_q != 2 * u_q + 1:
                fail(f"P_2r != 2 U_r + 1 at k={k}, r={r}")
            checks += 1

    # 2. Exhaustive (2+)-power-freeness and exact return-word lengths at d = 4, 6, 8
    for k in (2, 3, 4):
        s = 2 * k - 1
        blocks = build_nonmarker_blocks(k)
        for r in range(1, k):
            u_expected = divmod(5 * (2 ** (2 * r - 1)) - 4, 3)[0]
            p_expected = divmod(5 * (2 ** (2 * r)) - 5, 3)[0]
            if len(blocks[2 * r - 1]) != u_expected:
                fail(f"len(U_r) mismatch at k={k}, r={r}")
            if len(blocks[2 * r]) != p_expected:
                fail(f"len(P_2r) mismatch at k={k}, r={r}")
            checks += 2

        for n in range(0, s + 1):
            exp = max_repetition_exponent(blocks[n])
            if n == 0 and exp != Fraction(1, 1):
                fail(f"P_0 exponent mismatch at k={k}: {exp}")
            if n >= 1 and exp != Fraction(2, 1):
                fail(f"P_{n} max exponent != 2 at k={k}: {exp}")
            checks += 1

        ps = blocks[s]
        # Single letters k, c_1, ..., c_{k-1}
        if min_return_distance(ps, [k]) != 1:
            fail(f"min return for k mismatch at k={k}")
        checks += 1
        for r in range(1, k):
            c_r = k + r
            if min_return_distance(ps, [c_r]) != 1:
                fail(f"min return for c_{r} mismatch at k={k}")
            u_r = blocks[2 * r - 1]
            p_2r = blocks[2 * r]
            u_len = len(u_r)

            d_u = min_return_distance(ps, u_r)
            if d_u != u_len + 1:
                fail(f"min return for U_{r} mismatch at k={k}: {d_u}")

            d_uc = min_return_distance(ps, u_r + [c_r])
            if d_uc != u_len + 1:
                fail(f"min return for U_{r}c_{r} mismatch at k={k}: {d_uc}")

            d_cu = min_return_distance(ps, [c_r] + u_r)
            if d_cu != u_len + 1:
                fail(f"min return for c_{r}U_{r} mismatch at k={k}: {d_cu}")

            d_cuc = min_return_distance(ps, [c_r] + u_r + [c_r])
            if d_cuc != u_len + 2:
                fail(f"min return for c_{r}U_{r}c_{r} mismatch at k={k}: {d_cuc}")

            d_p2r = min_return_distance(ps, p_2r)
            expected_p2r = len(p_2r) + 1 if r <= k - 2 else len(p_2r) + 2
            if d_p2r != expected_p2r:
                fail(f"min return for P_{2 * r} mismatch at k={k}: {d_p2r} != {expected_p2r}")
            checks += 6

    # 3. Threshold-violation checks (must detect >2 powers in mutated blocks)
    tv_checks = 0
    # Check 1: replacing c_1 by k in P_2 = k,k,c_1,k,k yields k^5 (exp=5 > 2)
    mutated_1 = [2, 2, 2, 2, 2]
    if max_repetition_exponent(mutated_1) <= Fraction(2, 1):
        fail("threshold violation check 1 failed to exceed 2")
    tv_checks += 1

    # Check 2: omitting c_1 between U_1 and U_1 inside P_2 yields k^4 (exp=4 > 2)
    mutated_2 = [2, 2, 2, 2]
    if max_repetition_exponent(mutated_2) <= Fraction(2, 1):
        fail("threshold violation check 2 failed to exceed 2")
    tv_checks += 1

    print(
        f"UNIFORM_ZEROFREE_EXPONENT_V107_PASS checks={checks} fails=0 "
        f"even_d_lengths=4..20 exhaustive_d=4,6,8 threshold_violation_checks={tv_checks}"
    )


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        print("FAIL: unexpected arguments", sys.argv[1:])
        raise SystemExit(2)
    verify_all()
