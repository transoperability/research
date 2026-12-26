# Exact Exhaustive Closure of the Full-Saturated C7 Branch and Unconditional Minimum Covers in PG(3,2)

- **Author:** Henry Chan Jung (ORCID: https://orcid.org/0009-0007-6512-3326), B2AGI · TRANSOPERABILITY
- **Version:** 1.0.1 (2026-12-17)
- **Previous version:** `10.5281/zenodo.25327980`

## Scope Note
The compact script `verify_flag13_c7_fullsat.py` checks arithmetic and per-row digest consistency of supplied orbit totals, validates the 12 singleton K-table witnesses forcing `F12`, and runs exact hitting-set exhaustion over the supplied 120-mask antichain `M120` (enforcing `(U & marked) == {19}` on every size-17 cover). The exhaustive survivor and optimality claims depend on the underlying enumeration. The script does not regenerate that enumeration.

## Contents
- `main.pdf` — Compiled manuscript (Version 1.0.1).
- `main.tex` — LaTeX source.
- `verify_flag13_c7_fullsat.py` — Pure-stdlib exact-integer verifier (AST-pure; dual-mode deterministic; rejects both compensating orbit-row shifts and marked-line leakage).
- `CITATION.cff` — Citation metadata.
- `RUN_RECORD.md` — Build and replay record.
- `SHA256SUMS` — Cryptographic checksums for all release files.

## Reproduction
```bash
python3 -I -B verify_flag13_c7_fullsat.py
python3 -I -B -O verify_flag13_c7_fullsat.py
```
Expected result: `DIFF=0`, `AST_PURE bad=0`, `OUT_SHA256=e3140f9e40f619f46c7e52bf728a17213ef3b061590253da938203e612fa34a4`, `OVERALL=PASS`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25342989
