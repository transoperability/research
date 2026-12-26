#!/usr/bin/env python3
"""Exact rational certification for universal open realizability of all
(r, s)-block symmetric partitions (r >= 2, s >= 2) on the Lorentz cut-cone
boundary.

Standard-library only: fractions and sys. Zero floating-point operations and
zero assert statements. Dual-mode invariant under -I -S -B and -I -S -B -O.
"""

from fractions import Fraction
import sys


def fail(msg):
    sys.stderr.write("VERIFICATION_FAILED: " + msg + "\n")
    sys.exit(2)


def det_exact(matrix):
    n = len(matrix)
    a = [[Fraction(x) for x in row] for row in matrix]
    det = Fraction(1)
    for col in range(n):
        piv = -1
        for r in range(col, n):
            if a[r][col] != 0:
                piv = r
                break
        if piv == -1:
            return Fraction(0)
        if piv != col:
            a[col], a[piv] = a[piv], a[col]
            det = -det
        pv = a[col][col]
        det *= pv
        for r in range(col + 1, n):
            if a[r][col] != 0:
                factor = a[r][col] / pv
                for j in range(col, n):
                    a[r][j] -= factor * a[col][j]
    return det


def prod_int(vals):
    out = 1
    for x in vals:
        out *= x
    return out


def verify_certificate(p_list, q_list, u_list, v_list, orbits, expected_abs_det=None):
    r = len(p_list)
    s = len(q_list)
    if len(u_list) != r or len(v_list) != s:
        fail("weight dimension mismatch")
    for x in u_list + v_list:
        if x <= 0:
            fail("non-positive weight")
    lhs_tot = sum(p * u for p, u in zip(p_list, u_list))
    rhs_tot = sum(q * v for q, v in zip(q_list, v_list))
    if lhs_tot != rhs_tot:
        fail("global balance mismatch")
    if len(orbits) != r + s:
        fail("orbit count mismatch")
    mat = []
    for a_vec, b_vec in orbits:
        if len(a_vec) != r or len(b_vec) != s:
            fail("orbit dimension mismatch")
        for a, p in zip(a_vec, p_list):
            if a < 0 or a > p:
                fail("positive orbit out of bounds")
        for b, q in zip(b_vec, q_list):
            if b < 0 or b > q:
                fail("negative orbit out of bounds")
        if all(a == 0 for a in a_vec) and all(b == 0 for b in b_vec):
            fail("trivial zero orbit")
        if all(a == p for a, p in zip(a_vec, p_list)) and all(
            b == q for b, q in zip(b_vec, q_list)
        ):
            fail("trivial full orbit")
        if sum(a * u for a, u in zip(a_vec, u_list)) != sum(
            b * v for b, v in zip(b_vec, v_list)
        ):
            fail("orbit balance mismatch")
        row = [a * (p - a) for a, p in zip(a_vec, p_list)] + [
            b * (q - b) for b, q in zip(b_vec, q_list)
        ]
        mat.append(row)
    d = det_exact(mat)
    if d == 0:
        fail("singular cut-orbit matrix for " + str((p_list, q_list)))
    if expected_abs_det is not None and abs(d) != Fraction(expected_abs_det):
        fail(
            "determinant mismatch for "
            + str((p_list, q_list))
            + ": got "
            + str(abs(d))
            + ", expected "
            + str(expected_abs_det)
        )
    return d


