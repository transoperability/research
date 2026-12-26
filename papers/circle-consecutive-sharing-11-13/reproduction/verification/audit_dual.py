"""Check the finite dual certificate via explicit cyclic intervals."""

from itertools import combinations


def check(n, denom, weights, expected_nonempty_tight):
    pairs = list(combinations(range(n), 2))
    terms = []
    full = (1 << n) - 1
    for a, b in pairs:
        distance = min(b - a, n - (b - a))
        if distance < 2:
            continue
        endpoints = (1 << a) | (1 << b)
        interval = ((1 << (b - a + 1)) - 1) << a
        complement = full ^ interval
        other_interval = complement | endpoints
        terms.append((endpoints, interval, other_interval, weights[distance - 2]))
    tight = 0
    for mask in range(1, full + 1):
        weight = sum(w for endpoints, arc, other, w in terms
                     if mask & endpoints == endpoints
                     and mask & arc != arc and mask & other != other)
        cost = denom * mask.bit_count()
        if weight > cost:
            raise SystemExit(f"Dual inequality failed: n={n}, mask={mask:#x}")
        tight += weight == cost
    if tight != expected_nonempty_tight:
        raise SystemExit(f"Tight count: n={n}, got {tight}")
    print(f"n={n}: {full + 1} inequalities including empty set; tight {tight}+1")


if __name__ == "__main__":
    check(11, 59, (29, 11, 22, 33), 44)
    check(13, 344, (176, 91, 130, 104, 52), 78)
    print("INTERVAL_DUAL_PASS")
