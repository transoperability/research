from collections import Counter
from itertools import permutations, product


def require(condition):
    if not condition:
        raise RuntimeError("matching verification failed")


def matchings(vertices):
    if not vertices:
        yield ()
        return
    first, *rest = vertices
    for mate in rest:
        for tail in matchings([u for u in rest if u != mate]):
            yield ((first, mate), *tail)


def mapping(edges, size):
    out = [None] * size
    for a, b in edges:
        out[a] = b
        out[b] = a
    return tuple(out)


def cycles(p):
    unseen = set(range(len(p)))
    while unseen:
        current = min(unseen)
        cycle = []
        while current in unseen:
            unseen.remove(current)
            cycle.append(current)
            current = p[current]
        yield cycle


pairs = 0
for size in (2, 4, 6, 8):
    maps = [mapping(edges, size) for edges in matchings(list(range(size)))]
    for red, blue in product(maps, repeat=2):
        unseen = set(range(size))
        lengths = Counter()
        while unseen:
            component = {unseen.pop()}
            pending = list(component)
            while pending:
                i = pending.pop()
                for neighbour in (red[i], blue[i]):
                    if neighbour in unseen:
                        pending.append(neighbour)
                        component.add(neighbour)
                        unseen.remove(neighbour)
            lengths[len(component) // 2] += 1
        p = tuple(red[blue[i]] for i in range(size))
        require(Counter(map(len, cycles(p))) == {m: 2 * c for m, c in lengths.items()})
        power = tuple(range(size))
        traces = [0]
        recovered = {}
        for k in range(1, size // 2 + 1):
            power = tuple(p[i] for i in power)
            traces.append(sum(i == v for i, v in enumerate(power)))
            proper = sum(2 * m * c for m, c in recovered.items() if k % m == 0)
            count, rem = divmod(traces[k] - proper, 2 * k)
            require(rem == 0)
            if count:
                recovered[k] = count
        require(recovered == lengths)
        pairs += 1

realisable = 0
for p in permutations(range(6)):
    by_length = {}
    for cycle in cycles(p):
        by_length.setdefault(len(cycle), []).append(cycle)
    if any(len(group) % 2 for group in by_length.values()):
        continue
    red_edges, blue_edges = [], []
    for group in by_length.values():
        for first, second in zip(group[::2], group[1::2]):
            reversed_cycle = second[::-1]
            blue_edges.extend(zip(first, reversed_cycle))
            red_edges.extend(zip(reversed_cycle, first[1:] + first[:1]))
    r, b = mapping(red_edges, 6), mapping(blue_edges, 6)
    require(tuple(r[b[i]] for i in range(6)) == p)
    realisable += 1
require(pairs == 11260)
print(f"MATCHING_TRACES_PASS pairs={pairs} permutations=720 realisable={realisable}")
