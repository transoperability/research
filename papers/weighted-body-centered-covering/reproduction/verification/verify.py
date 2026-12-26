from fractions import Fraction
from itertools import combinations_with_replacement, product


def radius_squared(weights):
    weights = tuple(w for w in weights if w)
    if not weights:
        return Fraction(0)
    total = sum(weights)
    limit = total // 2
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
            radii.append((Fraction(total, 2) - gap * (w - gap) / w) / 4)
    return max(radii)


def edge_replay(weights):
    n = len(weights)
    half = Fraction(sum(weights), 2)
    best = Fraction(0)
    for index, w in enumerate(weights):
        for other in product((0, 1), repeat=n - 1):
            t = list(other[:index]) + [0] + list(other[index:])
            t[index] = (half - sum(v * x for v, x in zip(weights, t))) / w
            if 0 <= t[index] <= 1:
                left = sum(v * x ** 2 for v, x in zip(weights, t))
                right = sum(v * (1 - x) ** 2 for v, x in zip(weights, t))
                best = max(best, min(left, right) / 4)
    return best


def rounded_estimate(weights, epsilon):
    unit = epsilon * sum(weights) / (4 * len(weights))
    rounded = [w // unit for w in weights]
    return unit * radius_squared(rounded)


def grid_replay(weights):
    denominator = 12
    best = 0
    for t in product(range(denominator + 1), repeat=len(weights)):
        left = sum(w * a * a for w, a in zip(weights, t))
        right = sum(w * (denominator - a) ** 2 for w, a in zip(weights, t))
        best = max(best, min(left, right))
    return Fraction(best, 4 * denominator ** 2)


def main():
    checked = 0
    reductions = 0
    for n in range(1, 6):
        for weights in combinations_with_replacement(range(1, 7), n):
            exact = radius_squared(weights)
            if exact != edge_replay(weights):
                raise ValueError(f"edge enumeration disagrees: {weights}")
            for epsilon in (Fraction(1, 5), Fraction(1, 3)):
                if not (1 - epsilon) * exact <= rounded_estimate(weights, epsilon) <= exact:
                    raise ValueError(f"rounded value outside guarantee: {weights}")
            if n <= 4:
                total = sum(weights)
                balanced = any(2 * sum(w * a for w, a in zip(weights, flags)) == total
                               for flags in product((0, 1), repeat=n))
                offset = 10 * total + 1
                lifted = tuple(w + offset for w in weights) + (offset,) * n
                if balanced != (radius_squared(lifted) == Fraction(sum(lifted), 8)):
                    raise ValueError(f"partition reduction disagrees: {weights}")
                reductions += 1
            checked += 1

    grids = 0
    for n in range(1, 4):
        for weights in combinations_with_replacement(range(1, 4), n):
            if radius_squared(weights) != grid_replay(weights):
                raise ValueError(f"coordinate grid disagrees: {weights}")
            grids += 1
    examples = (((1, 1, 1), Fraction(5, 16)),
                ((2, 3, 5), Fraction(5, 4)),
                ((5, 6, 6, 10, 10), Fraction(69, 16)))
    for weights, expected in examples:
        if radius_squared(weights) != expected:
            raise ValueError(f"paper value disagrees: {weights}")
    print(f"{checked} exact edge replays and {2 * checked} approximation checks passed")
    print(f"{reductions} near-equal weight partition reductions passed")
    print(f"{grids} direct coordinate grids passed")
    print("all three paper examples passed")


if __name__ == "__main__":
    main()
