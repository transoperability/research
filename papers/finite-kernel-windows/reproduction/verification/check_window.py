from fractions import Fraction as Q
from itertools import product


def require(condition):
    if not condition:
        raise ValueError("kernel window certificate failed")


def multiply(left, right):
    columns = tuple(zip(*right, strict=True))
    return tuple(
        tuple(sum(a * b for a, b in zip(row, column, strict=True)) for column in columns)
        for row in left
    )


def close_window(left, center, right):
    reference = (Q(1, len(center[0])),) * len(center[0])
    deviation = max(abs(x / u - 1) for row in center for x, u in zip(row, reference))
    baseline, = multiply((reference,), right)
    output = multiply(multiply(left, center), right)
    for a, row in enumerate(output):
        for b, value in enumerate(row):
            require((1 - deviation) * baseline[b] <= value <= (1 + deviation) * baseline[b])
            path = any(
                left[a][x] > 0 and center[x][y] > 0 and right[y][b] > 0
                for x in range(len(center))
                for y in range(len(right))
            )
            require((value > 0) == path)
    return output


def main():
    rows = ((Q(n, 4), Q(4 - n, 4)) for n in range(5))
    matrices = tuple(product(tuple(rows), repeat=2))
    cases = 0
    for left, center, right in product(matrices, repeat=3):
        close_window(left, center, right)
        cases += 1

    identity = ((1, 0), (0, 1))
    center = ((Q(3, 4), Q(1, 4)), (Q(1, 4), Q(3, 4)))
    require(close_window(identity, center, identity) == center)
    collapsed = ((1, 0), (1, 0))
    require(close_window(identity, center, collapsed) == collapsed)
    rectangular = ((Q(1, 2), Q(1, 2), 0), (0, Q(1, 3), Q(2, 3)))
    propagated = close_window(((1, 0),), center, rectangular)
    require(propagated == ((Q(3, 8), Q(11, 24), Q(1, 6)),))
    print(f"KERNEL_WINDOW_PASS cases={cases} rectangular=1 endpoints=1 zero_column=1")


if __name__ == "__main__":
    main()
