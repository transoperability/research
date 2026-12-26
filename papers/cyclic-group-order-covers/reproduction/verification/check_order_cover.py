from itertools import combinations, combinations_with_replacement
from math import gcd, prod


def cover_count(order, exponents):
    return sum(
        (-1) ** (size + 1) * gcd(order, *subset)
        for size in range(1, len(exponents) + 1)
        for subset in combinations(exponents, size)
    )


def residue_members(order, exponent):
    return {j for j in range(order) if j * exponent % order == 0}


def check(order, exponents):
    values = [residue_members(order, exponent) for exponent in exponents]
    if cover_count(order, exponents) != len(set().union(*values)):
        raise ValueError((order, exponents))


def main():
    cases = 0
    for order in range(1, 129):
        divisors = [d for d in range(1, order + 1) if order % d == 0]
        for size in range(4):
            for exponents in combinations_with_replacement(divisors, size):
                check(order, exponents)
                cases += 1
    for order, exponents in [(255, (15, 51, 85)), (30, (3, 9, 12)), (36, (4, 6, 18))]:
        check(order, exponents)
    if cover_count(255, (15, 51, 85)) != 127:
        raise ValueError("255 example")
    factors = [3, 5, 17, 257, 641, 65537, 274177, 6700417, 67280421310721]
    if prod(factors) != 2**128 - 1:
        raise ValueError("integer identity")
    print(f"ORDER_COVER_PASS cases={cases} example=127 exceptional=3")


if __name__ == "__main__":
    main()
