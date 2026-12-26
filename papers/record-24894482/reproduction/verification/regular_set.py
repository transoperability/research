"""Exact regular sets of a verified faithful permutation action (Python 3.9+)."""
from collections import Counter
from itertools import combinations
from math import comb, isqrt
from pathlib import Path
import argparse
import json


def compose(a, b):
    return tuple(a[i] for i in b)


def closure(named_generators, identity):
    words = {identity: "1"}
    queue = [identity]
    for g in queue:
        for name, generator in named_generators.items():
            h = compose(generator, g)
            if h not in words:
                words[h] = name if g == identity else f"{name}*{words[g]}"
                queue.append(h)
    return words


def cycles(g):
    unseen = set(range(len(g)))
    while unseen:
        point = min(unseen)
        cycle = []
        while point in unseen:
            unseen.remove(point)
            cycle.append(point)
            point = g[point]
        yield cycle


def prime_cyclic_subgroups(group, identity):
    catalog = {}
    for g in group:
        if g == identity:
            continue
        powers = [g]
        h = compose(g, g)
        while h != identity:
            powers.append(h)
            h = compose(g, h)
        p = len(powers) + 1
        if all(p % d for d in range(2, 1 + isqrt(p))):
            catalog.setdefault(frozenset(powers), g)
    return catalog


def fixed_by_size(g):
    coeff = [1] + [0] * len(g)
    for cycle in cycles(g):
        length = len(cycle)
        for size in range(len(g), length - 1, -1):
            coeff[size] += coeff[size - length]
    return coeff


def analyze(data, max_size=None):
    classes = data["classes"]
    labels = [entry["label"] for entry in classes]
    n = len(labels)
    identity = tuple(range(n))
    generators = {key: tuple(value) for key, value in data["generators"].items()}
    if len(set(labels)) != n or any(sorted(g) != list(identity) for g in generators.values()):
        raise ValueError("Require unique class labels and valid generator permutations")
    for g in generators.values():
        for i, j in enumerate(g):
            for entry in ("size", "order"):
                if classes[i].get(entry) != classes[j].get(entry):
                    raise ValueError("A generator moves a class to incompatible metadata")
    group = closure(generators, identity)
    if len(group) != data["expected_order"]:
        raise ValueError("Image order changed or action has a kernel")
    primes = prime_cyclic_subgroups(group, identity)
    orbit_data = []
    remaining = set(identity)
    while remaining:
        x = min(remaining)
        orbit = sorted({g[x] for g in group})
        remaining.difference_update(orbit)
        orbit_data.append({"classes": [labels[i] for i in orbit],
                           "point_stabilizer": [group[g] for g in group if g[x] == x]})
    order_histogram = Counter()
    bad_count = 0
    bad_by_size = [0] * (n + 1)
    for subgroup, g in primes.items():
        lengths = [len(c) for c in cycles(g)]
        order_histogram[f"p={len(subgroup)+1}, moved={sum(k for k in lengths if k > 1)}"] += 1
        coeff = fixed_by_size(g)
        bad_count += 1 << len(lengths)
        bad_by_size = [a + b for a, b in zip(bad_by_size, coeff)]
    counted = []
    witness = None
    multiplicity = 0
    # Complements have equal stabilizers. Exhausting through floor(n/2) suffices.
    limit = n // 2 if max_size is None else min(n // 2, max_size)
    for k in range(limit + 1):
        multiplicity = 0
        for points in combinations(identity, k):
            selected = frozenset(points)
            if all(any(g[x] not in selected for x in points) for g in primes.values()):
                if witness is None:
                    witness = selected
                multiplicity += 1
        counted.append({"size": k, "tested": comb(n, k), "regular": multiplicity})
        if witness is not None:
            break
    result = {
        "group": data["group"], "provenance": data["provenance"],
        "image_order": len(group), "orbits": orbit_data,
        "prime_order_subgroups": dict(sorted(order_histogram.items())),
        "motion": {"sum_fixed": bad_count, "subsets": 1 << n,
                   "guaranteed_size": next((k for k, v in enumerate(bad_by_size)
                                            if v < comb(n, k)), None)},
        "layers": counted,
        "status": ("witness" if witness is not None else "no_regular_set"
                   if limit == n // 2 else "search_capped")
    }
    if witness is not None:
        result["minimum"] = len(witness)
        result["witness"] = [labels[i] for i in sorted(witness)]
        result["exclusions"] = []
        for g in group:
            if g == identity:
                continue
            x = next(i for i in sorted(witness) if g[i] not in witness)
            result["exclusions"].append({"word": group[g], "selected": labels[x],
                                         "excluded_image": labels[g[x]]})
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", type=Path)
    parser.add_argument("--max-size", type=int)
    args = parser.parse_args()
    if args.max_size is not None and args.max_size < 0:
        parser.error("--max-size must be nonnegative")
    print(json.dumps(analyze(json.loads(args.action.read_text()), args.max_size), indent=2))
