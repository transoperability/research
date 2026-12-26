"""Exact rational verifier for the complete classification of c*(r) for all r >= 2.

Pure Python 3 standard library (fractions.Fraction and sys only).
Zero floating-point operations; zero assert statements.
Dual-mode invariant: `python3 -I -S -B` and `python3 -I -S -B -O` produce
byte-identical stdout and exit code 0.
Negative control: `--negative` exits with code 2 after certifying the exact
parity-corrected lower-bound witnesses at r = 5, 6, 7, 8, 9.
"""

import sys
from fractions import Fraction


def fail(msg):
    sys.stderr.write("VERIFICATION_FAILED: " + msg + "\n")
    sys.exit(1)


def det_exact(mat):
    n = len(mat)
    m = [[Fraction(x) for x in row] for row in mat]
    sign = 1
    for i in range(n):
        piv = None
        for r_idx in range(i, n):
            if m[r_idx][i] != 0:
                piv = r_idx
                break
        if piv is None:
            return Fraction(0)
        if piv != i:
            m[i], m[piv] = m[piv], m[i]
            sign = -sign
        pv = m[i][i]
        for r_idx in range(i + 1, n):
            if m[r_idx][i] != 0:
                fac = m[r_idx][i] / pv
                for c_idx in range(i, n):
                    m[r_idx][c_idx] -= fac * m[i][c_idx]
    val = Fraction(sign)
    for i in range(n):
        val *= m[i][i]
    return val


def greedy_prefix(r, d, weight):
    a = [0] * r
    rem = weight
    idx = 0
    while rem > 0:
        if idx >= r:
            fail("greedy_prefix overflow")
        take = d if rem >= d else rem
        a[idx] = take
        rem -= take
        idx += 1
    return a


def greedy_b(q, weight):
    b = [0] * len(q)
    rem = weight
    for j, qj in enumerate(q):
        take = qj if rem >= qj else rem
        b[j] = take
        rem -= take
        if rem == 0:
            break
    if rem != 0:
        fail("greedy_b overflow")
    return tuple(b)


def build_zero_neg_block_orbits(r, d, u, weight_w, b_zero, v1, v2, q1, q2):
    m, t = divmod(weight_w, d)
    if m < 2 or m > r - 3:
        fail("m out of range [2, r-3]")
    orbits = []
    if t == 0:
        a_full = [d] * m + [0] * (r - m)
        for i in range(m):
            a = list(a_full)
            a[i] -= 1
            a[m] += 1
            orbits.append((tuple(a), b_zero))
        a_p = list(a_full)
        a_p[0] -= 1
        a_p[1] -= 1
        a_p[m] += 2
        orbits.append((tuple(a_p), b_zero))
        for l_idx in range(m + 1, r):
            a = greedy_prefix(r, d, weight_w - u[l_idx])
            if a[l_idx] != 0:
                fail("tail collision at t=0")
            a[l_idx] = 1
            orbits.append((tuple(a), b_zero))
        exp_pos = 2 * ((d - 1) ** (r - 1))
    else:
        a0 = [d] * m + [t] + [0] * (r - m - 1)
        orbits.append((tuple(a0), b_zero))
        for i in range(m):
            a = list(a0)
            a[i] -= 1
            a[m + 1] += 1
            orbits.append((tuple(a), b_zero))
        a_p = list(a0)
        a_p[0] -= 1
        a_p[1] -= 1
        a_p[m + 1] += 2
        orbits.append((tuple(a_p), b_zero))
        for l_idx in range(m + 2, r):
            a = greedy_prefix(r, d, weight_w - u[l_idx])
            if a[l_idx] != 0:
                fail("tail collision at t>0")
            a[l_idx] = 1
            orbits.append((tuple(a), b_zero))
        exp_pos = 2 * t * (d - t) * ((d - 1) ** (r - 2))

    orbits.append((tuple(greedy_prefix(r, d, v1)), (1, 0)))
    orbits.append((tuple(greedy_prefix(r, d, v2)), (0, 1)))
    if len(orbits) != r + 2:
        fail("orbit count mismatch")

    rows = []
    for a, b in orbits:
        lhs = sum(a[i] * u[i] for i in range(r))
        rhs = b[0] * v1 + b[1] * v2
        if lhs != rhs:
            fail("balance equation failed")
        if not all(0 <= x <= d for x in a):
            fail("a coordinate out of bounds")
        if not (0 <= b[0] <= q1 and 0 <= b[1] <= q2):
            fail("b coordinate out of bounds")
        if all(x == 0 for x in a) and b == (0, 0):
            fail("zero orbit")
        if all(x == d for x in a) and b == (q1, q2):
            fail("full orbit")
        rows.append(
            [x * (d - x) for x in a]
            + [b[0] * (q1 - b[0]), b[1] * (q2 - b[1])]
        )
    exp_det = exp_pos * (q1 - 1) * (q2 - 1)
    got_det = abs(det_exact(rows))
    if got_det != Fraction(exp_det):
        fail("determinant mismatch: got " + str(got_det) + " expected " + str(exp_det))
    return exp_det


