"""Exact rational validation of the two certificate types in the note."""
from fractions import Fraction as F
from itertools import product


def check(condition, message):
    if not condition:
        raise RuntimeError(message)


def power_bound(N, D, a, b):
    return N**b * 2**a <= D**b


def main():
    laws = 0
    for w in product(range(9), repeat=4):
        if sum(w) != 8:
            continue
        p00, p01, p10, p11 = (F(x,8) for x in w)
        pa, pb = p10+p11, p01+p11
        check(max(F(0),pa+pb-1)<=p11<=min(pa,pb), "marginal envelope")
        check((pa*(p11/pa) if pa else F(0))==p11, "conditional chain")
        laws += 1
    exponents = 0
    for k in range(2,7):
        D = 2**k
        for N in range(1,D):
            for a,b in ((2,1),(7,2),(23,10),(61,10)):
                check(power_bound(N,D,a,b)==(F(N,D)**b<=F(1,2**a)), "integer certificate")
                exponents += 1
    check(F(1,2)>F(1,2)*F(1,2), "dependent events control")
    check(3**100 * 2**541 < 128**100 < 3**100 * 2**542, "rounding control")
    print(f"PRODUCT_PROBABILITY_CERTIFICATES_PASS finite_laws={laws} exponent_cases={exponents} controls=2")


if __name__ == "__main__":
    main()
