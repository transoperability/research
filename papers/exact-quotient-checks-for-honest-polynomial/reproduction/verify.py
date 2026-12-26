from itertools import combinations

P = 101


def trim(coefficients):
    values = [value % P for value in coefficients]
    while values and values[-1] == 0:
        values.pop()
    return values


def add(left, right):
    values = [0] * max(len(left), len(right))
    for coeffs in (left, right):
        for index, value in enumerate(coeffs):
            values[index] += value
    return trim(values)


def scale(poly, multiplier):
    return trim([multiplier * value for value in poly])


def mul(left, right):
    if not left or not right:
        return []
    values = [0] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            values[i + j] += x * y
    return trim(values)


def evaluate(poly, point):
    value = 0
    for coefficient in reversed(poly):
        value = (value * point + coefficient) % P
    return value


def lagrange(points, values):
    if len(set(points)) != len(points):
        raise ValueError("evaluation points must be distinct")
    remainder = []
    divisor = [1]
    for index, (point, value) in enumerate(zip(points, values)):
        basis = [1]
        for other_index, other in enumerate(points):
            if other_index != index:
                basis = mul(basis, [-other, 1])
        remainder = add(remainder, scale(basis, value * pow(evaluate(basis, point), -1, P)))
        divisor = mul(divisor, [-point, 1])
    return remainder, divisor


def divided_update(points, values):
    remainder, basis = [], [1]
    for point, value in zip(points, values):
        factor = (value - evaluate(remainder, point)) * pow(evaluate(basis, point), -1, P)
        remainder = add(remainder, scale(basis, factor))
        basis = mul(basis, [-point, 1])
    return remainder


def divide_exact(poly, divisor):
    dividend = poly[:]
    quotient = [0] * max(0, len(dividend) + 1 - len(divisor))
    while len(dividend) >= len(divisor):
        degree = len(dividend) - len(divisor)
        quotient[degree] = dividend[-1]
        dividend = add(dividend, [0] * degree + scale(divisor, -dividend[-1]))
    if dividend:
        raise ValueError("nonzero division remainder")
    return trim(quotient)


def synthetic(poly, point):
    state = 0
    outputs = []
    for coefficient in reversed(poly):
        state = (coefficient + point * state) % P
        outputs.append(state)
    if outputs and outputs[-1] != 0:
        raise ValueError("nonzero synthetic remainder")
    return trim(list(reversed(outputs[:-1])))


cases = 0
for length in range(8):
    for seed in range(13):
        polynomial = trim([(seed * (i + 1)**2 + i**3 - 4 * i) % P for i in range(length)])
        for size in range(1, 5):
            for points in combinations(range(6), size):
                values = [evaluate(polynomial, point) for point in points]
                remainder, divisor = lagrange(points, values)
                newton = divided_update(points, values)
                quotient = divide_exact(add(polynomial, scale(remainder, -1)), divisor)
                second = add(polynomial, scale(newton, -1))
                for point in points:
                    second = synthetic(second, point)
                if (newton != remainder or quotient != second or len(remainder) > size
                        or add(remainder, mul(divisor, quotient)) != polynomial
                        or [evaluate(remainder, point) for point in points] != values):
                    raise SystemExit(f"polynomial identity disagreement in case {cases}")
                cases += 1
try:
    lagrange([4, 4], [7, 7])
except ValueError:
    pass
else:
    raise SystemExit("duplicate points must be rejected")
if cases != 5824:
    raise SystemExit(f"unexpected coverage: {cases}")
print(f"HONEST_POLYNOMIAL_QUOTIENT_PASS cases={cases} rejected_duplicate=1")
