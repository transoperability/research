"""Exact pure-rational verifier for the Universal Strictly Linear Weight-Height
Bound (H*(p; q) <= max(P, Q) - 2 for all r, s >= 2 with P != Q) on the
Lorentz cut-cone boundary.

Standard library only (fractions, sys). Zero floats, zero assertions,
read-and-print only. Supports --negative for deliberate falsification (exit 2).
"""

from fractions import Fraction
import sys


def igcd(a, b):
    a = abs(a)
    b = abs(b)
    while b != 0:
        a, b = b, a % b
    return a


def modinv(a, m):
    """Modular inverse of a mod m (gcd(a, m) == 1, m >= 2) via extended Euclid."""
    t, new_t = 0, 1
    r, new_r = m, a % m
    while new_r != 0:
        q = r // new_r
        t, new_t = new_t, t - q * new_t
        r, new_r = new_r, r - q * new_r
    if t < 0:
        t += m
    return t


def exact_det(matrix):
    """Exact Gaussian-elimination determinant over Q (Fraction)."""
    n = len(matrix)
    a = [[Fraction(x) for x in row] for row in matrix]
    sign = 1
    for i in range(n):
        piv = -1
        for r in range(i, n):
            if a[r][i] != 0:
                piv = r
                break
        if piv == -1:
            return Fraction(0)
        if piv != i:
            a[i], a[piv] = a[piv], a[i]
            sign = -sign
        piv_val = a[i][i]
        for r in range(i + 1, n):
            if a[r][i] != 0:
                fac = a[r][i] / piv_val
                for c in range(i, n):
                    a[r][c] -= fac * a[i][c]
    det = Fraction(sign)
    for i in range(n):
        det *= a[i][i]
    return det


def psi_image(p, q, a, b):
    return [a[i] * (p[i] - a[i]) for i in range(len(p))] + [
        b[j] * (q[j] - b[j]) for j in range(len(q))
    ]


def greedy_pack(caps, total):
    res = [0] * len(caps)
    rem = total
    for i in range(len(caps)):
        take = caps[i] if caps[i] < rem else rem
        res[i] = take
        rem -= take
    if rem != 0:
        return None
    return res


def check_witness(p, q, u, v, orbits):
    """Verify global balance, orbit bounds, orbit balance, and exact det."""
    lhs = sum(p[i] * u[i] for i in range(len(p)))
    rhs = sum(q[j] * v[j] for j in range(len(q)))
    if lhs != rhs:
        return (False, Fraction(0), "global_balance_failed")
    if len(orbits) != len(p) + len(q):
        return (False, Fraction(0), "orbit_count_mismatch")
    for a, b in orbits:
        if len(a) != len(p) or len(b) != len(q):
            return (False, Fraction(0), "dimension_mismatch")
        for i in range(len(p)):
            if a[i] < 0 or a[i] > p[i]:
                return (False, Fraction(0), "a_out_of_bounds")
        for j in range(len(q)):
            if b[j] < 0 or b[j] > q[j]:
                return (False, Fraction(0), "b_out_of_bounds")
        if sum(u[i] * a[i] for i in range(len(p))) != sum(
            v[j] * b[j] for j in range(len(q))
        ):
            return (False, Fraction(0), "orbit_balance_failed")
    mat = [psi_image(p, q, a, b) for a, b in orbits]
    det = exact_det(mat)
    if det == 0:
        return (False, det, "singular_matrix")
    return (True, abs(det), "ok")


