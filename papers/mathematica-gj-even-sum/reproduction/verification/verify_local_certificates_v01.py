"""Check branch coverage and replay 41 local collisions without the search code."""
import sys
from pathlib import Path
if str(Path(__file__).resolve().parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent))

from collections import Counter
from copy import deepcopy
from itertools import combinations
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
PATH4 = ((0, 0), (1, 0), (1, 1), (2, 1))
PATH5 = (*PATH4, (2, 2))
FORK4 = ((0, 0), (0, 1), (0, 2), (1, 2))
FORK5 = (*FORK4, (1, 3))
PARALLEL = ((0, 0), (0, 0), (0, 1))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def add_two_edges(edges, leaf_side):
    p_max = max(p for p, _ in edges)
    q_max = max(q for _, q in edges)
    fresh = (p_max + 1, q_max + 1)
    second = (fresh[0] + (leaf_side == 0), fresh[1] + (leaf_side == 1))
    return (*edges, fresh, second)


def check_shape(leaves, initial_edges, singletons, first_anchor=None):
    certificates = {}
    for item in leaves:
        steps = tuple(tuple(step) for step in item["steps"])
        require(steps not in certificates, "duplicate path")
        certificates[steps] = item
    ancestors = {steps[:length] for steps in certificates for length in range(len(steps))}
    require(not ancestors.intersection(certificates), "an internal node is also a leaf")
    seen = set()
    depth = Counter()

    def visit(edges, blocks, steps):
        if steps in certificates:
            item = certificates[steps]
            require(item["result"] == "collision", "leaf has no collision")
            require(edges == tuple(map(tuple, item["projection_rows"])), "wrong row projection")
            require(blocks == tuple(map(tuple, item["known_r_blocks"])), "wrong colour blocks")
            p_max = max(p for p, _ in edges) + 1
            q_max = max(q for _, q in edges) + 1
            first, second = item["collision"]
            require(first != second, "identical secrets")
            replies = []
            for p, q, r in (first, second):
                require(0 <= p <= p_max and 0 <= q <= q_max and 0 <= r < len(blocks),
                        "illegal secret")
                replies.append(tuple(
                    sum((p == a, q == b, row in blocks[r]))
                    for row, (a, b) in enumerate(edges)
                ))
            require(replies[0] == replies[1] == tuple(item["reply"]), "collision answer mismatch")
            depth[len(steps)] += 1
            seen.add(steps)
            return

        require(steps in ancestors, "missing branch")
        free = set(range(len(edges))) - {row for block in blocks for row in block}
        require(free, "no colour can be exposed")
        anchor = first_anchor if not steps and first_anchor is not None else min(free)
        require(anchor in free, "anchor already assigned")
        for partner in sorted(free - {anchor}):
            pair = (anchor, partner)
            visit(edges, (*blocks, pair), (*steps, pair))
        for side in (0, 1):
            partner = len(edges)
            visit(
                add_two_edges(edges, side),
                (*blocks, (anchor, partner)),
                (*steps, (anchor, partner, "fresh", side)),
            )

    visit(initial_edges, tuple((row,) for row in singletons), ())
    require(seen == certificates.keys(), "extra branches")
    return dict(sorted(depth.items()))


def check_all(exception, triple):
    exception_roots = {
        (4, 0): (PATH4, (0, 1), 2),
        (4, 3): (PATH4, (3, 1), 2),
        (5, 0): (PATH5, (0, 1, 2), 3),
    }
    triple_roots = {
        "tree_112": (FORK4, (2, 3)),
        "tree_113_D_short": (add_two_edges(FORK5, 0), (0, 2, 3)),
        "tree_113_D_long": (add_two_edges(FORK5, 0), (2, 3, 4)),
        "cycle_D_stub": (add_two_edges(PARALLEL, 0), (0, 1, 2)),
        "cycle_D_external_p": (add_two_edges(PARALLEL, 0), (0, 1, 3)),
        "cycle_D_external_q": (add_two_edges(add_two_edges(PARALLEL, 1), 0), (0, 1, 3)),
    }
    counts = {}
    require(len(exception) == len(exception_roots), "wrong E=0 roots")
    for record in exception:
        key = record["length"], record["row_with_two_singletons"]
        require(key in exception_roots, "unexpected E=0 root")
        counts[f"E0_{key[0]}_{key[1]}"] = check_shape(record["leaves"], *exception_roots.pop(key))
    require(len(triple) == len(triple_roots), "wrong E=1 roots")
    for record in triple:
        key = record["shape"]
        require(key in triple_roots, "unexpected E=1 root")
        counts[key] = check_shape(record["leaves"], *triple_roots.pop(key))
    return counts


def check_mutations(exception, triple):
    removed = deepcopy(exception)
    removed[0]["leaves"].pop()
    changed = deepcopy(triple)
    leaf = changed[0]["leaves"][0]
    p_values = 2 + max(p for p, _ in leaf["projection_rows"])
    leaf["collision"][0][0] = (leaf["collision"][0][0] + 1) % p_values
    mutations = {
        "deleted_leaf": (removed, triple),
        "changed_secret": (exception, changed),
    }
    decisions = {}
    for label, data in mutations.items():
        try:
            check_all(*data)
        except ValueError as exc:
            decisions[label] = str(exc)
        else:
            raise ValueError(f"mutation passed: {label}")
    return decisions


def main():
    exception = json.loads((HERE / "exception_v01.json").read_text())
    triple = json.loads((HERE / "triple_v01.json").read_text())
    counts = check_all(exception, triple)
    print(json.dumps({
        "roots": len(counts),
        "witnesses": sum(sum(leaves.values()) for leaves in counts.values()),
        "exposures_by_root": counts,
        "negative_controls": check_mutations(exception, triple),
    }, indent=2))


if __name__ == "__main__":
    main()
