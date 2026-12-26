from functools import reduce
from itertools import combinations
from operator import xor


def independent(columns):
    return all(reduce(xor, subset) for size in range(1, len(columns) + 1)
               for subset in combinations(columns, size))


def valid_cycle(columns):
    n = len(columns)
    for i in range(n):
        j = (i + 1) % n
        others = (k for k in range(n) if k not in (i, j))
        for s, t in combinations(others, 2):
            if not independent(tuple(columns[k] for k in (i, j, s, t))):
                return False
    return True


def search(target):
    visited = 0

    def extend(prefix):
        nonlocal visited
        visited += 1
        if len(prefix) == target:
            return prefix if valid_cycle(prefix) else None

        used = set(prefix)
        pair_sums = {a ^ b for a, b in combinations(prefix, 2)}
        adjacent_sums = {a ^ b for a, b in zip(prefix, prefix[1:])}
        for candidate in range(1, 32):
            if candidate in used or candidate in pair_sums:
                continue
            if candidate ^ prefix[-1] in pair_sums:
                continue
            if any(candidate ^ x in adjacent_sums for x in prefix):
                continue
            result = extend(prefix + (candidate,))
            if result is not None:
                return result
        return None

    witness = extend((1, 2, 4, 8))
    return visited, witness


def main():
    if not valid_cycle((1, 2, 4, 8, 16, 31)):
        raise ValueError("valid length-six witness rejected")
    if valid_cycle((1, 2, 4, 8, 16, 3)):
        raise ValueError("invalid length-six control accepted")
    print("length 6 positive and negative controls passed")
    for n in (7, 8, 9):
        visited, witness = search(n)
        if witness is not None:
            raise ValueError(f"unexpected length-{n} witness: {witness}")
        print(f"length {n}: {visited} prefixes, no circular witness")


if __name__ == "__main__":
    main()
