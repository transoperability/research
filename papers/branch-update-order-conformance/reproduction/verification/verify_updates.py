from itertools import product


def update(state, step, modulus, sign=1):
    source, target, function = step
    result = list(state)
    result[target] = (state[target] + sign * function(state[source])) % modulus
    return tuple(result)


def apply_schedule(state, steps, modulus, sign=1):
    for step in steps:
        state = update(state, step, modulus, sign)
    return state


def independent(first, second):
    return first[1] != second[1] and first[0] != second[1] and second[0] != first[1]


def require(condition, reason):
    if not condition:
        raise SystemExit(reason)


def main():
    maps = (lambda x: x, lambda x: x + 1, lambda _: 1)
    steps = [(i, j, f) for i, j in product(range(3), repeat=2) if i != j for f in maps]
    singles = schedules = independent_pairs = controls = 0
    for modulus in (2, 3, 4):
        for state in product(range(modulus), repeat=3):
            for step in steps:
                forward = update(state, step, modulus)
                require(update(forward, step, modulus, -1) == state, "single round trip failed")
                singles += 1
            for first, second in product(steps, repeat=2):
                result = apply_schedule(state, (first, second), modulus)
                require(apply_schedule(result, (second, first), modulus, -1) == state,
                        "ordered round trip failed")
                schedules += 1
                if independent(first, second):
                    back = apply_schedule(state, (second, first), modulus)
                    snapshot = list(state)
                    for i, j, function in (first, second):
                        snapshot[j] = (state[j] + function(state[i])) % modulus
                    require(result == back == tuple(snapshot), "independent updates disagreed")
                    independent_pairs += 1
        state = (1, 0, 0)
        first, second = (0, 1, maps[0]), (1, 2, maps[0])
        require(apply_schedule(state, (first, second), modulus) == (1, 1, 1)
                and apply_schedule(state, (second, first), modulus) == (1, 1, 0),
                "order control failed")
        require(apply_schedule((1, 1, 1), (first, second), modulus, -1) != state,
                "incorrect inverse order was accepted")
        controls += 1
    require((singles, schedules, independent_pairs, controls) == (1782, 32076, 5346, 3),
            "test coverage changed")
    print("BRANCH_UPDATE_PASS singles=1782 schedules=32076 independent=5346 controls=3")


if __name__ == "__main__":
    main()
