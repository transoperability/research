from fractions import Fraction
from itertools import combinations_with_replacement, product


def rdiv(numerator, denominator):
    num = Fraction(numerator)
    den = Fraction(denominator)
    if den == 0:
        raise ZeroDivisionError("division by zero in rdiv")
    return num * Fraction(den.denominator, den.numerator)


def radius_squared(weights):
    weights = tuple(w for w in weights if w)
    if not weights:
        return Fraction(0)
    total = sum(weights)
    limit = divmod(total, 2)[0]
    coefficients = [1] + [0] * limit
    for w in weights:
        for s in range(limit, w - 1, -1):
            coefficients[s] += coefficients[s - w]

    radii = []
    for w in weights:
        missing = [0] * (limit + 1)
        nearest = 0
        for s in range(limit + 1):
            missing[s] = coefficients[s] - (missing[s - w] if s >= w else 0)
            if missing[s]:
                nearest = s
        gap = Fraction(total, 2) - nearest
        if 0 <= gap <= w:
            penalty = rdiv(gap * (w - gap), w)
            radii.append(rdiv(Fraction(total, 2) - penalty, 4))
    return max(radii)


def edge_replay_and_holes(weights):
    n = len(weights)
    total = sum(weights)
    half = Fraction(total, 2)
    best = Fraction(0)
    holes = []
    for index, w in enumerate(weights):
        for other in product((0, 1), repeat=n - 1):
            t = list(other[:index]) + [0] + list(other[index:])
            s = sum(v * x for v, x in zip(weights, t))
            t[index] = rdiv(half - s, w)
            if 0 <= t[index] <= 1:
                left = sum(v * x * x for v, x in zip(weights, t))
                right = sum(v * (1 - x) * (1 - x) for v, x in zip(weights, t))
                val = rdiv(min(left, right), 4)
                if val > best:
                    best = val
                    holes = [tuple(t)]
                elif val == best:
                    holes.append(tuple(t))
    return best, holes


def edge_replay(weights):
    best, _ = edge_replay_and_holes(weights)
    return best


def rounded_estimate(weights, epsilon):
    unit = rdiv(epsilon * sum(weights), 4 * len(weights))
    rounded = [int(rdiv(w, unit)) for w in weights]
    return unit * radius_squared(rounded)


def grid_replay(weights):
    denominator = 12
    best = 0
    for t in product(range(denominator + 1), repeat=len(weights)):
        left = sum(w * a * a for w, a in zip(weights, t))
        right = sum(w * (denominator - a) * (denominator - a) for w, a in zip(weights, t))
        best = max(best, min(left, right))
    return Fraction(best, 4 * denominator * denominator)


def complement_symmetry_check(weights):
    n = len(weights)
    total = sum(weights)
    half = Fraction(total, 2)
    for index, w in enumerate(weights):
        for other in product((0, 1), repeat=n - 1):
            s = sum(v * x for v, x in zip(weights[:index] + weights[index + 1:], other))
            d = half - s
            if 0 <= d <= w:
                comp = tuple(1 - x for x in other)
                s_comp = sum(v * x for v, x in zip(weights[:index] + weights[index + 1:], comp))
                d_comp = half - s_comp
                if d_comp != w - d:
                    raise ValueError(f"complementation mismatch: {weights}")
                if d * (w - d) != d_comp * (w - d_comp):
                    raise ValueError(f"penalty asymmetry: {weights}")


def main():
    checked = 0
    reductions = 0
    ratio_checked = 0
    for n in range(1, 6):
        for weights in combinations_with_replacement(range(1, 7), n):
            exact = radius_squared(weights)
            if exact != edge_replay(weights):
                raise ValueError(f"edge enumeration disagrees: {weights}")
            if exact < Fraction(sum(weights), 16):
                raise ValueError(f"center lower bound violated: {weights}")
            if n <= 4:
                complement_symmetry_check(weights)
            for epsilon in (Fraction(1, 5), Fraction(1, 3)):
                approx = rounded_estimate(weights, epsilon)
                if not (1 - epsilon) * exact <= approx <= exact:
                    raise ValueError(f"rounded value outside guarantee: {weights}")
            if n <= 4:
                total = sum(weights)
                balanced = any(
                    2 * sum(w * a for w, a in zip(weights, flags)) == total
                    for flags in product((0, 1), repeat=n)
                )
                offset = 10 * total + 1
                lifted = tuple(w + offset for w in weights) + (offset,) * n
                if max(lifted) * 10 > min(lifted) * 11:
                    raise ValueError(f"ratio bound 11/10 exceeded: {lifted}")
                if balanced != (radius_squared(lifted) == Fraction(sum(lifted), 8)):
                    raise ValueError(f"partition reduction disagrees: {weights}")
                reductions += 1
                ratio_checked += 1
            checked += 1

    grids = 0
    for n in range(1, 4):
        for weights in combinations_with_replacement(range(1, 4), n):
            if radius_squared(weights) != grid_replay(weights):
                raise ValueError(f"coordinate grid disagrees: {weights}")
            grids += 1

    examples = (
        ((1, 1, 1), Fraction(5, 16)),
        ((2, 3, 5), Fraction(5, 4)),
        ((5, 6, 6, 10, 10), Fraction(69, 16)),
    )
    for weights, expected in examples:
        if radius_squared(weights) != expected:
            raise ValueError(f"paper value disagrees: {weights}")

    ex3_val, ex3_holes = edge_replay_and_holes((5, 6, 6, 10, 10))
    expected_holes = {
        (Fraction(1, 2), 0, 1, 0, 1),
        (Fraction(1, 2), 0, 1, 1, 0),
        (Fraction(1, 2), 1, 0, 0, 1),
        (Fraction(1, 2), 1, 0, 1, 0),
    }
    if ex3_val != Fraction(69, 16) or set(ex3_holes) != expected_holes:
        raise ValueError(f"example 3 deep holes mismatch: {ex3_holes}")

    print(f"{checked} exact edge replays and {2 * checked} approximation checks passed")
    print(f"{reductions} near-equal weight partition reductions passed (ratio <= 11/10: {ratio_checked})")
    print(f"{grids} direct coordinate grids passed")
    print("all three paper examples and all four folded deep holes of (5,6,6,10,10) passed")


if __name__ == "__main__":
    main()
