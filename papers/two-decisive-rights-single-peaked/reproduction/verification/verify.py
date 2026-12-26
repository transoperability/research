"""Compare the two-pair criterion with exact graph acyclicity."""

from functools import cache
from itertools import combinations, permutations, product


def require(condition, context):
    if not condition:
        raise ValueError(context)


@cache
def endpoint_orders(n):
    """Generate all best-to-worst single-peaked orders by removing endpoints."""
    if n == 1:
        return ((0,),)
    shorter = endpoint_orders(n - 1)
    return tuple(order + (n - 1,) for order in shorter) + tuple(
        tuple(x + 1 for x in order) + (0,) for order in shorter
    )


def ranks(order):
    return tuple(order.index(x) for x in range(len(order)))


def axis_no_valleys(rank):
    return all(
        rank[j] < max(rank[i], rank[k])
        for i, j, k in combinations(range(len(rank)), 3)
    )


def is_cyclic(first, second, right_a, right_b):
    n = len(first)
    outgoing = [set() for _ in range(n)]
    for i, j in product(range(n), repeat=2):
        if first[i] < first[j] and second[i] < second[j]:
            outgoing[i].add(j)
    for right, rank in ((right_a, first), (right_b, second)):
        winner, loser = sorted(right, key=rank.__getitem__)
        outgoing[winner].add(loser)
    indegree = [0] * n
    for adjacent in outgoing:
        for neighbor in adjacent:
            indegree[neighbor] += 1
    roots = [i for i, degree in enumerate(indegree) if degree == 0]
    removed = 0
    while roots:
        v = roots.pop()
        removed += 1
        for neighbor in outgoing[v]:
            indegree[neighbor] -= 1
            if indegree[neighbor] == 0:
                roots.append(neighbor)
    return removed < n


def predicted(first, second):
    a, b = first
    c, d = second
    if first == second:
        return True
    if a == c or b == d:
        return True
    return a < c < b < d or c < a < d < b


def run():
    trials = 0
    canonical = {}
    for n in range(2, 7):
        orders = tuple(sorted(ranks(order) for order in endpoint_orders(n)))
        require(orders == tuple(rank for rank in permutations(range(n)) if axis_no_valleys(rank)),
                f"Order recurrence disagrees with the no-valley test at {n}")
        rights = tuple(combinations(range(n), 2))
        for a, b in product(rights, repeat=2):
            count = sum(is_cyclic(x, y, a, b) for x, y in product(orders, repeat=2))
            trials += len(orders)**2
            require(bool(count) == predicted(a, b), f"Classification mismatch {(n, a,b,count)}")
            if len(set(a + b)) == n:
                canonical[n, a, b] = count
    cases = [
        (2, (0, 1), (0, 1), 2),
        (3, (0, 1), (0, 2), 1),
        (3, (0, 1), (1, 2), 0),
        (3, (0, 2), (1, 2), 1),
        (4, (0, 1), (2, 3), 0),
        (4, (0, 2), (1, 3), 1),
        (4, (0, 3), (1, 2), 0),
    ]
    for n, a, b, expected in cases:
        require(canonical[n, a, b] == expected, f"Canonical count {(n,a,b)}")
    print(f"TWO_PAIR_RIGHTS_PASS profiles_checked={trials} canonical_counts=2,1,0,1,0,1,0")


if __name__ == "__main__":
    run()
