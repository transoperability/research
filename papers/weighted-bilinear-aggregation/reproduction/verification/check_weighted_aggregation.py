from itertools import product


def weighted(rows):
    return sum(weight * value for weight, value in rows)


def check(rows, scalar, modulus):
    expected = scalar * weighted(rows) % modulus
    transformed = tuple((weight, scalar * value % modulus) for weight, value in rows)
    if weighted(transformed) % modulus != expected:
        raise ValueError("scaled values changed the result")
    for split in range(len(rows) + 1):
        left = weighted(transformed[:split]) % modulus
        right = weighted(transformed[split:]) % modulus
        if (left + right) % modulus != expected:
            raise ValueError("chunk results changed the answer")


def main():
    rows = tuple(product(range(-1, 2), repeat=2))
    cases = 0
    for length in range(5):
        for roster in product(rows, repeat=length):
            for scalar, modulus in product(range(5), (5, 7)):
                check(roster, scalar, modulus)
                cases += 1
    sample = ((2, 1), (3, 2), (1, 3))
    if weighted(sample) != 11 or weighted(((2, 3), (3, 2), (1, 1))) != 13:
        raise ValueError("printed order example")
    print(f"WEIGHTED_AGGREGATION_PASS cases={cases} order_example=1")


if __name__ == "__main__":
    main()
