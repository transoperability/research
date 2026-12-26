#!/usr/bin/env python3
"""Standalone direct checker for the explicit (4, 18, 30) most-perfect magic box.

Reads data/witness_4_18_30.csv directly (without using any construction formula)
and checks Bhargava's definition across every cell, toroidal 2x2 face, toroidal
2x2x2 sub-cube, half-shift antipodal pair, orthogonal line, and great pandiagonal.

Flags:
  --negative   Swap (0,0,0) and (0,1,0) in memory and verify the checker fails (exit 1).
  [csv_path]   Optional path to witness CSV (defaults to data/witness_4_18_30.csv).
  Unknown --* flags exit with code 2.
"""

import csv
import itertools
import math
import pathlib
import sys


def load_box(csv_path):
    dims = (4, 18, 30)
    box = [[[None for _ in range(dims[2])] for _ in range(dims[1])] for _ in range(dims[0])]
    count = 0
    with open(csv_path, "r", encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        for row in reader:
            i, j, k, v = int(row["i"]), int(row["j"]), int(row["k"]), int(row["value"])
            if not (0 <= i < 4 and 0 <= j < 18 and 0 <= k < 30):
                raise ValueError(f"Index out of range: {(i, j, k)}")
            if box[i][j][k] is not None:
                raise ValueError(f"Duplicate coordinate: {(i, j, k)}")
            box[i][j][k] = v
            count += 1
    if count != 2160:
        raise ValueError(f"Expected 2160 entries, got {count}")
    return box


def main():
    default_path = pathlib.Path(__file__).resolve().parent.parent / "data" / "witness_4_18_30.csv"
    negative = False
    csv_path = default_path
    path_given = False

    for arg in sys.argv[1:]:
        if arg == "--negative":
            negative = True
        elif arg.startswith("-"):
            print(f"ERROR: unknown flag: {arg}", file=sys.stderr)
            raise SystemExit(2)
        else:
            if path_given:
                print(f"ERROR: unexpected extra argument: {arg}", file=sys.stderr)
                raise SystemExit(2)
            csv_path = pathlib.Path(arg)
            path_given = True

    box = load_box(csv_path)
    if negative:
        box[0][0][0], box[0][1][0] = box[0][1][0], box[0][0][0]

    k0, k1, k2 = 4, 18, 30
    n = k0 * k1 * k2
    target_pair = n + 1
    target_face = 2 * target_pair
    target_cube = 4 * target_pair

    vals = [box[i][j][k] for i in range(k0) for j in range(k1) for k in range(k2)]
    if sorted(vals) != list(range(1, n + 1)):
        raise SystemExit("FAIL: entries are not a permutation of 1..2160")
    total_sum = sum(vals)

    faces_checked = 0
    cubes_checked = 0
    antipodal_checked = 0
    for i, j, k in itertools.product(range(k0), range(k1), range(k2)):
        ni, nj, nk = (i + 1) % k0, (j + 1) % k1, (k + 1) % k2
        f_ij = box[i][j][k] + box[ni][j][k] + box[i][nj][k] + box[ni][nj][k]
        f_ik = box[i][j][k] + box[ni][j][k] + box[i][j][nk] + box[ni][j][nk]
        f_jk = box[i][j][k] + box[i][nj][k] + box[i][j][nk] + box[i][nj][nk]
        if f_ij != target_face or f_ik != target_face or f_jk != target_face:
            raise SystemExit(f"FAIL: 2x2 face at {(i, j, k)} sums={(f_ij, f_ik, f_jk)}")
        faces_checked += 3

        cube = sum(box[a][b][c] for a in (i, ni) for b in (j, nj) for c in (k, nk))
        if cube != target_cube:
            raise SystemExit(f"FAIL: 2x2x2 cube at {(i, j, k)} sum={cube}")
        cubes_checked += 1

        ant = box[i][j][k] + box[(i + k0 // 2) % k0][(j + k1 // 2) % k1][(k + k2 // 2) % k2]
        if ant != target_pair:
            raise SystemExit(f"FAIL: antipodal pair at {(i, j, k)} sum={ant}")
        antipodal_checked += 1

    lines_checked = 0
    for j, k in itertools.product(range(k1), range(k2)):
        if sum(box[i][j][k] for i in range(k0)) != (k0 * target_pair) // 2:
            raise SystemExit(f"FAIL: axis-0 line at {(j, k)}")
        lines_checked += 1
    for i, k in itertools.product(range(k0), range(k2)):
        if sum(box[i][j][k] for j in range(k1)) != (k1 * target_pair) // 2:
            raise SystemExit(f"FAIL: axis-1 line at {(i, k)}")
        lines_checked += 1
    for i, j in itertools.product(range(k0), range(k1)):
        if sum(box[i][j][k] for k in range(k2)) != (k2 * target_pair) // 2:
            raise SystemExit(f"FAIL: axis-2 line at {(i, j)}")
        lines_checked += 1

    # All great pandiagonals: directions (1, s1, s2) with s1, s2 in {-1, +1}; period lcm(4,18,30)=180
    period = math.lcm(k0, k1, k2)
    target_diag = (period * target_pair) // 2
    pandiags_checked = 0
    for s1, s2 in itertools.product((-1, 1), (-1, 1)):
        seen = set()
        for start in itertools.product(range(k0), range(k1), range(k2)):
            if start in seen:
                continue
            pts = [((start[0] + t) % k0, (start[1] + s1 * t) % k1, (start[2] + s2 * t) % k2)
                   for t in range(period)]
            seen.update(pts)
            s = sum(box[a][b][c] for a, b, c in pts)
            if s != target_diag:
                raise SystemExit(f"FAIL: pandiagonal dir=(1,{s1},{s2}) start={start} sum={s}")
            pandiags_checked += 1

    print(
        f"DIRECT_WITNESS_CHECK_PASS: file={csv_path.name} perm=1..{n} sum={total_sum} "
        f"faces_2x2={faces_checked} cubes_2x2x2={cubes_checked} antipodal={antipodal_checked} "
        f"lines={lines_checked} pandiags_L{period}={pandiags_checked}"
    )


if __name__ == "__main__":
    main()
