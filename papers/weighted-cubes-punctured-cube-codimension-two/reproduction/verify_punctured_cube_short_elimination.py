"""Exact integer elimination certificate for Case III (one active square) of the punctured cube."""
# Coordinates o, b, c and the common scalar r*t_d, followed by the right side.
# Signed combination of the four equations vanishes on the left, not the right.
rows = [(-1, -1, 0, 0, 1), (-1, 0, -1, 0, 0), (0, 1, 0, 1, 0), (0, 0, 1, 1, -1)]


def certificate(M):
    return tuple(sum(c * x for c, x in zip((1, -1, 1, -1), col)) for col in zip(*M))


if certificate(rows) != (0, 0, 0, 0, 2):
    raise ArithmeticError
if certificate(rows[:3] + [(0, 0, 1, 2, -1)])[3] == 0:
    raise ArithmeticError
print('Same-slope elimination: 0 = 2. Unequal-slope control rejected.')
