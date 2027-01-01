r"""Exact integer elimination certificate for Case III (one active square) of the punctured cube."""
import sys

# Coordinates o, b, c and the common scalar r*t_d, followed by the right side.
# Signed combination of the four equations vanishes on the left, not the right.
rows = [(-1, -1, 0, 0, 1), (-1, 0, -1, 0, 0), (0, 1, 0, 1, 0), (0, 0, 1, 1, -1)]


def parse_args(argv):
    if len(argv) == 1:
        return False
    if len(argv) == 2 and argv[1] in ("--control-failure", "--negative"):
        return True
    sys.stderr.write("Usage: verify_punctured_cube_short_elimination.py [--control-failure|--negative]\n")
    sys.exit(2)


def certificate(M):
    return tuple(sum(c * x for c, x in zip((1, -1, 1, -1), col)) for col in zip(*M))


def main():
    neg = parse_args(sys.argv)
    unequal = certificate(rows[:3] + [(0, 0, 1, 2, -1)])
    if neg:
        # Negative control: require unequal-slope system to cancel on left (must fail)
        if unequal[:4] != (0, 0, 0, 0):
            sys.exit(2)
        raise ArithmeticError
    cert = certificate(rows)
    if cert != (0, 0, 0, 0, 2):
        raise ArithmeticError
    if unequal[3] == 0:
        raise ArithmeticError
    print(f'Same-slope elimination: 0 = {cert[4]}. Unequal-slope control rejected (residual {unequal[3]}).')


if __name__ == "__main__":
    main()
