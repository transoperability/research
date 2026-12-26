"""Exact local collision tests and independent small-board enumeration.

The two coordinates with missing colours are p and q. Coordinates in the
enumeration and in the witness output are always ordered (p, q, r).
"""

import argparse
from collections import Counter, defaultdict
from itertools import combinations, product
import json
from pathlib import Path


def reply(questions, secret):
    return tuple(sum(a == b for a, b in zip(row, secret)) for row in questions)


def masks(column):
    supports = [0] * (max(column) + 1)
    for row, colour in enumerate(column):
        supports[colour] |= 1 << (2 * row)
    return tuple(supports)


def exact_components(questions, dims):
    table = {}
    for secret in product(*(range(n) for n in dims)):
        signature = reply(questions, secret)
        if signature in table:
            return len(table), (table[signature], secret)
        table[signature] = secret
    return len(table), None


def check_templates():
    # Labels from p and q are independent. A final unused value is legal on each.
    # The two tests of the triple include the alternating orientation in a cycle.
    templates = [
        ("one_edge", [(0, 0)], (0, 1, 0), (1, 0, 0)),
        ("parallel_two", [(0, 0), (0, 0)], (0, 1, 0), (1, 0, 0)),
        (
            "three_internal_cycle",
            [(0, 0), (0, 1), (1, 1), (1, 0)],
            (0, 2, 2), (2, 1, 0),
        ),
        (
            "three_internal_path",
            [(0, 0), (1, 0), (1, 1), (2, 1), (2, 2)],
            (1, 3, 3), (3, 1, 1),
        ),
        (
            "four_edge_path",
            [(0, 0), (1, 0), (1, 1), (2, 1)],
            (2, 0, 2), (0, 1, 1),
        ),
        (
            "two_three_edge_paths",
            [(0, 0), (1, 0), (1, 1), (2, 2), (3, 2), (3, 3)],
            (1, 3, 4), (3, 1, 1),
        ),
    ]
    result = {}
    for name, edges, first, second in templates:
        questions = [(*edge, row) for row, edge in enumerate(edges)]
        # Append one row using fresh colours. None of the collision colours
        # appear there, including the unused colours in the relevant identities.
        fresh = tuple(
            max(*(q[i] for q in questions), first[i], second[i]) + 1
            for i in range(3)
        )
        questions.append(fresh)
        assert first != second
        signature = reply(questions, first)
        assert signature == reply(questions, second), name
        # Change the r colour of the first secret to a fresh legal colour.
        assert reply(questions, (*first[:2], fresh[2])) != signature, name
        result[name] = {
            "questions": questions,
            "collision": [first, second],
            "reply": signature,
        }
    return result


def partitions_by_pivot(m):
    """Partition row labels by taking the block of the least remaining label."""
    def generate(remaining):
        if not remaining:
            yield ()
            return
        pivot, *rest = sorted(remaining)
        for size in (1, 2, 3):
            for others in combinations(rest, size - 1):
                block = (pivot, *others)
                for tail in generate(remaining.difference(block)):
                    yield (block, *tail)

    by_count = defaultdict(list)
    for blocks in generate(set(range(m))):
        sizes = tuple(len(block) for block in blocks)
        extra = sizes.count(3)
        if extra > 1:
            continue
        column = [0] * m
        singletons = 0
        for colour, block in enumerate(blocks):
            for row in block:
                column[row] = colour
            if len(block) == 1:
                singletons |= 1 << block[0]
        by_count[len(blocks)].append(
            (tuple(column), masks(column), tuple(sorted(sizes)), extra, singletons)
        )
    return by_count


def component_lengths(p, q):
    edge_sets = defaultdict(set)
    for row, (a, b) in enumerate(zip(p, q)):
        edge_sets[0, a].add(row)
        edge_sets[1, b].add(row)
    unseen = set(range(len(p)))
    sizes = []
    while unseen:
        pending = {unseen.pop()}
        visited = set()
        while pending:
            row = pending.pop()
            visited.add(row)
            pending.update((edge_sets[0, p[row]] | edge_sets[1, q[row]]) - visited)
        unseen.difference_update(visited)
        sizes.append(len(visited))
    return tuple(sorted(sizes))


