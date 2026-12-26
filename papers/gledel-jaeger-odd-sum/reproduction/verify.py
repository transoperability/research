#!/usr/bin/env python3
"""Replay the Lean, encoding, and DRAT evidence in the 3-peg review package."""

import argparse
import hashlib
from itertools import product
import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

from encoders import encoding_a, encoding_b

ROOT = Path(__file__).resolve().parent
STANDARD_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def sha256(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def load_manifest():
    return json.loads((ROOT / "certificates.json").read_text(encoding="utf-8"))


def encoded_hash(kind, dimensions, queries):
    build = encoding_a.build if kind == "A" else encoding_b.cnf
    nvars, clauses = build(*dimensions, queries)
    digest = hashlib.sha256()
    buffer = bytearray(f"p cnf {nvars} {len(clauses)}\n", "ascii")
    for clause in clauses:
        buffer.extend((" ".join(map(str, clause)) + " 0\n").encode("ascii"))
        if len(buffer) >= 1024 * 1024:
            digest.update(buffer)
            buffer.clear()
    digest.update(buffer)
    return digest.hexdigest()


def verify_drat(checker, cnf, proof):
    result = subprocess.run(
        [str(checker), str(cnf), str(proof), "-t", "400000"],
        text=True, capture_output=True,
    )
    print(result.stdout, end="", flush=True)
    if result.stderr:
        print(result.stderr, end="", flush=True)
    require(result.returncode == 0 and "s VERIFIED" in result.stdout.splitlines(),
            f"DRAT verification failed: {proof}")


def build_drat_checker(directory):
    source = ROOT / "vendor/drat-trim/drat-trim.c"
    require(sha256(source) == load_manifest()["drat_trim"]["source_sha256"],
            "Unexpected DRAT checker source")
    checker = directory / "drat-trim"
    subprocess.run(["cc", "-O2", "-D_GNU_SOURCE", str(source), "-o", str(checker)], check=True)
    return checker


def verify_positive_controls():
    dims = (3, 3, 4)
    budget = 5
    for label, encoder in (("A", encoding_a.build), ("B", encoding_b.cnf)):
        nvars, clauses = encoder(*dims, budget)
        data = json.loads((ROOT / f"smoke/3_3_4_k5_{label}.json").read_text())
        truth = {abs(lit): lit > 0 for lit in data}
        require(len(data) == nvars and set(truth) == set(range(1, nvars + 1)),
                f"Incomplete or duplicated positive-control assignment: {label}")
        require(all(any(truth[abs(lit)] == (lit > 0) for lit in row) for row in clauses),
                f"Invalid positive-control assignment: {label}")
        queries = []
        variable = 1
        for _ in range(budget):
            query = []
            for dim in dims:
                colours = [i for i in range(dim) if truth[variable + i]]
                require(len(colours) == 1, f"Illegal positive-control query: {label}")
                query.append(colours[0])
                variable += dim
            queries.append(query)
        answer_vectors = {
            tuple(sum(x == y for x, y in zip(q, secret)) for q in queries)
            for secret in product(*(range(d) for d in dims))
        }
        require(len(answer_vectors) == 36, f"Positive control leaves a collision: {label}")
        print(f"PASS: Encoding {label}, five legal queries distinguish 36/36 secrets")


def smoke():
    cnf = ROOT / "smoke/3_3_4.cnf"
    proof = ROOT / "smoke/3_3_4.drat"
    require(encoded_hash("A", (3, 3, 4), 4) == sha256(cnf), "Smoke CNF differs from Encoding A")
    with tempfile.TemporaryDirectory(prefix="gj-review-") as tmp:
        verify_drat(build_drat_checker(Path(tmp)), cnf, proof)
    verify_positive_controls()
    print("PASS: small DRAT refutation (3,3,4) end to end and both positive controls")


def quick():
    require(shutil.which("lake") is not None,
            "Missing prerequisite: lake. Install Lean 4.35.0 with elan (see REPRODUCE.md) "
            "and put ~/.elan/bin on PATH, or run 'python3 -B verify.py smoke' for the checks without Lean.")
    subprocess.run(["lake", "build"], cwd=ROOT, check=True)
    audit = subprocess.run(["lake", "env", "lean", "Audit.lean"], cwd=ROOT,
                           text=True, stdout=subprocess.PIPE, check=True).stdout
    print(audit, end="")
    names = ("GJReview.eight_upper_bounds", *(f"collide_case{i}" for i in range(1, 5)),
             "GJReview.OddFull.odd_lower", "GJReview.OddFull.no_short_resolving_list",
             "GJReview.Bridge.odd_metric_dim", "GJReview.Bridge.resolvesG_iff")
    for name in names:
        match = re.search(rf"^'{re.escape(name)}' (?:does not depend on any axioms|depends on axioms: \[([^\]]*)\])",
                          audit, re.MULTILINE)
        require(match is not None, f"Missing Lean axiom audit: {name}")
        used = set(match.group(1).split(", ")) if match.group(1) else set()
        require(used <= STANDARD_AXIOMS, f"Unexpected Lean axioms for {name}: {used - STANDARD_AXIOMS}")
    smoke()
    print("PASS: eight Lean upper bounds, four collision lemmas, the odd-sum theorem with its link to the metric dimension, and both smoke directions")


def artifact_path(directory, metadata):
    path = directory / metadata["file"]
    require(path.is_file(), f"Missing certificate input: {path}")
    require(path.stat().st_size == metadata["bytes"] and sha256(path) == metadata["sha256"],
            f"Certificate hash mismatch: {path}")
    return path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("quick", "smoke", "hash", "encoding", "drat"))
    parser.add_argument("--cert-dir", type=Path, default=ROOT / "certificates")
    parser.add_argument("--case", help="Triple written with underscores, for example 6_7_10")
    args = parser.parse_args()
    if args.mode == "quick":
        quick()
        return
    if args.mode == "smoke":
        smoke()
        return
    cases = [entry for entry in load_manifest()["cases"]
             if args.case is None or entry["case"] == args.case]
    require(cases, f"Unknown case: {args.case}")
    if args.mode == "encoding":
        for entry in cases:
            actual = encoded_hash(entry["encoding"], entry["dimensions"], entry["queries"])
            require(actual == entry["cnf"]["sha256"], f"Regenerated CNF differs: {entry['case']}")
            print(f"PASS {entry['case']}: byte-identical CNF hash", flush=True)
        return
    with tempfile.TemporaryDirectory(prefix="gj-review-") as tmp:
        checker = build_drat_checker(Path(tmp)) if args.mode == "drat" else None
        for entry in cases:
            cnf = artifact_path(args.cert_dir, entry["cnf"])
            proof = artifact_path(args.cert_dir, entry["drat"])
            if checker is not None:
                verify_drat(checker, cnf, proof)
            print(f"PASS {entry['case']}: {args.mode}", flush=True)


if __name__ == "__main__":
    main()
