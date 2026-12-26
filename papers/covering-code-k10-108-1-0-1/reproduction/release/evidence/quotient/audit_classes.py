#!/usr/bin/env python3
"""Independent Burnside count and optional archival CNF-ledger binding."""

import argparse
from hashlib import sha256
from itertools import combinations, permutations
import json
from pathlib import Path
import re


def classify():
    """Count orbits by summing fixed column multiplicities."""
    actions = []
    for a, b, c in permutations(range(1, 8), 3):
        images = (0, a, b, a ^ b, c, a ^ c, b ^ c, a ^ b ^ c)
        if len(set(images)) == 8:
            actions.append(images)
    assert len(actions) == 168
    supports = [tuple(i for i in range(8) if (i & u).bit_count() % 2)
                for u in range(1, 8)]
    fixed = [0, 0]
    for dividers in combinations(range(17), 7):
        ends = (-1, *dividers, 17)
        counts = tuple(y - x - 1 for x, y in zip(ends, ends[1:]))
        distance = min(sum(counts[i] for i in support) for support in supports)
        if distance == 0:
            continue
        n = sum(all(counts[i] == counts[j] for i, j in enumerate(action))
                for action in actions)
        fixed[0] += n
        fixed[1] += n if distance >= 3 else 0
    assert fixed == [213 * 168, 80 * 168]
    print("Burnside orbits: 213 kernels, 80 distinct nonzero column classes")


def check_archive(path, classes):
    archived = json.loads((path / "classes.json").read_bytes())
    assert archived == classes
    core = {c["cls"] for c in classes if c["distinct_nonzero"]} - {21}
    found = set()
    proofs = 0
    for entry in sorted((path / "results").glob("*/*/summary.json")):
        summary = json.loads(entry.read_bytes())
        if not summary["all_unsat_verified"]:
            continue
        number = summary["cls"]
        assert number in core - found and summary["K"] == 15
        assert summary.get("n_open", 0) == summary["n_bad"] == 0
        case_data = json.loads(entry.with_name("cases.json").read_bytes())
        assert case_data["cls"] == number and case_data["K"] == 15
        cases = {r["file"] for r in case_data["cases"]}
        assert len(cases) == summary["ncases"]
        jobs = entry.with_name("jobs.jsonl").read_bytes()
        assert sha256(jobs).hexdigest() == summary["jobs_sha256"]
        verified_cases = set()
        for line in jobs.splitlines():
            row = json.loads(line)
            assert row["case"] in cases
            if row.get("drat") == "VERIFIED":
                assert row["status"] == "UNSATISFIABLE"
                for key in ("cnf_sha256", "drat_sha256"):
                    assert re.fullmatch(r"[0-9a-f]{64}", row[key])
                verified_cases.add(row["case"])
                proofs += 1
        assert verified_cases == cases
        found.add(number)
    assert found == core
    print(f"Archived verdict coverage: {len(found)} classes, {proofs} verified job records")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path, help="historical quotient run directory")
    args = parser.parse_args()
    classify()
    if args.archive:
        class_list = json.loads(Path(__file__).with_name("classes.json").read_bytes())
        check_archive(args.archive, class_list)
