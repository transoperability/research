"""Replay the explicit boards and their controls from the even-sum note."""
import sys
from pathlib import Path
if str(Path(__file__).resolve().parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent))

import json
from math import prod
from pathlib import Path
import contextlib
import io
import sys

from check_boundary_v02 import measure, main as boundary_main
from check_projection_v01 import reply


WITNESSES = {
    (6, 6, 10): "000 010 011 101 022 233 344 435 246 357 458",
    (6, 7, 9): "000 111 222 133 332 444 445 416 251 530 207",
    (6, 8, 8): "000 100 101 202 113 324 333 444 255 466 467",
    (7, 7, 8): "000 111 122 233 344 425 530 254 062 216 157",
}


def require(condition, label):
    if not condition:
        raise ValueError(label)


def main():
    for dims, encoded in WITNESSES.items():
        board = [tuple(map(int, row)) for row in encoded.split()]
        require(len(set(board)) == 11 and all(
            0 <= colour < bound for row in board for colour, bound in zip(row, dims)
        ), (dims, "legal questions"))
        records, collisions = measure(board, dims)
        require((records, collisions) == (prod(dims), 0), (dims, "resolving"))
        print(f"{dims}: 11 questions, {records} distinct replies, zero collisions")

    here = Path(__file__).resolve().parent
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        boundary_main()
    replay = buf.getvalue()
    boundary = json.loads(replay)
    require(boundary == json.loads((here.parent / "raw/boundary_v02.json").read_text()),
            "archived boundary replay")
    require([(row["distinct_records"], row["colliding_pairs"]) for row in boundary["extensions"]]
            == [(1116, 18), (1132, 3), (1132, 3)], "specific extension failures")
    print("Strategy 3 and three extensions: archived output reproduced")

    first, second = (0, 1, 0), (1, 0, 0)
    base = [(0, 0, 0), (2, 2, 1)]
    extended = [*base, (0, 0, 1)]
    require(reply(extended, first) == reply(extended, second) == (2, 0, 1),
            "an outside occurrence may preserve a collision")
    fresh = (1, 2, 1)
    require(reply(base[:1], first) == reply(base[:1], second) == (2,) and
            all(new_colour != old_colour for new_colour, old_colour in zip(fresh, base[0])) and
            (reply([fresh], first), reply([fresh], second)) == ((0,), (1,)),
            "freshness alone may fail")

    first, second = (2, 0, 2), (0, 1, 1)
    core = [(0, 0, 0), (1, 0, 1), (1, 1, 2), (2, 1, 3)]
    require(reply([*core, (3, 3, 4)], first) == reply([*core, (3, 3, 4)], second)
            == (1, 1, 1, 1, 0), "two-peg witness on original board")
    replacement = [*core, (3, 3, 2)]
    require((reply(replacement, first), reply(replacement, second))
            == ((1, 1, 1, 1, 1), (1, 1, 1, 1, 0)), "two-peg witness on modified board")
    print("All three witness-persistence controls passed")


if __name__ == "__main__":
    main()
