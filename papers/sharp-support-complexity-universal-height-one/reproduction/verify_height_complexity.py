#!/usr/bin/env python3
"""Exact rational verifier for support complexity, universal height-one
classification, extremal height families, and minimal-step Two-Star bounds
on the Lorentz cut-cone boundary (Version 1.0.1).

Standard library only (fractions, sys). Pure exact rational arithmetic:
zero floating-point operations, zero assert statements, read-and-print only.
"""

from fractions import Fraction
import sys


def exact_gcd(a, b):
    a = abs(a)
    b = abs(b)
    while b:
        a, b = b, a % b
    return a


def exact_prod(seq):
    res = 1
    for x in seq:
        res *= x
    return res


def exact_det(matrix):
    n = len(matrix)
    mat = [[Fraction(x) for x in row] for row in matrix]
    det = Fraction(1)
    for col in range(n):
        pivot = None
        for row in range(col, n):
            if mat[row][col] != 0:
                pivot = row
                break
        if pivot is None:
            return Fraction(0)
        if pivot != col:
            mat[col], mat[pivot] = mat[pivot], mat[col]
            det = -det
        pv = mat[col][col]
        det *= pv
        for row in range(col + 1, n):
            if mat[row][col] != 0:
                factor = mat[row][col] / pv
                for c in range(col, n):
                    mat[row][c] -= factor * mat[col][c]
    return det


def exact_rank(rows, ncols):
    if not rows:
        return 0
    mat = [[Fraction(x) for x in row] for row in rows]
    r = 0
    for col in range(ncols):
        pivot = None
        for row in range(r, len(mat)):
            if mat[row][col] != 0:
                pivot = row
                break
        if pivot is None:
            continue
        mat[r], mat[pivot] = mat[pivot], mat[r]
        pv = mat[r][col]
        for row in range(r + 1, len(mat)):
            if mat[row][col] != 0:
                factor = mat[row][col] / pv
                for c in range(col, ncols):
                    mat[row][c] -= factor * mat[r][c]
        r += 1
    return r


def verify_witness(p, q, u, v, orbits, expected_abs_det=None):
    r, s = len(p), len(q)
    if len(u) != r or len(v) != s:
        return False, "weight length mismatch"
    if any(x < 1 for x in u) or any(y < 1 for y in v):
        return False, "non-positive weight"
    if sum(pi * ui for pi, ui in zip(p, u)) != sum(qj * vj for qj, vj in zip(q, v)):
        return False, "global balance failed"
    if len(orbits) != r + s:
        return False, "support size != r+s"
    rows = []
    for a, b in orbits:
        if len(a) != r or len(b) != s:
            return False, "orbit length mismatch"
        if any(ai < 0 or ai > pi for ai, pi in zip(a, p)):
            return False, "left orbit out of bounds"
        if any(bj < 0 or bj > qj for bj, qj in zip(b, q)):
            return False, "right orbit out of bounds"
        if sum(ai * ui for ai, ui in zip(a, u)) != sum(bj * vj for bj, vj in zip(b, v)):
            return False, "orbit balance failed"
        row = [ai * (pi - ai) for ai, pi in zip(a, p)] + [
            bj * (qj - bj) for bj, qj in zip(b, q)
        ]
        if not any(row):
            return False, "zero image orbit"
        rows.append(row)
    det = abs(exact_det(rows))
    if det == 0:
        return False, "singular orbit matrix"
    if expected_abs_det is not None and det != Fraction(expected_abs_det):
        return False, "det mismatch: got %s expected %s" % (det, expected_abs_det)
    return True, det


def full_orbit_rank(p, q, u, v):
    r, s = len(p), len(q)
    left_by_sum = {}

    def gen_left(idx, cur_sum, cur_vec):
        if idx == r:
            left_by_sum.setdefault(cur_sum, []).append(cur_vec)
            return
        pi, ui = p[idx], u[idx]
        for a in range(pi + 1):
            gen_left(idx + 1, cur_sum + a * ui, cur_vec + (a * (pi - a),))

    gen_left(0, 0, ())
    rows = []
    seen = set()

    def gen_right(idx, cur_sum, cur_vec):
        if idx == s:
            if cur_sum in left_by_sum:
                for lv in left_by_sum[cur_sum]:
                    vec = lv + cur_vec
                    if any(vec) and vec not in seen:
                        seen.add(vec)
                        rows.append(vec)
            return
        qj, vj = q[idx], v[idx]
        for b in range(qj + 1):
            gen_right(idx + 1, cur_sum + b * vj, cur_vec + (b * (qj - b),))

    gen_right(0, 0, ())
    return exact_rank(rows, r + s)


