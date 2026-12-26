# Sub-greedy complementation duality, triangular deficit bounds, and c-bounded adjunction in unitary practical numbers

- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID `0009-0007-6512-3326`)
- **Version:** `1.0.0` (16 December 2026)
- **Based on:** `10.5281/zenodo.24750817` (v1.0.1: `10.5281/zenodo.24981568`)

## Contents
- `paper/main.tex`, `paper/main.pdf`: Manuscript establishing complementation duality, exact sub-greedy reduction, triangular deficit lower bounds, c-bounded block-adjunction upper bounds, and carry-over thresholds.
- `evidence/verify.py`: Pure-integer (`0` floats, `0` divisions, `0` asserts) deterministic verification script.
- `evidence/verify_report.json`: Generated verification output.
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS`: Metadata and integrity manifest.

## Verification
```bash
/usr/bin/python3 -I -B evidence/verify.py
/usr/bin/python3 -I -B -O evidence/verify.py
sha256sum -c SHA256SUMS
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25421757