def enumerate_boards(m):
    by_count = partitions_by_pivot(m)
    records = []
    for nr in range(1, m + 1):
        r_shapes = {}
        for record in by_count[nr]:
            r_shapes.setdefault(record[2], record)
        for used_p in range(1, m + 1):
            used_q = 2 * m - nr - used_p
            if not used_p <= used_q <= m:
                continue
            dims = (used_p + 1, used_q + 1, nr)
            counters = Counter()
            first_witnesses = {}
            projection_survivor = None
            for r, rm, _, re, rs in r_shapes.values():
                for p, pm, _, pe, ps in by_count[used_p]:
                    if re + pe > 1:
                        continue
                    for q, qm, _, qe, qs in by_count[used_q]:
                        extra = pe + qe + re
                        if extra > 1:
                            continue
                        counters["raw_E" + str(extra)] += 1
                        full = (1 << m) - 1
                        multiple = (ps & qs) | (ps & rs) | (qs & rs)
                        empty = full ^ (ps | qs | rs)
                        if extra == 0 and not multiple and not empty:
                            shape = "E0_one_each"
                        elif not ps & qs and multiple.bit_count() == 1:
                            if extra == 0 and empty.bit_count() == 1:
                                shape = "E0_double_and_zero"
                            elif extra == 1 and not empty:
                                shape = "E1_double"
                            else:
                                shape = "other"
                        else:
                            shape = "other"
                        counters[shape] += 1
                        pm0, qm0 = (*pm, 0), (*qm, 0)
                        if all(
                            len({a + b for a in first for b in second})
                            == len(first) * len(second)
                            for first, second in ((pm0, qm0), (pm0, rm), (qm0, rm))
                        ):
                            counters[shape + "_projections"] += 1
                            if projection_survivor is None and sorted(dims) == [5, 5, 6]:
                                questions = tuple(zip(p, q, r))
                                _, collision = exact_components(questions, dims)
                                projection_survivor = {
                                    "questions": questions,
                                    "collision": collision,
                                    "reply": reply(questions, collision[0]) if collision else None,
                                }
                        replies = {a + b + c for a in pm0 for b in qm0 for c in rm}
                        if len(replies) != dims[0] * dims[1] * dims[2]:
                            continue
                        questions = tuple(zip(p, q, r))
                        count, collision = exact_components(questions, dims)
                        assert count == len(replies) and collision is None
                        counters[shape + "_resolving"] += 1
                        # Direct injectivity, rather than the proof's structural
                        # filters, decides which normalized inputs resolve.
                        assert shape != "other", (dims, questions)
                        structural = {
                            "questions": questions,
                            "r_singletons": rs.bit_count(),
                            "component_lengths": component_lengths(p, q),
                        }
                        if shape == "E0_one_each":
                            assert rs.bit_count() <= 1, (dims, questions)
                            expected_components = (2,) * ((m - 3 * rs.bit_count()) // 2)
                            expected_components += (3,) * rs.bit_count()
                            assert structural["component_lengths"] == expected_components
                        first_witnesses.setdefault(shape, structural)
            if counters:
                records.append({
                    "dimensions_p_q_r": dims,
                    "counts": counters,
                    "first_witnesses": first_witnesses,
                    "projection_survivor": projection_survivor,
                })
    return records


def check_peer(root):
    path = root / "verification/audit_inputs/nofwd_controls_m7.json"
    result = {}
    for item in json.loads(path.read_text()):
        if "queries" not in item:
            continue
        questions, dims = item["queries"], item["dims"]
        count, collision = exact_components(questions, dims)
        assert count == dims[0] * dims[1] * dims[2] and collision is None
        columns = tuple(zip(*questions))
        misses = tuple(n - len(set(col)) for n, col in zip(dims, columns))
        assert misses.count(1) == item["positions_with_unused"]
        extra = sum(max(0, k - 2) for col in columns for k in Counter(col).values())
        record = {"secrets": count, "missing": misses, "E": extra}
        if misses.count(1) == 2:
            p, q = (col for col, miss in zip(columns, misses) if miss)
            r = columns[misses.index(0)]
            record["component_lengths"] = component_lengths(p, q)
            record["r_singletons"] = sum(n == 1 for n in Counter(r).values())
            record["singleton_counts_by_row"] = [
                sum(col.count(c) == 1 for col, c in zip(columns, row))
                for row in questions
            ]
            assert record["component_lengths"] == (2, 2, 3)
            assert record["singleton_counts_by_row"] == [1] * len(questions)
        result[",".join(map(str, dims))] = record
    assert set(result) == {"4,4,8", "4,5,7"}
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", type=Path, default=Path(__file__).resolve().parent.parent)
    args = parser.parse_args()
    print(json.dumps({
        "local_collisions": check_templates(),
        "peer_controls": check_peer(args.root),
        "enumeration": {m: enumerate_boards(m) for m in (5, 6, 7)},
    }, indent=2))


if __name__ == "__main__":
    main()