def coprime_tail_params(p, q):
    """Lemma 1: Compute (c, b_s, a_r) with 1 <= c, b_s <= p_r, gcd(c, b_s) = 1."""
    p1_sum = sum(p[:-1])
    pr = p[-1]
    q1_sum = sum(q[:-1])
    qs = q[-1]
    m_val = q1_sum - p1_sum
    n_val = qs
    g = igcd(pr, igcd(m_val, n_val))
    d = pr // g
    if d == 1:
        c, bs = 1, 1
    else:
        mp = m_val // g
        np_val = n_val // g
        gmn = igcd(mp, np_val)
        m0 = mp // gmn
        n0 = np_val // gmn
        c0 = (-n0) % d
        if c0 == 0:
            c0 = d
        b0 = m0 % d
        if b0 == 0:
            b0 = d
        k = igcd(c0, b0)
        c = c0 // k
        bs = b0 // k
    ar = (m_val * c + n_val * bs) // pr
    return (c, bs, ar)


def build_coprime_tail_witness(p, q):
    """Theorem 2(a): Explicit (r+s)-orbit witness for P_1 <= q_s and c < q_s,
    together with the exact closed-form determinant formula.
    """
    r, s = len(p), len(q)
    p1_sum = sum(p[:-1])
    q1_sum = sum(q[:-1])
    pr = p[-1]
    qs = q[-1]
    c, bs, ar = coprime_tail_params(p, q)
    if c == qs:
        return None
    u = [c] * (r - 1) + [ar]
    v = [c] * (s - 1) + [bs]
    orbits = []

    # Block A + Block B orbits
    if s >= 3:
        # Height-One witness on (p_1..p_{r-1}; q_1..q_{s-1})
        a = [0] * r
        b = [0] * s
        a[0] = 1
        b[0] = 1
        orbits.append((a, b))
        for i in range(1, r - 1):
            a = [0] * r
            b = [0] * s
            a[i] = 1
            b[0] = 1
            orbits.append((a, b))
        for j in range(1, s - 1):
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
        # Row r+s-1: (pack(bs) in p[:-1]; c e_s)
        orbits.append((greedy_pack(p[:-1], bs) + [0], [0] * (s - 1) + [c]))
        det_a = 2
        for i in range(1, r - 1):
            det_a *= p[i] - 1
        for j in range(0, s - 1):
            det_a *= q[j] - 1
        expected_det = det_a * c * (qs - c) * (pr - 1)
    elif r >= 3:
        # Symmetrically on (p_1..p_{r-1}; q_1) with r - 1 >= 2
        a = [0] * r
        b = [0] * s
        a[0] = 1
        b[0] = 1
        orbits.append((a, b))
        for i in range(1, r - 1):
            a = [0] * r
            b = [0] * s
            a[i] = 1
            b[0] = 1
            orbits.append((a, b))
        a = [0] * r
        b = [0] * s
        a[0] = 1
        a[1] = 1
        b[0] = 2
        orbits.append((a, b))
        orbits.append((greedy_pack(p[:-1], bs) + [0], [0] * (s - 1) + [c]))
        det_a = 2
        for i in range(0, r - 1):
            det_a *= p[i] - 1
        expected_det = det_a * c * (qs - c) * (pr - 1)
    else:
        # r == 2 and s == 2
        if p[0] < q[0]:
            orbits.append(([1, 0], [1, 0]))
            orbits.append(([2, 0], [2, 0]))
            orbits.append(([bs, 0], [0, c]))
            expected_det = 2 * (q[0] - p[0]) * c * (qs - c) * (pr - 1)
        else:
            # p_1 == q_1 == q_2 == d > p_2
            d_val = p[0]
            orbits.append(([1, 0], [1, 0]))
            orbits.append(([bs, 0], [0, c]))
            orbits.append(([bs + 1, 0], [1, c]))
            expected_det = 2 * bs * c * (d_val - 1) * (d_val - c) * (pr - 1)

    # Row r+s: p_r orbit with a_r' = 1
    base = (ar * modinv(bs, c)) % c if c > 1 else 0
    found_last = False
    for beta_s in range(base, qs + 1, c):
        q_val = (ar - bs * beta_s) // c
        alpha_sum = -q_val if q_val < 0 else 0
        beta_sum = q_val if q_val > 0 else 0
        if alpha_sum <= p1_sum and beta_sum <= q1_sum:
            orbits.append(
                (
                    greedy_pack(p[:-1], alpha_sum) + [1],
                    greedy_pack(q[:-1], beta_sum) + [beta_s],
                )
            )
            found_last = True
            break
    if not found_last:
        return None
    return (u, v, orbits, Fraction(expected_det))


