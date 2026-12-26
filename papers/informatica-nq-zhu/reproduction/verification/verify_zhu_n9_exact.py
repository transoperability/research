"""Exact maximum for three ternary length-nine words at deletion distance two."""

from itertools import combinations, product

ALPHABET = range(3)
WORDS = tuple(product(ALPHABET, repeat=9))
RETAIN_FIVE = tuple(combinations(range(9), 5))
WITNESS = ("012012012", "012021021", "021021012")
LOWER = 47
popcount = getattr(int, 'bit_count', lambda mask: bin(mask).count('1'))


def subsequences5(word):
    mask = 0
    for a, b, c, d, e in RETAIN_FIVE:
        index = (((word[a] * 3 + word[b]) * 3 + word[c]) * 3 + word[d]) * 3 + word[e]
        mask |= 1 << index
    return mask


def one_deletion(word):
    return {word[:i] + word[i + 1:] for i in range(len(word))}


def alphabet_normalized(word):
    return tuple(dict.fromkeys(word)) == tuple(range(len(set(word))))


def main():
    witness = tuple(tuple(map(int, word)) for word in WITNESS)
    a, b, c = map(subsequences5, witness)
    if popcount(a & b & c) != LOWER or any(
        one_deletion(x) & one_deletion(y) for x, y in combinations(witness, 2)
    ):
        raise RuntimeError("The printed witness failed.")

    eligible = []
    for word in WORDS:
        mask = subsequences5(word)
        if popcount(mask) > LOWER:
            eligible.append((word, mask, one_deletion(word)))

    candidates_count = 0
    distance_count = 0
    for i, (first, mask, one) in enumerate(eligible):
        if not alphabet_normalized(first):
            continue
        neighbors = []
        for j in range(i + 1, len(eligible)):
            word, second_mask, second_one = eligible[j]
            pair = mask & second_mask
            if popcount(pair) > LOWER and one.isdisjoint(second_one):
                neighbors.append((word, pair, second_one))
        for (second, a, one_a), (third, b, one_b) in combinations(neighbors, 2):
            candidates_count += 1
            if not one_a.isdisjoint(one_b):
                continue
            distance_count += 1
            if popcount(a & b) > LOWER:
                raise RuntimeError(f"Unexpected improvement: {(first, second, third)}")

    print(f"EXACT N_3(9,2,3,4) = {LOWER}; {candidates_count} pairs, "
          f"{distance_count} satisfy the third distance test.")


if __name__ == "__main__":
    main()
