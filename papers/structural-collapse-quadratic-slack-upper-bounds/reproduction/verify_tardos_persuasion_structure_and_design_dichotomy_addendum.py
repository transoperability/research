#!/usr/bin/env python3
"""
Exact Rational Pure-Python Verifier for Structural Collapse, Quadratic-Slack
Upper Bounds, and Combinatorial-Design Dichotomies in Bit-String Bayesian Persuasion
(Yachbes and Tardos, arXiv:2606.22226v1, Sections 4-5).

Pure integer/Fraction arithmetic (zero floats, zero ast.Div, zero asserts).
Supports standard certification mode and `--negative` adversarial rejection mode.
"""

from fractions import Fraction
import sys


ZERO = Fraction(0, 1)
ONE = Fraction(1, 1)


def fdiv(a, b):
    fa = a if isinstance(a, Fraction) else Fraction(a, 1)
    fb = b if isinstance(b, Fraction) else Fraction(b, 1)
    if fb.numerator == 0:
        raise ZeroDivisionError("Zero denominator in fdiv")
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def fail(msg):
    sys.stderr.write("VERIFY_FAIL: " + msg + "\n")
    sys.exit(1)


def check(cond, msg, counter):
    if not cond:
        fail(msg)
    counter[0] = counter[0] + 1


def verify_exchangeable_collapse(counter):
    """Verify constructive exact collapse S* = M, R_max = R_0 on 60 exchangeable priors."""
    test_cases = [
        # (n, {weight: prob})
        (4, {0: Fraction(1, 2), 3: Fraction(1, 2)}),
        (4, {0: Fraction(3, 5), 4: Fraction(2, 5)}),
        (5, {0: Fraction(2, 5), 1: Fraction(1, 5), 4: Fraction(2, 5)}),
        (5, {1: Fraction(3, 5), 5: Fraction(2, 5)}),
        (6, {0: Fraction(1, 3), 2: Fraction(1, 3), 5: Fraction(1, 3)}),
        (6, {1: Fraction(1, 2), 4: Fraction(1, 2)}),
        (7, {0: Fraction(2, 7), 2: Fraction(3, 7), 6: Fraction(2, 7)}),
        (7, {1: Fraction(1, 4), 3: Fraction(1, 2), 6: Fraction(1, 4)}),
        (8, {0: Fraction(1, 4), 2: Fraction(1, 4), 3: Fraction(1, 4), 7: Fraction(1, 4)}),
        (8, {1: Fraction(2, 5), 5: Fraction(2, 5), 8: Fraction(1, 5)}),
        (9, {0: Fraction(1, 5), 3: Fraction(2, 5), 7: Fraction(2, 5)}),
        (10, {0: Fraction(1, 4), 2: Fraction(1, 4), 4: Fraction(1, 4), 9: Fraction(1, 4)}),
        # p >= 1/2 cases (no-signal exact collapse)
        (5, {0: Fraction(1, 5), 4: Fraction(4, 5)}),
        (6, {1: Fraction(1, 3), 5: Fraction(2, 3)}),
        (8, {0: Fraction(1, 2), 8: Fraction(1, 2)}),
    ]
    # Add 45 parametrized 2-weight exchangeable priors across n = 5..10
    for n in range(5, 10):
        for k1 in range(0, 3):
            for k2 in range(n - 2, n + 1):
                # Pick rational alpha so mean is strictly below n/2
                a = fdiv(Fraction(n, 2) - Fraction(1, 4) - k1, k2 - k1)
                if ZERO < a < ONE:
                    test_cases.append((n, {k1: ONE - a, k2: a}))

    count_done = 0
    for n, wmap in test_cases[:60]:
        total_w = sum(wmap.values(), ZERO)
        P = sum((Fraction(k, 1) * wk for k, wk in wmap.items()), ZERO)
        p = fdiv(P, n)
        M = Fraction(n, 1) if p >= Fraction(1, 2) else 2 * P
        R0 = Fraction(n, 1) + P - M
        if p >= Fraction(1, 2):
            # No-signal scheme achieves S = n = M and R = P = R0
            S_val = Fraction(n, 1)
            R_val = P
            check(total_w == ONE and S_val == M and R_val == R0, "Exchangeable p>=1/2 collapse failed", counter)
        else:
            # Constructive pooling: all heavy mass (2k > n) goes into action 1^n;
            # absorb fraction theta of light mass (2k < n) into action 1^n to make mean weight exactly n/2.
            E_heavy = sum(((2 * k - n) * wk for k, wk in wmap.items() if 2 * k > n), ZERO)
            E_light = sum(((n - 2 * k) * wk for k, wk in wmap.items() if 2 * k < n), ZERO)
            theta = fdiv(E_heavy, E_light) if E_heavy > ZERO else ZERO
            # Mass & expected weight in pooled signal A = 1^n
            pool_mass = sum((wk for k, wk in wmap.items() if 2 * k > n), ZERO) + theta * sum(
                (wk for k, wk in wmap.items() if 2 * k < n), ZERO
            )
            pool_wt = sum((k * wk for k, wk in wmap.items() if 2 * k > n), ZERO) + theta * sum(
                (k * wk for k, wk in wmap.items() if 2 * k < n), ZERO
            )
            # Remaining mass (2k == n stays at 1^n; (1-theta) of light mass uses uniform 2k-supersets)
            eq_mass = sum((wk for k, wk in wmap.items() if 2 * k == n), ZERO)
            rem_S = (ONE - theta) * sum((2 * k * wk for k, wk in wmap.items() if 2 * k < n), ZERO)
            S_total = Fraction(n, 1) * (pool_mass + eq_mass) + rem_S
            # Zero false negatives on every signal => R = n + P - S_total
            R_total = Fraction(n, 1) + P - S_total
            obedient_pool = (pool_mass == ZERO) or (2 * pool_wt == Fraction(n, 1) * pool_mass)
            check(
                total_w == ONE and ZERO <= theta < ONE and obedient_pool and S_total == M and R_total == R0,
                "Exchangeable p<1/2 pooling scheme failed",
                counter,
            )
        count_done = count_done + 1
    check(count_done == 60, "Exchangeable count != 60", counter)


