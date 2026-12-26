"""Literal census of the four-variable endpoint under the affine convention."""
from collections import Counter

N = 16
FULL = (1 << N) - 1
LINEAR = [sum(((a & x).bit_count() % 2) << x for x in range(N))
          for a in range(1, N)]
AFFINE = LINEAR + [FULL ^ table for table in LINEAR]


def rotation(x):
    return (x >> 1) | ((x & 1) << 3)


def degree(table):
    coefficients = [(table >> x) & 1 for x in range(N)]
    for i in range(4):
        for x in range(N):
            if x & (1 << i):
                coefficients[x] ^= coefficients[x ^ (1 << i)]
    return max((x.bit_count() for x in range(N) if coefficients[x]), default=0)


def fast_immunity(table):
    if table in (0, FULL):
        return 0
    if any(g & table in (0, g) for g in AFFINE):
        return 2
    return min([4] + [1 + degree(g & table) for g in AFFINE if g & table])


def main():
    all_count = 0
    even = Counter()
    balanced = Counter()
    exceptions = []
    for table in range(FULL + 1):
        if any((table >> x ^ table >> rotation(x)) & 1 for x in range(N)):
            continue
        all_count += 1
        weight = table.bit_count()
        if weight % 2 == 0:
            value = fast_immunity(table)
            even[value] += 1
            if weight == 8:
                balanced[value] += 1
            if value == 4:
                exceptions.append(f"0x{table:04x}")
    pair = sum((((x & 5) == 5) ^ ((x & 10) == 10)) << x for x in range(N))
    print(f"n=4 total={all_count}, even={sorted(even.items())}, balanced={sorted(balanced.items())}")
    print(f"n=4 exceptions={exceptions}, opposite-pair quadratic=0x{pair:04x}")
    return all_count, even, balanced, len(exceptions), fast_immunity(pair)


if __name__ == "__main__":
    result = main()
    if result != (64, {0: 2, 2: 18, 3: 4, 4: 8}, {2: 2, 3: 4}, 8, 4):
        raise SystemExit(1)
    print("N4_VERIFIED")
