#!/usr/bin/env python3
"""Replay every strategy table under tables/ with check_table.py and compare against jp_published_values.csv."""

import ast
import csv
import json
import re
import subprocess
import sys
from pathlib import Path

LINE_RE = re.compile(
    r":\s+(\d+)\s+secrets,\s+worst=(\d+)\s+\(k=(\d+)\),\s+distribution=(\{.*?\}),\s+avg=([0-9.]+)\s*$"
)
SUITES = ("eight", "bw_2009", "bp_2011", "binary", "average")


AVERAGE_CLAIMS = {
    "standard-5625.json": (5625, 6),
    "standard-5626.json": (5626, 5),
}


def load_jp_reference(csv_path: Path) -> dict[tuple[str, int, int], dict[str, str]]:
    refs: dict[tuple[str, int, int], dict[str, str]] = {}
    with csv_path.open(newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            key = (row["kind"], int(row["p"]), int(row["c"]))
            refs[key] = row
    return refs


def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent
    check_table = repo_root / "verify" / "check_table.py"
    csv_path = repo_root / "verify" / "jp_published_values.csv"
    refs = load_jp_reference(csv_path)

    table_files: list[tuple[str, Path]] = []
    for suite in SUITES:
        suite_dir = repo_root / "tables" / suite
        for p in sorted(suite_dir.glob("*.json")):
            table_files.append((suite, p))

    if not table_files:
        print("FAIL: no strategy tables found under tables/")
        return 1

    average_files = {path.name for suite, path in table_files if suite == "average"}
    if average_files != set(AVERAGE_CLAIMS):
        print(f"FAIL  average strategy inventory: expected {sorted(AVERAGE_CLAIMS)}, got {sorted(average_files)}")
        return 1

    failures = 0
    for suite, path in table_files:
        rel = path.relative_to(repo_root)
        with path.open(encoding="utf-8") as fh:
            meta = json.load(fh)
        kind = meta["kind"]
        p = int(meta["p"])
        c = int(meta["c"])
        k = int(meta["k"])

        proc = subprocess.run(
            [sys.executable, str(check_table), str(path)],
            capture_output=True,
            text=True,
            check=False,
        )
        if proc.returncode != 0:
            failures += 1
            msg = (proc.stderr or proc.stdout).strip().replace("\n", " | ")
            print(f"FAIL  {rel}  kind={kind} p={p} c={c} k={k}  err={msg}")
            continue

        m = LINE_RE.search(proc.stdout.strip())
        if not m:
            failures += 1
            print(f"FAIL  {rel}  unparsed check_table output: {proc.stdout.strip()}")
            continue

        secrets = int(m.group(1))
        worst = int(m.group(2))
        parsed_k = int(m.group(3))
        dist = ast.literal_eval(m.group(4))
        total_q = sum(int(steps) * int(cnt) for steps, cnt in dist.items())
        avg_str = m.group(5)

        if sum(dist.values()) != secrets or parsed_k != k:
            failures += 1
            print(f"FAIL  {rel}  count mismatch secrets={secrets} sum_dist={sum(dist.values())}")
            continue

        ref = refs.get((kind, p, c))
        if ref is None:
            failures += 1
            print(f"FAIL  {rel}  no reference entry for ({kind}, {p}, {c})")
            continue

        jp_type = ref["jp_bound_type"]
        jp_val = int(ref["jp_value"])
        if jp_type == "exact":
            ok_jp = worst == jp_val
            jp_col = f"jp={jp_val} ({'EQ' if ok_jp else 'NEQ'})"
        elif jp_type == "upper":
            ok_jp = worst <= jp_val
            jp_col = f"jp<={jp_val} ({'LE' if ok_jp else 'GT'})"
        else:
            failures += 1
            print(f"FAIL  {rel}  unknown jp_bound_type={jp_type}")
            continue

        if suite == "average":
            avg_ref = refs[("bw_avg_num", p, c)]
            jp_num = int(avg_ref["jp_value"])
            if total_q == jp_num:
                w_ref = refs[("bw_avg_worst", p, c)]
                ok_jp = worst == int(w_ref["jp_value"])
                jp_col = f"jp_avg={jp_num}/{secrets},worst={w_ref['jp_value']} ({'EQ' if ok_jp else 'NEQ'})"
                ref_label = f"[{avg_ref['jp_paper']}; {avg_ref['jp_location']}]"
            else:
                ok_jp = ok_jp and (total_q >= jp_num)
                jp_col = f"jp_worst={jp_val},min_sum={jp_num} (sum={total_q}, diff=+{total_q - jp_num})"
                ref_label = f"[{ref['jp_paper']}; {ref['jp_location']} + p.2]"
        else:
            ref_label = f"[{ref['jp_paper']}; {ref['jp_location']}]"

        if suite == "average":
            expected = AVERAGE_CLAIMS[path.name]
            ok_jp = ok_jp and (kind, p, c) == ("bw", 4, 6) and (total_q, worst) == expected
            jp_col += f", claimed (sum,worst)={expected}, observed=({total_q},{worst})"

        status = "PASS" if ok_jp else "FAIL"
        if not ok_jp:
            failures += 1

        print(
            f"{status}  {str(rel):48s}  kind={kind:2s} p={p:2d} c={c:2d} "
            f"secrets={secrets:5d} worst={worst:2d} k={k:2d} avg={avg_str}  "
            f"{jp_col} {ref_label}"
        )

    print(f"SUMMARY: {len(table_files) - failures}/{len(table_files)} passed, {failures} failed")
    return 0 if failures == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
