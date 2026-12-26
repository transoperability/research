from itertools import product


def support(weights, modulus):
    sums = [0]
    for weight in weights:
        sums.extend([(current + weight) % modulus for current in sums])
    return set(sums)


def valuation_values(n, k):
    return range(1 << k, 1 << n, 1 << (k + 1))


def deficit(n, weights):
    modulus = 1 << n
    return modulus - len(support(weights, modulus))


def is_canonical_after_dilation(m, second_odd, evens):
    modulus = 1 << m
    canonical_second = modulus // 2 - 1
    if second_odd not in (canonical_second, (-canonical_second) % modulus):
        return False
    return all(value in (1 << k, (-(1 << k)) % modulus)
               for k, value in enumerate(evens, start=1))


def check_middle_blocks():
    evaluated = 0
    for m in range(2, 7):
        minimum = 1 << m
        optima = 0
        for values in product(valuation_values(m, 0),
                              *(valuation_values(m, k) for k in range(1, m - 1))):
            second_odd, *evens = values
            holes = deficit(m, (1, *values))
            minimum = min(minimum, holes)
            if (holes == 1) != is_canonical_after_dilation(m, second_odd, evens):
                raise ValueError(f"middle equality failed: m={m}, {values}, {holes}")
            optima += holes == 1
            evaluated += 1
        if (minimum, optima) != (1, 1 << (m - 1)):
            raise ValueError(f"unexpected middle block count for m={m}")
        print(f"middle m={m}: normalized optimum count {optima}")
    return evaluated


def check_full_sequences():
    evaluated = 0
    for n in range(2, 5):
        for j, r in product(range(n), repeat=2):
            if j == r:
                continue
            profile = [k for k in range(n) if k != j] + [r]
            target = 1 << (n - 1 if j < r else n - j - 1 + r)
            least = 1 << n
            factor = 1 << (n - j - 1 + r) if r < j else 1
            for values in product(*(valuation_values(n, k) for k in profile)):
                holes = deficit(n, values)
                least = min(least, holes)
                evaluated += 1
                if j < r and holes != target:
                    raise ValueError("lower missing valuation should lose half")
                if r < j:
                    middle = tuple(value >> r for value, k in zip(values, profile)
                                   if r <= k <= j)
                    if holes != factor * deficit(j - r + 1, middle):
                        raise ValueError("middle block reduction failed")
            if least != target:
                raise ValueError(f"wrong exact deficit for {(n, j, r)}")
    return evaluated


def main():
    middle_count = check_middle_blocks()
    full_count = check_full_sequences()
    if deficit(8, (1, 2, 4, 8, 16, 32, 64, 127)) != 1:
        raise ValueError("8-bit one-hole construction failed")
    print(f"{middle_count} normalized middle blocks and {full_count} full sequences PASS")


if __name__ == "__main__":
    main()
