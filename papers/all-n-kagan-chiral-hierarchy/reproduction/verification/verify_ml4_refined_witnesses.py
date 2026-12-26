#!/usr/bin/env python3
"""
Exact pure-Fraction verifier for refined ML_4 rational witnesses (v1.0.1).
Zero floats, zero ast.Div, zero asserts.
"""
from fractions import Fraction
import sys


def fdiv(a, b):
    fa = a if isinstance(a, Fraction) else Fraction(a, 1)
    fb = b if isinstance(b, Fraction) else Fraction(b, 1)
    if fb.numerator == 0:
        raise ZeroDivisionError("Zero denominator in fdiv")
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def eval_r4(z, X0, m):
    P = 1 + 6 * z + z * z
    Q = 4 * (1 + z)
    gam = fdiv(Fraction(3, 1), 1 + 4 * X0)
    num = Q * (1 + X0) * P
    den = (P + gam * (1 - z) ** m) * (P + X0 * Q)
    return fdiv(num, den)


def main():
    if sys.argv[1:] not in ([], ["--negative"]):
        print("usage: verify_ml4_refined_witnesses.py [--negative]", file=sys.stderr)
        sys.exit(2)
    neg = (sys.argv[1:] == ["--negative"])
    if neg:
        # Claimed false upper bound: R_4(31/100; 97/500, 2) <= 123807/100000 must fail
        val = eval_r4(Fraction(31, 100), Fraction(97, 500), 2)
        if not (val <= Fraction(123807, 100000)):
            sys.stderr.write("NEGATIVE_CONTROL_REJECTED: false bound 1.23807 refuted by exact witness.\n")
            sys.exit(1)
        sys.exit(0)

    r4_m1 = eval_r4(Fraction(1, 4), Fraction(21, 50), 1)
    r4_m2 = eval_r4(Fraction(31, 100), Fraction(97, 500), 2)
    r4_m1_old = eval_r4(Fraction(1, 4), Fraction(2, 5), 1)
    r4_m2_old = eval_r4(Fraction(31, 100), Fraction(1, 5), 2)

    checks = [
        (r4_m1 > Fraction(1146997, 1000000), "m=1 lower bound failed"),
        (r4_m1 > r4_m1_old, "m=1 did not improve over v1.0.0"),
        (fdiv(Fraction(1, 1), r4_m1) < Fraction(87185, 100000), "m=1 alpha_min bound failed"),
        (r4_m2 > Fraction(1238078, 1000000), "m=2 lower bound failed"),
        (r4_m2 > r4_m2_old, "m=2 did not improve over v1.0.0"),
        (fdiv(Fraction(1, 1), r4_m2) < Fraction(80771, 100000), "m=2 alpha_min bound failed"),
    ]
    for ok, msg in checks:
        if not ok:
            sys.stderr.write("FAIL: " + msg + "\n")
            sys.exit(1)
    sys.stdout.write("ML4_REFINED_WITNESS_STATUS=PASS checks=6\n")


if __name__ == "__main__":
    main()