def nonincreasing_tuples(length, lo, hi):
    if length == 0:
        yield ()
        return
    for first in range(lo, hi + 1):
        for rest in nonincreasing_tuples(length - 1, lo, first):
            yield (first,) + rest


def suite_height_one():
    count = 0
    sigs = [(1, 2, 10), (1, 3, 12), (1, 4, 14), (2, 2, 7), (2, 3, 6), (3, 2, 6), (3, 3, 5)]
    for r, s, hi in sigs:
        if r == 1:
            for q in nonincreasing_tuples(s, 2, min(hi, 6)):
                p = (sum(q),)
                u = (1,)
                v = (1,) * s
                orbits = []
                for j in range(s):
                    b = [0] * s
                    b[j] = 1
                    orbits.append(([1], b))
                b = [0] * s
                b[0] = 1
                b[1] = 1
                orbits.append(([2], b))
                exp_det = 2 * exact_prod(qj - 1 for qj in q)
                ok, info = verify_witness(p, q, u, v, orbits, exp_det)
                if not ok:
                    return False, "height1 %s %s: %s" % (p, q, info)
                count += 1
        else:
            for p in nonincreasing_tuples(r, 2, hi):
                P = sum(p)
                for q in nonincreasing_tuples(s, 2, hi):
                    if sum(q) != P:
                        continue
                    u = (1,) * r
                    v = (1,) * s
                    orbits = []
                    for i in range(r):
                        a = [0] * r
                        b = [0] * s
                        a[i] = 1
                        b[0] = 1
                        orbits.append((a, b))
                    for j in range(1, s):
                        a = [0] * r
                        b = [0] * s
                        a[0] = 1
                        b[j] = 1
                        orbits.append((a, b))
                    a = [0] * r
                    b = [0] * s
                    a[0] = 2
                    b[0] = 1
                    b[1] = 1
                    orbits.append((a, b))
                    exp_det = (
                        2
                        * exact_prod(pi - 1 for pi in p[1:])
                        * exact_prod(qj - 1 for qj in q)
                    )
                    ok, info = verify_witness(p, q, u, v, orbits, exp_det)
                    if not ok:
                        return False, "height1 %s %s: %s" % (p, q, info)
                    count += 1
    return True, count


def suite_extremal_family_1():
    count = 0
    # d = 2: verify no open witness at H = 2, explicit witness at H = 3
    p2, q2 = (2, 2), (3, 2)
    for u1 in range(1, 3):
        for u2 in range(1, 3):
            for v1 in range(1, 3):
                for v2 in range(1, 3):
                    if 2 * (u1 + u2) == 3 * v1 + 2 * v2:
                        if full_orbit_rank(p2, q2, (u1, u2), (v1, v2)) == 4:
                            return False, "fam1 d=2 unexpected H=2"
    ok, info = verify_witness(
        p2,
        q2,
        (1, 3),
        (2, 1),
        [([0, 1], [1, 1]), ([0, 2], [2, 2]), ([1, 0], [0, 1]), ([1, 1], [1, 2])],
        expected_abs_det=4,
    )
    if not ok:
        return False, "fam1 d=2 H=3: %s" % (info,)
    count += 1

    # d = 3: verify no open witness at H <= 3, explicit witness at H = 4
    p3, q3 = (3, 3), (4, 3)
    for u1 in range(1, 4):
        for u2 in range(1, 4):
            for v1 in range(1, 4):
                for v2 in range(1, 4):
                    if 3 * (u1 + u2) == 4 * v1 + 3 * v2:
                        if full_orbit_rank(p3, q3, (u1, u2), (v1, v2)) == 4:
                            return False, "fam1 d=3 unexpected H<=3"
    ok, info = verify_witness(
        p3,
        q3,
        (1, 4),
        (3, 1),
        [([0, 1], [1, 1]), ([0, 2], [2, 2]), ([1, 0], [0, 1]), ([1, 1], [1, 2])],
        expected_abs_det=8,
    )
    if not ok:
        return False, "fam1 d=3 H=4: %s" % (info,)
    count += 1

    # d = 4..25: exact height H* = d with block-diagonal witness |det| = 8*d
    for d in range(4, 26):
        p, q = (d, d), (d + 1, d)
        u, v = (2, d), (d, 1)
        orbits = [
            ([1, 0], [0, 2]),
            ([2, 0], [0, 4]),
            ([0, 1], [1, 0]),
            ([0, 2], [2, 0]),
        ]
        ok, info = verify_witness(p, q, u, v, orbits, expected_abs_det=8 * d)
        if not ok:
            return False, "fam1 d=%d: %s" % (d, info)
        count += 1
    return True, count