def coin_represent(q_list, v_list, target):
    """Deterministic greedy representation for coin weights v_j in {1, 2, 3}
    when at least max(v_j) - 1 total capacity is held by unit-weight coins."""
    s = len(q_list)
    b = [0] * s
    rem = target
    # First assign non-unit coins greedily
    for j in range(s):
        if v_list[j] > 1:
            take = min(q_list[j], rem // v_list[j])
            b[j] = take
            rem -= take * v_list[j]
    # Then fill remainder with unit-weight coins
    for j in range(s):
        if v_list[j] == 1 and rem > 0:
            take = min(q_list[j], rem)
            b[j] = take
            rem -= take
    if rem != 0:
        fail("coin representation failed for target " + str(target))
    return b


def certify_two_star(p_list, q_list):
    """Theorem 2: Two-Star Block-Diagonal Engine for (r >= 3 or p_1 >= 4) and
    (s >= 3 or q_1 >= 4), assuming p_list and q_list sorted descending."""
    r = len(p_list)
    s = len(q_list)
    p_star = p_list[:-1]
    p_last = p_list[-1]
    q_star = q_list[:-1]
    q_last = q_list[-1]
    P1 = sum(p_star)
    Q1 = sum(q_star)
    b1 = q_last // 2
    a2 = p_last // 2
    D1 = P1 * b1 - q_last
    D2 = Q1 * a2 - p_last
    if D1 <= 0 or D2 <= 0:
        fail("two-star imbalance not positive")

    u = [b1 * D2] * (r - 1) + [D1]
    v = [a2 * D1] * (s - 1) + [D2]

    orbits = []
    # Star 1: (p_1,...,p_{r-1}) paired with q_s
    if r >= 3:
        for i in range(r - 1):
            a_vec = [0] * r
            a_vec[i] = 1
            b_vec = [0] * s
            b_vec[s - 1] = b1
            orbits.append((a_vec, b_vec))
        a_vec = [0] * r
        a_vec[0] = 1
        a_vec[1] = 1
        b_vec = [0] * s
        b_vec[s - 1] = 2 * b1
        orbits.append((a_vec, b_vec))
        det1 = 2 * (b1 * b1) * prod_int([x - 1 for x in p_star])
    else:
        orbits.append(([1, 0], [0] * (s - 1) + [b1]))
        orbits.append(([2, 0], [0] * (s - 1) + [2 * b1]))
        det1 = 2 * b1 * D1

    # Star 2: (q_1,...,q_{s-1}) paired with p_r
    if s >= 3:
        for j in range(s - 1):
            a_vec = [0] * r
            a_vec[r - 1] = a2
            b_vec = [0] * s
            b_vec[j] = 1
            orbits.append((a_vec, b_vec))
        a_vec = [0] * r
        a_vec[r - 1] = 2 * a2
        b_vec = [0] * s
        b_vec[0] = 1
        b_vec[1] = 1
        orbits.append((a_vec, b_vec))
        det2 = 2 * (a2 * a2) * prod_int([x - 1 for x in q_star])
    else:
        orbits.append(([0] * (r - 1) + [a2], [1, 0]))
        orbits.append(([0] * (r - 1) + [2 * a2], [2, 0]))
        det2 = 2 * a2 * D2

    verify_certificate(p_list, q_list, u, v, orbits, expected_abs_det=det1 * det2)


def certify_anchor_22(q_list):
    """Proposition 1: Universal Anchor-Star for (2, 2; q_1, ..., q_s), s >= 2."""
    s = len(q_list)
    Q = sum(q_list)
    pq = prod_int([q - 1 for q in q_list])
    if Q % 2 == 0:
        v = [1] * s
        u = [1, Q // 2 - 1]
        orbits = []
        for j in range(s):
            b = [0] * s
            b[j] = 1
            orbits.append(([1, 0], b))
        b12 = [0] * s
        b12[0] = 1
        b12[1] = 1
        orbits.append(([2, 0], b12))
        orbits.append(([0, 1], coin_represent(q_list, v, u[1])))
        verify_certificate([2, 2], q_list, u, v, orbits, expected_abs_det=2 * pq)
    else:
        idx_odd = -1
        for i, q in enumerate(q_list):
            if q % 2 == 1:
                idx_odd = i
                break
        v = [1] * s
        v[idx_odd] = 2
        S = Q + q_list[idx_odd]
        u = [1, S // 2 - 1]
        others = [j for j in range(s) if j != idx_odd]
        orbits = []
        b0 = [0] * s
        b0[idx_odd] = 1
        orbits.append(([2, 0], b0))
        for j in others:
            bj = [0] * s
            bj[j] = 1
            orbits.append(([1, 0], bj))
        if len(others) >= 2:
            b12 = [0] * s
            b12[others[0]] = 1
            b12[others[1]] = 1
            orbits.append(([2, 0], b12))
            orbits.append(([0, 1], coin_represent(q_list, v, u[1])))
            verify_certificate([2, 2], q_list, u, v, orbits, expected_abs_det=2 * pq)
        else:
            j_e = others[0]
            q_o = q_list[idx_odd]
            q_e = q_list[j_e]
            b3 = [0, 0]
            b3[idx_odd] = (q_o - 1) // 2
            b3[j_e] = q_e // 2
            b4 = [0, 0]
            b4[idx_odd] = (q_o + 1) // 2
            b4[j_e] = q_e // 2 - 1
            orbits.append(([0, 1], b3))
            orbits.append(([1, 1], b4))
            verify_certificate(
                [2, 2], q_list, u, v, orbits, expected_abs_det=q_e * (q_o - 1)
            )


def certify_anchor_32(q_list):
    """Proposition 2: Universal Anchor-Star for (3, 2; q_1, ..., q_s), s >= 2,
    assuming q_list sorted descending and excluding duals (2,2), (3,3)."""
    s = len(q_list)
    Q = sum(q_list)
    pq = prod_int([q - 1 for q in q_list])
    if Q % 2 == 1:
        v = [1] * s
        u = [1, (Q - 3) // 2]
        orbits = []
        for j in range(s):
            b = [0] * s
            b[j] = 1
            orbits.append(([1, 0], b))
        b12 = [0] * s
        b12[0] = 1
        b12[1] = 1
        orbits.append(([2, 0], b12))
        orbits.append(([0, 1], coin_represent(q_list, v, u[1])))
        verify_certificate([3, 2], q_list, u, v, orbits, expected_abs_det=2 * pq)
    elif s == 2 and Q == 6:
        # q_list == [4, 2]
        u = [2, 1]
        v = [1, 2]
        orbits = [
            ([0, 1], [1, 0]),
            ([1, 0], [2, 0]),
            ([1, 0], [0, 1]),
            ([2, 0], [2, 1]),
        ]
        verify_certificate([3, 2], q_list, u, v, orbits, expected_abs_det=8)
    elif s == 3 and Q == 6:
        # q_list == [2, 2, 2]
        u = [2, 1]
        v = [1, 1, 2]
        orbits = [
            ([0, 1], [1, 0, 0]),
            ([0, 1], [0, 1, 0]),
            ([1, 0], [1, 1, 0]),
            ([1, 0], [0, 0, 1]),
            ([2, 0], [1, 1, 1]),
        ]
        verify_certificate([3, 2], q_list, u, v, orbits, expected_abs_det=4)
    elif s == 2 and Q >= 8:
        q1, q2 = q_list[0], q_list[1]
        v = [1, 1]
        u = [2, (Q - 6) // 2]
        if q2 >= 3:
            orbits = [
                ([1, 0], [2, 0]),
                ([1, 0], [1, 1]),
                ([2, 0], [2, 2]),
                ([0, 1], coin_represent(q_list, v, u[1])),
            ]
            verify_certificate(
                [3, 2], q_list, u, v, orbits, expected_abs_det=4 * (q1 - 3) * (q2 - 2)
            )
        else:
            orbits = [
                ([1, 0], [2, 0]),
                ([1, 0], [1, 1]),
                ([2, 0], [3, 1]),
                ([0, 1], coin_represent(q_list, v, u[1])),
            ]
            verify_certificate(
                [3, 2], q_list, u, v, orbits, expected_abs_det=4 * (q1 - 4)
            )
    else:
        # s >= 3 and Q >= 8 even
        v = [1] * s
        u = [2, (Q - 6) // 2]
        orbits = []
        for j in range(1, s):
            b = [0] * s
            b[0] = 1
            b[j] = 1
            orbits.append(([1, 0], b))
        b12 = [0] * s
        b12[1] = 1
        b12[2] = 1
        orbits.append(([1, 0], b12))
        if s >= 4:
            b4 = [0] * s
            b4[0] = b4[1] = b4[2] = b4[3] = 1
            orbits.append(([2, 0], b4))
            exp_d = 4 * pq
        else:
            orbits.append(([2, 0], [2, 1, 1]))
            exp_d = 4 * (q_list[0] - 2) * (q_list[1] - 1) * (q_list[2] - 1)
        orbits.append(([0, 1], coin_represent(q_list, v, u[1])))
        verify_certificate([3, 2], q_list, u, v, orbits, expected_abs_det=exp_d)


def certify_anchor_33(q_list):
    """Proposition 3: Universal Anchor-Star for (3, 3; q_1, ..., q_s), s >= 2."""
    s = len(q_list)
    Q = sum(q_list)
    pq = prod_int([q - 1 for q in q_list])
    if Q % 3 == 0:
        v = [1] * s
        u = [1, Q // 3 - 1]
        orbits = []
        for j in range(s):
            b = [0] * s
            b[j] = 1
            orbits.append(([1, 0], b))
        b12 = [0] * s
        b12[0] = 1
        b12[1] = 1
        orbits.append(([2, 0], b12))
        orbits.append(([0, 1], coin_represent(q_list, v, u[1])))
        verify_certificate([3, 3], q_list, u, v, orbits, expected_abs_det=4 * pq)
        return

    idx_neg = -1
    for i, q in enumerate(q_list):
        if (Q + q) % 3 == 0:
            idx_neg = i
            break
    if idx_neg != -1:
        v = [1] * s
        v[idx_neg] = 2
        S = Q + q_list[idx_neg]
        u = [1, S // 3 - 1]
        j0 = 0 if idx_neg != 0 else 1
        orbits = []
        bk = [0] * s
        bk[idx_neg] = 1
        orbits.append(([2, 0], bk))
        for j in range(s):
            if j == idx_neg:
                continue
            bj = [0] * s
            bj[j] = 1
            orbits.append(([1, 0], bj))
        bkj = [0] * s
        bkj[idx_neg] = 1
        bkj[j0] = 1
        orbits.append(([3, 0], bkj))
        orbits.append(([0, 1], coin_represent(q_list, v, u[1])))
        verify_certificate([3, 3], q_list, u, v, orbits, expected_abs_det=8 * pq)
        return

    idx_k = -1
    for i, q in enumerate(q_list):
        if q % 3 == Q % 3:
            idx_k = i
            break
    v = [1] * s
    v[idx_k] = 3
    S = Q + 2 * q_list[idx_k]
    u = [1, S // 3 - 1]
    others = [j for j in range(s) if j != idx_k]
    orbits = []
    bk = [0] * s
    bk[idx_k] = 1
    orbits.append(([3, 0], bk))
    for j in others:
        bj = [0] * s
        bj[j] = 1
        orbits.append(([1, 0], bj))
    if len(others) >= 2:
        b12 = [0] * s
        b12[others[0]] = 1
        b12[others[1]] = 1
        orbits.append(([2, 0], b12))
        orbits.append(([0, 1], coin_represent(q_list, v, u[1])))
        verify_certificate([3, 3], q_list, u, v, orbits, expected_abs_det=4 * pq)
    else:
        j_m = others[0]
        q_k = q_list[idx_k]
        q_m = q_list[j_m]
        if q_m >= 6:
            bm2 = [0, 0]
            bm2[j_m] = 2
            orbits.append(([2, 0], bm2))
            orbits.append(([0, 1], coin_represent(q_list, v, u[1])))
            verify_certificate(
                [3, 3], q_list, u, v, orbits, expected_abs_det=4 * (q_k - 1) * (q_m - 3)
            )
        else:
            b3 = [0, 0]
            b3[idx_k] = q_k // 3
            b3[j_m] = q_k % 3
            b4 = [0, 0]
            b4[idx_k] = q_k // 3
            b4[j_m] = (q_k % 3) + 1
            orbits.append(([0, 1], b3))
            orbits.append(([1, 1], b4))
            exp_d = 8 * (q_k - 1) if q_k % 3 == 1 else 16 * (q_k - 1)
            verify_certificate([3, 3], q_list, u, v, orbits, expected_abs_det=exp_d)


def gen_noninc(length, lo, hi):
    if length == 0:
        return [[]]
    out = []
    for first in range(lo, hi + 1):
        for rest in gen_noninc(length - 1, lo, first):
            out.append([first] + rest)
    return out


def run_negative_control():
    """Deliberate falsification: test singular 4x4 matrix on (2,2; 2,2) using only
    weight-1 orbits {(1,0;1,0), (1,0;0,1), (0,1;1,0), (0,1;0,1)}, which obey
    q1 + q2 = q3 + q4 and therefore have exact determinant 0."""
    orbits_singular = [
        ([1, 0], [1, 0]),
        ([1, 0], [0, 1]),
        ([0, 1], [1, 0]),
        ([0, 1], [0, 1]),
    ]
    mat = []
    for a_vec, b_vec in orbits_singular:
        mat.append([a * (2 - a) for a in a_vec] + [b * (2 - b) for b in b_vec])
    d = det_exact(mat)
    if d == 0:
        sys.stdout.write(
            "NEGATIVE_FALSIFICATION_OK: unit-only 4-orbit matrix on (2,2;2,2) has det=0\n"
        )
        sys.exit(2)
    fail("negative control unexpectedly nonsingular")


def main():
    if "--negative" in sys.argv:
        run_negative_control()

    # Suite 1: Two-Star Engine on (2, 2) with p1 >= 4, q1 >= 4 (p_i, q_j <= 8)
    c_star22 = 0
    for p_list in gen_noninc(2, 2, 8):
        if p_list[0] < 4:
            continue
        for q_list in gen_noninc(2, 2, 8):
            if q_list[0] < 4:
                continue
            if p_list < q_list:
                continue
            certify_two_star(p_list, q_list)
            c_star22 += 1

    # Suite 2: Two-Star Engine on (3, 2) with q1 >= 4 (p_i <= 5, q_j <= 6)
    c_star32 = 0
    for p_list in gen_noninc(3, 2, 5):
        for q_list in gen_noninc(2, 2, 6):
            if q_list[0] < 4:
                continue
            certify_two_star(p_list, q_list)
            c_star32 += 1

    # Suite 3: Two-Star Engine on (3, 3) (all p_i, q_j <= 5)
    c_star33 = 0
    for p_list in gen_noninc(3, 2, 5):
        for q_list in gen_noninc(3, 2, 5):
            if p_list < q_list:
                continue
            certify_two_star(p_list, q_list)
            c_star33 += 1

    # Suite 4: Two-Star Engine on higher dimensions (4, 3), (4, 4), (5, 3)
    c_star_hi = 0
    for r, s, hi in [(4, 3, 4), (4, 4, 3), (5, 3, 3)]:
        for p_list in gen_noninc(r, 2, hi):
            for q_list in gen_noninc(s, 2, hi):
                if r == s and p_list < q_list:
                    continue
                certify_two_star(p_list, q_list)
                c_star_hi += 1

    # Suite 5: Anchor-Star (2, 2; q_1..q_s) for s in {2, 3, 4}
    c_anc22 = 0
    for s, hi in [(2, 12), (3, 7), (4, 5)]:
        for q_list in gen_noninc(s, 2, hi):
            certify_anchor_22(q_list)
            c_anc22 += 1

    # Suite 6: Anchor-Star (3, 2; q_1..q_s) for s in {2, 3, 4}
    c_anc32 = 0
    for s, hi in [(2, 12), (3, 7), (4, 5)]:
        for q_list in gen_noninc(s, 2, hi):
            if q_list == [2, 2] or q_list == [3, 3]:
                continue
            certify_anchor_32(q_list)
            c_anc32 += 1

    # Suite 7: Anchor-Star (3, 3; q_1..q_s) for s in {2, 3, 4}
    c_anc33 = 0
    for s, hi in [(2, 12), (3, 7), (4, 5)]:
        for q_list in gen_noninc(s, 2, hi):
            certify_anchor_33(q_list)
            c_anc33 += 1

    total = (
        c_star22 + c_star32 + c_star33 + c_star_hi + c_anc22 + c_anc32 + c_anc33
    )
    sys.stdout.write(
        "ALL_CHECKS_PASSED: "
        + "star22="
        + str(c_star22)
        + " star32="
        + str(c_star32)
        + " star33="
        + str(c_star33)
        + " star_hi="
        + str(c_star_hi)
        + " anc22="
        + str(c_anc22)
        + " anc32="
        + str(c_anc32)
        + " anc33="
        + str(c_anc33)
        + " total="
        + str(total)
        + "\n"
    )


if __name__ == "__main__":
    main()
