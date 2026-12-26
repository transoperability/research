"""Exact ternary deletion-ball intersection under two-deletion separation."""

from collections import Counter
from itertools import combinations, permutations, product


def require(condition, message):
    if not condition:
        raise ValueError(message)


def delete_one(word):
    return {word[:i] + word[i + 1:] for i in range(len(word))}


def subsequences(word, length):
    return {tuple(word[j] for j in indexes) for indexes in combinations(range(len(word)), length)}


def word_index(word):
    value = 0
    for bit in word:
        value = 3 * value + bit
    return value


def bitmask(subwords):
    return sum(1 << word_index(word) for word in subwords)


def orbit_key(pair):
    images = []
    for rename in permutations(range(3)):
        a, b = (tuple(rename[x] for x in word) for word in pair)
        images.extend([tuple(sorted((a, b))), tuple(sorted((a[::-1], b[::-1])))])
    return min(images)


def main():
    words = list(product(range(3), repeat=7))
    one = [bitmask(delete_one(word)) for word in words]
    four = [bitmask(subsequences(word, 3)) for word in words]
    admissible = 0
    max_intersection = -1
    witnesses = []
    for i, first in enumerate(words):
        for j in range(i):
            if one[i] & one[j]:
                continue
            admissible += 1
            count = (four[i] & four[j]).bit_count()
            if count > max_intersection:
                max_intersection = count
                witnesses = []
            if count == max_intersection:
                witnesses.append((first, words[j]))
    orbits = Counter(orbit_key(pair) for pair in witnesses)
    def encode(word):
        return ''.join(str(x) for x in word)
    print("Orbits:", [(tuple(encode(word) for word in pair), size) for pair, size in sorted(orbits.items())])
    sample_a, sample_b = (tuple(map(int, s)) for s in ("0120120", "0210210"))
    ref_b = tuple(map(int, "1021020"))
    missing = set(product(range(3), repeat=3)) - (subsequences(sample_a, 3) & subsequences(sample_b, 3))
    require(missing == {(1,1,1), (1,1,2), (1,2,2), (2,1,1), (2,2,1), (2,2,2)}, "Incorrect missing triples")
    require(not delete_one(sample_a) & delete_one(sample_b), "Bad sharp pair distance")
    require(len(subsequences(sample_a, 3) & subsequences(sample_b, 3)) == 21, "Bad sharp intersection")
    require(len(subsequences(sample_a, 3) & subsequences(ref_b, 3)) == 20, "Original construction mismatch")
    require((max_intersection, len(witnesses), sorted(orbits.values())) == (21, 15, [3, 6, 6]), "Unexpected exact census")
    require(bool(delete_one(sample_a) & delete_one(tuple(map(int, "0120121")))), "Distance negative control")
    print(f"TERNARY_BOUNDARY_PASS words={len(words)} admissible={admissible} maximum={max_intersection} extremizers={len(witnesses)} orbits={len(orbits)} controls=2/2")


if __name__ == "__main__":
    main()