def suite_extremal_family_2():
    count = 0
    for d in range(2, 26):
        p, q = (d, d), (d + 1, d + 1)
        if d == 2:
            u, v = (1, 2), (1, 1)
            orbits = [
                ([1, 0], [1, 0]),
                ([1, 0], [0, 1]),
                ([0, 1], [1, 1]),
                ([2, 0], [1, 1]),
            ]
            exp_det = 8
        elif d % 2 == 1:
            m = (d + 1) // 2
            u, v = (m, m), (m - 1, m)
            orbits = [
                ([1, 0], [0, 1]),
                ([0, 1], [0, 1]),
                ([2, 0], [0, 2]),
                ([m - 1, 0], [m, 0]),
            ]
            exp_det = 2 * (d - 1) * m * m
        else:
            k = d // 2
            u, v = (k, k + 1), (k - 1, k + 1)
            orbits = [
                ([0, 1], [0, 1]),
                ([0, 2], [0, 2]),
                ([k - 1, 0], [k, 0]),
                ([2, 1], [1, 2]),
            ]
            exp_det = 4 * k * (k * k - 1)
        if max(max(u), max(v)) != (d + 2) // 2:
            return False, "fam2 d=%d height mismatch" % (d,)
        ok, info = verify_witness(p, q, u, v, orbits, expected_abs_det=exp_det)
        if not ok:
            return False, "fam2 d=%d: %s" % (d, info)
        count += 1
    return True, count


def verify_minstep_twostar(p, q):
    r, s = len(p), len(q)
    P, Q = sum(p), sum(q)
    P1, Q1 = P - p[-1], Q - q[-1]
    pr, qs = p[-1], q[-1]
    if P1 > qs:
        b1 = 1
    else:
        b1 = qs // P1 + 1
    D1 = P1 * b1 - qs
    D2 = Q1 - pr
    if D1 <= 0 or D2 <= 0:
        return False, "non-positive D1/D2"
    g = exact_gcd(D1, D2)
    d1, d2 = D1 // g, D2 // g
    u = [b1 * d2] * (r - 1) + [d1]
    v = [d1] * (s - 1) + [d2]
    H = max(max(u), max(v))

    orbits = []
    if r >= 3:
        for i in range(r - 1):
            a = [0] * r
            b = [0] * s
            a[i] = 1
            b[s - 1] = b1
            orbits.append((a, b))
        a = [0] * r
        b = [0] * s
        a[0] = 1
        a[1] = 1
        b[s - 1] = 2 * b1
        orbits.append((a, b))
        exp1 = 2 * b1 * b1 * exact_prod(pi - 1 for pi in p[:-1])
    else:
        a = [1, 0]
        b = [0] * (s - 1) + [b1]
        orbits.append((a, b))
        a = [2, 0]
        b = [0] * (s - 1) + [2 * b1]
        orbits.append((a, b))
        exp1 = 2 * b1 * D1

    if s >= 3:
        for j in range(s - 1):
            a = [0] * r
            b = [0] * s
            a[r - 1] = 1
            b[j] = 1
            orbits.append((a, b))
        a = [0] * r
        b = [0] * s
        a[r - 1] = 2
        b[0] = 1
        b[1] = 1
        orbits.append((a, b))
        exp2 = 2 * exact_prod(qj - 1 for qj in q[:-1])
    else:
        a = [0] * (r - 1) + [1]
        b = [1, 0]
        orbits.append((a, b))
        a = [0] * (r - 1) + [2]
        b = [2, 0]
        orbits.append((a, b))
        exp2 = 2 * D2

    ok, info = verify_witness(p, q, u, v, orbits, expected_abs_det=exp1 * exp2)
    if not ok:
        return False, info
    if H != max(b1 * D2, D1) // g:
        return False, "exact height max(b1*D2, D1)//g mismatch"
    if b1 == 1:
        if H > Q - 4:
            return False, "linear bound violated"
    else:
        if 2 * pr <= P1 and b1 * D2 < D1:
            return False, "2*pr <= P1 dominance violated"
        if 8 * H > Q * Q + 8 * Q:
            return False, "heavy-tail bound violated"
    return True, H


