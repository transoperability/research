"""Replay the four-factor table, the projection obstruction and retained DRAT proofs."""
import argparse
from collections import Counter
import hashlib
from itertools import combinations, product
import json
from math import prod
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent

def _load_module(path, mod_name):
    import importlib.util
    spec = importlib.util.spec_from_file_location(mod_name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def sha256(path):
    with path.open("rb") as source:
        return hashlib.file_digest(source, "sha256").hexdigest()

def check_manifest():
    for row in (ROOT / "SHA256SUMS").read_text().splitlines():
        digest, name = row.split("  ", 1)
        if sha256(ROOT / name) != digest:
            raise ValueError(f"Hash mismatch: {name}")

def read_jsonl(path):
    return [json.loads(line) for line in path.read_text().splitlines()]

def scored_secrets(dims, queries, size):
    if len(queries) != size or any(
        len(query) != 4 or any(not 0 <= value < bound for value, bound in zip(query, dims))
        for query in queries
    ):
        raise ValueError(f"Incorrect number or domain of queries: {dims}")
    for secret in product(*(range(bound) for bound in dims)):
        yield secret, tuple(sum(x == y for x, y in zip(query, secret)) for query in queries)

def verify_resolving_list(dims, queries, size):
    answers = {score for _, score in scored_secrets(dims, queries, size)}
    if len(answers) != prod(dims):
        raise ValueError(f"Nonresolving list: {dims}")
    return len(answers)

def verify_table():
    rows = json.loads((ROOT / "data/four_factor_witnesses.json").read_text())
    slices = json.loads((ROOT / "data/three_factor_bounds.json").read_text())
    values = {tuple(entry["dims"]): entry["value"] for entry in slices}
    if len(rows) != 114 or len({tuple(row["dims"]) for row in rows}) != 114:
        raise ValueError("Incorrect four-factor inventory")
    counts = Counter()
    secrets_checked = 0
    for row in rows:
        dims, queries, f = row["dims"], row["queries"], row["value"]
        secrets_checked += verify_resolving_list(dims, queries, f)
        mu = max(values[side] for side in combinations(dims, 3))
        relation = next((i for i, candidate in enumerate((dims[-1]-1, mu, mu+1), 1)
                         if candidate == f), None)
        if relation is None or mu != row["sub_max"]:
            raise ValueError(f"Incorrect sub-product value or regime: {dims}")
        counts[relation] += 1
    if counts != {1: 39, 2: 67, 3: 8}:
        raise ValueError(f"Incorrect regime counts: {counts}")
    print(f"PASS: 114/114 legal resolving lists, {secrets_checked} secrets, regimes 39/67/8",
          flush=True)

def verify_appendix_c():
    rows = read_jsonl(ROOT / "data/appendix_c_replays.jsonl")
    if len(rows) != 30 or len({tuple(row["cell"]) for row in rows}) != 30:
        raise ValueError("Incorrect Appendix C inventory")
    secrets_checked = sum(
        verify_resolving_list(row["cell"], row["witness"], row["f_printed"]) for row in rows
    )
    print(f"PASS: 30/30 Appendix C resolving lists, {secrets_checked} secrets", flush=True)

def verify_additional_witnesses():
    open_cells = {(5, 5, 5, 6), (5, 5, 5, 7), (5, 5, 6, 6)}
    partial_cells = {
        (3, 3, 3, 3), (3, 3, 3, 6), (3, 3, 4, 4),
        (4, 4, 4, 4), (4, 4, 4, 5), (4, 4, 5, 6), (4, 5, 5, 5),
    }
    open_rows = json.loads((ROOT / "data/open_cell_witnesses.json").read_text())
    partial_rows = json.loads((ROOT / "data/three_separating_witnesses.json").read_text())
    for rows, expected in ((open_rows, open_cells), (partial_rows, partial_cells)):
        if len(rows) != len(expected) or {tuple(row["dims"]) for row in rows} != expected:
            raise ValueError("Incorrect supplemental witness inventory")
    for row in open_rows:
        verify_resolving_list(row["dims"], row["queries"], 9)
    values = {
        tuple(row["dims"]): row["value"]
        for row in json.loads((ROOT / "data/four_factor_witnesses.json").read_text())
    }
    values.update({
        tuple(row["cell"]): row["f_printed"]
        for row in read_jsonl(ROOT / "data/appendix_c_replays.jsonl")
    })
    for row in partial_rows:
        dims, queries = tuple(row["dims"]), row["queries"]
        if len({tuple(query) for query in queries}) != len(queries):
            raise ValueError(f"Repeated question in partial witness: {dims}")
        groups = {}
        for secret, score in scored_secrets(dims, queries, values[dims] - 1):
            peers = groups.setdefault(score, [])
            if any(sum(x != y for x, y in zip(secret, peer)) <= 3 for peer in peers):
                raise ValueError(f"Non-3-separating list: {dims}")
            peers.append(secret)
    print("PASS: 3/3 open-cell upper-bound witnesses, 7/7 three-separating witnesses", flush=True)

def verify_prediction_counts():
    rows = json.loads((ROOT / "data/four_factor_witnesses.json").read_text())
    fitted = {(3, 3, 3, 3), (3, 3, 3, 4), (3, 3, 4, 4), (5, 5, 5, 5)}
    eligible, excluded, sharp_misses = [], set(), 0
    window_misses = Counter()
    for row in rows:
        dims = tuple(row["dims"])
        f = row["value"]
        lo, remainder = divmod(2 * sum(dims), 5)
        hi = lo + bool(remainder)
        window = {dims[-1] - 1} if dims[-1] - 1 > hi else {lo, hi}
        if f not in window:
            window_misses["all"] += 1
            if dims[0] >= 3:
                window_misses["scope"] += 1
        sharp = (2 * sum(dims) + 2) // 5
        if dims[0] < 3 or dims[-1] - 1 > sharp:
            continue
        eligible.append(dims)
        if dims in fitted:
            excluded.add(dims)
        else:
            sharp_misses += f != sharp
    if len(eligible) != 55 or excluded != {(5, 5, 5, 5)} or sharp_misses != 13:
        raise ValueError("Incorrect sharper-rule scope or counts")
    if window_misses != {"all": 12, "scope": 3}:
        raise ValueError("Incorrect window-rule counts")
    print("PASS: prediction window 3/56 (12/114 without scope restriction); sharper rule 13/54 scored")


def regenerate_cnf(case):
    retained = json.loads((ROOT / "drat/retained.json").read_text())
    digests = {row["case"]: row["files"][0]["sha256"] for row in retained}
    for path in sorted((ROOT / "drat").glob("*_archived.jsonl")):
        for row in read_jsonl(path):
            if row.get("status") == "DRAT_VERIFIED":
                key = "_".join(map(str, row["cell"])) + f"_m{row['f'] - 1}"
                digests.setdefault(key, row["cnf_sha256"])
    for row in read_jsonl(ROOT / "data/appendix_c_replays.jsonl"):
        key = "_".join(map(str, row["cell"])) + f"_m{row['f_printed'] - 1}"
        digests.setdefault(key, row["cnf_sha256"])
    if case not in digests:
        raise ValueError(f"No recorded CNF digest for {case}")
    dims, budget = case.rsplit("_m", 1)
    enc = _load_module(ROOT / "code/encoder.py", "_enc")
    _, nv, cls = enc.build(tuple(map(int, dims.split("_"))), int(budget))
    digest = hashlib.sha256(enc.dimacs_text(nv, cls).encode("utf-8")).hexdigest()
    if digest != digests[case]:
        raise ValueError(f"CNF mismatch for {case}: {digest} != {digests[case]}")
    print(f"PASS: {case} CNF SHA-256 {digest}", flush=True)

def verify_remark_8():
    _load_module(ROOT / "code/verify_4457_shapes.py", "_v4457s")
    _load_module(ROOT / "code/verify_4457_gluing.py", "_v4457g")
    print("PASS: (4,4,5,7) has no seven-question 3-separating list")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", nargs="?", default="quick", choices=("hash", "quick", "regen", "remark8"))
    parser.add_argument("--case")
    parser.add_argument("--cert-dir", type=Path)
    args = parser.parse_args()
    check_manifest()
    if args.mode == "quick":
        verify_table()
        verify_appendix_c()
        verify_additional_witnesses()
        verify_prediction_counts()
        _load_module(ROOT / "code/verify_3345.py", "_v3345")
    if args.mode == "regen":
        if args.case is None:
            parser.error("regen needs --case")
        regenerate_cnf(args.case)
    if args.mode == "remark8":
        verify_remark_8()

if __name__ == "__main__":
    main()
