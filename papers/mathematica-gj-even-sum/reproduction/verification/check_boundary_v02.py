"""Replay Gledel–Jäger Strategy 3 and all three matched two-path extensions."""
import sys
from pathlib import Path
if str(Path(__file__).resolve().parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent))

from itertools import product
import json

from check_projection_v01 import component_lengths, reply


def measure(board, dims):
    records = {}
    collisions = 0
    for secret in product(*(range(n) for n in dims)):
        signature = reply(board, secret)
        previous, count = records.get(signature, (secret, 0))
        collisions += count
        records[signature] = (previous, count + 1)
    return len(records), collisions


def form_strategy(a):
    # Zero-based version of the source's Strategy 3, in p,q,r order.
    return [(i, i // 2, (i + 1) // 2) for i in range(2 * a - 1)]


def main():
    a = 6
    board = form_strategy(a)
    dims = (2 * a, a, a)
    base_records, base_collisions = measure(board, dims)
    assert base_records == 432 and base_collisions == 0
    q, r = tuple(zip(*board))[1:]
    assert component_lengths(q, r) == (11,)

    new_dims = (14, 9, 9)
    new_rows = [(6, 6), (7, 6), (8, 7), (8, 8)]
    extensions = []
    for partner in (1, 2, 3):
        leftover = tuple(i for i in range(1, 4) if i != partner)
        blocks = ((0, partner), leftover)
        extra = [(11 if i in blocks[0] else 12, *edge) for i, edge in enumerate(new_rows)]
        questions = [*board, *extra]
        records, collisions = measure(questions, new_dims)
        if partner == 1:
            # q-leaf pair 11 is the r-centre 6. On the original path, p=10
            # and q=5 are singletons in the same row, so use the r-leaf pair.
            first, second = (12, 5, 8), (10, 8, 8)
            kind = "same_side"
        else:
            sibling_of_r_partner = 8 if partner == 2 else 7
            first, second = (11, 7, sibling_of_r_partner), (13, 8, 6)
            kind = "mixed"
        assert first != second and all(
            0 <= item < n for secret in (first, second) for item, n in zip(secret, new_dims)
        )
        signature = reply(questions, first)
        assert signature == reply(questions, second), (partner, first, second)
        assert collisions > 0
        extensions.append({
            "pairing": blocks,
            "kind": kind,
            "distinct_records": records,
            "colliding_pairs": collisions,
            "witness": [first, second],
            "common_reply": signature,
            "added_questions": extra,
        })
    print(json.dumps({
        "strategy_3": {"dimensions": dims, "questions": board, "records": base_records},
        "extended_dimensions": new_dims,
        "extensions": extensions,
    }, indent=2))


if __name__ == "__main__":
    main()
