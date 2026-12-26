"""Expose r pairs in the remaining E=1 projection shapes."""
import sys
from pathlib import Path
if str(Path(__file__).resolve().parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent))

import json

from check_exception_v01 import add_path, collision, verify


def check_shape(name, edges, singleton_rows, needs_p_leaf_path):
    if needs_p_leaf_path:
        edges = add_path(edges, 0)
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
        open_rows = sorted(set(range(len(edges))) - {row for block in r_blocks for row in block})
        if not open_rows or len(steps) == 4:
            leaves.append({
                "steps": steps,
                "result": "open" if open_rows else "resolved_local_board",
                "projection_rows": edges,
                "known_r_blocks": r_blocks,
                "unpaired_rows": open_rows,
            })
            return
        anchor, *other_rows = open_rows
        for partner in other_rows:
            visit(edges, [*r_blocks, (anchor, partner)], [*steps, [anchor, partner]])
        for side in (0, 1):
            partner = len(edges)
            visit(
                add_path(edges, side),
                [*r_blocks, (anchor, partner)],
                [*steps, [anchor, partner, "fresh", side]],
            )

    visit(edges, [(row,) for row in singleton_rows], [])
    return {"shape": name, "leaves": leaves}


def main():
    tree_short = [(0, 0), (0, 1), (0, 2), (1, 2)]
    tree_long = [*tree_short, (1, 3)]
    cycle = [(0, 0), (0, 0), (0, 1)]
    fixtures = [
        ("tree_112", tree_short, (2, 3), False),
        ("tree_113_D_short", tree_long, (0, 2, 3), True),
        ("tree_113_D_long", tree_long, (2, 3, 4), True),
        ("cycle_D_stub", cycle, (0, 1, 2), True),
        ("cycle_D_external_p", add_path(cycle, 0), (0, 1, 3), False),
        ("cycle_D_external_q", add_path(cycle, 1), (0, 1, 3), True),
    ]
    print(json.dumps([check_shape(*arguments) for arguments in fixtures], indent=2))


if __name__ == "__main__":
    main()
