"""Exact arithmetic checks for the handwritten length-130 exclusion.

Kurz v5 Table 2 is an input. Checking its printed matrix does not
independently reproduce LinCode's uniqueness or dimension enumeration.
"""
from collections import Counter
from fractions import Fraction

GENERATOR_50 = (
    "11111111111111111111111111111110000000000010000000",
    "00000000000000011111111111111111111111000001000000",
    "00000001111111100000000111111110001111111000100000",
    "00011110000111100001111000011110110011011100010000",
    "01100110011001100110011001100111010101101100001000",
    "00111010101010101000111010101011100011011100000100",
    "00101101010010010010001010010010100100001000000010",
    "11111101000000101011010111111110000000110100000001",
)


def require(condition, description):
    if not condition:
        raise SystemExit(description)


def residual_divisible_lengths(length):
    return length in {15, 16, 30, 31, 32, *range(45, 52)} or length >= 60


def printed_reference_code():
    columns = {tuple(column) for column in zip(*GENERATOR_50)}
    require(all(len(row) == 50 for row in GENERATOR_50), "n=50")
    require(len(columns) == 50 and all("1" in col for col in columns),
            "published matrix is projective")
    words = [0]
    for row in GENERATOR_50:
        words.extend([word ^ int(row, 2) for word in words])
    require(len(set(words)) == 256, "published example has rank 8")
    require(Counter(bin(word).count("1") for word in words)
            == {0: 1, 16: 5, 24: 210, 32: 40}, "published spectrum")


def moment_and_pair_checks():
    weights = tuple(w for w in range(0, 131, 16)
                    if residual_divisible_lengths(130 - w))
    require(weights == (0, 16, 32, 48, 64, 80), "ambient weights")
    require(((65 * 65 + Fraction(130, 4)) - 128 * 65 + 64**2)
            == Fraction(67, 2), "mean square centered at 64")
    g = lambda w: ((w - 64)**2 - 16 * (w - 64)) // 512
    require(tuple(g(w) for w in weights) == (10, 6, 3, 1, 0, 0),
            "moment coefficients")
    for x in weights:
        for y in weights:
            if x > y or not (0 <= x <= 80 and 0 <= y <= 80):
                continue
            residual = Fraction(x + y - 80, 2)
            if residual == 0:
                require((x, y) in {(0, 80), (16, 64), (32, 48)},
                        "kernel coset pair")
            if x == 16 and y <= 80:
                require(residual not in (16, 24, 32),
                        "weight-16 word belongs to each 80-support")


def contradiction_coefficients():
    # 48 * (lower bound - upper bound), evaluated independently at 0, 1, 2.
    def gap(t):
        return 48 * ((t - 1) * Fraction(131*t - 8, 3)
                     - Fraction((35*t - 20)**2, 48))

    constant = gap(0)
    quadratic = (gap(2) - 2*gap(1) + constant) / 2
    linear = gap(1) - quadratic - constant
    require((quadratic, linear, constant) == (871, -824, -272),
            "global gap coefficients")
    # 871*t^2 - 824*t - 272 = 871*(t-2)^2 + 2660*(t-2) + 1564.
    require((quadratic, 4*quadratic+linear, gap(2)) == (871, 2660, 1564),
            "certificate of positivity for all t>=2")


def main():
    printed_reference_code()
    simplex_words = {
        sum((bin(vertex & word).count('1') & 1) << (vertex - 1) for vertex in range(1, 16))
        for word in range(16)
    }
    require(Counter(bin(word).count("1") for word in simplex_words) == {0: 1, 8: 15},
            "length-15 simplex spectrum")
    require(2 * len(GENERATOR_50[0]) + 2 * 15 == 130, "8-divisible direct-sum length")
    moment_and_pair_checks()
    contradiction_coefficients()
    print("KURZ_130_RESIDUAL_DOUBLE_COUNT_PASS source_classification=Kurz_v5_Table_2")


if __name__ == "__main__":
    main()
