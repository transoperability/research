"""Exact rational/integer verifier for the h=11 lower-island extinction theorem.

Pure standard library (fractions.Fraction, math, sys). Read and print only.
Zero floats, zero asserts, zero dynamic execution, zero file writes.

Usage:
    python3 -I -S -B verify_h125.py
    python3 -I -B -O verify_h125.py
    python3 -I -B verify_h125.py --negative
"""

from fractions import Fraction
import math
import sys


def check(cond, errors, label):
    if not cond:
        errors.append(label)
    return 1


def W(d, a):
    return math.comb(a + d - 1, a) - d


def ratio(degs, c, a):
    cap = sum(d - 1 for d in degs)
    return Fraction(c - 1, cap * W(c, a)) * sum(W(d, a) for d in degs)


def q1(h, c):
    return -c * c + (h * h - h - 1) * c - h * h * (h - 1)


def q2(h, c):
    return -c * c + (h * h - h + 1) * c - h * h * (h - 1) - 4


def r1(h, c):
    return h * (h - 1) * (h - c) * (c * h + 4 * (h + c) + 10) + c * (c + 1) * (c * c + 9 * c + 14)


def r2(h, c):
    return r1(h, c) + 12 * (2 - c) * (c + 3)


def run_verification(mutate_negative=False):
    checks = 0
    errors = []

    # 1. Exact normalization C_1 = h + 2c - 2, C_2 = h + 2c - 1
    for h in range(3, 21):
        for c in range(3, 21):
            c1 = sum(d - 1 for d in (h, c, c + 1))
            c2 = sum(d - 1 for d in (2, h, c, c + 1))
            checks += check(c1 == h + 2 * c - 2 and c2 == h + 2 * c - 1, errors, f"norm_{h}_{c}")

    # 2. Empty common window for h <= 5 (D_2 alone opens at h = 5 on {9,10,11,12})
    for h in (3, 4, 5):
        w1 = [c for c in range(3, h * h + 20) if q1(h, c) > 0]
        w2 = [c for c in range(3, h * h + 20) if q2(h, c) > 0]
        checks += check(w1 == [], errors, f"empty_w1_{h}")
        if h <= 4:
            checks += check(w2 == [], errors, f"empty_w2_{h}")
        else:
            checks += check(w2 == [9, 10, 11, 12], errors, "open_w2_5")
            checks += check(all(r2(5, c) > 0 for c in w2), errors, "pos_r2_5")

    # 3. Exact closed-form endpoints for I_h^(1) (h >= 8) and I_h^(2) (h >= 7)
    for h in range(8, 61):
        checks += check(q1(h, h + 1) == -4 * h - 2 and -4 * h - 2 < 0, errors, f"q1_lo_out_{h}")
        checks += check(q1(h, h + 2) == h * h - 7 * h - 6 and h * h - 7 * h - 6 > 0, errors, f"q1_lo_in_{h}")
        hi1 = h * h - 2 * h - 3
        checks += check(q1(h, hi1) == h * h - 7 * h - 6 and q1(h, hi1) > 0, errors, f"q1_hi_in_{h}")
        checks += check(q1(h, hi1 + 1) == -4 * h - 2 and q1(h, hi1 + 1) < 0, errors, f"q1_hi_out_{h}")
        checks += check(hi1 - (h + 2) + 1 == (h - 4) * (h + 1), errors, f"q1_len_{h}")

    for h in range(7, 61):
        checks += check(q2(h, h + 1) == -2 * h - 4 and -2 * h - 4 < 0, errors, f"q2_lo_out_{h}")
        checks += check(q2(h, h + 2) == (h - 6) * (h + 1) and (h - 6) * (h + 1) > 0, errors, f"q2_lo_in_{h}")
        hi2 = h * h - 2 * h - 1
        checks += check(q2(h, hi2) == (h - 6) * (h + 1) and q2(h, hi2) > 0, errors, f"q2_hi_in_{h}")
        checks += check(q2(h, hi2 + 1) == -2 * h - 4 and q2(h, hi2 + 1) < 0, errors, f"q2_hi_out_{h}")
        checks += check(hi2 - (h + 2) + 1 == h * h - 3 * h - 2, errors, f"q2_len_{h}")

    # 4. Exact closed-form evaluation of r_h^(1)(h+2) and r_h^(2)(h+2) + h^3 cancellation
    for h in range(1, 61):
        checks += check(r1(h, h + 2) == -h**4 + 91 * h**2 + 294 * h + 216, errors, f"r1_lo_{h}")
        checks += check(r2(h, h + 2) == -h**4 + 79 * h**2 + 234 * h + 216, errors, f"r2_lo_{h}")

    # 5. Shifted lower-endpoint polynomials in t = h - 11 >= 0 (all negative coefficients)
    for t in range(0, 61):
        h = t + 11
        v1 = -(t**4 + 44 * t**3 + 635 * t**2 + 3028 * t + 180)
        v2 = -(t**4 + 44 * t**3 + 647 * t**2 + 3352 * t + 2292)
        if mutate_negative and h == 11:
            v1 = 1
        checks += check(r1(h, h + 2) == v1 and v1 < 0, errors, f"ext1_{h}")
        checks += check(r2(h, h + 2) == v2 and v2 < 0, errors, f"ext2_{h}")

    # 6. Single-crossing Descartes expansion at c = h + 2 + s, h = t + 11 (t, s >= 0)
    for t in range(0, 21):
        h = t + 11
        for s in range(0, 21):
            c = h + 2 + s
            d1 = (
                s**4
                + (4 * t + 62) * s**3
                - (t**3 + 30 * t**2 + 239 * t + 223) * s**2
                - (t**4 + 51 * t**3 + 917 * t**2 + 6745 * t + 16220) * s
                - (t**4 + 44 * t**3 + 635 * t**2 + 3028 * t + 180)
            )
            d2 = (
                s**4
                + (4 * t + 62) * s**3
                - (t**3 + 30 * t**2 + 239 * t + 235) * s**2
                - (t**4 + 51 * t**3 + 917 * t**2 + 6769 * t + 16544) * s
                - (t**4 + 44 * t**3 + 647 * t**2 + 3352 * t + 2292)
            )
            checks += check(r1(h, c) == d1 and r2(h, c) == d2, errors, f"descartes_{t}_{s}")

    # 7. Exact all-positive shifted upper-endpoint polynomials at c = h^2 - 2h - 3 (t = h - 11 >= 0)
    for t in range(0, 61):
        h = t + 11
        hi = h * h - 2 * h - 3
        u1 = (
            t**8
            + 79 * t**7
            + 2719 * t**6
            + 53246 * t**5
            + 648840 * t**4
            + 5037625 * t**3
            + 24334768 * t**2
            + 66867830 * t
            + 80026428
        )
        u2 = (
            t**8
            + 79 * t**7
            + 2719 * t**6
            + 53246 * t**5
            + 648828 * t**4
            + 5037145 * t**3
            + 24327652 * t**2
            + 66821510 * t
            + 79914756
        )
        checks += check(r1(h, hi) == u1 and u1 > 0, errors, f"hi_poly1_{h}")
        checks += check(r2(h, hi) == u2 and u2 > 0, errors, f"hi_poly2_{h}")

    # 8. Exact phase transitions h = 6..12
    phase_expected = {
        6: (10, 19, 10, 10),
        7: (10, 31, 22, 22),
        8: (10, 45, 2, 2),
        9: (11, 60, 1, 1),
        10: (12, 77, 1, 1),
        11: (13, 96, 0, 0),
        12: (14, 117, 0, 0),
    }
    for h, (lo_e, hi_e, l1_e, l2_e) in phase_expected.items():
        b = h * h - h - 1
        win = [c for c in range(3, b) if q1(h, c) > 0]
        checks += check(win[0] == lo_e and win[-1] == hi_e, errors, f"win_ep_{h}")
        c1 = lo_e
        while c1 <= hi_e and r1(h, c1) > 0:
            c1 += 1
        c2 = lo_e
        while c2 <= hi_e and r2(h, c2) > 0:
            c2 += 1
        checks += check(c1 - lo_e == l1_e, errors, f"low1_{h}")
        checks += check(c2 - lo_e == l2_e, errors, f"low2_{h}")

    # 9. Exact gap lengths and upper-edge positive transition at h = 11, 12
    for h, f1_e, f2_e in ((11, 29, 30), (12, 34, 35)):
        c1 = h + 2
        while r1(h, c1) <= 0:
            c1 += 1
        c2 = h + 2
        while r2(h, c2) <= 0:
            c2 += 1
        checks += check(c1 == f1_e and c2 == f2_e, errors, f"gap_up_{h}")
        checks += check(ratio((h, c1, c1 + 1), c1, 4) > ratio((h, c1, c1 + 1), c1, 3), errors, f"rat1_up_{h}")
        checks += check(ratio((h, c1 - 1, c1), c1 - 1, 4) < ratio((h, c1 - 1, c1), c1 - 1, 3), errors, f"rat1_dn_{h}")
        checks += check(ratio((2, h, c2, c2 + 1), c2, 4) > ratio((2, h, c2, c2 + 1), c2, 3), errors, f"rat2_up_{h}")
        checks += check(ratio((2, h, c2 - 1, c2), c2 - 1, 4) < ratio((2, h, c2 - 1, c2), c2 - 1, 3), errors, f"rat2_dn_{h}")

    # 10. Exact tie verification at (8,14) with C_1 = h + 2c - 2 = 34
    checks += check(r1(8, 14) == 0, errors, "tie_r1_8_14")
    checks += check(ratio((8, 14, 15), 14, 3) == Fraction(63, 68), errors, "tie_val3_8_14")
    checks += check(ratio((8, 14, 15), 14, 4) == Fraction(63, 68), errors, "tie_val4_8_14")

    # 11. Full-window exact integer tie scan for 6 <= h <= 100
    ties1 = []
    ties2 = []
    scanned1 = 0
    scanned2 = 0
    for h in range(6, 101):
        lo1 = 10 if h <= 8 else h + 2
        hi1 = h * h - 2 * h - 3
        for c in range(lo1, hi1 + 1):
            if q1(h, c) > 0:
                scanned1 += 1
                if r1(h, c) == 0:
                    ties1.append((h, c))
        lo2 = 9 if h <= 6 else h + 2
        hi2 = h * h - 2 * h - 1
        for c in range(lo2, hi2 + 1):
            if q2(h, c) > 0:
                scanned2 += 1
                if r2(h, c) == 0:
                    ties2.append((h, c))
    checks += check(ties1 == [(8, 14)], errors, "ties1_full_scan")
    checks += check(ties2 == [], errors, "ties2_full_scan")

    status = "PASS" if not errors else "FAIL"
    print(f"r1(10,12)={r1(10,12)} r1(11,13)={r1(11,13)}")
    print(f"r2(10,12)={r2(10,12)} r2(11,13)={r2(11,13)}")
    print(f"r1(11,96)={r1(11,96)} r2(11,96)={r2(11,96)}")
    print(f"ties1_h<=100={ties1} ties2_h<=100={ties2} scanned1={scanned1} scanned2={scanned2}")
    print(f"checks={checks} errors={len(errors)} STATUS={status}")
    if errors:
        print("ERRORS:", errors[:10])
    return 0 if not errors else 1


def main():
    args = sys.argv[1:]
    if not args:
        sys.exit(run_verification(mutate_negative=False))
    if args == ["--negative"]:
        sys.exit(run_verification(mutate_negative=True))
    sys.stderr.write("Usage: verify_h125.py [--negative]\n")
    sys.exit(2)


if __name__ == "__main__":
    main()