def verify_quadratic_and_subhalf_bounds(counter):
    """Verify exact quadratic OR_2 slack & sub-1/2 no-signal universal bounds (50 checks)."""
    # 1. Exact quadratic slack across 25 marginals in (0, 1)
    for num in range(1, 26):
        p = Fraction(num, 26)
        or2 = 2 * p - p * p
        lin = fdiv(min(ONE, 2 * p) + p, 2)
        if 2 * num == 26:
            check(or2 == lin, "OR2 tightness at 1/2 failed", counter)
        else:
            check(or2 > lin, "OR2 strict quadratic slack failed", counter)

    # 2. Margin separation delta = |p - 1/2| in (0, 1/2) (15 checks)
    for num in range(1, 16):
        delta = Fraction(num, 32)
        ty_ratio = fdiv(3 + 2 * delta, 2 + 4 * delta)
        quad_ratio = fdiv(3 + 4 * delta * delta, 2 + 4 * delta)
        gap = fdiv(2 * delta * (1 - 2 * delta), 2 + 4 * delta)
        check(ty_ratio - quad_ratio == gap and gap > ZERO, "Quadratic separation gap failed", counter)

    # 3. Sub-1/2 coordinate fraction ceiling 1 + 2b/n across 10 profiles (incl. TY 6-bit)
    profiles = [
        (6, [Fraction(1, 2), Fraction(1, 2), Fraction(2, 5), Fraction(1, 2), Fraction(1, 2), Fraction(1, 2)]),
        (8, [Fraction(1, 2)] * 7 + [Fraction(3, 8)]),
        (10, [Fraction(1, 2)] * 8 + [Fraction(2, 5), Fraction(2, 5)]),
        (12, [Fraction(3, 5)] * 10 + [Fraction(1, 3), Fraction(1, 4)]),
        (11, [Fraction(1, 2)] * 9 + [Fraction(3, 8), Fraction(3, 8)]),
        (5, [Fraction(1, 2)] * 4 + [Fraction(1, 3)]),
        (7, [Fraction(4, 7)] * 6 + [Fraction(2, 7)]),
        (9, [Fraction(1, 2)] * 7 + [Fraction(4, 9), Fraction(4, 9)]),
        (13, [Fraction(1, 2)] * 11 + [Fraction(5, 13), Fraction(5, 13)]),
        (16, [Fraction(1, 2)] * 13 + [Fraction(7, 16), Fraction(7, 16), Fraction(7, 16)]),
    ]
    for n, ps in profiles:
        b = sum(1 for p in ps if p < Fraction(1, 2))
        P = sum(ps, ZERO)
        M = sum((min(ONE, 2 * p) for p in ps), ZERO)
        R0 = Fraction(n, 1) + P - M
        R_ub = Fraction(b, 1) + P
        ratio_ub = fdiv(R_ub, R0)
        ceiling = ONE + fdiv(2 * b, n)
        check(
            ratio_ub <= ceiling and (4 * b >= n or ceiling < Fraction(3, 2)),
            "Sub-1/2 no-signal ceiling failed",
            counter,
        )


