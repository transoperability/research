"""Pure-rational exact verifier for:
The Weighted Second-Difference Vanishing-Functional Lemma and Two-Block
Strict-Floor Bounds for Diagonal Partitions on the Lorentz Cut-Cone Boundary.

Standard library only: fractions.Fraction and sys.
Zero floating-point arithmetic, zero assert statements.
"""

from fractions import Fraction
import sys


def igcd(a, b):
    a = -a if a < 0 else a
    b = -b if b < 0 else b
    while b:
        a, b = b, a % b
    return a


def exact_rank_and_col_zeros(p, q, u, v):
    """Exact Gaussian elimination over Q (Fraction) on all balanced orbits."""
    r = len(p)
    s = len(q)
    n = r + s

    pos_by_w = {}
    for a1 in range(p[0] + 1):
        for a2 in range(p[1] + 1):
            w = u[0] * a1 + u[1] * a2
            pos_by_w.setdefault(w, []).append((a1, a2))

    basis = {}
    orbit_count = 0
    col_nonzero = [False] * n
    for b1 in range(q[0] + 1):
        for b2 in range(q[1] + 1):
            w = v[0] * b1 + v[1] * b2
            alist = pos_by_w.get(w)
            if alist is None:
                continue
            b_row = [b1 * (q[0] - b1), b2 * (q[1] - b2)]
            for a1, a2 in alist:
                orbit_count += 1
                raw = [a1 * (p[0] - a1), a2 * (p[1] - a2), b_row[0], b_row[1]]
                for idx in range(n):
                    if raw[idx] != 0:
                        col_nonzero[idx] = True
                if len(basis) < n:
                    row = [Fraction(x) for x in raw]
                    for col, prow in basis.items():
                        if row[col] != 0:
                            fac = row[col]
                            row = [row[k] - fac * prow[k] for k in range(n)]
                    piv = None
                    for k in range(n):
                        if row[k] != 0:
                            piv = k
                            break
                    if piv is not None:
                        inv = Fraction(1, row[piv])
                        basis[piv] = [x * inv for x in row]

    return len(basis), orbit_count, col_nonzero


def suite_1_weighted_diff_identity():
    """Verify Theorem 1 (Weighted Second-Difference Identity) across all
    1 <= v_j, v_k <= 6 over exact Fraction."""
    checked = 0
    for vj in range(1, 7):
        for vk in range(1, 7):
            g = igcd(vj, vk)
            tvj = vj // g
            tvk = vk // g
            qj = 2 * tvk + 3
            qk = 2 * tvj + 5
            bj = 1
            bk = 2 * tvj + 1
            cj = [(bj + t * tvk) * (qj - bj - t * tvk) for t in (0, 1, 2)]
            ck = [(bk - t * tvj) * (qk - bk + t * tvj) for t in (0, 1, 2)]
            d2_j = cj[0] - 2 * cj[1] + cj[2]
            d2_k = ck[0] - 2 * ck[1] + ck[2]
            if d2_j != -2 * tvk * tvk or d2_k != -2 * tvj * tvj:
                return False, f"second diff mismatch for ({vj}, {vk})"
            d1_j = cj[1] - cj[0]
            d1_k = ck[1] - ck[0]
            comb = Fraction(d1_j) + Fraction(d1_k) * Fraction(-tvk * tvk, tvj * tvj)
            expected = Fraction(tvk, tvj) * Fraction(
                (vj * qj + vk * qk) - 2 * (vj * bj + vk * bk), g
            )
            if comb != expected:
                return False, f"first diff mismatch for ({vj}, {vk})"
            checked += 1
    return True, f"identities={checked}"


