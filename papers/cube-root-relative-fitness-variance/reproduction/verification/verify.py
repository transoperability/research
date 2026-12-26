"""Exact finite checks for the cube-root minimum of a variance model."""
from fractions import Fraction as F


def require(condition, message):
    if not condition:
        raise ValueError(message)


def scaled_objective(c, s, y):
    r = c ** 3
    u = s * r
    q = c ** 2 * y
    p = 1 - q
    h = (r - q ** 2) / (q * (1 + u - 2 * q))
    require(0 <= h <= 1, "Example lies outside the equilibrium branch")
    require(r - h * (1 + u) * q - (1 - 2 * h) * q ** 2 == 0, "Balance mismatch")
    mean = 2 * h * p * q + q ** 2
    raw_var = 2 * h ** 2 * p * q + q ** 2 - mean ** 2
    pair_var = p ** 2 * (2 * p * q) * h ** 2 + p ** 2 * q ** 2 + (2 * p * q) * q ** 2 * (1 - h) ** 2
    require(raw_var == pair_var, "Pair-variance identity mismatch")
    return raw_var / ((1 - s * mean) ** 2 * c ** 4)


def run():
    tests = 0
    for c in (F(1, 64), F(1, 128), F(1, 512), F(1, 1024)):
        for s in (F(1, 100), F(1, 2), F(99, 100)):
            for y in (F(1, 2), F(3, 4), F(1), F(5, 4), F(2)):
                observed = scaled_objective(c, s, y)
                expected = 2 / y + y ** 2 - 4 * c * y + c ** 2 * (2 * y ** 3 + 2)
                require(abs(observed - expected) < 100 * c ** 3, "Scaled expansion check failed")
                tests += 1
            center = 1 + F(2, 3) * c
            value = scaled_objective(c, s, center)
            approximation = 3 - 4 * c + F(8, 3) * c ** 2
            require(abs(value - approximation) < 100 * c ** 3, "Minimum-value coefficient check failed")
            for offset in (-c / 2, c / 2):
                require(value < scaled_objective(c, s, center + offset), "Expected valley missing")
                tests += 1
    c, s = F(1, 1024), F(1, 2)
    incorrect = 3 - 4 * c + F(7, 3) * c ** 2
    observed = scaled_objective(c, s, 1 + F(2, 3) * c)
    require(abs(observed - incorrect) > 100 * c ** 3, "Incorrect second-order coefficient not detected")
    print(f"DOMINANCE_MINIMUM_PASS comparisons={tests} negative_controls=1/1")


if __name__ == "__main__":
    run()
