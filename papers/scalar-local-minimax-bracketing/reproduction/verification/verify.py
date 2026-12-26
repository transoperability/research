"""Replay the gradient-only interval algorithm with exact rational gradients."""

from fractions import Fraction as F
from itertools import product


def require(condition, label):
    if not condition:
        raise SystemExit(f"KAIST_LOCAL_MINIMAX_REPLAY_FAIL {label}")


class GradientOracle:
    def __init__(self, evaluate):
        self.evaluate = evaluate
        self.calls = 0

    def __call__(self, x, y):
        self.calls += 1
        return self.evaluate(x, y)


def inner_query(gradient, x, interval):
    left, right = interval
    midpoint = (left + right) / 2
    dx, dy = gradient(x, midpoint)
    if dy > 0:
        narrowed = (midpoint, right)
    elif dy < 0:
        narrowed = (left, midpoint)
    else:
        # The theorem's single-crossing condition makes this root the maximizer.
        narrowed = (midpoint, midpoint)
    old_radius = (right - left) / 2
    certified_radius = F(0) if dy == 0 else old_radius
    return dx, certified_radius, narrowed


def shrink(gradient, outer, inner, lipschitz, max_zeros):
    left, right = outer
    width = right - left
    probes = [
        left + width * (F(1, 4) + F(i, 2 * (max_zeros + 2)))
        for i in range(1, max_zeros + 2)
    ]
    brackets = [inner for _ in probes]
    for _ in range(500):
        for i, x in enumerate(probes):
            dx, radius, brackets[i] = inner_query(gradient, x, brackets[i])
            if dx < -lipschitz * radius:
                return x, right
            if dx > lipschitz * radius:
                return left, x
    raise SystemExit("KAIST_LOCAL_MINIMAX_REPLAY_FAIL certification stalled")


def run(gradient, outer, inner, lipschitz, max_zeros, witness, iterations=36):
    old_width = outer[1] - outer[0]
    for _ in range(iterations):
        outer = shrink(gradient, outer, inner, lipschitz, max_zeros)
        width = outer[1] - outer[0]
        require(width <= F(3, 4) * old_width, "outer contraction")
        require(any(outer[0] < root < outer[1] for root in witness), "min removed")
        old_width = width
    x = sum(outer) / 2
    for _ in range(iterations):
        _, _, inner = inner_query(gradient, x, inner)
    require(inner[1] - inner[0] <= F(4, 2**iterations), "inner contraction")
    dy_left = gradient(x, inner[0])[1]
    dy_right = gradient(x, inner[1])[1]
    require(dy_left >= 0 >= dy_right, "inner bracketing")
    return x


def polynomial(m, r, shift):
    def gradient(x, y):
        x -= shift
        dx = m * x ** (m - 1) * (-2 * x**m + 3 * y**r + 3 * x ** (2 * m) * y)
        dy = 3 * r * x**m * y ** (r - 1) - 2 * r * y ** (2 * r - 1) + x ** (3 * m)
        return dx, dy

    return gradient


def polynomial_checks():
    calls = 0
    games = ((1, 3), (1, 7), (1, 11), (3, 5), (3, 9), (5, 9))
    shifts = (F(0), F(1, 40), F(-1, 32))
    for (m, r), shift in product(games, shifts):
        gradient = GradientOracle(polynomial(m, r, shift))
        # Uniform bound for |f_xy| on |x-shift|<=1, |y|<=2.
        lipschitz = 3 * m * r * 2 ** (r - 1) + 3 * m
        result = run(
            gradient, (F(-1, 5), F(1, 4)), (F(-2), F(2)), lipschitz, 1, (shift,)
        )
        require(abs(result - shift) < F(1, 4096), f"coordinate error {m} {r} {shift}")
        calls += gradient.calls
    return len(games) * len(shifts), calls


def multiwell_check():
    def gradient(x, y):
        mismatch = y - x
        return 4 * x * (x * x - F(1, 4)) + 4 * mismatch**3, -4 * mismatch**3

    oracle = GradientOracle(gradient)
    x = run(
        oracle, (F(-1), F(1)), (F(-2), F(2)), 108, 3, (F(-1, 2), F(1, 2))
    )
    require(abs(abs(x) - F(1, 2)) < F(1, 4096), "convergence to a maximum")
    return oracle.calls


def negative_controls():
    x = F(1, 8)
    m, r = 1, 3
    dx, dy = polynomial(m, r, F(0))(x, F(0))
    require(dx < 0 < dy, "uncertified outer sign should be misleading")
    require(F(5, 2) * x > 0, "true envelope sign")
    # Removing the tilt gives a stationary y=0 at x>0 that is not the maximizer.
    y = F(1, 2)
    gain = 3 * x * y**r - y ** (2 * r)
    require(gain > 0, "nonmaximizing stationary y after removing tilt")
    return 2


def main():
    cases, calls = polynomial_checks()
    calls += multiwell_check()
    controls = negative_controls()
    print(
        f"KAIST_LOCAL_MINIMAX_REPLAY_PASS polynomial={cases} multiwell=1 "
        f"gradient_queries={calls} negctrl={controls}"
    )


if __name__ == "__main__":
    main()
