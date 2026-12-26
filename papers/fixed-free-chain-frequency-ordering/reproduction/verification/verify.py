"""Exact checks of the free-end chain's frequency order under permutations."""

from fractions import Fraction
from functools import lru_cache
from itertools import combinations, permutations


def require(condition, message):
    if not condition:
        raise ValueError(message)


@lru_cache(maxsize=None)
def first_squared_interval(masses, compliance):
    # Test positive definiteness of K - s M by leading principal minors.
    spring = tuple(Fraction(1, c) for c in compliance)
    diagonal = tuple(x + y for x, y in zip(spring, spring[1:] + (Fraction(0),)))

    def positive(s):
        prev, curr = Fraction(1), diagonal[0] - s * masses[0]
        if curr <= 0:
            return False
        for i in range(1, len(masses)):
            prev, curr = curr, (diagonal[i] - s * masses[i]) * curr - spring[i] ** 2 * prev
            if curr <= 0:
                return False
        return True

    low, high = Fraction(0), max(diagonal) / min(masses)
    require(positive(low) and not positive(high), "Invalid root bracket")
    for _ in range(50):
        mid = (low + high) / 2
        if positive(mid):
            low = mid
        else:
            high = mid
    return low, high


def swap(values, i, j):
    result = list(values)
    result[i], result[j] = result[j], result[i]
    return tuple(result)


def run():
    order_checks, arrangements = 0, 0
    for mass_set, compliance_set in (
        ((1, 2, 6), (1, 3, 4)),
        ((2, 3, 7), (2, 5, 7)),
        ((1, 3, 3), (1, 2, 4)),
    ):
        for masses in sorted(set(permutations(mass_set))):
            for compliance in sorted(set(permutations(compliance_set))):
                low, high = first_squared_interval(masses, compliance)
                floor = Fraction(1, sum(masses) * sum(compliance))
                require(floor < low, "A distributed chain must exceed the endpoint bound")
                arrangements += 1
                for i, j in combinations(range(len(masses)), 2):
                    if masses[i] > masses[j]:
                        _, other_high = first_squared_interval(swap(masses, i, j), compliance)
                        require(other_high < low, "Moving the larger mass outward did not lower frequency")
                        order_checks += 1
                    if compliance[i] < compliance[j]:
                        _, other_high = first_squared_interval(masses, swap(compliance, i, j))
                        require(other_high < low, "Moving the softer spring inward did not lower frequency")
                        order_checks += 1
    low, high = first_squared_interval((1, 2, 6), (4, 3, 1))
    require(Fraction(159, 10000) < low < high < Fraction(160, 10000), "Sorted example changed")
    low, high = first_squared_interval((6, 2, 1), (1, 3, 4))
    require(Fraction(644, 10000) < low < high < Fraction(645, 10000), "Reverse example changed")
    print(f"CHAIN_PERMUTATIONS_PASS arrangements={arrangements} strict_swaps={order_checks} reversed_controls=2/2")


if __name__ == "__main__":
    run()
