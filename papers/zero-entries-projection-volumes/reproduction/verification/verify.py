"""Exact finite checks for the extrusion formula and planar width criterion."""

from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import prod


def require(condition, label):
    if not condition:
        raise SystemExit(f"HUH_ZERO_BOUNDARY_REPLAY_FAIL {label}")


def det(matrix):
    dimension = len(matrix)
    total = 0
    for columns in permutations(range(dimension)):
        inversions = sum(a > b for a, b in combinations(columns, 2))
        sign = (-1) ** inversions
        total += sign * prod(matrix[row][col] for row, col in enumerate(columns))
    return total


def volume(generators, retained):
    dimension = len(retained)
    return sum(
        abs(det([[vector[coord] for coord in retained] for vector in choice]))
        for choice in combinations(generators, dimension)
    )


def check_extrusion():
    ambient = set(range(5))
    missing = 1
    base = ambient - {missing}
    eye = tuple(tuple(F(i == j) for i in range(5)) for j in sorted(base))
    extras = ((2, 0, -1, 1, 3), (-3, 0, 2, 0, 1), (0, 0, 1, -2, 1))
    bases = (eye, eye + extras, (eye[0], eye[1]) + extras[:1], extras)
    count = 0
    for generators in bases:
        for lam in (F(0), F(1, 2), F(2)):
            for t in (1, 4, 9):
                segment = (t * lam, F(t), F(0), F(0), F(0))
                for deleted in combinations(range(5), 2):
                    remaining = sorted(ambient - set(deleted))
                    actual = F(volume(generators + (segment,), remaining), t)
                    if missing not in deleted:
                        expected = volume(generators, sorted(base - set(deleted)))
                    else:
                        other = next(i for i in deleted if i != missing)
                        expected = F(volume(generators, remaining), t)
                        if other != 0:
                            expected += lam * volume(
                                generators, sorted(base - {0, other})
                            )
                    require(actual == expected, f"extrusion {lam} {t} {deleted}")
                    count += 1
    return count


def polygon_widths(normal, widths):
    # Parametrize the plane by (x,y,-(n0*x+n1*y)/n2).
    n0, n1, n2 = normal
    projection = ((F(1), F(0)), (F(0), F(1)), (-F(n0, n2), -F(n1, n2)))
    planes = [
        (sign * a, sign * b, F(width, 2))
        for (a, b), width in zip(projection, widths)
        for sign in (-1, 1)
    ]
    vertices = []
    for (a, b, c), (d, e, f) in combinations(planes, 2):
        denom = a * e - b * d
        if not denom:
            continue
        x, y = (c * e - b * f) / denom, (a * f - c * d) / denom
        if all(g * x + h * y <= bound for g, h, bound in planes):
            vertices.append((x, y))
    require(len(vertices) >= 3, f"polygon {normal} {widths}")
    return tuple(2 * max(a * x + b * y for x, y in vertices) for a, b in projection)


def check_widths():
    count = 0
    for normal in product(range(1, 4), repeat=3):
        for widths in product(range(1, 4), repeat=3):
            actual = polygon_widths(normal, widths)
            expected = tuple(
                min(width, F(sum(normal[j] * widths[j] for j in range(3) if j != i), n))
                for i, (n, width) in enumerate(zip(normal, widths))
            )
            require(actual == expected, f"width {normal} {widths}")
            count += 1
    return count


def check_obstructions():
    def minor_with_long_entry(long):
        return (
            (0, 1, 1, 1),
            (1, 0, long, 1),
            (1, long, 0, 1),
            (1, 1, 1, 0),
        )

    minor = minor_with_long_entry(3)
    require(det(minor) == -3, "example determinant")
    # The first three coordinates have trace zero and positive determinant.
    require(det(tuple(row[:3] for row in minor[:3])) == 6, "example inertia")
    require(polygon_widths((1, 1, 1), (1, 1, 3)) == (1, 1, 2), "linear failure")
    require(det(minor_with_long_entry(5)) == 5, "outside Lorentz cone")
    return 2


def main():
    extrusion = check_extrusion()
    widths = check_widths()
    negative_controls = check_obstructions()
    print(
        f"HUH_ZERO_BOUNDARY_REPLAY_PASS extrusion={extrusion} width_cases={widths} "
        f"gap=3_gt_2 inertia_Q_det=-3 negctrl={negative_controls}"
    )


if __name__ == "__main__":
    main()
