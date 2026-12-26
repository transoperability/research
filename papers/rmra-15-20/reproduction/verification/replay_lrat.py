"""Regenerate and verify the formulas and compressed DRAT proofs in the two datasets."""

import argparse
import csv
from functools import lru_cache
from hashlib import file_digest, sha256
from importlib.util import module_from_spec, spec_from_file_location
import lzma
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent.parent


def entries(path):
    return [row.split("\t") for row in path.read_text().splitlines()
            if row and not row.startswith("#")]


def read_cases():
    cases = {}
    with (ROOT / "verification/LRAT_RECORDS.tsv").open() as file:
        for row in csv.DictReader(file, delimiter="\t"):
            case = row["case"]
            if case in cases:
                raise ValueError(f"Duplicate case {case}")
            if case.startswith("N20_"):
                _, aperture, index = case.split("_")
                proof = ROOT / "n20/proofs" / aperture / f"c{index}.core.xz"
            else:
                proof = ROOT / "base/certificates" / f"{case}.core.drat.xz"
            cases[case] = (proof, row["cnf_sha256"], row["compressed_drat_sha256"])
    base_count = sum(k.startswith("rmra_") for k in cases)
    if (base_count, len(cases) - base_count) != (59, 12436):
        raise ValueError("Unexpected base or N=20 ledger count")
    count = 0
    for case, cnf, proof, _ in entries(ROOT / "n19/certificates/N19_DRAT_MANIFEST.tsv"):
        if case in cases:
            raise ValueError(f"Duplicate case {case}")
        cases[case] = (ROOT / "n19/proofs" / f"{case}.core.xz", cnf, proof)
        count += 1
    if count != 720:
        raise ValueError("Unexpected N=19 ledger count")
    return cases


def verify_saved_verdicts(cases):
    """Verify the per-case inputs, checker identities and recorded acceptance."""
    import json

    scope = json.loads((ROOT / "verification/LRAT_SCOPE.json").read_text())
    tools = scope["tools"]
    found = set()
    with (ROOT / "verification/LRAT_VERDICTS.tsv").open() as file:
        for row in csv.DictReader(file, delimiter="\t"):
            case = row["case"]
            if case not in cases or case in found or case.startswith("L"):
                raise ValueError(f"Unexpected or duplicate verdict {case}")
            if (row["cnf_sha256"], row["proof_sha256"]) != cases[case][1:]:
                raise ValueError(f"Input hashes differ for {case}")
            if any(row[k] != tools[k] for k in ("drat_trim_sha256", "cake_lpr_sha256")):
                raise ValueError(f"Checker identity differs for {case}")
            if row["checker_verdict"] != "s VERIFIED UNSAT":
                raise ValueError(f"Checker did not accept {case}")
            found.add(case)
    if found != {case for case in cases if not case.startswith("L")}:
        raise ValueError("Missing saved verdicts")
    print(f"{len(found)} saved verdicts match the proof ledger and checker identities")


@lru_cache(maxsize=1)
def n19_formulas(aperture):
    inputs = ROOT / "n19/inputs"
    with TemporaryDirectory() as tmp:
        work = Path(tmp)
        base = work / "base.cnf"
        subprocess.run([sys.executable, "-IB", inputs / "rmra.py", "19", aperture, base],
                       check=True, capture_output=True)
        subprocess.run([sys.executable, "-IB", inputs / "cubes.py", "19", aperture, base, work],
                       check=True, capture_output=True)
        return {f"L{aperture}_{p.stem}": p.read_bytes() for p in work.glob("cube_*.cnf")}


@lru_cache(maxsize=None)
def n20_module(name):
    spec = spec_from_file_location(name, ROOT / "n20/inputs" / f"{name}.py")
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@lru_cache(maxsize=1)
def n20_base(aperture):
    formula = n20_module("rmra").cnf(20, aperture)
    body = "".join(" ".join(map(str, line)) + " 0\n" for line in formula.clauses)
    header = f"p cnf {formula.nv} {len(formula.clauses) + 18}\n"
    return (header + body).encode(), n20_module("cuts").survivors(20, aperture, 8)


def formula_bytes(case):
    if case.startswith("rmra_"):
        return (ROOT / "base/certificates" / f"{case}.cnf").read_bytes()
    if case.startswith("N20_"):
        _, aperture, index = case.split("_")
        length = int(aperture[1:])
        base, masks = n20_base(length)
        a, b = masks[int(index)]
        units = [i + 1 if a >> i & 1 else -(i + 1) for i in range(9)]
        units.extend(length - i + 1 if b >> i & 1 else -(length - i + 1) for i in range(9))
        return base + "".join(f"{u} 0\n" for u in units).encode()
    aperture = case.split("_", 1)[0][1:]
    return n19_formulas(aperture)[case]


def replay(case, row, args):
    proof, cnf_hash, proof_hash = row
    formula = formula_bytes(case)
    if sha256(formula).hexdigest() != cnf_hash:
        raise ValueError("CNF SHA-256 differs")
    if args.formulas_only:
        return
    with proof.open("rb") as compressed:
        if file_digest(compressed, "sha256").hexdigest() != proof_hash:
            raise ValueError("Compressed proof SHA-256 differs")
    with TemporaryDirectory(dir=args.scratch) as tmp:
        cnf, core, hints = (Path(tmp) / name for name in ("formula.cnf", "proof.drat", "proof.lrat"))
        cnf.write_bytes(formula)
        with lzma.open(proof, "rb") as src, core.open("wb") as dst:
            shutil.copyfileobj(src, dst)
        conversion = subprocess.run([args.drat_trim, cnf, core, "-L", hints], capture_output=True)
        if conversion.returncode or b"s VERIFIED" not in conversion.stdout.splitlines():
            raise ValueError("DRAT check or LRAT conversion failed")
        verdict = subprocess.run([args.cake_lpr, cnf, hints], capture_output=True)
        if verdict.returncode or b"s VERIFIED UNSAT" not in verdict.stdout.splitlines():
            raise ValueError("CakeML checker did not verify UNSAT")
    print(f"{case} s VERIFIED UNSAT", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--all", action="store_true")
    group.add_argument("--case", action="append", help="Case identifier from either ledger")
    group.add_argument("--saved-verdicts", action="store_true",
                       help="Compare saved base and N=20 checker verdicts with the proof ledger")
    parser.add_argument("--formulas-only", action="store_true", help="Compare CNF hashes only")
    parser.add_argument("--drat-trim", default="drat-trim")
    parser.add_argument("--cake-lpr", default="cake_lpr")
    parser.add_argument("--scratch", type=Path, help="Directory for temporary uncompressed files")
    args = parser.parse_args()
    cases = read_cases()
    if args.saved_verdicts:
        try:
            verify_saved_verdicts(cases)
        except (OSError, ValueError) as error:
            parser.exit(1, f"{error}\n")
        return
    selected = cases if args.all else dict.fromkeys(args.case)
    for case in selected:
        if case not in cases:
            parser.error(f"Unknown case {case}")
        try:
            replay(case, cases[case], args)
        except (OSError, ValueError) as error:
            parser.exit(1, f"{case}: {error}\n")
    scope = "CNF hashes matched" if args.formulas_only else "proofs accepted by cake_lpr"
    print(f"{len(selected)}/{len(selected)} {scope}")


if __name__ == "__main__":
    main()
