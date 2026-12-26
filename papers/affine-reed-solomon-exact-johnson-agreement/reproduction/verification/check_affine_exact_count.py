from itertools import combinations


def multiply(a, b):
    acc = 0
    while b:
        if b & 1:
            acc ^= a
        b >>= 1
        a <<= 1
        if a & 64:
            a ^= 0b1000011
    return acc


def power(x, exponent):
    value = 1
    for _ in range(exponent):
        value = multiply(value, x)
    return value


def main():
    for x in range(1, 64):
        if multiply(x, power(x, 62)) != 1:
            raise ValueError("field inverse")
    subfield = [x for x in range(64) if power(x, 8) == x]
    if len(subfield) != 8:
        raise ValueError("subfield")
    line_pairs = [(x, y, power(x ^ y, 62)) for x, y in combinations(subfield, 2)]
    good_slopes = []
    for beta in range(64):
        values = {x: power(x, 4) ^ multiply(beta, power(x, 2)) for x in subfield}
        best = 0
        for x, y, inverse in line_pairs:
            slope = multiply(values[x] ^ values[y], inverse)
            intercept = values[x] ^ multiply(slope, x)
            best = max(best, sum(values[z] == multiply(slope, z) ^ intercept for z in subfield))
        if best >= 4:
            if best != 4:
                raise ValueError("quartic root cap")
            good_slopes.append(beta)
    if good_slopes != subfield[1:]:
        raise ValueError(good_slopes)
    print("AFFINE_EXACT_COUNT_PASS slopes=7 of 64; coefficient_pairs=448 of 4096")


if __name__ == "__main__":
    main()
