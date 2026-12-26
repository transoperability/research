"""Exact coefficient arithmetic for three negacyclic Gram forms."""

from itertools import product


def require(condition, case):
    if not condition:
        raise ValueError(case)


def multiply(left, right):
    degree = len(left)
    result = [0] * degree
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            turns, position = divmod(i + j, degree)
            result[position] += (-1) ** turns * a * b
    return result


def shift(coefficients):
    return [-coefficients[-1], *coefficients[:-1]]


def determinant(matrix):
    matrix = [row.copy() for row in matrix]
    previous, sign = 1, 1
    for col in range(len(matrix) - 1):
        row = next((i for i in range(col, len(matrix)) if matrix[i][col]), None)
        if row is None:
            return 0
        if row != col:
            matrix[col], matrix[row] = matrix[row], matrix[col]
            sign *= -1
        pivot = matrix[col][col]
        for i in range(col + 1, len(matrix)):
            for j in range(col + 1, len(matrix)):
                numerator = pivot * matrix[i][j] - matrix[i][col] * matrix[col][j]
                matrix[i][j], remainder = divmod(numerator, previous)
                require(remainder == 0, "inexact Bareiss division")
            matrix[i][col] = 0
        previous = pivot
    return sign * matrix[-1][-1]


def basis_columns(degree):
    s, g, t = ([0] * degree for _ in range(3))
    s[0] = s[1] = g[0] = t[1] = t[-1] = 1
    g[2] = -1
    column = [1] + [0] * (degree - 1)
    columns = []
    for a, b in ((column, [0] * degree), ([0] * degree, column)):
        for _ in range(degree):
            top = [x + y for x, y in zip(a, multiply(t, b))]
            bottom = [x + y for x, y in zip(b, multiply(g, top))]
            top = [x + y for x, y in zip(top, multiply(s, bottom))]
            columns.append(top + bottom)
            a, b = shift(a), shift(b)
    return columns


def case(degree):
    columns = basis_columns(degree)
    basis = [list(row) for row in zip(*columns)]
    gram = [[sum(x * y for x, y in zip(a, b)) for b in columns] for a in columns]
    require(determinant(basis) == determinant(gram) == 1, (degree, "determinants"))
    for turns in range(2 * degree):
        image = []
        for i in range(len(gram)):
            component, slot = divmod(i, degree)
            wraps, shifted = divmod(slot + turns, degree)
            image.append((component * degree + shifted, (-1) ** wraps))
        for i, (ii, si) in enumerate(image):
            for j, (jj, sj) in enumerate(image):
                require(si * sj * gram[ii][jj] == gram[i][j], (degree, turns, i, j))
    print(f"degree={degree} detB=detQ=1 rotations={2 * degree}")


def classification():
    checked = 0
    for degree in range(1, 7):
        identity = [1] + [0] * (degree - 1)
        for values in product((-1, 0, 1), repeat=degree):
            star = [values[0], *(-c for c in reversed(values[1:]))]
            norm_one = multiply(star, values) == identity
            require(norm_one == (sum(c != 0 for c in values) == 1), (degree, values))
            checked += 1
    print(f"ternary vectors={checked}")


for n in (8, 16, 32):
    case(n)
classification()
print("RELEASE_REPLAY_PASS")
