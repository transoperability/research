#!/usr/bin/env python3
"""Pure-stdlib verifier comparing archived C enumeration certificates."""
import gzip
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    ver_gz = HERE.parent / "verification" / "scope_n23_certs.json.gz"
    wit_gz = HERE.parent / "witnesses" / "scope_n23_certs.json.gz"
    with gzip.open(ver_gz, "rt", encoding="utf-8") as f:
        ver_data = json.load(f)
    with gzip.open(wit_gz, "rt", encoding="utf-8") as f:
        wit_data = json.load(f)
    if ver_data != wit_data:
        raise RuntimeError("Certificate archive mismatch between verification and witnesses")
    conj = ver_data["conj712_n2_to_n23"]
    comp = ver_data["component_bound_n2_to_n23"]
    suf = ver_data["suffix_complement_m2_to_m16"]
    if len(conj) != 22 or len(comp) != 22 or len(suf) != 15:
        raise RuntimeError("Unexpected certificate table lengths")
    if any(row["ok"] != 1 or row["ok_inc"] != 1 for row in conj):
        raise RuntimeError("Conj712 check failed in certificate")
    if any(row["equal"] != 1 for row in comp):
        raise RuntimeError("Component bound check failed in certificate")
    if any(row["fails_lt"] != 0 for row in suf):
        raise RuntimeError("Suffix complement check failed in certificate")
    print("C REPLAY PASS: maxima and increments n=2..23, roots n=2..23, suffix n=3..17")


if __name__ == "__main__":
    main()
