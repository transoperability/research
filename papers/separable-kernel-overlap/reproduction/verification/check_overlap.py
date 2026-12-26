from fractions import Fraction as Q
from itertools import product
from math import prod


def require(condition):
    if not condition:
        raise ValueError("overlap certificate failed")


def dot(left, right):
    return sum(x * y for x, y in zip(left, right, strict=True))


def tensor(vectors):
    return tuple(prod(coordinates) for coordinates in product(*vectors))


def check(left, right):
    local = [dot(a, b) for a, b in zip(left, right, strict=True)]
    energies = [dot(a, a) * dot(b, b) for a, b in zip(left, right, strict=True)]
    overlap = dot(tensor(left), tensor(right))
    require(overlap == prod(local))
    require(overlap ** 2 <= prod(energies))
    return overlap


def main():
    grid = [(Q(n, 4), Q(4 - n, 4)) for n in range(5)]
    cases = 0
    for pairs in product(tuple(product(grid, repeat=2)), repeat=3):
        left, right = zip(*pairs)
        check(left, right)
        cases += 1

    half = (Q(1, 2),) * 2
    left = ((Q(3, 4), Q(1, 4)),) + (half,) * 3
    right = ((Q(1, 4), Q(3, 4)),) + (half,) * 3
    require(check(left, right) == Q(3, 64) < Q(5, 64))
    require(dot(left[0], left[0]) * dot(right[0], right[0]) * Q(1, 2) ** 6 == Q(5, 64) ** 2)

    coupled = (Q(1, 2), 0, 0, Q(1, 2))
    require(tuple(coupled[i] + coupled[i + 1] for i in (0, 2)) == half)
    require(tuple(coupled[i] + coupled[i + 2] for i in (0, 1)) == half)
    require(dot(coupled, coupled) == Q(1, 2) > dot(half, half) ** 2)
    print(f"TENSOR_OVERLAP_PASS cases={cases} strict=1 coupled=1")


if __name__ == "__main__":
    main()
