#!/usr/bin/env python3
"""Recalculate the certified packing cut and the cited Q9 covering cut."""
import csv
import re
from pathlib import Path
import sys


def main(output):
    here = Path(__file__).resolve().parent
    results = (here / "PACKING_UPPER.log").read_text().splitlines()
    alpha = {}
    for line in results:
        match = re.fullmatch(r"(\d+): \d+ maps, upper and witness = (\d+)", line)
        if not match:
            raise ValueError("invalid packing transcript")
        k, bound = map(int, match.groups())
        if k in alpha:
            raise ValueError("duplicate packing bound")
        alpha[k] = bound
    if set(alpha) != set(range(36, 41)):
        raise ValueError("incomplete packing bounds")
    rows = [("c53_u8", "q9_covering_bound", 61, 62)]
    for c in range(51, 54):
        for u in range(432 - 8 * c, 104 - c):
            loss = 10 * c + u - 512
            minimum = c - loss // 2
            if c + u < 62 or minimum < 36 or not minimum <= 40:
                continue
            lower = min(2 * (c-k) + max(0, c-k-alpha[k]) for k in range(minimum, 41))
            if lower > loss:
                rows.append((f"c{c}_u{u}", "packing_29", loss, lower))
    with open(output, "w", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(("cell", "route", "observed", "required_at_least"))
        writer.writerows(sorted(rows))
    if len(rows) != 30:
        raise SystemExit(f"unexpected route count {len(rows)}")
    print("PASS: 29 packing cells and 1 cited covering cell")


if __name__ == "__main__":
    main(sys.argv[1])
