# Two-Colour Rado Numbers for the Chained Shifted Schur System

- **Author:** Henry Chan Jung · B2AGI · TRANSOPERABILITY (`https://b2agi.com`, `https://www.transoperability.com`, `https://www.transoperability.org`, ORCID `0009-0007-6512-3326`)
- **Version:** 1.0.0 (25 December 2026)
- **System:** `S3(c,k): x1 + x2 + c = z, z + y1 + k = y0` over the positive integers (variables may repeat).

## Contents

- `paper/main.tex`, `paper/main.pdf`: Manuscript source and compiled A4 PDF (8 pages).
- `verification/S3Rado.lean`: Pure-`Init` Lean 4.35.0 formalization (0 imports, 0 `sorryAx`, 0 `Lean.ofReduceBool`, 16 core theorems audited with `#print axioms`).
- `verification/s3rado_verify.py`, `verification/s3rado_verify.c`, `verification/s3rado_verify.out`: Pure-integer mirror verifiers (Python exact checks reach `N <= 23`; `SUMMARY 60/60 PASS_ALL FNV1A_64=b4b8f13c9ec8a911`).
- `verification/check_independent_s3rado.py`, `verification/check_independent_s3rado.out`, `verification/check_independent_s3rado_mutations.out`: Independent pure-integer DPLL checker (`SUMMARY 11/11 ALL_PASS`, 6 mutations rejected).
- `CITATION.cff`, `CHANGELOG.md`, `SHA256SUMS`.

## Quick Verification

```bash
sha256sum -c SHA256SUMS
python3 -I -B verification/s3rado_verify.py
python3 -I -B verification/check_independent_s3rado.py
```

Note: Lean 4 is not required to run the Python verifiers; live Lean compilation requires Lean 4.35.0.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25618493
