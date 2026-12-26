"""Exact checks for the heat-lift break-even comparison."""
from fractions import Fraction as Q


def threshold_at(x, rho):
    return (1 + rho * x**4) / (1 + x + x*x + x**3)


def stationary_ratio(x):
    return (1 + 2*x + 3*x*x) / (x**3 * (4 + 3*x + 2*x*x + x**3))


def lift(x, rho, phi):
    return (1 + (x-1)/phi) * (x**(-4) + rho) / (1+rho)


def slope_num(x, rho, phi):
    return rho*x**5 - 3*x + 4*(1-phi)


def require(condition, label):
    if not condition:
        raise SystemExit(f"Failed: {label}")


def main():
    count = 0
    for a in range(1, 12):
        for b in range(1, 9):
            for c in range(1, 10):
                x, rho, phi = Q(12+a, 12), Q(b, 7), Q(c, 9)
                identity = (x-1) * (1 + rho*x**4 - phi*(1+x+x*x+x**3))
                require((lift(x, rho, phi)-1) * phi * (1+rho) * x**4 == identity,
                        "mass-difference factorization")
                count += 1
    rho = Q(17, 208)
    require(stationary_ratio(Q(1)) == Q(3, 5), "monotonicity breakpoint")
    require(stationary_ratio(Q(2)) == rho and threshold_at(Q(2), rho) == Q(2, 13),
            "exact interior tie")
    require(lift(Q(2), rho, Q(2, 13)) == 1 and lift(Q(2), rho, Q(1, 6)) < 1,
            "strict improvement after tie")
    require(slope_num(Q(1), rho, Q(1, 6)) > 0, "small lift can increase mass")
    rho, phi = Q(1, 2), Q(187, 500)
    signs = [slope_num(x, rho, phi) for x in (Q(1), Q(26, 25), Q(2))]
    require(signs[0] > 0 > signs[1] and signs[2] > 0, "two stationary points")
    require(lift(Q(2), Q(3), Q(1)) > 1, "no improvement at high solar mass")
    print(f"HEAT_LIFT_PASS factorizations={count} exact_cases=6")


if __name__ == "__main__":
    main()