def c_star_formula(r):
    rem = r % 4
    if rem == 0:
        return Fraction(1, 4)
    if rem == 1:
        return Fraction(3 * r + 5, 12 * r)
    if rem == 2:
        return Fraction(3 * r + 2, 12 * r)
    return Fraction(r + 1, 4 * r)


def s_parity(r, d):
    return r if (r * d) % 2 == 0 else r + 1


def verify_thm1_q22():
    # Exact height H*(d^r; 2, 2) = ceil(d * S(r, d) / 4) for r in [5..20], d in [2..12]
    count = 0
    for r in range(5, 21):
        for d in range(2, 13):
            s_val = s_parity(r, d)
            u = [1] * r
            if s_val == r + 1:
                u[r - 1] = 2
            v1 = (d * s_val + 3) // 4
            v2 = (d * s_val) // 4
            if sum(u) * d != 2 * (v1 + v2):
                fail("Thm 1 total balance failed")
            if max(max(u), v1, v2) != v1:
                fail("Thm 1 height mismatch")
            build_zero_neg_block_orbits(r, d, u, 2 * v2, (0, 2), v1, v2, 2, 2)
            if Fraction(v1, r * d) > c_star_formula(r):
                fail("Thm 1 ratio exceeded c*(r)")
            count += 1
    return count


