"""Run the Python verification paths for the six-cube results.

The modes quick, anchors and encoding run here. The modes lean, pb and drat
check the hashes, unpack the proof and print the command of the external checker.
"""

import argparse
import hashlib
import lzma
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
CERT = ROOT / "certificates"
BRANCHES = ("q6_lid_k13_branchA_indep", "q6_lid_k13_branchB_edge01")
DRAT_INPUTS = {
    "lid13": "lid13-anchored.cnf",
    "lid14-isolated": "lid14-isolated.cnf",
    "ld15": "ld15-anchored.cnf",
    "ld16-edge": "ld16-edge.cnf",
}


def digest(path):
    sha = hashlib.sha256()
    with path.open("rb") as f:
        for data in iter(lambda: f.read(1024 * 1024), b""):
            sha.update(data)
    return sha.hexdigest()


def check_hashes():
    for line in (ROOT / "SHA256SUMS").read_text().splitlines():
        sha, name = line.split(maxsplit=1)
        if digest(ROOT / name) != sha:
            raise SystemExit(f"SHA-256 mismatch: {name}")
    print("Manifest verified.", flush=True)


def unpack(proof, output):
    with lzma.open(proof, "rb") as source, output.open("wb") as target:
        shutil.copyfileobj(source, target)


def show(*args):
    print("Run:", " ".join(f'"{a}"' if " " in str(a) else str(a) for a in args))


def prepare_drat(case, checker, detached, out):
    stem = Path(DRAT_INPUTS[case]).stem
    bundled = CERT / f"{stem}.drat.xz"
    hashes = CERT / f"{stem}.sha256"
    if detached is None:
        if not bundled.exists():
            raise SystemExit(f"Supply the companion proof {stem}.drat.xz with --proof")
        proof = bundled
    else:
        proof = Path(detached).resolve()
        if not hashes.exists():
            raise SystemExit(f"{case} uses the bundled proof")
        packed_sha, raw_sha = hashes.read_text().split()
        if digest(proof) != packed_sha:
            raise SystemExit(f"Compressed proof SHA-256 mismatch: {case}")
    raw = out / f"{stem}.drat"
    unpack(proof, raw)
    if detached is not None and digest(raw) != raw_sha:
        raise SystemExit(f"Decompressed proof SHA-256 mismatch: {case}")
    show(checker, CERT / DRAT_INPUTS[case], raw)
    print("The proof is accepted only if the checker prints: s VERIFIED")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", nargs="?", default="quick",
                        choices=("quick", "anchors", "lean", "encoding", "pb", "drat"))
    parser.add_argument("--checker", help="Override the checker executable")
    parser.add_argument("--case", choices=DRAT_INPUTS)
    parser.add_argument("--proof", help="Detached .drat.xz proof for the selected DRAT case")
    parser.add_argument("--out", default=".", type=Path,
                        help="Existing directory for unpacked proofs (pb and drat)")
    args = parser.parse_args()
    check_hashes()
    if args.mode == "quick":
        import check_witnesses
        from verification import verify_12, verify_13
        if check_witnesses.main():
            raise SystemExit("Witness check failed")
        verify_12.verify()
        sys.argv = [sys.argv[0]]
        verify_13.main()
    elif args.mode == "anchors":
        from verification import verify_13
        sys.argv = [sys.argv[0], "--all-anchors"]
        verify_13.main()
    elif args.mode == "encoding":
        from verification import audit_encodings
        audit_encodings.main()
    elif args.mode == "lean":
        for name in ("LocalIdentifying", "LocatingDominating", "CoverExtension"):
            show(args.checker or "lean", ROOT / "lean" / f"{name}.lean")
    elif args.mode == "pb":
        for stem in BRANCHES:
            raw = args.out / f"{stem}.pbp"
            unpack(CERT / "pb" / f"{stem}.pbp.xz", raw)
            show(args.checker or "veripb", CERT / "pb" / f"{stem}.opb", raw)
        print("Both proofs are needed; each must print: s VERIFIED UNSATISFIABLE")
    else:
        if args.case is None:
            parser.error("drat requires --case")
        prepare_drat(args.case, args.checker or "drat-trim", args.proof, args.out)


if __name__ == "__main__":
    main()
