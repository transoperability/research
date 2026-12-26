from collections import Counter
from itertools import combinations, product


def partitions(total, low, high):
    if total == 0:
        yield ()
    for first in range(low, min(high, total) + 1):
        for tail in partitions(total - first, first, high):
            yield (first, *tail)


def minimum_twos(mass):
    target = mass * (mass - 12)
    per_column = {}
    for p in partitions(mass, 2, mass - 10):
        cost = sum(x * (x - 2) for x in p)
        per_column[cost] = min(per_column.get(cost, 1000), p.count(2))
    sums = {0: 0}
    for _ in range(11):
        acc = {}
        for used, twos in sums.items():
            for add, count in per_column.items():
                total = used + add
                if total <= target:
                    acc[total] = min(acc.get(total, 1000), twos + count)
        sums = acc
    return sums.get(target)


bounds = {mass: minimum_twos(mass) for mass in range(13, 20)}
if bounds[13] is not None or bounds[14] != 67:
    raise RuntimeError(f"Residual marginal filter inconsistent: {bounds}")
for mass in range(14, 20):
    e = 19 - mass
    if bounds[mass] is None or 4 * (bounds[mass] - 11 * e) <= 2 * mass + e:
        raise RuntimeError(f"Could not force an ordinary pair at {mass}")
cases = set()
for mass in range(14, 20):
    for excess in range(20 - mass):
        for overlap in range(7, 10):
            combined = 0
            for s, t in product(range(2, mass - 9), repeat=2):
                if max(0, overlap + 1 - 2 * s) + max(0, overlap + 1 - 2 * t) <= excess:
                    combined |= 1 << (s + t - 4)
            allowed = {i for i in range(combined.bit_length()) if combined & (1 << i)}
            use = {0}
            for _ in range(11 - overlap):
                use = {cost + x for cost in use for x in allowed}
            if any(x <= 2 * (mass - 12) for x in use):
                cases.add((mass, excess, overlap))
if cases != {(17, 2, 9), (18, 0, 9), (18, 1, 9), (19, 0, 9)}:
    raise RuntimeError(f"Disagreement survivors mismatch: {cases}")

domain = range(10)
all_labels = {(a, b) for a, b in product(range(11), repeat=2)}
diagonals = {(a, a) for a in range(11)}
for x, y in product(domain, repeat=2):
    distribution = Counter(
        ((a * x + b) % 11, (a * y + b) % 11)
        for a in range(1, 11) for b in range(11)
    )
    if (set(distribution) != (diagonals if x == y else all_labels - diagonals)
            or set(distribution.values()) != ({10} if x == y else {1})):
        raise RuntimeError("Affine correctness or equality privacy mismatch")

edges = [frozenset(e) for e in combinations(range(12), 2)]
neighborhoods = [{i for i, e in enumerate(edges) if edge != e and edge & e} for edge in edges]
cliques = set()
for i, field in enumerate(neighborhoods):
    if len(field) != 20:
        raise RuntimeError("degree mismatch")
    for j in range(i + 1, len(edges)):
        if len(field & neighborhoods[j]) != (10 if j in field else 4):
            raise RuntimeError("common neighbors mismatch")
    a, b = tuple(edges[i])
    left, right = ({j for j in field if vertex in edges[j]} for vertex in (a, b))
    if any(len(neighborhoods[j] & right) != 1 for j in left):
        raise RuntimeError("cross-part matching mismatch")
    cliques.update((frozenset(left | {i}), frozenset(right | {i})))
if len(cliques) != 12:
    raise RuntimeError("star count mismatch")
print(f"PE110_INDEPENDENT_PASS min_cells={bounds} survivors={sorted(cases)} affine=100 graph_pairs=2145 stars={len(cliques)}")
