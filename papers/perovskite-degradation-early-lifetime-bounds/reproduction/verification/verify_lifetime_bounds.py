"""Rational enclosures for the reported-endpoint examples."""
from fractions import Fraction
from math import isqrt


def log_bounds(ratio, terms=35):
    if not 1 < ratio < 2:
        raise ValueError("The implemented series expects a ratio between one and two")
    x = (ratio - 1) / (ratio + 1)
    total = sum(x ** (2*j+1) / (2*j+1) for j in range(terms))
    tail = x ** (2*terms+1) / ((2*terms+1) * (1-x*x))
    return 2*total, 2*(total+tail)


def root_bounds(value):
    denominator = 10**20
    integer_floor = isqrt(value.numerator * denominator**2 // value.denominator)
    return Fraction(integer_floor, denominator), Fraction(integer_floor+1, denominator)


def bracket(label, limits, target):
    lower, upper = limits
    a, b = map(Fraction, target)
    if not a < lower <= upper < b:
        raise ValueError(f"{label}: incorrect claimed interval {target}")
    print(f"{label}: ({target[0]}, {target[1]}) h")


def earliest(t, loss, rest, acceleration, below_transition):
    p, q = loss
    d, e = rest
    if below_transition:
        if acceleration * t*t >= 2*p:
            raise ValueError("Unverified linear-branch selection")
        v0, v1 = p/t + acceleration*t/2, q/t + acceleration*t/2
    else:
        if acceleration * t*t <= 2*q:
            raise ValueError("Unverified truncated-branch selection")
        v0 = root_bounds(2*acceleration*p)[0]
        v1 = root_bounds(2*acceleration*q)[1]
    low_root = root_bounds(v0*v0 + 2*acceleration*d)[0]
    high_root = root_bounds(v1*v1 + 2*acceleration*e)[1]
    return t + 2*d/(v1+high_root), t + 2*e/(v0+low_root)


def main():
    loss = log_bounds(Fraction(100, 93))
    threshold = log_bounds(Fraction(5, 4))
    rest = log_bounds(Fraction(93, 80))
    for name, t, claimed in (
        ("LIANG_REFERENCE", 1500, ("4612.265", "4612.266")),
        ("MIAO_REFERENCE", 1011, ("3108.667", "3108.668")),
    ):
        bracket(name, (t*threshold[0]/loss[1], t*threshold[1]/loss[0]), claimed)
    bracket("MIAO_CAP_1E-7", earliest(1011, loss, rest, Fraction(1, 10**7), True), ("1910.7", "1910.9"))
    bracket("MIAO_CAP_1E-6", earliest(1011, loss, rest, Fraction(1, 10**6), False), ("1297.9", "1298.1"))

    # Synthetic two-interval witnesses, with Delta=1 and alpha=2.
    # A ramp starting at the middle of the first interval gives mean 1/4.
    first = Fraction(1, 4)
    if root_bounds(4*first)[0] != 1 or Fraction(1+3, 2) != 2:
        raise ValueError("Incompatible boundary example")
    # A constant rate 2 in the first interval, then a half-interval ramp.
    if 2 + root_bounds(Fraction(4, 4))[0] != 3 or 2 + Fraction(1, 4) != Fraction(9, 4):
        raise ValueError("Incorrect terminal rate on the small-increment branch")
    if not Fraction(21, 10) > root_bounds(4*first)[1] + 1:
        raise ValueError("The incompatible example was not separated")
    print("TWO_INTERVAL_EXAMPLES_PASS compatible=2 incompatible=1")


if __name__ == "__main__":
    main()