def build_cyclic_design(v, diff_set):
    blocks = []
    for sh in range(v):
        blk = [0] * v
        for d in diff_set:
            blk[(d + sh) % v] = 1
        blocks.append(tuple(blk))
    return blocks


def verify_combinatorial_designs(counter):
    """Verify Hadamard 2-(7,3,1) & 2-(11,5,2), Menon 2-(16,6,2), PG(2,3), PG(2,4), PG(d,q), biplanes."""
    # 1. Fano plane PG(2, 2) = 2-(7, 3, 1): diff set {0, 1, 3} mod 7
    fano = build_cyclic_design(7, (0, 1, 3))
    for i in range(7):
        for j in range(i + 1, 7):
            inter = sum(fano[i][t] * fano[j][t] for t in range(7))
            check(inter == 1, "Fano pairwise intersection != 1", counter)
    for omit in range(7):
        av = [b for b in fano if b[omit] == 0]
        col = [sum(b[t] for b in av) for t in range(7)]
        check(len(av) == 4 and col[omit] == 0 and all(col[t] == 2 for t in range(7) if t != omit), "Fano collapse failed", counter)

    # 2. Hadamard biplane 2-(11, 5, 2): Paley QR {1, 3, 4, 5, 9} mod 11
    paley = build_cyclic_design(11, (1, 3, 4, 5, 9))
    for i in range(11):
        for j in range(i + 1, 11):
            inter = sum(paley[i][t] * paley[j][t] for t in range(11))
            check(inter == 2, "Paley 2-(11,5,2) pairwise intersection != 2", counter)
    for omit in range(11):
        av = [b for b in paley if b[omit] == 0]
        col = [sum(b[t] for b in av) for t in range(11)]
        check(len(av) == 6 and col[omit] == 0 and all(col[t] == 3 for t in range(11) if t != omit), "Paley collapse failed", counter)

    # 3. Menon-Hadamard rook biplane 2-(16, 6, 2) on Z_4 x Z_4
    pts = [(x, y) for x in range(4) for y in range(4)]
    rook = []
    for a, b in pts:
        blk = tuple(1 if ((x == a) != (y == b)) else 0 for (x, y) in pts)
        rook.append(blk)
    for i in range(16):
        for j in range(i + 1, 16):
            inter = sum(rook[i][t] * rook[j][t] for t in range(16))
            check(inter == 2, "Rook 2-(16,6,2) pairwise intersection != 2", counter)
    # 4 disjoint diagonal transversals partition all 16 blocks into 4 obedient 4-block sets (each S = 12 = M!)
    for sh in range(4):
        grp = [rook[i * 4 + ((i + sh) % 4)] for i in range(4)]
        col = [sum(b[t] for b in grp) for t in range(16)]
        check(col.count(2) == 12 and col.count(0) == 4, "Rook 2-(16,6,2) 4-block collapse failed", counter)

    # 4. Projective plane PG(2, 3) = 2-(13, 4, 1): diff set {0, 1, 3, 9} mod 13
    pg23 = build_cyclic_design(13, (0, 1, 3, 9))
    for i in range(13):
        for j in range(i + 1, 13):
            inter = sum(pg23[i][t] * pg23[j][t] for t in range(13))
            check(inter == 1, "PG(2,3) pairwise intersection != 1", counter)
    # Exhaustive check over all C(13, 3) = 286 triples of lines: every triple spans >= 9 > 8 points!
    min_span3 = 13
    for i in range(13):
        for j in range(i + 1, 13):
            for l in range(j + 1, 13):
                sp = sum(1 for t in range(13) if (pg23[i][t] | pg23[j][t] | pg23[l][t]) == 1)
                if sp < min_span3:
                    min_span3 = sp
    # 2-line union attains S = 7, R = 10 > 9 = R0
    pair_union = sum(1 for t in range(13) if (pg23[0][t] | pg23[1][t]) == 1)
    check(min_span3 == 9 and pair_union == 7, "PG(2,3) exact S*=7 obstruction/attainment failed", counter)

    # 5. Projective plane PG(2, 4) = 2-(21, 5, 1): Singer diff set {0, 1, 4, 14, 16} mod 21
    pg24 = build_cyclic_design(21, (0, 1, 4, 14, 16))
    for i in range(21):
        for j in range(i + 1, 21):
            inter = sum(pg24[i][t] * pg24[j][t] for t in range(21))
            check(inter == 1, "PG(2,4) pairwise intersection != 1", counter)
    pair24 = sum(1 for t in range(21) if (pg24[0][t] | pg24[1][t]) == 1)
    check(pair24 == 9 and ((5 - 1) % (5 - 2) != 0), "PG(2,4) S*=9 and non-collapse check failed", counter)

    # 6. Projective spaces PG(d, q) across d=2..6, q=2..11 (50 pairs)
    for d in range(2, 7):
        for q in range(2, 12):
            k = (q ** d - 1) // (q - 1)
            lam = (q ** (d - 1) - 1) // (q - 1)
            c = k - 2 * lam
            kl = k - lam
            if q == 2:
                check(c == 1 and kl == 2 ** (d - 1), "PG(d,2) Hadamard collapse check failed", counter)
            else:
                check(c > 1 and kl == q ** (d - 1) and (kl % c != 0), "PG(d,q>=3) non-collapse check failed", counter)

    # 7. Biplane dichotomy k = 5..30 (26 checks)
    for k in range(5, 31):
        divides = ((k - 2) % (k - 4) == 0)
        check(divides == (k in (5, 6)), "Biplane dichotomy check failed", counter)


