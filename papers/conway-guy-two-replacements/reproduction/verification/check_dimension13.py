"""Compute the restricted height minimum over all 78 dimension-13 cores."""

from itertools import combinations

from check_witnesses import sequence


def positive_differences(core, limit):
    # Bit i represents the signed sum i - total.
    total = sum(core)
    reachable = 1 << total
    for value in core:
        reachable |= (reachable << value) | (reachable >> value)
    return (reachable >> total) & ((1 << (limit + 1)) - 1)


def candidates_below_bound(seed, bound):
    candidates = set()
    for first, second in combinations(seed, 2):
        core = seed - {first, second}
        if max(core) >= bound:
            continue
        differences = positive_differences(core, 2 * (bound - 1))
        allowed = [v for v in range(1, bound) if not (differences >> v) & 1]
        for x, y in combinations(allowed, 2):
            if (differences >> (y - x)) & 1 or (differences >> (x + y)) & 1:
                continue
            candidate = frozenset(core | {x, y})
            if candidate != seed:
                candidates.add(candidate)
    return candidates


def main():
    values, _ = sequence(13)
    seed = frozenset(values[13] - value for value in values[:13])
    bound = 2 * values[13] - values[12] - values[11]
    candidates = candidates_below_bound(seed, bound)
    heights = sorted(map(max, candidates))
    if heights != [2567, 2569] or bound != 2810:
        raise ArithmeticError(f"Unexpected dimension-13 result: {bound=}, {heights=}")
    if any(len(candidate & seed) != 11 for candidate in candidates):
        raise ArithmeticError("Expected both examples to differ in exactly two entries")
    print(f"Dimension 13: 78 cores checked. Non-seed heights below {bound}: {heights}")
    for candidate in sorted(candidates, key=max):
        print("Delete", sorted(seed - candidate), "insert", sorted(candidate - seed))


if __name__ == "__main__":
    main()
