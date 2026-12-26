from itertools import combinations, product
from math import gcd


def explore(edges, start):
    first = {}
    run = []
    state = start
    while state not in first:
        first[state] = len(run)
        run.append(state)
        state = edges[state]
    return first[state], len(run) - first[state]


runs = pairs = 0
for n in range(1, 5):
    for edges in product(range(n), repeat=n):
        for start in range(n):
            mu, period = explore(edges, start)
            runs += 1
            trace = [start]
            for _ in range(100):
                trace.append(edges[trace[-1]])
            for a, b in combinations(range(1, 6), 2):
                spacing = period // gcd(period, b - a)
                first = spacing * max(1, (mu + a * spacing - 1) // (a * spacing))
                match = [j for j in range(1, 21) if trace[a * j] == trace[b * j]]
                if match != list(range(first, 21, spacing)):
                    raise RuntimeError("comparison schedule mismatch")
                pairs += 1
print(f"FINITE_STRIDE_PASS runs={runs} schedules={pairs}")
