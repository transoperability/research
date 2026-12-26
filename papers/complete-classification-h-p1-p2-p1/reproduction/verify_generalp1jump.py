"""Exact rational verifier for the complete classification of H*(p1, p2; p1, p1).

Pure Python 3 standard library (fractions.Fraction and sys only).
Zero floating-point operations; zero assert statements.
Dual-mode invariant: `python3 -I -S -B` and `python3 -I -S -B -O` produce
byte-identical stdout and exit code 0.
Negative control: `--negative` exits with code 2 after certifying exact
rank-3 zero-row and mod-p1 column-collision obstructions at p1 in {4, 5, 6, 7}.
"""

import sys
from fractions import Fraction


def fail(msg):
    sys.stderr.write("VERIFICATION_FAILED: " + msg + "\n")
    sys.exit(1)


def gcd_int(a, b):
    while b != 0:
        a, b = b, a % b
    return a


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


def rank_exact(rows):
    if not rows:
        return 0
    m = [[Fraction(x) for x in row] for row in rows]
    n_rows = len(m)
    n_cols = len(m[0])
    rk = 0
    for c_idx in range(n_cols):
        piv = None
        for r_idx in range(rk, n_rows):
            if m[r_idx][c_idx] != 0:
                piv = r_idx
                break
        if piv is None:
            continue
        m[rk], m[piv] = m[piv], m[rk]
        pv = m[rk][c_idx]
        for r_idx in range(rk + 1, n_rows):
            if m[r_idx][c_idx] != 0:
                fac = m[r_idx][c_idx] / pv
                for cc in range(c_idx, n_cols):
                    m[r_idx][cc] -= fac * m[rk][cc]
        rk += 1
    return rk


def all_orbit_rows_22(p1, p2, u1, u2, v1, v2):
    rows = []
    for a1 in range(p1 + 1):
        for a2 in range(p2 + 1):
            w = a1 * u1 + a2 * u2
            for b1 in range(p1 + 1):
                rem = w - b1 * v1
                if rem < 0 or rem % v2 != 0:
                    continue
                b2 = rem // v2
                if 0 <= b2 <= p1:
                    if (a1, a2, b1, b2) == (0, 0, 0, 0):
                        continue
                    if (a1, a2, b1, b2) == (p1, p2, p1, p1):
                        continue
                    rows.append([
                        a1 * (p1 - a1),
                        a2 * (p2 - a2),
                        b1 * (p1 - b1),
                        b2 * (p1 - b2),
                    ])
    return rows


def verify_all_pairs():
    # Theorem 1 & Theorem 2: all 2 <= p1 <= 15, p1 < p2 <= 42
    coprime_cnt = 0
    noncoprime_cnt = 0
    threshold_cnt = 0
    for p1 in range(2, 16):
        for p2 in range(p1 + 1, 43):
            g = gcd_int(p1, p2)
            a_val = p1 // g
            b_val = p2 // g
            lam = a_val if a_val >= (b_val + 2) // 2 else (b_val + 2) // 2
            is_jump = (g == 1) and (
                (p2 % (2 * p1) == 2 * p1 - 1)
                or (p1 % 2 == 1 and p2 % (2 * p1) == 2 * p1 - 2)
            )
            h_exp = lam + (1 if is_jump else 0)

            if g == 1:
                if p2 % (2 * p1) == 2 * p1 - 1:
                    v1, v2 = (p2 - 1) // 2, (p2 + 3) // 2
                elif p1 % 2 == 1 and p2 % (2 * p1) == 2 * p1 - 2:
                    v1, v2 = (p2 - 2) // 2, (p2 + 4) // 2
                else:
                    v1, v2 = (p2 + 1) // 2, (p2 + 2) // 2
                r1, q1 = v1 % p1, v1 // p1
                r2, q2 = v2 % p1, v2 // p1
                r4, q4 = (v1 + v2) % p1, (v1 + v2) // p1
                if r1 == 0 or r2 == 0:
                    fail("Coprime v divisible by p1")
                orbits = [
                    ((0, v1), (p1, 0)),
                    ((r1, q1), (1, 0)),
                    ((r2, q2), (0, 1)),
                    ((r4, q4), (1, 1)),
                ]
                t1 = r1 * r2
                t2 = (p1 - r1) * (p1 - r2)
                s_term = 2 * (t1 if t1 <= t2 else t2)
                exp_det = s_term * ((p1 - 1) ** 2) * v1 * (p2 - v1)
                coprime_cnt += 1
            else:
                v1, v2 = (b_val + 1) // 2, (b_val + 2) // 2
                r1 = v1 % a_val if v1 % a_val != 0 else a_val
                q1 = (v1 - r1) // a_val
                r2 = v2 % a_val if v2 % a_val != 0 else a_val
                q2 = (v2 - r2) // a_val
                r4, q4 = r1 + r2, q1 + q2
                orbits = [
                    ((0, g * v1), (p1, 0)),
                    ((r1, q1), (1, 0)),
                    ((r2, q2), (0, 1)),
                    ((r4, q4), (1, 1)),
                ]
                exp_det = 2 * r1 * r2 * ((p1 - 1) ** 2) * (g * v1) * (p2 - g * v1)
                noncoprime_cnt += 1

            if max(1, a_val, v1, v2) != h_exp:
                fail("Height mismatch at (" + str(p1) + "," + str(p2) + ")")

            rows = []
            for aa, bb in orbits:
                if aa[0] + a_val * aa[1] != bb[0] * v1 + bb[1] * v2:
                    fail("Orbit balance failed")
                if not (0 <= aa[0] <= p1 and 0 <= aa[1] <= p2 and 0 <= bb[0] <= p1 and 0 <= bb[1] <= p1):
                    fail("Orbit bounds failed")
                if (aa[0], aa[1], bb[0], bb[1]) in ((0, 0, 0, 0), (p1, p2, p1, p1)):
                    fail("Orbit not proper")
                rows.append([
                    aa[0] * (p1 - aa[0]),
                    aa[1] * (p2 - aa[1]),
                    bb[0] * (p1 - bb[0]),
                    bb[1] * (p1 - bb[1]),
                ])
            d_val = abs(det_exact(rows))
            if d_val != Fraction(exp_det) or d_val == 0:
                fail("Det mismatch at (" + str(p1) + "," + str(p2) + ")")

            # Theorem 3: strict < 1/2 for all p1 >= 4
            if p1 >= 4:
                if Fraction(h_exp, p1 + p2) >= Fraction(1, 2):
                    fail("Ratio >= 1/2 at p1 >= 4")
                threshold_cnt += 1

    return coprime_cnt, noncoprime_cnt, threshold_cnt