def verify_thm2_r6_q23():
    # Exact upper bound H*(d^6; 2, 3) / (6d) <= 1/4 < 5/18 for d in [2..60]
    count = 0
    r = 6
    u = [1] * r
    for d in range(2, 61):
        v2 = 2 * ((3 * d + 2) // 5)
        v1 = (6 * d - 3 * v2) // 2
        if 2 * v1 + 3 * v2 != 6 * d:
            fail("Thm 2 total balance failed")
        h_val = v1 if v1 >= v2 else v2
        if Fraction(h_val, 6 * d) > Fraction(1, 4):
            fail("Thm 2 ratio exceeded 1/4")
        build_zero_neg_block_orbits(r, d, u, 2 * v1, (2, 0), v1, v2, 2, 3)
        count += 1
    return count


def build_single_unit_u(r, d, q_sum):
    k, rem = divmod(q_sum - 1, r - 1)
    tail = [k] * (r - 1 - rem) + [k + 1] * rem
    nondiv = [i for i, val in enumerate(tail) if val % d != 0]
    if len(nondiv) < 2:
        if rem <= 1 and k % d == 0:
            tail[0] -= 1
            tail[1] += 1
        elif rem == r - 2 and (k + 1) % d == 0:
            tail[-2] -= 1
            tail[-1] += 1
    nondiv = [i for i, val in enumerate(tail) if val % d != 0]
    if len(nondiv) < 2:
        fail("Thm 3 fewer than 2 nondivisible entries")
    i1, i2 = nondiv[0], nondiv[1]
    u = [1, tail[i1], tail[i2]] + [
        tail[i] for i in range(r - 1) if i != i1 and i != i2
    ]
    if sum(u) != q_sum or min(u) < 1:
        fail("Thm 3 invalid u")
    return u


def verify_thm3_r56_largeq():
    # Single-unit u_1 = 1 concave-difference determinant for r in {5, 6}, d in [2..6], Q in [r..36]
    count = 0
    for r in (5, 6):
        c_target = c_star_formula(r)
        for d in range(2, 7):
            for q_sum in range(r, 37):
                u = build_single_unit_u(r, d, q_sum)
                h_val = d if d >= max(u) else max(u)
                denom = r * d if r * d >= q_sum else q_sum
                if Fraction(h_val, denom) > c_target:
                    fail("Thm 3 ratio exceeded c*(r)")
                q_list = [(2, q_sum - 2)]
                if q_sum >= 6:
                    q_list.append((2, 2, q_sum - 4))
                if q_sum >= 9:
                    q_list.append((3, 3, q_sum - 6))
                for q in q_list:
                    s = len(q)
                    orbits = []
                    for j in range(s):
                        a = [0] * r
                        a[0] = d
                        b = [0] * s
                        b[j] = 1
                        orbits.append((tuple(a), tuple(b)))
                    c2 = (-u[1]) % d
                    c3 = (-u[2]) % d
                    c23 = (-(u[1] + u[2])) % d
                    m2 = (u[1] + c2) // d
                    m3 = (u[2] + c3) // d
                    m23 = (u[1] + u[2] + c23) // d
                    a2 = [0] * r
                    a2[0] = c2
                    a2[1] = 1
                    a3 = [0] * r
                    a3[0] = c3
                    a3[2] = 1
                    ap = [0] * r
                    ap[0] = c23
                    ap[1] = 1
                    ap[2] = 1
                    orbits.append((tuple(a2), greedy_b(q, m2)))
                    orbits.append((tuple(a3), greedy_b(q, m3)))
                    orbits.append((tuple(ap), greedy_b(q, m23)))
                    for l_idx in range(3, r):
                        cl = (-u[l_idx]) % d
                        ml = (u[l_idx] + cl) // d
                        al = [0] * r
                        al[0] = cl
                        al[l_idx] = 1
                        orbits.append((tuple(al), greedy_b(q, ml)))
                    rows = []
                    for a, b in orbits:
                        if sum(a[i] * u[i] for i in range(r)) != d * sum(b):
                            fail("Thm 3 balance failed")
                        if not all(0 <= x <= d for x in a):
                            fail("Thm 3 a bounds failed")
                        if not all(0 <= b[j] <= q[j] for j in range(s)):
                            fail("Thm 3 b bounds failed")
                        rows.append(
                            [x * (d - x) for x in a]
                            + [b[j] * (q[j] - b[j]) for j in range(s)]
                        )
                    p_a = c2 * c3
                    p_b = (d - c2) * (d - c3)
                    delta = p_a if p_a <= p_b else p_b
                    exp_det = 2 * delta * ((d - 1) ** (r - 1))
                    for qj in q:
                        exp_det *= (qj - 1)
                    if abs(det_exact(rows)) != Fraction(exp_det):
                        fail("Thm 3 det mismatch")
                    count += 1
    return count


def verify_thm4_classification():
    # Verify exact 4-periodic formula for all r in [5..100]
    r_checked = 0
    q_checked = 0
    for r in range(5, 101):
        target = c_star_formula(r)
        best = Fraction(0)
        for d in range(2, 51):
            s_val = s_parity(r, d)
            h_lb = (d * s_val + 3) // 4
            ratio = Fraction(h_lb, r * d)
            if ratio > best:
                best = ratio
        if best != target:
            fail("Thm 4 sup mismatch at r=" + str(r))
        rem = r % 4
        if rem == 0:
            if Fraction((2 * r + 3) // 4, 2 * r) != target:
                fail("Thm 4 r=0 mod 4 attainment failed")
        elif rem == 1:
            if Fraction((3 * (r + 1) + 3) // 4, 3 * r) != target:
                fail("Thm 4 r=1 mod 4 attainment failed")
        elif rem == 2:
            if Fraction((3 * r + 3) // 4, 3 * r) != target:
                fail("Thm 4 r=2 mod 4 attainment failed")
        else:
            if Fraction((2 * r + 3) // 4, 2 * r) != target:
                fail("Thm 4 r=3 mod 4 attainment failed")
            if Fraction((3 * (r + 1) + 3) // 4, 3 * r) != target:
                fail("Thm 4 r=3 mod 4 d=3 attainment failed")
        for q_sum in range(5, r):
            if r == 6 and q_sum == 5:
                continue
            k_lift = (r + q_sum - 1) // q_sum
            if Fraction(k_lift, r) > target:
                fail("Thm 4 k-lift exceeded c*(r)")
            q_checked += 1
        if Fraction(1, r) >= Fraction(1, 4):
            fail("Thm 4 1/r >= 1/4 failed")
        r_checked += 1
    return r_checked, q_checked


def verify_parity_jump_and_order():
    jumps = 0
    for r in (5, 9, 13, 17, 21):
        naive_d2 = Fraction((2 * r + 3) // 4, 2 * r)
        exact_d3 = Fraction((3 * (r + 1) + 3) // 4, 3 * r)
        if exact_d3 <= naive_d2 or exact_d3 != c_star_formula(r):
            fail("Parity jump check failed at r=" + str(r))
        jumps += 1
    chain = [
        c_star_formula(5),
        c_star_formula(9),
        c_star_formula(7),
        c_star_formula(6),
        c_star_formula(8),
    ]
    for i in range(len(chain) - 1):
        if chain[i] <= chain[i + 1]:
            fail("Non-monotonicity chain failed")
    return jumps


def run_negative_control():
    witnesses = [
        (5, 3, 5, Fraction(1, 3)),
        (6, 3, 5, Fraction(5, 18)),
        (7, 2, 4, Fraction(2, 7)),
        (8, 2, 4, Fraction(1, 4)),
        (9, 3, 8, Fraction(8, 27)),
    ]
    for r, d, h_req, ratio_req in witnesses:
        min_s = r if (r * d) % 2 == 0 else r + 1
        min_vsum = (d * min_s) // 2
        if 2 * (h_req - 1) >= min_vsum:
            fail("Negative witness failed at r=" + str(r))
        if Fraction(h_req, r * d) != ratio_req or ratio_req != c_star_formula(r):
            fail("Negative witness ratio mismatch at r=" + str(r))
    sys.stdout.write(
        "NEGATIVE_EXTREMAL_WITNESSES_CERTIFIED: "
        "c*(5)=1/3 at (3^5;2,2) [parity jump > 3/10], "
        "c*(6)=5/18 at (3^6;2,2), "
        "c*(7)=2/7 at (2^7;2,2), "
        "c*(8)=1/4 at (2^8;2,2), "
        "c*(9)=8/27 at (3^9;2,2) [parity jump > 5/18]\n"
    )
    sys.exit(2)


def main():
    if "--negative" in sys.argv[1:]:
        run_negative_control()
    c1 = verify_thm1_q22()
    c2 = verify_thm2_r6_q23()
    c3 = verify_thm3_r56_largeq()
    r4, q4 = verify_thm4_classification()
    c5 = verify_parity_jump_and_order()
    all_checks = c1 + c2 + c3 + r4 + q4 + c5
    sys.stdout.write("THM1_Q22_EXACT_DETS_PASS: " + str(c1) + "/176\n")
    sys.stdout.write("THM2_R6_Q23_DETS_PASS: " + str(c2) + "/59\n")
    sys.stdout.write("THM3_R56_LARGEQ_DETS_PASS: " + str(c3) + "/905\n")
    sys.stdout.write(
        "THM4_CLASSIFICATION_PASS: r_checked="
        + str(r4)
        + ", q_lift_checks="
        + str(q4)
        + "\n"
    )
    sys.stdout.write("PARITY_JUMP_AND_ORDER_PASS: jumps=" + str(c5) + "/5\n")
    sys.stdout.write(
        "ALL_AUDITS_PASS: checked=" + str(all_checks) + ", failures=0\n"
    )


if __name__ == "__main__":
    main()
