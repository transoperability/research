"""
Exact rational verifier for:
  "Exact Zero-Obstruction Criterion and Complete Finite Obstruction Sets
   for Three-Block Open Realizability"
  (version 1.0.0)

Uses only Python standard library modules `fractions` and `sys`.
Zero floating-point literals or calls, zero `assert` statements.
Supports dual-mode (-I -S -B and -I -S -B -O) and `--negative` control.
"""

import sys
from fractions import Fraction


def gcd_int(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        a, b = b, a % b
    return a


def fail(msg):
    sys.stdout.write("VERIFICATION_FAILED: " + msg + "\n")
    sys.exit(2)


def quad_vec(p1, p2, p3, r):
    r1, r2, r3 = r
    return (
        Fraction(r1 * (p1 - r1), 1),
        Fraction(r2 * (p2 - r2), 1),
        Fraction(r3 * (p3 - r3), 1),
    )


def det3_frac(a, b, c):
    return (
        a[0] * (b[1] * c[2] - b[2] * c[1])
        - a[1] * (b[0] * c[2] - b[2] * c[0])
        + a[2] * (b[0] * c[1] - b[1] * c[0])
    )


def rank_frac_3(vecs):
    if not vecs:
        return 0
    for i in range(len(vecs)):
        for j in range(i + 1, len(vecs)):
            for k in range(j + 1, len(vecs)):
                if det3_frac(vecs[i], vecs[j], vecs[k]) != 0:
                    return 3
    for i in range(len(vecs)):
        for j in range(i + 1, len(vecs)):
            a = vecs[i]
            b = vecs[j]
            c0 = a[1] * b[2] - a[2] * b[1]
            c1 = a[2] * b[0] - a[0] * b[2]
            c2 = a[0] * b[1] - a[1] * b[0]
            if c0 != 0 or c1 != 0 or c2 != 0:
                return 2
    for v in vecs:
        if v[0] != 0 or v[1] != 0 or v[2] != 0:
            return 1
    return 0


def balanced_orbits(p1, p2, p3, u, v):
    L = v * p2 + u * p3
    orbits = []
    seen = set()
    for r1 in range(1, p1):
        if (r1 * L) % p1 != 0:
            continue
        C = (r1 * L) // p1
        for r3 in range(0, p3 + 1):
            rem = C - u * r3
            if rem < 0 or rem % v != 0:
                continue
            r2 = rem // v
            if 0 <= r2 <= p2:
                comp = (p1 - r1, p2 - r2, p3 - r3)
                key = (r1, r2, r3) if (r1, r2, r3) <= comp else comp
                if key not in seen:
                    seen.add(key)
                    orbits.append(key)
    return orbits


def exact_candidate_slopes(p1, p2, p3):
    slopes = set()
    half = p1 // 2
    for r1 in range(1, half + 1):
        for r2 in range(0, p2 + 1):
            A = r1 * p2 - p1 * r2
            if A == 0:
                continue
            for r3 in range(0, p3 + 1):
                B = p1 * r3 - r1 * p3
                if B == 0:
                    continue
                if (A > 0 and B > 0) or (A < 0 and B < 0):
                    a = A if A > 0 else -A
                    b = B if B > 0 else -B
                    g = gcd_int(a, b)
                    slopes.add((a // g, b // g))
    return sorted(slopes)


def verify_3orbs(p1, p2, p3, u, v, orbs):
    if u <= 0 or v <= 0:
        fail("Non-positive slope ({0}, {1})".format(u, v))
    g = gcd_int(u, v)
    u = u // g
    v = v // g
    L = v * p2 + u * p3
    seen = set()
    for r in orbs:
        r1, r2, r3 = r
        if not (1 <= r1 <= p1 - 1 and 0 <= r2 <= p2 and 0 <= r3 <= p3):
            fail("Orbit out of bounds {0} for ({1}, {2}, {3})".format(r, p1, p2, p3))
        if p1 * (v * r2 + u * r3) != r1 * L:
            fail("Orbit not balanced {0} for ({1}, {2}, {3}) at ({4}, {5})".format(r, p1, p2, p3, u, v))
        comp = (p1 - r1, p2 - r2, p3 - r3)
        key = r if r <= comp else comp
        if key in seen:
            fail("Duplicate complement orbit {0}".format(r))
        seen.add(key)
    vecs = [quad_vec(p1, p2, p3, r) for r in orbs]
    d = det3_frac(vecs[0], vecs[1], vecs[2])
    if d == 0:
        fail("Zero determinant for ({0}, {1}, {2}) at ({3}, {4})".format(p1, p2, p3, u, v))
    return d


def certify_obstructed(p1, p2, p3):
    slopes = exact_candidate_slopes(p1, p2, p3)
    max_rk = 0
    for (u, v) in slopes:
        orbs = balanced_orbits(p1, p2, p3, u, v)
        rk = rank_frac_3([quad_vec(p1, p2, p3, r) for r in orbs])
        if rk >= 3:
            fail("Pair ({0}, {1}, {2}) unexpectedly realizable at ({3}, {4})".format(p1, p2, p3, u, v))
        if rk > max_rk:
            max_rk = rk
    return len(slopes), max_rk


def run_negative_control():
    # Intentionally inject a false rank-3 claim for obstructed pair (14, 3, 3) at (1, 1).
    orbs = balanced_orbits(14, 3, 3, 1, 1)
    rk = rank_frac_3([quad_vec(14, 3, 3, r) for r in orbs])
    if rk == 3:
        sys.stdout.write("NEGATIVE_CONTROL_UNEXPECTED_PASS\n")
        sys.exit(0)
    fail("Negative control rejected false rank-3 claim for (14, 3, 3) at (1, 1): actual rank = {0}".format(rk))


WITS_8 = {(3, 2): (1, 2, [(1, 0, 1), (2, 1, 0), (2, 0, 2)], -24),
 (4, 3): (4, 1, [(1, 2, 0), (2, 4, 0), (2, 0, 1)], -96),
 (5, 4): (1, 4, [(1, 0, 3), (2, 1, 2), (3, 2, 1)], -48),
 (7, 2): (5, 2, [(2, 3, 0), (3, 2, 1), (4, 1, 2)], 120),
 (7, 3): (3, 1, [(1, 2, 0), (2, 4, 0), (2, 1, 1)], -72),
 (7, 4): (3, 4, [(2, 1, 2), (3, 3, 1), (4, 2, 4)], -240),
 (8, 3): (8, 1, [(1, 4, 0), (2, 8, 0), (2, 0, 1)], -384),
 (8, 7): (8, 3, [(2, 4, 1), (3, 2, 3), (4, 0, 5)], 960),
 (9, 2): (3, 2, [(1, 0, 1), (2, 3, 0), (2, 0, 2)], -216),
 (9, 4): (3, 4, [(1, 0, 2), (2, 3, 0), (2, 0, 4)], -864),
 (11, 2): (1, 2, [(1, 1, 1), (2, 3, 0), (2, 2, 2)], -72),
 (11, 4): (1, 4, [(1, 1, 2), (2, 3, 0), (2, 2, 4)], -288),
 (11, 8): (1, 8, [(1, 1, 4), (2, 3, 0), (2, 2, 8)], -1152),
 (13, 2): (7, 2, [(2, 5, 0), (3, 4, 1), (4, 3, 2)], 280),
 (13, 4): (1, 4, [(1, 1, 3), (2, 3, 2), (3, 5, 1)], -112),
 (15, 2): (5, 2, [(1, 0, 1), (2, 5, 0), (2, 0, 2)], -600),
 (15, 4): (3, 4, [(1, 0, 3), (2, 3, 2), (3, 6, 1)], -432),
 (17, 2): (3, 2, [(1, 1, 1), (2, 5, 0), (2, 2, 2)], -360),
 (17, 4): (3, 4, [(1, 1, 2), (2, 5, 0), (2, 2, 4)], -1440),
 (19, 2): (1, 2, [(1, 2, 1), (2, 5, 0), (2, 4, 2)], -120),
 (19, 4): (1, 4, [(1, 2, 2), (2, 5, 0), (2, 4, 4)], -480)}

WITS_9 = {(3, 2): (3, 1, [(1, 1, 0), (2, 2, 0), (3, 0, 1)], -12),
 (4, 3): (2, 3, [(1, 0, 1), (2, 0, 2), (3, 2, 0)], 48),
 (5, 2): (2, 1, [(1, 1, 0), (2, 2, 0), (2, 0, 1)], -8),
 (5, 3): (1, 3, [(1, 0, 2), (2, 1, 1), (3, 2, 0)], -72),
 (6, 2): (6, 1, [(1, 2, 0), (2, 4, 0), (3, 0, 1)], -48),
 (6, 5): (3, 2, [(1, 0, 1), (2, 3, 0), (2, 0, 2)], -72),
 (8, 3): (4, 3, [(1, 0, 1), (2, 0, 2), (3, 4, 0)], 192),
 (9, 2): (9, 1, [(1, 3, 0), (2, 6, 0), (3, 0, 1)], -108),
 (10, 3): (2, 3, [(1, 0, 2), (2, 2, 1), (3, 4, 0)], -288),
 (11, 3): (1, 3, [(1, 1, 1), (2, 2, 2), (3, 4, 0)], 48),
 (13, 3): (2, 3, [(1, 1, 1), (2, 2, 2), (3, 5, 0)], 120),
 (14, 3): (1, 3, [(1, 1, 2), (2, 3, 1), (3, 5, 0)], -180),
 (16, 3): (5, 3, [(2, 3, 1), (3, 7, 0), (3, 2, 3)], -1260),
 (17, 3): (4, 3, [(1, 1, 1), (2, 2, 2), (3, 7, 0)], 336),
 (19, 3): (2, 3, [(1, 1, 2), (2, 4, 1), (3, 7, 0)], -504),
 (20, 3): (1, 3, [(1, 2, 1), (2, 4, 2), (3, 7, 0)], 84),
 (22, 3): (2, 3, [(1, 2, 1), (2, 4, 2), (3, 8, 0)], 192),
 (23, 3): (1, 3, [(1, 2, 2), (2, 5, 1), (3, 8, 0)], -288),
 (25, 3): (5, 3, [(1, 0, 2), (2, 5, 1), (3, 10, 0)], -1800),
 (26, 3): (4, 3, [(1, 2, 1), (2, 4, 2), (3, 10, 0)], 480),
 (28, 3): (2, 3, [(1, 2, 2), (2, 6, 1), (3, 10, 0)], -720),
 (29, 3): (1, 3, [(1, 3, 1), (2, 6, 2), (3, 10, 0)], 120),
 (31, 3): (2, 3, [(1, 3, 1), (2, 6, 2), (3, 11, 0)], 264),
 (32, 3): (1, 3, [(1, 3, 2), (2, 7, 1), (3, 11, 0)], -396),
 (34, 3): (5, 3, [(1, 1, 2), (2, 7, 1), (3, 13, 0)], -2340),
 (35, 3): (4, 3, [(1, 3, 1), (2, 6, 2), (3, 13, 0)], 624),
 (37, 3): (2, 3, [(1, 3, 2), (2, 8, 1), (3, 13, 0)], -936),
 (38, 3): (1, 3, [(1, 4, 1), (2, 8, 2), (3, 13, 0)], 156),
 (40, 3): (2, 3, [(1, 4, 1), (2, 8, 2), (3, 14, 0)], 336),
 (41, 3): (1, 3, [(1, 4, 2), (2, 9, 1), (3, 14, 0)], -504),
 (43, 3): (5, 3, [(1, 2, 2), (2, 9, 1), (3, 16, 0)], -2880),
 (44, 3): (4, 3, [(1, 4, 1), (2, 8, 2), (3, 16, 0)], 768)}

WITS_10 = {(2, 2): (1, 4, [(1, 0, 1), (2, 0, 2), (4, 1, 0)], 16),
 (5, 3): (5, 1, [(1, 2, 0), (2, 4, 0), (3, 1, 1)], -120),
 (5, 4): (5, 2, [(2, 3, 0), (3, 2, 1), (4, 1, 2)], 120),
 (6, 5): (2, 5, [(1, 0, 2), (2, 0, 4), (3, 2, 1)], 480),
 (7, 5): (1, 5, [(1, 0, 4), (2, 1, 3), (3, 2, 2)], -80),
 (8, 5): (4, 5, [(2, 0, 3), (3, 2, 2), (4, 4, 1)], -480),
 (9, 5): (3, 5, [(1, 0, 2), (2, 0, 4), (3, 3, 1)], 1080),
 (11, 5): (3, 5, [(2, 1, 3), (3, 3, 2), (4, 5, 1)], -420),
 (12, 5): (4, 5, [(1, 0, 2), (2, 0, 4), (3, 4, 1)], 1920),
 (13, 5): (1, 5, [(1, 1, 2), (2, 2, 4), (3, 4, 1)], 420),
 (14, 5): (2, 5, [(1, 0, 4), (2, 2, 3), (3, 4, 2)], -320),
 (16, 5): (2, 5, [(1, 1, 2), (2, 2, 4), (3, 5, 1)], 1080),
 (17, 5): (1, 5, [(1, 1, 4), (2, 3, 3), (3, 5, 2)], -180),
 (18, 5): (4, 5, [(2, 2, 3), (3, 5, 2), (4, 8, 1)], -880),
 (19, 5): (3, 5, [(1, 1, 2), (2, 2, 4), (3, 6, 1)], 1980),
 (21, 5): (3, 5, [(1, 0, 4), (2, 3, 3), (3, 6, 2)], -720),
 (22, 5): (4, 5, [(1, 1, 2), (2, 2, 4), (3, 7, 1)], 3120),
 (23, 5): (1, 5, [(1, 2, 2), (2, 4, 4), (3, 7, 1)], 720),
 (24, 5): (2, 5, [(1, 1, 4), (2, 4, 3), (3, 7, 2)], -520),
 (26, 5): (2, 5, [(1, 2, 2), (2, 4, 4), (3, 8, 1)], 1680),
 (27, 5): (1, 5, [(1, 2, 4), (2, 5, 3), (3, 8, 2)], -280),
 (28, 5): (4, 5, [(1, 0, 4), (2, 4, 3), (3, 8, 2)], -1280),
 (29, 5): (3, 5, [(1, 2, 2), (2, 4, 4), (3, 9, 1)], 2880)}


def main():
    if "--negative" in sys.argv:
        run_negative_control()

    # Check 1: Theorem 1 (Universal Parity & Mod-3 Obstructions)
    odd_22_slopes = 0
    odd_22_cnt = 0
    for p1 in range(3, 26, 2):
        ns, mr = certify_obstructed(p1, 2, 2)
        if mr > 2:
            fail("Unexpected max_rk={0} for ({1}, 2, 2)".format(mr, p1))
        odd_22_slopes += ns
        odd_22_cnt += 1

    not3_33_slopes = 0
    not3_33_cnt = 0
    for p1 in range(4, 27):
        if p1 % 3 == 0:
            continue
        ns, mr = certify_obstructed(p1, 3, 3)
        if mr > 2:
            fail("Unexpected max_rk={0} for ({1}, 3, 3)".format(mr, p1))
        not3_33_slopes += ns
        not3_33_cnt += 1

    # Check 2: Theorem 3 (Complete Exact Finite Obstruction Sets for p1 in {8, 9, 10, 12, 14, 15, 18})
    # p1 = 8
    cand_8 = sorted(set((a if a >= b else b, b if a >= b else a) for (a, b) in (
        [(p2, 2) for p2 in range(3, 21, 2)]
        + [(p2, 4) for p2 in range(3, 21, 2)]
        + [(3, 3), (7, 3), (8, 3), (8, 7), (11, 8)]
    )))
    obs_8 = [(3, 3), (5, 2)]
    for pair in cand_8:
        if pair in obs_8:
            continue
        u, v, orbs, exp_d = WITS_8[pair]
        if verify_3orbs(8, pair[0], pair[1], u, v, orbs) != Fraction(exp_d, 1):
            fail("p1=8 witness det mismatch at {0}".format(pair))
    s8 = {}
    for pair in obs_8:
        ns, mr = certify_obstructed(8, pair[0], pair[1])
        s8[pair] = ns

    # p1 = 9
    cand_9 = sorted(set((a if a >= b else b, b if a >= b else a) for (a, b) in (
        [(p2, 3) for p2 in range(2, 45) if p2 % 3 != 0]
        + [(2, 2), (5, 2), (6, 2), (9, 2), (6, 5)]
    )))
    obs_9 = [(2, 2), (7, 3)]
    for pair in cand_9:
        if pair in obs_9:
            continue
        u, v, orbs, exp_d = WITS_9[pair]
        if verify_3orbs(9, pair[0], pair[1], u, v, orbs) != Fraction(exp_d, 1):
            fail("p1=9 witness det mismatch at {0}".format(pair))
    s9 = {}
    for pair in obs_9:
        ns, mr = certify_obstructed(9, pair[0], pair[1])
        s9[pair] = ns

    # p1 = 10
    cand_10 = sorted(set((a if a >= b else b, b if a >= b else a) for (a, b) in (
        [(p2, 5) for p2 in range(2, 31) if p2 % 5 != 0]
        + [(2, 2), (3, 3)]
    )))
    obs_10 = [(3, 3), (5, 2)]
    for pair in cand_10:
        if pair in obs_10:
            continue
        u, v, orbs, exp_d = WITS_10[pair]
        if verify_3orbs(10, pair[0], pair[1], u, v, orbs) != Fraction(exp_d, 1):
            fail("p1=10 witness det mismatch at {0}".format(pair))
    s10 = {}
    for pair in obs_10:
        ns, mr = certify_obstructed(10, pair[0], pair[1])
        s10[pair] = ns

    # p1 = 12 (all 6 pairs of O_3 cap O_4 realized -> O_12 = empty)
    wits_12 = {
        (3, 2): (3, 2, [(2, 1, 0), (3, 0, 1), (4, 2, 0)], 24),
        (4, 3): (4, 3, [(2, 0, 1), (3, 2, 0), (4, 0, 2)], -96),
        (5, 2): (1, 2, [(1, 0, 1), (2, 1, 0), (2, 0, 2)], -80),
        (7, 3): (1, 3, [(1, 0, 2), (2, 1, 1), (3, 2, 0)], -144),
        (8, 3): (8, 3, [(2, 0, 1), (3, 4, 0), (4, 0, 2)], -384),
        (9, 2): (9, 2, [(2, 3, 0), (3, 0, 1), (4, 6, 0)], 216),
    }
    for pair in sorted(wits_12.keys()):
        u, v, orbs, exp_d = wits_12[pair]
        if verify_3orbs(12, pair[0], pair[1], u, v, orbs) != Fraction(exp_d, 1):
            fail("p1=12 witness det mismatch at {0}".format(pair))

    # p1 = 14 (3 of 4 pairs of O_7 realized; (3, 3) obstructed)
    wits_14 = {
        (2, 2): (1, 6, [(1, 0, 1), (2, 0, 2), (6, 1, 0)], 24),
        (7, 3): (7, 1, [(1, 2, 0), (2, 4, 0), (4, 1, 1)], -168),
        (7, 5): (7, 1, [(1, 3, 0), (2, 6, 0), (3, 2, 1)], -840),
    }
    for pair in sorted(wits_14.keys()):
        u, v, orbs, exp_d = wits_14[pair]
        if verify_3orbs(14, pair[0], pair[1], u, v, orbs) != Fraction(exp_d, 1):
            fail("p1=14 witness det mismatch at {0}".format(pair))
    ns14, _ = certify_obstructed(14, 3, 3)

    # p1 = 15 (3 of 4 pairs of O_3 cap O_5 realized; (2, 2) obstructed)
    wits_15 = {
        (5, 2): (5, 1, [(1, 1, 0), (2, 2, 0), (5, 0, 1)], -20),
        (5, 3): (5, 3, [(3, 2, 0), (4, 1, 1), (5, 0, 2)], 360),
        (6, 5): (3, 5, [(1, 0, 1), (2, 0, 2), (5, 3, 0)], 180),
    }
    for pair in sorted(wits_15.keys()):
        u, v, orbs, exp_d = wits_15[pair]
        if verify_3orbs(15, pair[0], pair[1], u, v, orbs) != Fraction(exp_d, 1):
            fail("p1=15 witness det mismatch at {0}".format(pair))
    ns15, _ = certify_obstructed(15, 2, 2)

    # p1 = 18 (O_6 cap O_9 = {(7, 3)} realized -> O_18 = empty)
    if verify_3orbs(18, 7, 3, 5, 3, [(3, 2, 0), (4, 1, 1), (5, 0, 2)]) != Fraction(720, 1):
        fail("p1=18 witness det mismatch at (7, 3)")

    # p1 = 30 (O_10 cap O_15 = empty)
    if set(obs_10).intersection(set([(2, 2)])):
        fail("O_10 cap O_15 unexpectedly nonempty")

    # Check 3: Theorem 2 (Closed-form zero-obstruction families for p1 = 6k, gcd(k, 30) == 1)
    ks = [k for k in range(7, 35) if gcd_int(k, 30) == 1]
    c6k_spor = 0
    c6k_inf = 0
    for k in ks:
        p1 = 6 * k
        # Sporadic 1: (6k, 5, 2)
        u1 = (3 * k - 5) // 2
        if verify_3orbs(p1, 5, 2, u1, 1, [(2, 1, 0), (4, 2, 0), (3 * k - 5, 0, 1)]) != Fraction(-24 * k + 40, 1):
            fail("6k (5,2) det mismatch")
        # Sporadic 2: (6k, 9, 2)
        u2 = (3 * k - 9) // 2
        if verify_3orbs(p1, 9, 2, u2, 1, [(2, 1, 0), (4, 2, 0), (3 * k - 9, 0, 1)]) != Fraction(-24 * k + 72, 1):
            fail("6k (9,2) det mismatch")
        # Sporadic 3: (6k, 6, 5)
        v3 = k % 5
        u3 = 6 * (k - v3) // 5
        if verify_3orbs(p1, 6, 5, u3, v3, [(v3, 1, 0), (2 * v3, 2, 0), (u3, 0, 1)]) != Fraction(48 * v3 * (v3 - k), 1):
            fail("6k (6,5) det mismatch")
        c6k_spor += 3

        # Infinite family (6k, p2, 3), 2 <= p2 <= 10k, 3 nmid p2
        for p2 in range(2, 10 * k + 1):
            if p2 % 3 == 0:
                continue
            if p2 < 2 * k:
                u = 2 * k - p2
                d = verify_3orbs(p1, p2, 3, u, 3, [(3, 1, 0), (6, 2, 0), (u, 0, 1)])
                exp = Fraction(-36 * u, 1)
            elif p2 < 4 * k:
                u = 4 * k - p2
                r2_3 = 0 if u % 2 == 0 else 1
                r1_3 = (3 * r2_3 + u) // 2
                d = verify_3orbs(p1, p2, 3, u, 3, [(3, 2, 0), (6, 4, 0), (r1_3, r2_3, 1)])
                exp = Fraction(-72 * u, 1)
            elif p2 < 6 * k:
                u = 8 * k - p2
                r2_3 = u % 4
                r1_3 = (3 * r2_3 + u) // 4
                d = verify_3orbs(p1, p2, 3, u, 3, [(3, 4, 0), (6, 8, 0), (r1_3, r2_3, 1)])
                exp = Fraction(-144 * u, 1)
            else:
                u0 = (-p2) % (2 * k)
                if u0 == 0:
                    u0 = 2 * k
                u = 0
                for s in (0, 2 * k, 4 * k):
                    cand = u0 + s
                    if cand % 3 == p2 % 3:
                        u = cand
                        break
                if u <= 0 or u >= 6 * k:
                    fail("Regime C u out of range")
                m = (p2 + u) // (2 * k)
                d = verify_3orbs(p1, p2, 3, u, 3, [(3, m, 0), (6, 2 * m, 0), (2 * k, (p2 - u) // 3, 2)])
                exp = Fraction(-36 * m * u, 1)
            if d != exp:
                fail("6k (p2,3) det mismatch at k={0}, p2={1}".format(k, p2))
            c6k_inf += 1

    sys.stdout.write("VERIFICATION_PASSED: Exact Zero-Obstruction Criterion and Complete Finite Obstruction Sets (1.0.0)\n")
    sys.stdout.write("  Theorem 1a (Universal odd-p1 obstruction {2,2}, 3<=p1<=25): " + str(odd_22_cnt) + " values, " + str(odd_22_slopes) + " slopes, max_rank=2\n")
    sys.stdout.write("  Theorem 1b (Universal 3-nmid-p1 obstruction {3,3}, 4<=p1<=26): " + str(not3_33_cnt) + " values, " + str(not3_33_slopes) + " slopes, max_rank=2\n")
    sys.stdout.write("  Theorem 2 (6k zero-obstruction families, gcd(k,30)=1, 7<=k<=31): " + str(len(ks)) + " values of k, " + str(c6k_spor) + " sporadic + " + str(c6k_inf) + " infinite-family pairs certified (det=-36*m*u)\n")
    sys.stdout.write("  Theorem 3 (Exact finite obstruction sets):\n")
    sys.stdout.write("    O_8  = {(3,3), (5,2)} (21 realized, 2 obstructed: " + str(s8) + ")\n")
    sys.stdout.write("    O_9  = {(2,2), (7,3)} (32 realized, 2 obstructed: " + str(s9) + ")\n")
    sys.stdout.write("    O_10 = {(3,3), (5,2)} (23 realized, 2 obstructed: " + str(s10) + ")\n")
    sys.stdout.write("    O_12 = empty (6/6 realized); O_18 = empty (1/1 realized); O_30 = empty (O_10 cap O_15 = empty)\n")
    sys.stdout.write("    O_14 = {(3,3)} (3 realized, 1 obstructed: " + str(ns14) + " slopes); O_15 = {(2,2)} (3 realized, 1 obstructed: " + str(ns15) + " slopes)\n")
    sys.stdout.write("ALL_CHECKS_PASSED\n")


if __name__ == "__main__":
    main()
