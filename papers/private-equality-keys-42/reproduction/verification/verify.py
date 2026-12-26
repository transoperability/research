from collections import Counter
from fractions import Fraction
from itertools import product


def check_affine_protocol(n, prime, keys):
    expected = {
        True: Counter({(u, u): prime - 1 for u in range(prime)}),
        False: Counter({(u, v): 1 for u, v in product(range(prime), repeat=2) if u != v}),
    }
    for x, y in product(range(n), repeat=2):
        transcript = Counter(((a * x + b) % prime, (a * y + b) % prime)
                             for a, b in keys)
        if any((left == right) != (x == y) for left, right in transcript):
            return False
        want = expected[x == y]
        if want != transcript:
            return False
    return True


def affine_keys(prime):
    return tuple(product(range(1, prime), range(prime)))


def main():
    for n, prime in ((5, 5), (6, 7), (7, 7)):
        keys = affine_keys(prime)
        if not check_affine_protocol(n, prime, keys):
            raise ValueError(f"affine protocol failed: domain={n}, field={prime}")
        if check_affine_protocol(n, prime, keys[:-1]):
            raise ValueError("removing a key should break exact privacy")
        reduced = keys[:-1]
        witness = (prime - 1, prime - 2)
        forward = sum((b, (a + b) % prime) == witness for a, b in reduced)
        reverse = sum(((a + b) % prime, b) == witness for a, b in reduced)
        if (forward, reverse) != (0, 1):
            raise ValueError("explicit deletion control failed")
        print(f"domain={n}, field={prime}: {len(keys)} keys, every input pair checked")
        print(f"  delete {keys[-1]}: transcript {witness} counts {forward} vs {reverse}")

    for n in range(5, 101):
        lower, upper = n * (n - 1), n * (n + 1)
        if 2 * upper > 3 * lower:
            raise ValueError(f"three-symbol co-occurrence bound fails for {n}")
    if 2 * 30 - 41 <= 18 or 2 * 30 - 42 <= 17:
        raise ValueError("singleton bounds do not rule out the intended cases")
    if not Fraction(13, 12) ** 2 > Fraction(65, 63) ** 5:
        raise ValueError("exact entropy comparison failed")
    print("co-occurrence, singleton and entropy arithmetic passed")
    print("KEY_SUPPORT_REPLAY_PASS")


if __name__ == "__main__":
    main()