def build_boundary_split_witness(p, q):
    """Theorem 2(b): Boundary Split for r = 2, p = (d, d), q_s = d, d nmid Q_1."""
    d = p[0]
    s = len(q)
    q1_sum = sum(q[:-1])
    g = igcd(d, q1_sum)
    b1 = d // g
    a2 = q1_sum // g
    u = [1, a2]
    v = [b1] * (s - 1) + [1]
    orbits = []
    for j in range(s - 1):
        b = [0] * s
        b[j] = 1
        orbits.append(([b1, 0], b))
    b = [0] * s
    b[-1] = 1
    orbits.append(([1, 0], b))
    beta1, beta_s = divmod(a2, b1)
    prod_q = 1
    for j in range(s - 1):
        prod_q *= q[j] - 1
    if b1 < d:
        b = [0] * s
        b[0] = 1
        b[-1] = 1
        orbits.append(([b1 + 1, 0], b))
        orbits.append(([0, 1], greedy_pack(q[:-1], beta1) + [beta_s]))
        expected_det = 2 * b1 * (d - 1) * (d - 1) * prod_q
    else:
        orbits.append(([0, 1], greedy_pack(q[:-1], beta1) + [beta_s]))
        b1p, bsp = divmod(a2 + 1, b1)
        orbits.append(([1, 1], greedy_pack(q[:-1], b1p) + [bsp]))
        expected_det = 2 * beta_s * (d - 1) * (d - 1) * prod_q
    return (u, v, orbits, Fraction(expected_det))


def verify_suite_1():
    """Theorem 2(a): Heavy-tail Coprime-Tail Star across r, s in {2, 3, 4}."""
    certs = 0
    for r in [2, 3, 4]:
        for s in [2, 3, 4]:
            for pr in range(2, 6):
                for p1_ex in range(0, 3):
                    p = [pr + p1_ex] + [pr] * (r - 1)
                    p1_sum = sum(p[:-1])
                    for qs in range(p1_sum, p1_sum + 5):
                        for q1_ex in range(0, 3):
                            q = [qs + q1_ex] + [qs] * (s - 1)
                            if sum(p) >= sum(q):
                                continue
                            c, bs, ar = coprime_tail_params(p, q)
                            if c == qs:
                                continue
                            res = build_coprime_tail_witness(p, q)
                            if res is None:
                                return (False, certs, "builder returned None")
                            u, v, orbits, exp_det = res
                            h = max(max(u), max(v))
                            if h > sum(q) - 2:
                                return (False, certs, "height exceeded Q-2")
                            ok, adet, msg = check_witness(p, q, u, v, orbits)
                            if not ok or adet != exp_det:
                                return (False, certs, "det mismatch: " + msg)
                            certs += 1
    return (True, certs, "all_heavy_tail_c_lt_qs_certified")


def verify_suite_2():
    """Theorem 2(b): Boundary Split p = (d, d), q_s = d, d nmid Q_1."""
    certs = 0
    for s in [2, 3, 4]:
        for d in range(2, 11):
            p = [d, d]
            for q1_ex in range(1, 9):
                q = [d + q1_ex] + [d] * (s - 1)
                if sum(q[:-1]) % d == 0:
                    continue
                u, v, orbits, exp_det = build_boundary_split_witness(p, q)
                h = max(max(u), max(v))
                if h > sum(q) - 2:
                    return (False, certs, "boundary height exceeded Q-2")
                ok, adet, msg = check_witness(p, q, u, v, orbits)
                if not ok or adet != exp_det:
                    return (False, certs, "boundary det mismatch: " + msg)
                certs += 1
    return (True, certs, "s_range=2..4, d_range=2..10")