def verify_jump_obstructions():
    # Exhaustive rank-3 obstruction audit for p1 in [2..9], m in [1, 2]
    zero_row_cnt = 0
    col_coll_cnt = 0
    for p1 in range(2, 10):
        for m_val in (1, 2):
            # Class 1: p2 = 2*p1*m - 1 (all p1 >= 2) -> u=(1, p1), v=(p1*m, p1*m) has col1 = 0
            p2 = 2 * p1 * m_val - 1
            rows1 = all_orbit_rows_22(p1, p2, 1, p1, p1 * m_val, p1 * m_val)
            if any(r[0] != 0 for r in rows1) or rank_exact(rows1) >= 4:
                fail("Class 1 zero-row obstruction failed")
            zero_row_cnt += 1

            # Class 2: odd p1 >= 3, p2 = 2*p1*m - 2 -> col1 == col3 at u=(1,p1) AND col1 == 0 at u=(2,p1)
            if p1 % 2 == 1:
                p2_e = 2 * p1 * m_val - 2
                rows2a = all_orbit_rows_22(p1, p2_e, 1, p1, p1 * m_val - 1, p1 * m_val)
                if any(r[0] != r[2] for r in rows2a) or rank_exact(rows2a) >= 4:
                    fail("Class 2a column-collision obstruction failed")
                rows2b = all_orbit_rows_22(p1, p2_e, 2, p1, p1 * m_val, p1 * m_val)
                if any(r[0] != 0 for r in rows2b) or rank_exact(rows2b) >= 4:
                    fail("Class 2b zero-row obstruction failed")
                col_coll_cnt += 2
    return zero_row_cnt, col_coll_cnt


def run_negative_control():
    # Certify exact rank-3 obstructions across prime and composite p1 in {4, 5, 6, 7}
    r1 = all_orbit_rows_22(4, 7, 1, 4, 4, 4)
    if rank_exact(r1) != 3 or any(r[0] != 0 for r in r1):
        fail("Negative control 1 failed")

    r2 = all_orbit_rows_22(5, 8, 1, 5, 4, 5)
    if rank_exact(r2) != 3 or any(r[0] != r[2] for r in r2):
        fail("Negative control 2 failed")

    r3 = all_orbit_rows_22(6, 11, 1, 6, 6, 6)
    if rank_exact(r3) != 3 or any(r[0] != 0 for r in r3):
        fail("Negative control 3 failed")

    r4 = all_orbit_rows_22(7, 12, 1, 7, 6, 7)
    if rank_exact(r4) != 3 or any(r[0] != r[2] for r in r4):
        fail("Negative control 4 failed")

    sys.stdout.write(
        "NEGATIVE_OBSTRUCTIONS_CERTIFIED: "
        "(4,7;4,4)@u=(1,4),v=(4,4)->rk=3 [col1=0], "
        "(5,8;5,5)@u=(1,5),v=(4,5)->rk=3 [col1=col3], "
        "(6,11;6,6)@u=(1,6),v=(6,6)->rk=3 [col1=0], "
        "(7,12;7,7)@u=(1,7),v=(6,7)->rk=3 [col1=col3]\n"
    )
    sys.exit(2)


def main():
    if "--negative" in sys.argv[1:]:
        run_negative_control()
    c_cop, c_noncop, c_thr = verify_all_pairs()
    c_zr, c_cc = verify_jump_obstructions()
    total = c_cop + c_noncop + c_thr + c_zr + c_cc
    sys.stdout.write(
        "THM1_THM2_ALL_PAIRS_PASS: coprime=" + str(c_cop)
        + ", noncoprime=" + str(c_noncop)
        + ", total_dets=" + str(c_cop + c_noncop) + "\n"
    )
    sys.stdout.write(
        "THM2_OBSTRUCTIONS_PASS: zero_row=" + str(c_zr)
        + "/16, odd_p1_col_collision_and_zero_row=" + str(c_cc) + "/16\n"
    )
    sys.stdout.write("THM3_P1GE4_STRICT_HALF_PASS: " + str(c_thr) + "/" + str(c_thr) + "\n")
    sys.stdout.write("ALL_AUDITS_PASS: checked=" + str(total) + ", failures=0\n")


if __name__ == "__main__":
    main()
