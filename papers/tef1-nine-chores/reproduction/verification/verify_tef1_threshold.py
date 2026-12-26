#!/usr/bin/env python3
"""Standalone verifier for three-agent TEF1 chores (witnesses + SMT-LIB2 QF_LRA certificates)."""
import argparse, itertools, json, pathlib
from fractions import Fraction
import z3

def verify_witnesses():
    w = json.loads(pathlib.Path("witnesses/tef1_threshold_witnesses.json").read_text(encoding="utf-8"))
    if w["n"] != 3 or w["exact_minimum_nonex"] != 9 or w["exact_minimum_unbounded_alpha"] != 9:
        raise SystemExit("Unexpected witness metadata in witnesses/tef1_threshold_witnesses.json")
    for key in ("m9_table3_zero_survivors_verified", "m9_z3_rational_zero_survivors_verified"):
        mat = [[Fraction(x) for x in row] for row in w[key]]
        if len(mat) != 3 or len(mat[0]) != 9:
            raise SystemExit(f"{key}: expected 3x9 matrix")
        if not all(v > 0 for row in mat for v in row):
            raise SystemExit(f"{key}: all entries must be strictly positive")
        surv = 0
        for alloc in itertools.product(range(3), repeat=9):
            ok = True
            for k in range(1, 10):
                p = alloc[:k]
                for i in range(3):
                    Ai = [t for t, ow in enumerate(p) if ow == i]
                    if len(Ai) <= 1:
                        continue
                    res_i = sum(mat[i][t] for t in Ai) - max(mat[i][t] for t in Ai)
                    for j in range(3):
                        if j == i:
                            continue
                        Aj = [t for t, ow in enumerate(p) if ow == j]
                        if res_i > sum(mat[i][t] for t in Aj):
                            ok = False
                            break
                    if not ok:
                        break
                if not ok:
                    break
            if ok:
                surv += 1
        if surv != 0:
            raise SystemExit(f"{key} had {surv} surviving TEF1 allocations")
    # Verify m=4..7 SMT2 certificates fast (< 1s total)
    for m in (4, 5, 6, 7):
        s = z3.SolverFor("QF_LRA")
        s.from_string(pathlib.Path(f"certificates/tef1_n3_m{m}_qflra.smt2").read_text(encoding="utf-8"))
        verdict = s.check()
        if verdict != z3.unsat:
            raise SystemExit(f"m={m} was not UNSAT (got {verdict})")
    print("TEF1_WITNESS_AND_M4_TO_M7_PASS")

def verify_cert(cert_path):
    smt = pathlib.Path(cert_path).read_text(encoding="utf-8")
    # Structural check: require all 1,458 leaves (3^6 * 6) for m=8 to be constrained in the SMT-LIB2 file
    rf8_count = smt.count("rf_8_")
    if rf8_count < 1458:
        raise SystemExit(f"expected >= 1458 leaf variables rf_8_, found {rf8_count}")
    s = z3.SolverFor("QF_LRA")
    s.from_string(smt)
    verdict = s.check()
    if verdict != z3.unsat:
        raise SystemExit(f"{cert_path} did not check UNSAT (got {verdict})")
    print(f"TEF1_CERT_PASS cert={cert_path} unsat_verified=True")

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--witnesses", action="store_true")
    ap.add_argument("--cert", type=str)
    args = ap.parse_args()
    if not args.witnesses and not args.cert:
        ap.error("Specify --witnesses and/or --cert")
    if args.witnesses:
        verify_witnesses()
    if args.cert:
        verify_cert(args.cert)
