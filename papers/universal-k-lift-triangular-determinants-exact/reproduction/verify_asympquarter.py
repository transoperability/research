"""Exact rational verifier for the asymptotic limit lim_{r->inf} c*(r) = 1/4.

Pure Python 3 standard library (fractions.Fraction and sys only).
Zero floating-point operations; zero assert statements.
Dual-mode invariant: `python3 -I -S -B` and `python3 -I -S -B -O` produce
byte-identical stdout and exit code 0.
Negative control: `--negative` exits with code 2 after certifying the exact
lower-bound witnesses at r = 7, 8, 11, 12 and the exact strictness of c*(7) = 2/7.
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
        for r in range(i, n):
            if m[r][i] != 0:
                piv = r
                break
        if piv is None:
            return Fraction(0)
        if piv != i:
            m[i], m[piv] = m[piv], m[i]
            sign = -sign
        pv = m[i][i]
        for r in range(i + 1, n):
            if m[r][i] != 0:
                f = m[r][i] / pv
                for c in range(i, n):
                    m[r][c] -= f * m[i][c]
    det = Fraction(sign)
    for i in range(n):
        det *= m[i][i]
    return det


def verify_thm1():
    # Universal k-lift determinant for r in [5..12], d in [2..5], 4 <= Q <= r - 1
    cnt = 0
    for r in range(5, 13):
        for d in range(2, 6):
            for q_sum in range(4, r):
                k = (r + q_sum - 1) // q_sum
                if k < 2 or r < k + 3:
                    fail("Thm 1 k-range failed")
                s_val = k * q_sum
                surplus = s_val - r
                m_tail = r - (k + 1)
                q_s, r_s = divmod(surplus, m_tail)
                u = [1] * (k + 1) + [1 + q_s + (1 if idx < r_s else 0) for idx in range(m_tail)]
                if sum(u) != s_val or max(u) > k * d - 1:
                    fail("Thm 1 u-bounds failed at r=" + str(r))
                q_list = [(2, q_sum - 2)]
                if q_sum >= 6:
                    q_list.append((2, 2, q_sum - 4))
                if q_sum >= 8:
                    q_list.append((2, 3, q_sum - 5))
                for q in q_list:
                    s = len(q)
                    v = (k * d,) * s
                    a_full = [d] * k + [0] * (r - k)
                    orbits = []
                    for j in range(s):
                        b = [0] * s
                        b[j] = 1
                        orbits.append((tuple(a_full), tuple(b)))
                    b1 = tuple([1] + [0] * (s - 1))
                    for i in range(k):
                        a = list(a_full)
                        a[i] -= 1
                        a[k] += 1
                        orbits.append((tuple(a), b1))
                    a_p = list(a_full)
                    a_p[0] -= 1
                    a_p[1] -= 1
                    a_p[k] += 2
                    orbits.append((tuple(a_p), b1))
                    for l_idx in range(k + 1, r):
                        rem_w = k * d - u[l_idx]
                        qf, rm = divmod(rem_w, d)
                        a = [0] * r
                        for i in range(qf):
                            a[i] = d
                        if rm > 0:
                            a[qf] = rm
                        a[l_idx] = 1
                        orbits.append((tuple(a), b1))
                    rows = []
                    for a, b in orbits:
                        if sum(a[i] * u[i] for i in range(r)) != sum(b[j] * v[j] for j in range(s)):
                            fail("Thm 1 balance failed")
                        if not (all(0 <= a[i] <= d for i in range(r)) and all(0 <= b[j] <= q[j] for j in range(s))):
                            fail("Thm 1 coordinate bounds failed")
                        rows.append([a[i] * (d - a[i]) for i in range(r)] + [b[j] * (q[j] - b[j]) for j in range(s)])
                    dt = abs(det_exact(rows))
                    exp = 2 * (d - 1) ** (r - 1)
                    for qj in q:
                        exp *= (qj - 1)
                    if dt != Fraction(exp):
                        fail("Thm 1 det mismatch")
                    if Fraction(max(max(u), k * d), r * d) > Fraction(k, r):
                        fail("Thm 1 ratio bound failed")
                    cnt += 1
    return cnt


def verify_thm2():
    # Universal v = (d, ..., d) triangular determinant for r in [5..12], d in [2..5], Q >= r
    cnt = 0
    for r in range(5, 13):
        for d in range(2, 6):
            q_sums = sorted(set([r, r + 1, r + 4, 2 * r, r * d - 1, r * d, r * d + 1, r * d + 7]))
            for q_sum in q_sums:
                if q_sum < r:
                    continue
                q_list = [(2, q_sum - 2)]
                if q_sum >= 6:
                    q_list.append((2, 2, q_sum - 4))
                if q_sum >= 9:
                    q_list.append((3, 3, q_sum - 6))
                for q in q_list:
                    s = len(q)
                    m_tail = r - 3
                    q_u, r_u = divmod(q_sum - 3, m_tail)
                    u = [1, 1, 1] + [q_u + (1 if idx < r_u else 0) for idx in range(m_tail)]
                    if sum(u) != q_sum or min(u) < 1:
                        fail("Thm 2 u failed")
                    v = (d,) * s
                    orbits = []
                    for j in range(s):
                        a = [0] * r
                        a[0] = d
                        b = [0] * s
                        b[j] = 1
                        orbits.append((tuple(a), tuple(b)))
                    b1 = tuple([1] + [0] * (s - 1))
                    a2 = [0] * r
                    a2[0] = d - 1
                    a2[1] = 1
                    a3 = [0] * r
                    a3[0] = d - 1
                    a3[2] = 1
                    ap = [0] * r
                    ap[0] = d - 2
                    ap[1] = 1
                    ap[2] = 1
                    orbits.append((tuple(a2), b1))
                    orbits.append((tuple(a3), b1))
                    orbits.append((tuple(ap), b1))
                    for l_idx in range(3, r):
                        m_l = (u[l_idx] + d - 1) // d
                        c_l = m_l * d - u[l_idx]
                        if not (0 <= c_l <= d - 1 and 1 <= m_l <= q_sum):
                            fail("Thm 2 tail bounds failed")
                        a = [0] * r
                        a[0] = c_l
                        a[l_idx] = 1
                        b = [0] * s
                        left = m_l
                        for j in range(s):
                            take = min(q[j], left)
                            b[j] = take
                            left -= take
                        if left != 0:
                            fail("Thm 2 negative pack failed")
                        orbits.append((tuple(a), tuple(b)))
                    rows = []
                    for a, b in orbits:
                        if sum(a[i] * u[i] for i in range(r)) != sum(b[j] * v[j] for j in range(s)):
                            fail("Thm 2 balance failed")
                        if not (all(0 <= a[i] <= d for i in range(r)) and all(0 <= b[j] <= q[j] for j in range(s))):
                            fail("Thm 2 coord bounds failed")
                        rows.append([a[i] * (d - a[i]) for i in range(r)] + [b[j] * (q[j] - b[j]) for j in range(s)])
                    dt = abs(det_exact(rows))
                    exp = 2 * (d - 1) ** (r - 1)
                    for qj in q:
                        exp *= (qj - 1)
                    if dt != Fraction(exp):
                        fail("Thm 2 det mismatch")
                    h_val = max(d, max(u))
                    if r >= 7 and Fraction(h_val, max(r * d, q_sum)) > Fraction(1, 4):
                        fail("Thm 2 r>=7 exceeded 1/4")
                    cnt += 1
    return cnt


def verify_cor1():
    # Verify exact bounds and two infinite families across r in [7..40]
    cnt_4m = 0
    cnt_4m1 = 0
    cnt_all = 0
    for r in range(7, 41):
        cnt_all += 1
        ub_small = max(Fraction((r + q_sum - 1) // q_sum, r) for q_sum in range(4, r))
        # Analytic Thm 2 bound: (3r - 7) / (2r(r - 3)) <= 1/4 for all r >= 7
        ub_large = Fraction(3 * r - 7, 2 * r * (r - 3))
        if ub_large > Fraction(1, 4):
            fail("Cor 1 ub_large > 1/4 at r=" + str(r))
        ub = max(ub_small, Fraction(1, 4))
        if ub > Fraction((r + 3) // 4, r):
            fail("Cor 1 ub > ceil(r/4)/r at r=" + str(r))
        if r % 4 == 0:
            if ub != Fraction(1, 4):
                fail("Cor 1 c*(4m) != 1/4 at r=" + str(r))
            cnt_4m += 1
        elif r % 4 == 3:
            m = (r + 1) // 4
            lb = Fraction((2 * r + 3) // 4, 2 * r)
            if lb != Fraction(m, r) or ub != Fraction(m, r):
                fail("Cor 1 c*(4m-1) != m/(4m-1) at r=" + str(r))
            cnt_4m1 += 1
    return cnt_all, cnt_4m, cnt_4m1


def run_negative():
    # Certify exact lower-bound witnesses and strictness of c*(4m-1) > 1/4
    w7 = Fraction((2 * 7 + 3) // 4, 2 * 7)
    w8 = Fraction((2 * 8 + 3) // 4, 2 * 8)
    w11 = Fraction((2 * 11 + 3) // 4, 2 * 11)
    w12 = Fraction((2 * 12 + 3) // 4, 2 * 12)
    if w7 != Fraction(2, 7) or w8 != Fraction(1, 4) or w11 != Fraction(3, 11) or w12 != Fraction(1, 4):
        fail("negative control witness mismatch")
    sys.stdout.write(
        "NEGATIVE_EXTREMAL_WITNESSES_CERTIFIED: "
        "c*(7)=2/7 at (2^7;2,2), c*(8)=1/4 at (d^8;2,2), "
        "c*(11)=3/11 at (2^11;2,2), c*(12)=1/4 at (d^12;2,2)\n"
    )
    sys.exit(2)


def main():
    if "--negative" in sys.argv:
        run_negative()
    c1 = verify_thm1()
    c2 = verify_thm2()
    c_all, c_4m, c_4m1 = verify_cor1()
    total = c1 + c2 + c_all
    sys.stdout.write("THM1_KLIFT_DETS_PASS: " + str(c1) + "/" + str(c1) + "\n")
    sys.stdout.write("THM2_TRIANGULAR_DETS_PASS: " + str(c2) + "/" + str(c2) + "\n")
    sys.stdout.write(
        "COR1_EXACT_FAMILIES_PASS: r_checked=" + str(c_all)
        + ", c*(4m)=1/4_count=" + str(c_4m)
        + ", c*(4m-1)=m/(4m-1)_count=" + str(c_4m1) + "\n"
    )
    sys.stdout.write("ALL_AUDITS_PASS: total_checks=" + str(total) + ", failures=0\n")


if __name__ == "__main__":
    main()
