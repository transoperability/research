"""Check the detached indexes and independently replay the embedded direct bounds."""

import csv
import json
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path


if not __debug__:
    raise SystemExit("Run without Python optimization.")

here = Path(__file__).resolve().parent


def load(name):
    return json.loads((here / name).read_text())


with (here / "cells.tsv").open() as stream:
    rows = list(csv.DictReader(stream, delimiter="\t"))
grid = {(c, u) for c in range(47, 54) for u in range(432 - 8 * c, 104 - c)}
assert len(rows) == len(grid) == 154
assert {(int(row["c"]), int(row["u"])) for row in rows} == grid
assert all(int(row["f"]) == 107 - int(row["c"]) - int(row["u"]) for row in rows)
assert Counter(row["recorded_route"] for row in rows) == {
    "short exclusion or early certificate": 93,
    "certified profile join": 36,
    "acceptance procedure": 25,
}
assert {int(row["u"]) for row in rows if row["c"] == "50" and "37-leaf" in row["recorded_evidence"]} == {u for c, u in grid if c == 50}
required_records = {f"c{row['c']}_u{row['u']}" for row in rows if row["recorded_route"] == "acceptance procedure"}
assert {row["cell"] for row in load("ACCEPTANCE_INDEX.json")} == required_records

parts = [entry for entry in load("ARCHIVE_PARTS.json")["archives"] if entry["file"].endswith(".zip")]
shards = load("SHARD_INDEX.json")
catalogues = load("CATALOGUES_VERIFIED.json")["catalogues"]
assert len(parts) == len({part["file"] for part in parts}) == 70
assert len(shards) == len({shard["id"] for shard in shards}) == 449
assert {shard["archive"] for shard in shards} == {part["file"] for part in parts}
assert len(catalogues) == len({entry["sha256"] for entry in catalogues}) == 20

ranges = defaultdict(list)
catalogue_hashes = {entry["sha256"] for entry in catalogues}
exceptions = {(row["key"], row["index"]) for row in load("BRANCHING_INDEX.json")["records"]}
assert len(exceptions) == 627
recovered = set()
for shard in shards:
    for r in shard["replay_ranges"]:
        key, start, end = r["key"], r["start"], r["end"]
        assert r["catalogue_sha256"] in catalogue_hashes
        covered = {entry for entry in exceptions if entry[0] == key and start <= entry[1] < end}
        assert 0 < r["count"] == end - start - len(covered)
        recovered.update(covered)
        ranges[key].append((start, end, r["catalogue_sha256"]))
assert recovered == exceptions
assert len(ranges) == 108
for intervals in ranges.values():
    end = 0
    assert len({entry[2] for entry in intervals}) == 1
    for start, next_end, _ in sorted(intervals):
        assert start == end
        end = next_end

quotient = load("quotient/classes.json")
assert len(quotient) == 213
assert sum(row["distinct_nonzero"] for row in quotient) == 80
assert set(quotient[21]["A_cols"]) == {1, 2, 4, 8, 16, 32, 48, 64, 80, 96}
print("PASS: 154 cells, 25 acceptance records, 108 interval indexes, 449 shards, 627 branch indexes, 213/80 quotient entries")

out = subprocess.check_output([sys.executable, "-B", str(here / "recompute.py"), str(here.parent)])
assert out == (here / "bound-replay.tsv").read_bytes()
assert len(out.splitlines()) == 232
print("PASS: 231 embedded direct bounds match the recorded values")
