# Strong Grobner Quotient Leakage, Hensel Multi-Claim Batching Blowup, and Non-Grid Smith Normal Form Kernels over Composite Rings

- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID `0009-0007-6512-3326`)
- **Version:** `1.0.2` (21 December 2026)
- **Related record:** `10.5281/zenodo.24942156`

## Contents
- `paper/main.tex`, `paper/main.pdf`: Manuscript proving strong Grobner quotient leakage on scaled non-grid domains, Hensel multi-claim batching blowup ($n^{1-1/d}$), and records Smith's (1861) SNF kernel formula for arbitrary non-grid integer domains over $\mathbb{Z}/n\mathbb{Z}$.
- `evidence/verify.py`: Pure-integer (`0` floats, `0` divisions, `0` asserts) deterministic verification script.
- `evidence/verify_report.json`: Generated verification output.
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS`: Metadata and integrity manifest.

## Verification
```bash
/usr/bin/python3 -I -B evidence/verify.py
/usr/bin/python3 -I -B -O evidence/verify.py
sha256sum -c SHA256SUMS
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25552628
