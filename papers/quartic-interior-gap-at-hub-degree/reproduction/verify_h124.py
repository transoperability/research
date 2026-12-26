"""Exact rational verifier for SELF-24763403-H124 (v1.0.1).

Pure standard library (fractions.Fraction, math, sys). Read and print only.
Zero floats, zero asserts, zero dynamic execution, zero file writes.

CLI options:
  (no args)   Run all checks (exits 0 on PASS, 1 on FAIL).
  --negative  Run with a mutated tie target (63/68 -> 63/67) to verify
              failure detection (exits 1).

Unknown arguments print usage to stderr and exit with status 2.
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


def poly_mul(a, b):
    res = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            res[i + j] += ai * bj
    return res


def poly_add(a, b, sign=1):
    n = max(len(a), len(b))
    res = [0] * n
    for i, v in enumerate(a):
        res[i] += v
    for i, v in enumerate(b):
        res[i] += sign * v
    return res


def poly_shift(p, s):
    res = [0]
    for c in reversed(p):
        nxt = [0] * (len(res) + 1)
        for i, v in enumerate(res):
            nxt[i] += v * s
            nxt[i + 1] += v
        nxt[0] += c
        res = nxt
    while len(res) > 1 and res[-1] == 0:
        res.pop()
    return res


def rising_poly(d):
    p = [1]
    for k in range(1, d):
        p = poly_mul(p, [k, 1])
    return p


def w_scaled(d, denom_fact):
    mult = denom_fact // math.factorial(d - 1)
    p = [x * mult for x in rising_poly(d)]
    p[0] -= d * denom_fact
    return p


def cert_poly(degs, c):
    f = math.factorial(c)
    num_p = [0]
    for d in degs:
        num_p = poly_add(num_p, w_scaled(d, f))
    den_p = w_scaled(c, f)
    diff = poly_add(poly_mul(poly_shift(num_p, 1), den_p), poly_mul(num_p, poly_shift(den_p, 1)), sign=-1)
    while len(diff) > 1 and diff[-1] == 0:
        diff.pop()
    if diff[0] != 0:
        return None
    diff = diff[1:]
    q = [0] * (len(diff) - 1)
    rem = 0
    for i in range(len(diff) - 1, 0, -1):
        val = diff[i] + rem
        q[i - 1] = val
        rem = val
    if diff[0] + rem != 0:
        return None
    shifted = poly_shift(q, 3)
    while len(shifted) > 1 and shifted[-1] == 0:
        shifted.pop()
    if shifted[-1] <= 0:
        return None
    g = math.gcd(*shifted)
    return [x // g for x in shifted]


def run_all(tie_target=None):
    if tie_target is None:
        tie_target = Fraction(63, 68)
    checks = 0
    errors = []

    # 1. Exact W(d,4) and factorization identity
    for d in range(2, 13):
        checks += check(W(d, 4) == d * (d - 1) * (d * d + 7 * d + 18) // 24, errors, f"W4_{d}")
    for d in range(2, 11):
        for c in range(2, 11):
            lhs = (d * d + 7 * d + 18) * (c + 4) - (c * c + 7 * c + 18) * (d + 4)
            rhs = (d - c) * (c * d + 4 * (d + c) + 10)
            checks += check(lhs == rhs, errors, f"fac_{d}_{c}")

    # 2. Exact windows and quartic gaps for h = 6..11
    expected = {
        6: (10, 19, [], [], [], []),
        7: (10, 31, [], [], [], []),
        8: (10, 45, [12, 13, 14], [14], [12, 13, 14, 15], []),
        9: (11, 60, list(range(12, 20)), [], list(range(12, 20)), []),
        10: (12, 77, list(range(13, 25)), [], list(range(13, 25)), []),
        11: (13, 96, list(range(13, 29)), [], list(range(13, 30)), []),
    }
    for h, (lo, hi, g1_exp, t1_exp, g2_exp, t2_exp) in expected.items():
        b = h * h - h - 1
        win = [c for c in range(3, b) if q1(h, c) > 0]
        checks += check(win == list(range(lo, hi + 1)), errors, f"win_{h}")
        g1 = [c for c in win if r1(h, c) <= 0]
        t1 = [c for c in win if r1(h, c) == 0]
        g2 = [c for c in win if r2(h, c) <= 0]
        t2 = [c for c in win if r2(h, c) == 0]
        checks += check(g1 == g1_exp, errors, f"g1_{h}")
        checks += check(t1 == t1_exp, errors, f"t1_{h}")
        checks += check(g2 == g2_exp, errors, f"g2_{h}")
        checks += check(t2 == t2_exp, errors, f"t2_{h}")
        sample = sorted(set([lo, lo + 1, hi - 1, hi] + g1 + g2))
        for c in sample:
            d1 = ratio((h, c, c + 1), c, 4) - ratio((h, c, c + 1), c, 3)
            d2 = ratio((2, h, c, c + 1), c, 4) - ratio((2, h, c, c + 1), c, 3)
            checks += check((r1(h, c) > 0) == (d1 > 0) and (r1(h, c) == 0) == (d1 == 0), errors, f"sgn1_{h}_{c}")
            checks += check((r2(h, c) > 0) == (d2 > 0) and (r2(h, c) == 0) == (d2 == 0), errors, f"sgn2_{h}_{c}")

    # 3. Exact tie at (h,c) = (8,14) and one-sided switch at (8,15)
    t3 = ratio((8, 14, 15), 14, 3)
    t4 = ratio((8, 14, 15), 14, 4)
    checks += check(t3 == tie_target and t4 == tie_target, errors, "tie_8_14")
    checks += check(r1(8, 14) == 0 and r2(8, 14) < 0, errors, "r_8_14_signs")

    s1_3 = ratio((8, 15, 16), 15, 3)
    s1_4 = ratio((8, 15, 16), 15, 4)
    s2_3 = ratio((2, 8, 15, 16), 15, 3)
    s2_4 = ratio((2, 8, 15, 16), 15, 4)
    checks += check(s1_4 > s1_3, errors, "onesided_8_15_d1")
    checks += check(s2_4 < s2_3, errors, "onesided_8_15_d2")

    # 4. Exact shifted-polynomial global positivity certificates for h = 6 (full window)
    for c in range(10, 20):
        for i, degs in enumerate(((6, c, c + 1), (2, 6, c, c + 1)), 1):
            p = cert_poly(degs, c)
            checks += check(p is not None and len(p) - 1 == 2 * c - 4 and min(p) > 0, errors, f"pos_6_{c}_{i}")

    # 5. Exact shifted-polynomial global positivity certificates for h = 7 (full window)
    for c in range(10, 32):
        for i, degs in enumerate(((7, c, c + 1), (2, 7, c, c + 1)), 1):
            p = cert_poly(degs, c)
            checks += check(p is not None and len(p) - 1 == 2 * c - 4, errors, f"deg_7_{c}_{i}")
            checks += check(p is not None and min(p) > 0, errors, f"pos_7_{c}_{i}")
            checks += check(ratio(degs, c, 2) > ratio(degs, c, 3), errors, f"ld_7_{c}_{i}")

    # 6. Exact shifted-polynomial global positivity certificates for h = 8 (both islands)
    for c in [10, 11] + list(range(15, 46)):
        p = cert_poly((8, c, c + 1), c)
        checks += check(p is not None and len(p) - 1 == 2 * c - 4 and min(p) > 0, errors, f"pos_8_{c}_1")
        checks += check(ratio((8, c, c + 1), c, 2) > ratio((8, c, c + 1), c, 3), errors, f"ld_8_{c}_1")
    for c in [10, 11] + list(range(16, 46)):
        p = cert_poly((2, 8, c, c + 1), c)
        checks += check(p is not None and len(p) - 1 == 2 * c - 4 and min(p) > 0, errors, f"pos_8_{c}_2")
        checks += check(ratio((2, 8, c, c + 1), c, 2) > ratio((2, 8, c, c + 1), c, 3), errors, f"ld_8_{c}_2")

    # 7. Exact a >= 4 strict ascent inside the h = 8 interior gaps
    for c in (12, 13, 14):
        p = cert_poly((8, c, c + 1), c)
        checks += check(p is not None and min(p[1:]) > 0 and sum(p) > 0, errors, f"gap_ascent_8_{c}_1")
    for c in (12, 13, 14, 15):
        p = cert_poly((2, 8, c, c + 1), c)
        checks += check(p is not None and min(p[1:]) > 0 and sum(p) > 0, errors, f"gap_ascent_8_{c}_2")

    # 8. Exact c = 2h polynomial identities proving failure for all h >= 9
    for h in range(3, 101):
        checks += check(q1(h, 2 * h) == h * (h * h - 5 * h - 2), errors, f"q1_2h_{h}")
        checks += check(r1(h, 2 * h) == -2 * h * (h + 1) * (h ** 3 - 4 * h * h - 37 * h - 14), errors, f"r1_2h_{h}")
        if h >= 9:
            checks += check(q1(h, 2 * h) > 0 and r1(h, 2 * h) < 0, errors, f"fail1_2h_{h}")
            checks += check(q2(h, 2 * h) > q1(h, 2 * h) and r2(h, 2 * h) < r1(h, 2 * h), errors, f"fail2_2h_{h}")

    status = "PASS" if not errors else "FAIL"
    print(f"tie_8_14_D1 R(3)=R(4)={t3} r1(8,14)={r1(8,14)}")
    print(f"onesided_8_15 D1: {s1_4 > s1_3} D2: {s2_4 < s2_3}")
    print("h6_certified=20 h7_certified_pairs=22 h8_D1_certified=33 h8_D2_certified=32 h8_gap_a4_verified=7")
    print(f"checks={checks} errors={len(errors)} STATUS={status}")
    if errors:
        print("ERRORS:", errors[:10])
    return 0 if not errors else 1


def main(argv):
    if len(argv) == 0:
        return run_all()
    if argv == ["--negative"]:
        return run_all(tie_target=Fraction(63, 67))
    sys.stderr.write("Usage: python3 verify_h124.py [--negative]\n")
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
