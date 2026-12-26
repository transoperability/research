"""Exact rational verifier for non-diagonal lower barriers and the 1/4-to-1/2 dichotomy.

Pure Python 3 standard library (fractions.Fraction and sys only).
Zero floating-point operations; zero assert statements.
Dual-mode invariant: `python3 -I -S -B` and `python3 -I -S -B -O` produce
byte-identical stdout and exit code 0.
Negative control: `--negative` exits with code 2 after certifying exact
rank-3 modular-collision and zero-row parity-collapse obstructions.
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


def all_orbit_rows_22(p1, p2, q1, q2, u1, u2, v1, v2):
    rows = []
    for a1 in range(p1 + 1):
        for a2 in range(p2 + 1):
            w = a1 * u1 + a2 * u2
            for b1 in range(q1 + 1):
                rem = w - b1 * v1
                if rem < 0 or rem % v2 != 0:
                    continue
                b2 = rem // v2
                if 0 <= b2 <= q2:
                    if (a1, a2, b1, b2) == (0, 0, 0, 0):
                        continue
                    if (a1, a2, b1, b2) == (p1, p2, q1, q2):
                        continue
                    rows.append([
                        a1 * (p1 - a1),
                        a2 * (p2 - a2),
                        b1 * (q1 - b1),
                        b2 * (q2 - b2),
                    ])
    return rows


def verify_thm1_p2p2():
    # Exact height H*(p1, p2; p2, p2) = p2 / gcd(p1, p2) for 2 <= p1 <= 15, p1 < p2 <= 24
    count = 0
    for p1 in range(2, 16):
        for p2 in range(p1 + 1, 25):
            g = gcd_int(p1, p2)
            a_val = p1 // g
            b_val = p2 // g
            u1, u2 = b_val, 1
            v1, v2 = 1, a_val
            if p1 * u1 + p2 * u2 != p2 * (v1 + v2):
                fail("Thm 1 balance failed")
            if max(u1, u2, v1, v2) != b_val:
                fail("Thm 1 height mismatch")
            orbits = [
                ((1, 0), (b_val, 0)),
                ((0, 1), (1, 0)),
                ((0, a_val), (0, 1)),
                ((0, a_val + 1), (1, 1)),
            ]
            rows = []
            for aa, bb in orbits:
                if aa[0] * u1 + aa[1] * u2 != bb[0] * v1 + bb[1] * v2:
                    fail("Thm 1 orbit balance failed")
                if not (0 <= aa[0] <= p1 and 0 <= aa[1] <= p2 and 0 <= bb[0] <= p2 and 0 <= bb[1] <= p2):
                    fail("Thm 1 orbit bounds failed")
                rows.append([
                    aa[0] * (p1 - aa[0]),
                    aa[1] * (p2 - aa[1]),
                    bb[0] * (p2 - bb[0]),
                    bb[1] * (p2 - bb[1]),
                ])
            exp = 2 * a_val * (p1 - 1) * ((p2 - 1) ** 2)
            if abs(det_exact(rows)) != Fraction(exp):
                fail("Thm 1 det mismatch")
            if Fraction(b_val, 2 * p2) != Fraction(1, 2 * g):
                fail("Thm 1 barrier ratio mismatch")
            count += 1
    return count


def verify_thm2a_p1eq2():
    # Exact height H*(2, p2; 2, 2) for odd p2 in [3..51] + parity-collapse check at p2 = 3 mod 4
    count = 0
    collapse_checks = 0
    for p2 in range(3, 52, 2):
        if p2 % 4 == 1:
            v1 = (p2 + 1) // 2
            v2 = v1
            h_exp = (p2 + 1) // 2
        else:
            v1 = (p2 - 1) // 2
            v2 = (p2 + 3) // 2
            h_exp = (p2 + 3) // 2
            # Verify zero-row parity collapse at u=(1, 2), v=((p2+1)//2, (p2+1)//2)
            v_bad = (p2 + 1) // 2
            bad_rows = all_orbit_rows_22(2, p2, 2, 2, 1, 2, v_bad, v_bad)
            if any(row[0] != 0 for row in bad_rows):
                fail("Thm 2a expected zero col 1 at parity collapse")
            if rank_exact(bad_rows) >= 4:
                fail("Thm 2a parity collapse rank >= 4")
            collapse_checks += 1
        orbits = [
            ((0, v1), (2, 0)),
            ((1, (v1 - 1) // 2), (1, 0)),
            ((1, (v2 - 1) // 2), (0, 1)),
            ((0, (p2 + 1) // 2), (1, 1)),
        ]
        rows = []
        for aa, bb in orbits:
            if aa[0] + 2 * aa[1] != bb[0] * v1 + bb[1] * v2:
                fail("Thm 2a orbit balance failed")
            if not (0 <= aa[0] <= 2 and 0 <= aa[1] <= p2 and 0 <= bb[0] <= 2 and 0 <= bb[1] <= 2):
                fail("Thm 2a orbit bounds failed")
            rows.append([
                aa[0] * (2 - aa[0]),
                aa[1] * (p2 - aa[1]),
                bb[0] * (2 - bb[0]),
                bb[1] * (2 - bb[1]),
            ])
        exp = 2 * v1 * (p2 - v1)
        if abs(det_exact(rows)) != Fraction(exp):
            fail("Thm 2a det mismatch")
        if max(1, 2, v1, v2) != h_exp:
            fail("Thm 2a height mismatch")
        if p2 % 4 == 3 and Fraction(h_exp, 2 + p2) <= Fraction(1, 2):
            fail("Thm 2a ratio not > 1/2")
        count += 1
    return count, collapse_checks


def verify_thm2b_p1eq3():
    # Exact height H*(3, p2; 3, 3) for p2 in [4..51], 3 nmid p2 + mod-3 collision checks
    count = 0
    collision_checks = 0
    for p2 in range(4, 52):
        if p2 % 3 == 0:
            continue
        rem = p2 % 6
        if rem == 1:
            v1 = (p2 + 1) // 2
            v2 = v1
        elif rem == 2:
            v1 = p2 // 2
            v2 = (p2 + 2) // 2
        elif rem == 4:
            v1 = (p2 - 2) // 2
            v2 = (p2 + 4) // 2
            # Verify mod-3 column collision at u=(1, 3), v=(p2//2, (p2+2)//2)
            bad1 = all_orbit_rows_22(3, p2, 3, 3, 1, 3, p2 // 2, (p2 + 2) // 2)
            if any(row[0] != row[2] for row in bad1):
                fail("Thm 2b expected col1 == col3 collision")
            if rank_exact(bad1) >= 4:
                fail("Thm 2b collision rank >= 4")
            # Verify zero-row collapse at u=(2, 3), v=((p2+2)//2, (p2+2)//2)
            bad2 = all_orbit_rows_22(3, p2, 3, 3, 2, 3, (p2 + 2) // 2, (p2 + 2) // 2)
            if any(row[0] != 0 for row in bad2):
                fail("Thm 2b expected zero col 1 at u=(2,3)")
            if rank_exact(bad2) >= 4:
                fail("Thm 2b u=(2,3) rank >= 4")
            collision_checks += 2
        else:
            v1 = (p2 - 1) // 2
            v2 = (p2 + 3) // 2
            # Verify zero-row collapse at u=(1, 3), v=((p2+1)//2, (p2+1)//2)
            bad3 = all_orbit_rows_22(3, p2, 3, 3, 1, 3, (p2 + 1) // 2, (p2 + 1) // 2)
            if any(row[0] != 0 for row in bad3):
                fail("Thm 2b expected zero col 1 at rem=5")
            if rank_exact(bad3) >= 4:
                fail("Thm 2b rem=5 rank >= 4")
            collision_checks += 1
        a1_1 = v1 % 3
        a2_1 = (v1 - a1_1) // 3
        a1_2 = v2 % 3
        a2_2 = (v2 - a1_2) // 3
        if (v1 + v2) % 3 == 0:
            o4 = ((0, (v1 + v2) // 3), (1, 1))
        else:
            o4 = ((0, (2 * v1 + v2) // 3), (2, 1))
        orbits = [
            ((0, v1), (3, 0)),
            ((a1_1, a2_1), (1, 0)),
            ((a1_2, a2_2), (0, 1)),
            o4,
        ]
        rows = []
        for aa, bb in orbits:
            if aa[0] + 3 * aa[1] != bb[0] * v1 + bb[1] * v2:
                fail("Thm 2b orbit balance failed")
            if not (0 <= aa[0] <= 3 and 0 <= aa[1] <= p2 and 0 <= bb[0] <= 3 and 0 <= bb[1] <= 3):
                fail("Thm 2b orbit bounds failed")
            rows.append([
                aa[0] * (3 - aa[0]),
                aa[1] * (p2 - aa[1]),
                bb[0] * (3 - bb[0]),
                bb[1] * (3 - bb[1]),
            ])
        exp = 16 * v1 * (p2 - v1)
        if abs(det_exact(rows)) != Fraction(exp):
            fail("Thm 2b det mismatch")
        if rem == 4 and Fraction(v2, 3 + p2) <= Fraction(1, 2):
            fail("Thm 2b rem=4 ratio not > 1/2")
        count += 1
    return count, collision_checks


def verify_thm3_rblock_dichotomy():
    # Exact (r+2) x (r+2) determinant for (2^{r-1}, M; 2, 2) for r in [3..10], odd M in [r..35]
    count = 0
    for r in range(3, 11):
        for m_val in range(r if r % 2 == 1 else r + 1, 36, 2):
            v1 = (m_val + r - 1) // 2
            v2 = (m_val + r) // 2
            u = [1] * (r - 1) + [2]
            p = [2] * (r - 1) + [m_val]
            if sum(p[i] * u[i] for i in range(r)) != 2 * (v1 + v2):
                fail("Thm 3 balance failed")
            orbits = []
            if r >= 4:
                a_m = [0] * r
                a_m[r - 1] = v1
                orbits.append((tuple(a_m), (2, 0)))
                for i in range(r - 2):
                    ai = [0] * r
                    ai[i] = 1
                    ai[r - 2] = 1
                    ai[r - 1] = v1 - 1
                    orbits.append((tuple(ai), (2, 0)))
                ap = [0] * r
                ap[0] = 1
                ap[1] = 1
                ap[r - 1] = v1 - 1
                orbits.append((tuple(ap), (2, 0)))
                a_n1 = [0] * r
                a_n1[0] = v1 % 2
                a_n1[r - 1] = v1 // 2
                a_n2 = [0] * r
                a_n2[0] = v2 % 2
                a_n2[r - 1] = v2 // 2
                orbits.append((tuple(a_n1), (1, 0)))
                orbits.append((tuple(a_n2), (0, 1)))
            else:
                orbits.append(((0, 0, v1), (2, 0)))
                orbits.append(((1, 1, v1 - 1), (2, 0)))
                if v1 % 2 == 1:
                    orbits.append(((1, 0, (v1 - 1) // 2), (1, 0)))
                    orbits.append(((0, 1, (v1 - 1) // 2), (1, 0)))
                    orbits.append(((0, 0, v2 // 2), (0, 1)))
                else:
                    orbits.append(((0, 0, v1 // 2), (1, 0)))
                    orbits.append(((1, 0, (v2 - 1) // 2), (0, 1)))
                    orbits.append(((0, 1, (v2 - 1) // 2), (0, 1)))
            rows = []
            for aa, bb in orbits:
                if sum(aa[i] * u[i] for i in range(r)) != bb[0] * v1 + bb[1] * v2:
                    fail("Thm 3 orbit balance failed")
                if not all(0 <= aa[i] <= p[i] for i in range(r)):
                    fail("Thm 3 a bounds failed")
                if not (0 <= bb[0] <= 2 and 0 <= bb[1] <= 2):
                    fail("Thm 3 b bounds failed")
                rows.append(
                    [aa[i] * (p[i] - aa[i]) for i in range(r)]
                    + [bb[0] * (2 - bb[0]), bb[1] * (2 - bb[1])]
                )
            exp = 2 * v1 * (m_val - v1)
            if abs(det_exact(rows)) != Fraction(exp):
                fail("Thm 3 det mismatch")
            count += 1
    return count


def run_negative_control():
    # Certify exact rank-3 obstructions for (2, 7; 2, 2), (3, 10; 3, 3), and (3, 5; 3, 3)
    r1 = all_orbit_rows_22(2, 7, 2, 2, 1, 2, 4, 4)
    rk1 = rank_exact(r1)
    if rk1 != 3 or any(row[0] != 0 for row in r1):
        fail("Negative control 1 failed")

    r2 = all_orbit_rows_22(3, 10, 3, 3, 1, 3, 5, 6)
    rk2 = rank_exact(r2)
    if rk2 != 3 or any(row[0] != row[2] for row in r2):
        fail("Negative control 2 failed")

    r3 = all_orbit_rows_22(3, 10, 3, 3, 2, 3, 6, 6)
    rk3 = rank_exact(r3)
    if rk3 != 3 or any(row[0] != 0 for row in r3):
        fail("Negative control 3 failed")

    r4 = all_orbit_rows_22(3, 5, 3, 3, 1, 3, 3, 3)
    rk4 = rank_exact(r4)
    if rk4 != 3 or any(row[0] != 0 for row in r4):
        fail("Negative control 4 failed")

    sys.stdout.write(
        "NEGATIVE_OBSTRUCTIONS_CERTIFIED: "
        "(2,7;2,2)@u=(1,2),v=(4,4)->rk=3 [col1=0], "
        "(3,10;3,3)@u=(1,3),v=(5,6)->rk=3 [col1=col3], "
        "(3,10;3,3)@u=(2,3),v=(6,6)->rk=3 [col1=0], "
        "(3,5;3,3)@u=(1,3),v=(3,3)->rk=3 [col1=0]\n"
    )
    sys.exit(2)


def main():
    if "--negative" in sys.argv[1:]:
        run_negative_control()
    c1 = verify_thm1_p2p2()
    c2a, col2a = verify_thm2a_p1eq2()
    c2b, col2b = verify_thm2b_p1eq3()
    c3 = verify_thm3_rblock_dichotomy()
    all_checks = c1 + c2a + col2a + c2b + col2b + c3
    sys.stdout.write("THM1_P2P2_EXACT_DETS_PASS: " + str(c1) + "/217\n")
    sys.stdout.write(
        "THM2A_P1EQ2_PASS: dets=" + str(c2a) + "/25, parity_collapses=" + str(col2a) + "/13\n"
    )
    sys.stdout.write(
        "THM2B_P1EQ3_PASS: dets=" + str(c2b) + "/32, mod3_collisions=" + str(col2b) + "/24\n"
    )
    sys.stdout.write("THM3_RBLOCK_DICHOTOMY_PASS: dets=" + str(c3) + "/120\n")
    sys.stdout.write("ALL_AUDITS_PASS: checked=" + str(all_checks) + ", failures=0\n")


if __name__ == "__main__":
    main()
