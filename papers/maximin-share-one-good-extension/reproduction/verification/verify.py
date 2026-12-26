"""Exact covering proof for the extension of the eleven-good instance."""
from itertools import product
from math import comb

VALUES = (
    (1, 17, 3, 10, 1, 10, 7, 7, 7, 3, 18),
    (1, 14, 5, 10, 1, 9, 6, 7, 7, 5, 19),
)
ITEMS = len(VALUES[0])
FULL = (1 << ITEMS) - 1
THRESHOLD = 21


def members(mask):
    return (i for i in range(ITEMS) if mask & (1 << i))


def minimal_bundles(valuation):
    sums = [sum(valuation[i] for i in members(mask)) for mask in range(FULL + 1)]
    return [
        mask for mask in range(1, FULL + 1)
        if sums[mask] >= THRESHOLD
        and all(sums[mask ^ (1 << i)] < THRESHOLD for i in members(mask))
    ]


def remainders_for(first, second, third):
    return {
        FULL ^ (a | b | c) for a, b, c in product(first, second, third)
        if not (a & b or a & c or b & c)
    }


def partitions(mask, blocks):
    if bin(mask).count("1") < blocks:
        return
    if blocks == 1:
        yield (mask,)
        return
    anchor = mask & -mask
    free = mask ^ anchor
    remaining = free
    while remaining:
        first = mask ^ remaining
        for tail in partitions(remaining, blocks - 1):
            yield (first, *tail)
        remaining = (remaining - 1) & free


def main():
    first, second = map(minimal_bundles, VALUES)
    if (len(first), len(second)) != (68, 59):
        raise SystemExit("Minimal-bundle census differs.")
    families = (
        remainders_for(first, second, first),
        remainders_for(first, second, second),
    )
    available = tuple(
        {mask for mask in range(1, FULL + 1) if any(mask & end == mask for end in rest)}
        for rest in (*families, families[0] | families[1])
    )
    total = 0
    missing = [0] * len(available)
    for blocks in partitions(FULL, 4):
        total += 1
        for i, allowed in enumerate(available):
            missing[i] += not any(block in allowed for block in blocks)
    stirling = sum((-1) ** (4 - j) * comb(4, j) * j ** ITEMS for j in range(5)) // 24
    if total != stirling or total != 145750:
        raise SystemExit(f"Partition count differs: {total}")
    counts = tuple(map(len, available))
    if counts != (157, 159, 170) or missing != [12, 8, 0]:
        raise SystemExit(f"Covering census differs: {counts}, {missing}")
    print("MMS_EXTENSION_PASS minimum_bundles=68,59 partitions=145750 "
          "available=157,159,170 uncovered=12,8,0 negative_controls=2/2")


if __name__ == "__main__":
    main()
