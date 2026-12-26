"""Append isolated-origin shell consequences to the original 50+57 instance."""

from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "base.opb"
ROOMS = range(1024)
EVEN = [x for x in ROOMS if x.bit_count() % 2 == 0]
PAIRS = list(combinations(range(10), 2))
WORD_PAIRS = [(1 << i) + (1 << j) for i, j in PAIRS]
TRIPLES = [x for x in ROOMS if x.bit_count() == 3]
QUARTICS = [x for x in ROOMS if x.bit_count() == 4]
TERM = re.compile(r"([+-]?\d+)\s+x(\d+)")
ROW = re.compile(r"(.+?)\s*(>=|<=|=)\s*(-?\d+)\s*;")


def vars_for(x):
    return range(1025 + 3 * EVEN.index(x), 1028 + 3 * EVEN.index(x))


def terms(words, coefficient=1):
    return [(coefficient, word + 1) for word in words]


def row(terms, operator, rhs):
    return " ".join(f"{a:+d} x{i}" for a, i in terms) + f" {operator} {rhs} ;"


def verify_source(lines):
    normalized = set()
    for line in lines:
        match = ROW.fullmatch(line)
        assert match
        lhs, op, rhs = match.groups()
        ts = [(int(a), int(v)) for a, v in TERM.findall(lhs)]
        assert len(ts) == lhs.count("x")
        normalized.add((tuple(sorted(ts)), op, int(rhs)))

    def has(ts, op, rhs):
        assert (tuple(sorted(ts)), op, rhs) in normalized

    for x in ROOMS:
        has(terms([x] + [x ^ (1 << j) for j in range(10)]), ">=", 1)
    has(terms(EVEN), "=", 50)
    has(terms([y for y in ROOMS if y.bit_count() % 2]), "=", 57)
    has([(1, v) for v in range(1025, 2561)], "=", 3)
    for x in WORD_PAIRS:
        local = [x ^ (1 << j) for j in range(10)]
        local += [x ^ (1 << i) ^ (1 << j) for i, j in PAIRS]
        has(terms(local) + [(6, x + 1)] + [(-1, v) for v in vars_for(x)], ">=", 6)
        has(terms(local, -1) + [(49, x + 1)] + [(1, v) for v in vars_for(x)], ">=", -6)


def local_rows(total, force_triple):
    added = [row([(1, x + 1)], "=", 0) for x in ROOMS if x.bit_count() in (1, 2)]
    if force_triple:
        added.append(row([(1, 8)], "=", 1))
    shell_slack = [(1, v) for x in WORD_PAIRS for v in vars_for(x)]
    added.append(row(shell_slack, "=", total))
    added.append(row(terms(TRIPLES) + terms(QUARTICS, 2), "=", 75 + total // 3))
    for i in range(10):
        bit = 1 << i
        t = [x for x in TRIPLES if x & bit]
        q = [x for x in QUARTICS if x & bit]
        slack = [v for x in WORD_PAIRS if x & bit for v in vars_for(x)]
        added.extend([
            row(terms(t), ">=", 5),
            row(terms(t) + [(-1, v) for v in slack], "<=", 9),
            row(terms(t, 2) + terms(q, 3) + [(-1, v) for v in slack], "=", 45),
        ])
        if total == 0:
            higher = 3073 + i
            added.append(row(terms(t) + [(-3, higher)], "=", 6))
            added.append(row(terms(q) + [(2, higher)], "=", 11))
    if total == 0:
        many = [(1, 3073 + i) for i in range(10)]
        added.extend([row(many, ">=", 1), row(many, "<=", 3)])
    return added


def canonical(pattern):
    vertices = sorted(set().union(*(set(edge) for edge in pattern)))
    vmap = {v: i for i, v in enumerate(vertices)}
    edges = [(vmap[i], vmap[j]) for i, j in pattern]
    return min(tuple(sorted(tuple(sorted((p[i], p[j]))) for i, j in edges))
               for p in permutations(range(len(vertices))))


def patterns():
    classes = Counter()
    # Relabel by first appearance before the factorial canonical step.
    labeled = Counter()
    for pattern in combinations_with_replacement(PAIRS, 3):
        seen = {}
        key = []
        for i, j in pattern:
            ids = [seen.setdefault(v, len(seen)) for v in (i, j)]
            key.append(tuple(sorted(ids)))
        labeled[tuple(key)] += 1
    for pattern, frequency in labeled.items():
        classes[canonical(pattern)] += frequency
    assert len(classes) == 8 and sum(classes.values()) == 16215
    return classes


def zero_pair_graphs():
    """Five coordinate orbits for pairs lying in two selected triples."""
    for lengths in ((9,), (3, 6), (4, 5), (3, 3, 3)):
        repeats = {(0, j) for j in range(1, 10)}
        i = 1
        for length in lengths:
            cycle = list(range(i, i + length))
            repeats.update(tuple(sorted((a, b))) for a, b in zip(cycle, cycle[1:] + cycle[:1]))
            i += length
        assert i == 10
        yield lengths, repeats
    yield (), {(i, j) for i, j in PAIRS if i < 3}


def save(path, original, added, variable_count):
    lines = [*original, *added]
    equality_count = sum(" = " in l and ">= " not in l and "<= " not in l for l in lines)
    header = f"* #variable= {variable_count} #constraint= {len(lines)} #equal= {equality_count} intsize= 8"
    path.write_text("\n".join([header, *lines, ""]))


def main(out):
    header, *lines = SOURCE.read_text().splitlines()
    assert "3072" in header and "7174" in header and len(lines) == 7174
    verify_source(lines)
    out.mkdir(parents=True, exist_ok=True)
    save(out / "shell0.opb", lines, local_rows(0, force_triple=True), 3082)
    save(out / "shell3.opb", lines, local_rows(3, force_triple=True), 3072)
    for k, (lengths, graph) in enumerate(zero_pair_graphs(), 1):
        shape = []
        for edge, bits in zip(PAIRS, WORD_PAIRS):
            t = 2 if edge in graph else 1
            shape.append(row(terms([x for x in TRIPLES if x & bits == bits]), "=", t))
            shape.append(row(terms([x for x in QUARTICS if x & bits == bits]), "=", 5 - t))
        save(out / f"shell0_shape{k}.opb", lines, local_rows(0, force_triple=False) + shape, 3082)
        print(f"zero shape{k} cycle_lengths={lengths} repeated_pairs={len(graph)}")
    for k, (pattern, count) in enumerate(sorted(patterns().items()), 1):
        multiplicity = Counter((1 << a) + (1 << b) for a, b in pattern)
        shape = [
            row([(1, v) for v in vars_for(x)], "=", multiplicity[x]) for x in WORD_PAIRS
        ]
        save(out / f"shell3_shape{k}.opb", lines, local_rows(3, force_triple=False) + shape, 3072)
        print(f"three shape{k} {pattern} labeled_assignments={count}")
    print("source audit PASS: 1,024 coverage rows, 2 parity rows, total slack and all 45 local bindings")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
