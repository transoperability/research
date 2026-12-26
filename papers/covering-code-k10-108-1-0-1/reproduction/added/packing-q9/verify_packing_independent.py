"""Recheck the maximum independent count with radius-two masks and clique enumeration."""

from itertools import combinations

from packing_lower import AXES, load

BALLS = [
    sum(1 << (v ^ d) for d in [0, *AXES, *(a ^ b for a, b in combinations(AXES, 2))])
    for v in range(512)
]


def unique_positions(pack):
    once = multiple = 0
    for v in pack:
        multiple |= BALLS[v] & once
        once |= BALLS[v]
    return once & ~multiple & ~sum(1 << v for v in pack)


def can_choose(pool, n):
    while n and pool.bit_count() >= n:
        point = pool & -pool
        pool ^= point
        if can_choose(pool & ~BALLS[point.bit_length() - 1], n - 1):
            return True
    return n == 0


if __name__ == "__main__":
    catalogs = {k: list(load(k)) for k in range(36, 41)}
    for k, target in ((36, 6), (37, 4), (38, 3), (39, 0), (40, 0)):
        total = 0
        witness = False
        for parent in range(k, 41):
            for source in catalogs[parent]:
                for subset in combinations(source, k):
                    pool = unique_positions(subset)
                    assert not can_choose(pool, target + 1)
                    witness |= can_choose(pool, target)
                    total += 1
        assert witness
        print(f"{k}: {total} maps, upper and witness = {target}", flush=True)
