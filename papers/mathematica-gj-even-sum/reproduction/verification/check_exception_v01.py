"""Check finite local completions of the exceptional E=0 paths."""

from itertools import combinations, product
import json


def supports(edges, side):
    colours = 1 + max(edge[side] for edge in edges)
    masks = [0] * (colours + 1)  # last colour is unused
    for row, edge in enumerate(edges):
        masks[edge[side]] |= 1 << (2 * row)
    return masks


def collision(edges, r_blocks):
    p_masks, q_masks = (supports(edges, side) for side in (0, 1))
    sums = {}
    for p, q, r in product(range(len(p_masks)), range(len(q_masks)), range(len(r_blocks))):
        r_value = sum(1 << (2 * row) for row in r_blocks[r])
        answer = p_masks[p] + q_masks[q] + r_value
        if answer in sums:
            return sums[answer], (p, q, r)
        sums[answer] = (p, q, r)
    return None


def verify(edges, r_blocks, pair):
    def answers(secret):
        p, q, r = secret
        return tuple(
            (p == edge[0]) + (q == edge[1]) + (row in r_blocks[r])
            for row, edge in enumerate(edges)
        )

    first, second = pair
    assert first != second and answers(first) == answers(second)
    return answers(first)


def add_path(edges, leaf_side):
    p = 1 + max(edge[0] for edge in edges)
    q = 1 + max(edge[1] for edge in edges)
    same = [(p, q), (p + 1, q)] if leaf_side == 0 else [(p, q), (p, q + 1)]
    return [*edges, *same]


def check_shape(length, d_row, max_depth):
    if length == 4:
        edges = [(0, 0), (1, 0), (1, 1), (2, 1)]
        r_singletons = [(d_row,), (1,)]
        z_row = 2
    else:
        edges = [(0, 0), (1, 0), (1, 1), (2, 1), (2, 2)]
        r_singletons = [(d_row,), (1,), (2,)]
        z_row = 3
    leaves = []

    def visit(edges, r_blocks, steps):
        pair = collision(edges, r_blocks)
        if pair is not None:
            leaves.append({
                "steps": steps,
                "result": "collision",
                "projection_rows": edges,
                "known_r_blocks": r_blocks,
                "collision": pair,
                "reply": verify(edges, r_blocks, pair),
            })
            return
        open_rows = set(range(len(edges))) - {row for block in r_blocks for row in block}
        if not open_rows or len(steps) == max_depth:
            leaves.append({
                "steps": steps,
                "result": "open" if open_rows else "resolved_local_board",
                "projection_rows": edges,
                "known_r_blocks": r_blocks,
                "unpaired_rows": sorted(open_rows),
            })
            return
        anchor = z_row if not steps else min(open_rows)
        for partner in sorted(open_rows - {anchor}):
            visit(edges, [*r_blocks, (anchor, partner)], [*steps, [anchor, partner]])
        for side in (0, 1):
            partner = len(edges)
            visit(
                add_path(edges, side),
                [*r_blocks, (anchor, partner)],
                [*steps, [anchor, partner, "fresh", side]],
            )

    visit(edges, r_singletons, [])
    return {
        "length": length,
        "row_with_two_singletons": d_row,
        "leaves": leaves,
    }


def main():
    print(json.dumps([
        check_shape(length, d, 6)
        for length, d in ((4, 0), (4, 3), (5, 0))
    ], indent=2))


if __name__ == "__main__":
    main()
