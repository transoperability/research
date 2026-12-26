"""Exhaustive independent check of the supplied 32-point witness."""

import json
from itertools import combinations
from pathlib import Path


def cross(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def strictly_inside(point, triangle):
    a, b, c = triangle
    x, y, z = cross(a, b, point), cross(b, c, point), cross(c, a, point)
    return (x > 0 and y > 0 and z > 0) or (x < 0 and y < 0 and z < 0)


def main():
    path = Path(__file__).with_name("witnesses_es7.json")
    points = json.loads(path.read_text())["planar_integer_witnesses"]["P_32_no_7gon"]
    if len(points) != 32 or any(cross(*row) == 0 for row in combinations(points, 3)):
        raise RuntimeError("The input is not a 32-point set in general position.")
    nonconvex = set()
    for row in combinations(range(32), 4):
        for j, i in enumerate(row):
            if strictly_inside(points[i], tuple(points[k] for k in row[:j] + row[j + 1:])):
                nonconvex.add(row)
                break
    check = nonconvex.__contains__
    scanned = 0
    for seven in combinations(range(32), 7):
        if not any(map(check, combinations(seven, 4))):
            raise RuntimeError(f"Found a convex heptagon: {seven}")
        scanned += 1
    if scanned != 3_365_856:
        raise RuntimeError(f"Unexpected number of verified subsets: {scanned}")
    print(f"P32 WITNESS VERIFIED: {scanned} seven-point subsets.")


if __name__ == "__main__":
    main()
