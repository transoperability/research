"""Check rational witnesses and representative dyadic query budgets."""

from fractions import Fraction as F


def require(condition, label):
    if not condition:
        raise ValueError(label)


def witness(nodes, weights):
    return [(F(x), F(w)) for x, w in zip(nodes, weights)]


P = witness(('0', '1/10', '3/10', '7/10', '9/10', '1'),
            ('67/1134', '25/324', '275/756', '275/756', '25/324', '67/1134'))
Q = witness(('0', '1/4', '1/2', '3/4', '1'),
            ('7/90', '16/45', '2/15', '16/45', '7/90'))


def payoff(atoms, strike):
    return sum(weight * max(0, x - strike) for x, weight in atoms)


def secant(fa, fb, a, b, strike):
    return ((b - strike) * fa + (strike - a) * fb) / (b - a)


def replacement_checks():
    gap = F(61, 11340)
    require(payoff(P, F(1, 2)) - payoff(Q, F(1, 2)) == gap, 'original midpoint gap')
    require(gap / 144 == F(61, 1632960), 'fixed minimax constant')
    require(gap / 2 == F(61, 22680), 'adaptive minimax constant')
    grid = [F(i, 8) for i in range(9)]
    tested = 0
    for i, a in enumerate(grid):
        for b in grid[i + 1:]:
            h = b - a
            midpoint = (a + b) / 2
            interval_arms = [[(a + h*x, h*w) for x, w in atoms] for atoms in (P, Q)]
            for arm in interval_arms:
                for order in range(6):
                    uniform = (b**(order + 1) - a**(order + 1)) / (order + 1)
                    require(sum(w * x**order for x, w in arm) == uniform,
                            ('replacement moments', a, b, order))
                for strike in grid:
                    if not a < strike < b:
                        integral = h * (midpoint - strike) if strike <= a else 0
                        require(payoff(arm, strike) == integral, ('query outside gap', a, b, strike))
            require(payoff(interval_arms[0], midpoint) - payoff(interval_arms[1], midpoint)
                    == gap * h*h, ('adaptive midpoint gap', a, b))
            tested += 1
    return tested


def dyadic_cases():
    laws = (
        (lambda t: (1 - t)**2 / 2, lambda a, b: b-a, ()),
        (lambda t: payoff(P, t), lambda a, b: sum(w for x, w in P if a < x < b), P),
        (lambda t: payoff(Q, t), lambda a, b: sum(w for x, w in Q if a < x < b), Q),
    )
    total = 0
    for f, mass, atoms in laws:
        for q in (2, 9, 17, 33, 65, 129, 257):
            tolerance = F(32, (q - 1)**2)
            todo = [(F(0), F(1))]
            count = 0
            while todo:
                a, b = todo.pop()
                midpoint = (a + b) / 2
                left, center, right = f(a), f(midpoint), f(b)
                error = (left + right) / 2 - center
                require(0 <= error <= (b-a) * mass(a,b) / 4, ('secant envelope', q, a, b))
                count += 1
                require(count <= q, ('query count', q, count))
                if error > tolerance / 2:
                    todo.extend(((a, midpoint), (midpoint, b)))
                else:
                    # For the uniform law the maximum is at the midpoint.
                    # For atomic laws the maximum occurs at an atom or endpoint.
                    sample = [midpoint, *(x for x, _ in atoms if a < x < b)]
                    require(max(secant(left, right, a, b, t)-f(t) for t in sample)
                            <= tolerance, ('accepted secant', q, a, b))
            total += 1
    return total


def benchmark_check():
    mean, second = F(1, 4), F(7, 48)
    for alpha in (F(0), F(1, 48), F(43, 100), F(44, 100), F(1, 2)):
        residual = (1-alpha) * (second-alpha/3) - (mean-alpha/2)**2
        require(residual == (4 - 11*alpha + 4*alpha**2)/48, ('full interval polynomial', alpha))
    require(4 - 11*F(43, 100)+4*F(43, 100)**2 > 0
            and 4 - 11*F(44, 100)+4*F(44, 100)**2 < 0, 'bracket for optimal full mass')


benchmark_check()
print(f'replacement_intervals={replacement_checks()} budget_cases={dyadic_cases()}')
print('QUERY_BOUNDS_REPLAY_PASS')