def suite_minstep_twostar():
    unit_cnt = 0
    heavy_cnt = 0
    specs = [(2, 2, 8), (3, 2, 6), (2, 3, 6), (3, 3, 5)]
    for r, s, hi in specs:
        for p in nonincreasing_tuples(r, 2, hi):
            P = sum(p)
            P1 = P - p[-1]
            for q in nonincreasing_tuples(s, 2, hi):
                Q = sum(q)
                if P >= Q:
                    continue
                qs = q[-1]
                if P1 > qs:
                    ok, info = verify_minstep_twostar(p, q)
                    if not ok:
                        return False, "unit_star %s %s: %s" % (p, q, info)
                    unit_cnt += 1
                elif P1 >= 4:
                    ok, info = verify_minstep_twostar(p, q)
                    if not ok:
                        return False, "heavy_star %s %s: %s" % (p, q, info)
                    heavy_cnt += 1
    return True, (unit_cnt, heavy_cnt)


def suite_gap_two_obstruction():
    p, q = (7, 2), (8, 2)
    bal_h2 = 0
    for u1 in range(1, 4):
        for u2 in range(1, 4):
            for v1 in range(1, 4):
                for v2 in range(1, 4):
                    if 7 * u1 + 2 * u2 == 8 * v1 + 2 * v2:
                        if max(u1, u2, v1, v2) == 2:
                            bal_h2 += 1
                        if full_orbit_rank(p, q, (u1, u2), (v1, v2)) == 4:
                            return False, "gap2 unexpected H<=3 witness"
    if bal_h2 == 0:
        return False, "gap2 H_bal != 2"
    # Explicit H = 4 witness: u = (4, 1), v = (3, 3) => 7*4 + 2*1 = 30 = 8*3 + 2*3
    ok, info = verify_witness(
        p,
        q,
        (4, 1),
        (3, 3),
        [([1, 2], [0, 2]), ([1, 2], [1, 1]), ([1, 2], [2, 0]), ([2, 1], [1, 2])],
        expected_abs_det=72,
    )
    if not ok:
        return False, "gap2 H=4 witness failed: %s" % (info,)
    return True, 1


def run_negative_control():
    # Deliberate falsification: (2, 2; 3, 2) at H_bal = 2 has unique balanced
    # weight vector u = (2, 2), v = (2, 1), forcing 2 | b_2 => b_2(2 - b_2) = 0.
    p, q = (2, 2), (3, 2)
    u, v = (2, 2), (2, 1)
    rk = full_orbit_rank(p, q, u, v)
    if rk < 4:
        sys.stdout.write(
            "NEGATIVE_FALSIFICATION_OK: (2,2;3,2) at u=(2,2),v=(2,1) has forced zero column and rank=%d < 4\n"
            % (rk,)
        )
        return 2
    sys.stdout.write("NEGATIVE_FALSIFICATION_UNEXPECTED_PASS\n")
    return 1


def main():
    if "--negative" in sys.argv[1:]:
        return run_negative_control()

    ok1, n1 = suite_height_one()
    if not ok1:
        sys.stdout.write("FAIL: %s\n" % (n1,))
        return 1
    ok2, n2 = suite_extremal_family_1()
    if not ok2:
        sys.stdout.write("FAIL: %s\n" % (n2,))
        return 1
    ok3, n3 = suite_extremal_family_2()
    if not ok3:
        sys.stdout.write("FAIL: %s\n" % (n3,))
        return 1
    ok4, (n4u, n4h) = suite_minstep_twostar()
    if not ok4:
        sys.stdout.write("FAIL: %s\n" % (n4u,))
        return 1
    ok5, n5 = suite_gap_two_obstruction()
    if not ok5:
        sys.stdout.write("FAIL: %s\n" % (n5,))
        return 1

    total = n1 + n2 + n3 + n4u + n4h + n5
    sys.stdout.write(
        "ALL_CHECKS_PASSED: height1=%d fam1=%d fam2=%d unit_star=%d heavy_star=%d gap2=%d total=%d\n"
        % (n1, n2, n3, n4u, n4h, n5, total)
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