def verify_suite_3():
    """Theorem 3: Small-P_1 completion p in {(3, 2), (3, 3)} with q_s = 2."""
    certs = 0
    # Part (a): p = (3, 2), q_s = 2
    # Two Q = 6 exceptions: (3,2; 4,2) and (3,2; 2,2,2) at H* = 2 <= 4 = Q-2
    ok1, d1, _ = check_witness(
        [3, 2],
        [4, 2],
        [2, 1],
        [1, 2],
        [([1, 0], [2, 0]), ([0, 1], [1, 0]), ([2, 0], [2, 1]), ([1, 1], [1, 1])],
    )
    ok2, d2, _ = check_witness(
        [3, 2],
        [2, 2, 2],
        [2, 1],
        [2, 1, 1],
        [
            ([1, 0], [1, 0, 0]),
            ([1, 0], [0, 1, 1]),
            ([0, 1], [0, 1, 0]),
            ([0, 1], [0, 0, 1]),
            ([2, 0], [1, 1, 1]),
        ],
    )
    if not ok1 or d1 != Fraction(8) or not ok2 or d2 != Fraction(4):
        return (False, certs, "Q=6 small-P1 witness failed")
    certs += 2

    # General Q >= 7 for p = (3, 2), q_s = 2
    q_cases_32 = []
    for q0 in range(5, 16):
        q_cases_32.append([q0, 2])
    for q0 in range(3, 10):
        for q1 in range(2, q0 + 1):
            q_cases_32.append([q0, q1, 2])
    q_cases_32.append([2, 2, 2, 2])
    q_cases_32.append([3, 2, 2, 2])
    for q in q_cases_32:
        p = [3, 2]
        q_sum = sum(q)
        s = len(q)
        if q_sum % 2 == 1:
            a2 = (q_sum - 3) // 2
            u = [1, a2]
            v = [1] * s
            orbits = []
            for j in range(s):
                b = [0] * s
                b[j] = 1
                orbits.append(([1, 0], b))
            b = [0] * s
            b[0] = 1
            b[1] = 1
            orbits.append(([2, 0], b))
            orbits.append(([0, 1], greedy_pack(q, a2)))
        else:
            a2 = (q_sum - 6) // 2
            u = [2, a2]
            v = [1] * s
            if s == 2:
                orbits = [
                    ([1, 0], [1, 1]),
                    ([1, 0], [2, 0]),
                    ([2, 0], [3, 1]),
                    ([0, 1], greedy_pack(q, a2)),
                ]
            else:
                orbits = []
                for j in range(1, s):
                    b = [0] * s
                    b[0] = 1
                    b[j] = 1
                    orbits.append(([1, 0], b))
                b = [0] * s
                b[1] = 1
                b[2] = 1
                orbits.append(([1, 0], b))
                if q[0] >= 3:
                    b = [0] * s
                    b[0] = 2
                    b[1] = 1
                    b[2] = 1
                    orbits.append(([2, 0], b))
                else:
                    b = [0] * s
                    b[0] = 1
                    b[1] = 1
                    b[2] = 1
                    b[3] = 1
                    orbits.append(([2, 0], b))
                orbits.append(([0, 1], greedy_pack(q, a2)))
        if max(max(u), max(v)) > q_sum - 2:
            return (False, certs, "p=(3,2) height exceeded Q-2")
        ok, _, msg = check_witness(p, q, u, v, orbits)
        if not ok:
            return (False, certs, "p=(3,2) witness failed: " + msg)
        certs += 1

    # Part (b): p = (3, 3), q_s = 2, Q >= 7
    q_cases_33 = []
    for q0 in range(5, 16):
        q_cases_33.append([q0, 2])
    for q0 in range(3, 10):
        for q1 in range(2, q0 + 1):
            q_cases_33.append([q0, q1, 2])
    q_cases_33.append([2, 2, 2, 2])
    for q in q_cases_33:
        p = [3, 3]
        q_sum = sum(q)
        s = len(q)
        rem = q_sum % 3
        bs = 1 if rem == 0 else (2 if rem == 1 else 3)
        a2 = (q_sum + 2 * (bs - 1)) // 3 - 1
        u = [1, a2]
        v = [1] * (s - 1) + [bs]
        orbits = []
        for j in range(s - 1):
            b = [0] * s
            b[j] = 1
            orbits.append(([1, 0], b))
        if s == 2:
            orbits.append(([2, 0], [2, 0]))
        else:
            b = [0] * s
            b[0] = 1
            b[1] = 1
            orbits.append(([2, 0], b))
        b = [0] * s
        b[-1] = 1
        orbits.append(([bs, 0], b))
        orbits.append(([0, 1], greedy_pack(q[:-1], a2) + [0]))
        if max(max(u), max(v)) > q_sum - 2:
            return (False, certs, "p=(3,3) height exceeded Q-2")
        ok, _, msg = check_witness(p, q, u, v, orbits)
        if not ok:
            return (False, certs, "p=(3,3) witness failed: " + msg)
        certs += 1

    return (True, certs, "p_in_{(3,2),(3,3)}_qs_eq_2")