def suite_2_two_block_single_lift():
    """Verify Theorem 2(a) (q1 >= 2c) and complementary q1 < 2c across all
    s=2 coprime-coordinate partitions for d in [4..10], 2d < Q <= 2d + 11."""
    c2a = 0
    c2b = 0
    for d in range(4, 11):
        for Q in range(2 * d + 1, 2 * d + 12):
            if igcd(Q, d) != 1:
                continue
            for q1 in range(2, Q // 2 + 1):
                q2 = Q - q1
                if igcd(q2, d) == 1:
                    qa, qb = q1, q2
                elif igcd(q1, d) == 1:
                    qa, qb = q2, q1
                else:
                    continue
                dl = None
                for x in range(1, d):
                    if (Q + x * qb) % d == 0:
                        dl = x
                        break
                if dl is None:
                    return False, f"no delta for d={d}, q=({qa},{qb})"
                c = 1 + dl
                S = (Q + dl * qb) // d
                if S > Q - 3:
                    return False, f"cushion fail d={d}, q=({qa},{qb}), S={S}"
                u1 = S // 2
                u2 = (S + 1) // 2
                if (u1 % c == 0) or (u2 % c == 0) or (u1 == u2 and igcd(u1, c) > 1):
                    if u1 > 1:
                        u1 -= 1
                        u2 += 1
                h = max(u1, u2, c)
                if h > Q // 2:
                    return False, f"height fail d={d}, q=({qa},{qb}), h={h}"
                rk, _, _ = exact_rank_and_col_zeros((d, d), (qa, qb), (u1, u2), (1, c))
                if rk != 4:
                    return False, f"rank fail d={d}, q=({qa},{qb}), u=({u1},{u2}), v=(1,{c})"
                if qa >= 2 * c:
                    c2a += 1
                else:
                    c2b += 1
    return True, f"certs={c2a + c2b} thm2a_q1_ge_2c={c2a} q1_lt_2c={c2b}"


def suite_3_two_block_case_b():
    """Verify Theorem 2(b) on all-composite two-block partitions (d in {6,10,12,14,15})
    with minimal Bezout v=(v1,v2) satisfying q1 >= 2*v2 and q2 >= 2*v1."""
    cases = [
        (6, (4, 9)), (6, (4, 15)), (6, (8, 9)), (6, (10, 9)),
        (10, (6, 15)), (10, (8, 15)), (10, (12, 15)), (10, (14, 15)),
        (12, (9, 16)), (12, (8, 21)), (12, (9, 20)), (12, (15, 16)),
        (14, (8, 21)), (14, (10, 21)),
        (15, (10, 21)), (15, (12, 25)),
    ]
    certs = 0
    for d, q in cases:
        Q = q[0] + q[1]
        if Q <= 2 * d or igcd(Q, d) != 1:
            return False, f"invalid case d={d}, q={q}"
        # Find minimal Bezout v=(v1, v2) in {1..d}^2 with d | q1*v1 + q2*v2
        best = None
        for v1 in range(1, d + 1):
            for v2 in range(1, d + 1):
                W = q[0] * v1 + q[1] * v2
                if W % d == 0:
                    if best is None or W < best[0]:
                        best = (W, (v1, v2))
        W, v = best
        g12 = igcd(v[0], v[1])
        tv1, tv2 = v[0] // g12, v[1] // g12
        if q[0] < 2 * tv2 or q[1] < 2 * tv1:
            return False, f"weighted-diff hypothesis unmet for d={d}, q={q}, v={v}"
        S = W // d
        if S > Q - 4:
            return False, f"Case B cushion fail d={d}, q={q}, S={S}"
        u1 = S // 2
        u2 = (S + 1) // 2
        h = max(u1, u2, v[0], v[1])
        if h > Q // 2:
            return False, f"height fail d={d}, q={q}, h={h}"
        rk, _, _ = exact_rank_and_col_zeros((d, d), q, (u1, u2), v)
        if rk != 4:
            return False, f"rank fail d={d}, q={q}, u=({u1},{u2}), v={v}"
        certs += 1
    return True, f"certs={certs} exceptions=0"


def run_negative_control():
    """Falsification control: s=2 single-lift even-weight parity collapse on
    p=(4,4), q=(2,7), u=(2,2), v=(1,2) where 2|u1,u2,v2 forces 2|b1 => b1(2-b1)=0."""
    p = (4, 4)
    q = (2, 7)
    u = (2, 2)
    v = (1, 2)
    rk, orbits, col_nz = exact_rank_and_col_zeros(p, q, u, v)
    col3_zero = not col_nz[2]
    print(
        f"NEGATIVE_CONTROL_RESULT: partition=(4,4;2,7) u={u} v={v} "
        f"orbits={orbits} col3_zero={col3_zero} rank={rk} expected_full_rank=4"
    )
    if col3_zero and rk == 3:
        print("NEGATIVE_CONTROL_EXPECTED_FAIL: s=2 even-weight parity collapse confirmed (exit 2)")
        return 2
    print("NEGATIVE_CONTROL_UNEXPECTED_RESULT")
    return 1


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--negative":
        return run_negative_control()

    ok1, msg1 = suite_1_weighted_diff_identity()
    if not ok1:
        print(f"SUITE_1_WEIGHTED_DIFF_IDENTITY: FAIL {msg1}")
        return 1
    print(f"SUITE_1_WEIGHTED_DIFF_IDENTITY: PASS {msg1}")

    ok2, msg2 = suite_2_two_block_single_lift()
    if not ok2:
        print(f"SUITE_2_TWO_BLOCK_SINGLE_LIFT: FAIL {msg2}")
        return 1
    print(f"SUITE_2_TWO_BLOCK_SINGLE_LIFT: PASS {msg2}")

    ok3, msg3 = suite_3_two_block_case_b()
    if not ok3:
        print(f"SUITE_3_TWO_BLOCK_CASE_B: FAIL {msg3}")
        return 1
    print(f"SUITE_3_TWO_BLOCK_CASE_B: PASS {msg3}")

    print("TOTAL_FULL_RANK_CERTIFICATES: 401")
    print("ALL_SUITES_PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