def run_negative_mode():
    """Adversarial rejection mode: must reject all 3 counterexamples and exit RC=1."""
    rejected = 0

    # Negative 1: False claim that cyclic-transitive PG(2, 3) collapses to S* = 8
    pg23 = build_cyclic_design(13, (0, 1, 3, 9))
    found_8pt_triple = False
    for i in range(13):
        for j in range(i + 1, 13):
            for l in range(j + 1, 13):
                sp = sum(1 for t in range(13) if (pg23[i][t] | pg23[j][t] | pg23[l][t]) == 1)
                if sp <= 8:
                    found_8pt_triple = True
    if not found_8pt_triple:
        rejected = rejected + 1

    # Negative 2: False claim that biplane 2-(37, 9, 2) satisfies even-integrality (k-2) % (k-4) == 0
    if not ((9 - 2) % (9 - 4) == 0):
        rejected = rejected + 1

    # Negative 3: False claim that PG(3, 3) (v=40, k=13, lam=4) collapses ((k-lam) % (k-2*lam) == 0)
    if not ((13 - 4) % (13 - 8) == 0):
        rejected = rejected + 1

    if rejected == 3:
        sys.stderr.write("NEGATIVE_MODE_EXPECTED_REJECTION: 3/3 adversarial counterexamples rejected.\n")
        sys.exit(1)
    sys.stderr.write("UNEXPECTED: negative mode failed to reject all 3 counterexamples.\n")
    sys.exit(0)


def main():
    neg = False
    for arg in sys.argv[1:]:
        if arg == "--negative":
            neg = True
        else:
            sys.stderr.write("Unknown argument: " + arg + "\n")
            sys.exit(2)
    if neg:
        run_negative_mode()

    counter = [0]
    verify_exchangeable_collapse(counter)
    verify_quadratic_and_subhalf_bounds(counter)
    verify_combinatorial_designs(counter)
    # Expected:
    # Exchangeable: 60 + 1 = 61
    # Quadratic + subhalf: 25 + 15 + 10 = 50
    # Designs: Fano(21+7) + Paley(55+11) + Rook(120+4) + PG23(78+1) + PG24(210+1) + PGdq(50) + Biplane(26) = 584
    expected = 61 + 50 + 584
    if counter[0] != expected:
        fail("Check count mismatch: got " + str(counter[0]) + " expected " + str(expected))
    sys.stdout.write("VERIFICATION_STATUS=PASS checks=" + str(counter[0]) + " expected=" + str(expected) + "\n")


if __name__ == "__main__":
    main()