def run_negative_control():
    """Deliberate falsification control: attempting Theorem 2(a)'s Coprime-Tail
    Star orbit (b_s e_1; c e_s) at the excluded boundary c = q_s on (4, 4; 5, 4)
    (where c = 4 = q_2, b_2 = 1, a_2 = 2) produces a zero entry c(q_2 - c) = 0
    in Column 4 and a singular 4x4 orbit matrix (det = 0), confirming why
    Theorem 2(b)'s Boundary Split is essential. Returns exit code 2.
    """
    p = [4, 4]
    q = [5, 4]
    c, bs, ar = coprime_tail_params(p, q)
    u = [c, ar]
    v = [c, bs]
    orbits = [
        ([1, 0], [1, 0]),
        ([2, 0], [2, 0]),
        ([bs, 0], [0, c]),
        ([0, 1], [0, 2]),
    ]
    ok, adet, msg = check_witness(p, q, u, v, orbits)
    print(
        "NEGATIVE_CONTROL_RESULT: partition=(4,4;5,4) c="
        + str(c)
        + " qs="
        + str(q[-1])
        + " u="
        + str(u)
        + " v="
        + str(v)
        + " det="
        + str(adet)
        + " status="
        + msg
    )
    if (not ok) and c == q[-1] and adet == Fraction(0) and msg == "singular_matrix":
        print("NEGATIVE_CONTROL_EXPECTED_FAIL: c=qs singular boundary confirmed (exit 2)")
        return 2
    print("NEGATIVE_CONTROL_UNEXPECTED_PASS")
    return 1


def main():
    if "--negative" in sys.argv[1:]:
        return run_negative_control()

    ok1, c1, info1 = verify_suite_1()
    ok2, c2, info2 = verify_suite_2()
    ok3, c3, info3 = verify_suite_3()
    total = c1 + c2 + c3

    print("SUITE_1_COPRIME_TAIL_STAR:", "PASS" if ok1 else "FAIL", "certs=" + str(c1), info1)
    print("SUITE_2_BOUNDARY_SPLIT:", "PASS" if ok2 else "FAIL", "certs=" + str(c2), info2)
    print("SUITE_3_SMALL_P1_SLICE:", "PASS" if ok3 else "FAIL", "certs=" + str(c3), info3)
    print("TOTAL_CERTIFICATES:", total)
    if ok1 and ok2 and ok3:
        print("ALL_SUITES_PASS")
        return 0
    print("VERIFICATION_FAILED")
    return 1


if __name__ == "__main__":
    sys.exit(main())
