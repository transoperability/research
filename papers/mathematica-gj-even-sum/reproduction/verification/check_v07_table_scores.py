"""Recheck the nine local layouts of v07 §3.4 by scoring full queries."""

from itertools import product
import json


# For the direct layouts, the last pair gives the two singleton rows.
DIRECT = (
    ("RZ, D at Z end", "00 10 11 21", (1, 3)),
    ("RRZ", "00 10 11 21 22", (0, 2)),
    ("arms 113, D at long end", "00 01 02 12 13 24 34", (2, 4)),
)

# Other layouts specify every displayed candidate for the mate of e.
PAIRED = (
    ("RZ, D at R end", "00 10 11 21", (0, 1), 0, 2, (3,)),
    ("arms 112", "00 01 02 12", (2, 3), 3, 0, (1,)),
    ("arms 113, D at short end", "00 01 02 12 13 24 34", (0, 2, 3), 0, 5, (1, 4, 6)),
    ("parallel, D at arm end", "00 00 01 12 22", (0, 1, 2), 2, 3, (4,)),
    ("parallel, D at outer p leaf", "00 00 01 12 22", (0, 1, 3), 3, 2, (4,)),
    ("parallel, D at outer q leaf", "00 00 01 12 13 24 34", (0, 1, 3), 3, 5, (2, 4, 6)),
)


def score(secret, board):
    return tuple(sum(a == b for a, b in zip(secret, query)) for query in board)


def collision(pairs, left_rows, right_rows):
    # Give irrelevant rows fresh r labels. Only the two named r colours
    # occur in either secret; all other r equalities are immaterial.
    board = tuple(
        (int(p), int(q), "c" if i in left_rows else "s" if i in right_rows else str(i))
        for i, (p, q) in enumerate(pairs)
    )
    colours = tuple(sorted({-1, *(query[i] for query in board)}) for i in range(2))
    left = {score((p, q, "c"), board): (p, q, "c") for p, q in product(*colours)}
    for p, q in product(*colours):
        right = (p, q, "s")
        response = score(right, board)
        if response in left:
            # Vary the r colour on a used row without changing p or q.
            # The exhibited collision must depend on that row's r match.
            row = left_rows[0]
            altered = list(board)
            altered[row] = (*board[row][:2], "fresh")
            assert score(left[response], altered) != score(right, altered)
            return {"secrets": [left[response], right], "response": response}
    raise AssertionError((pairs, left_rows, right_rows))


def main():
    results = []
    for name, encoded, (first, second) in DIRECT:
        results.append({
            "layout": name,
            "branch": "direct",
            **collision(encoded.split(), (first,), (second,)),
        })

    for name, encoded, singletons, d, e, mates in PAIRED:
        pairs = encoded.split()
        assert d in singletons and e not in singletons
        assert set(mates) == set(range(len(pairs))) - set(singletons) - {e}
        for f in mates:
            results.append({
                "layout": name,
                "branch": f"internal mate {f}",
                **collision(pairs, (e, f), (d,)),
            })
        for leaves_on, outer in (("p", ["87", "97"]), ("q", ["78", "79"])):
            for mate_index in range(2):
                f = len(pairs) + mate_index
                results.append({
                    "layout": name,
                    "branch": f"external {leaves_on} leaves, edge {mate_index}",
                    **collision(pairs + outer, (e, f), (d,)),
                })
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
