# The delta-Defect Involution Moment-Splitting Obstruction, Forbidden-Band Subspace Rigidity, and Analytic Exclusion of [16, 8, >= 3] from Binary Linear Fixed-Point Codes

- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID: 0009-0007-6512-3326)
- **Websites:** transoperability.com · transoperability.org
- **Version:** 1.0.0 (16 December 2026, Preprint — Zenodo DOI pending)

## Contents

- `paper/main.tex` — LaTeX source for the manuscript.
- `paper/main.pdf` — Compiled 6-page A4 PDF (3-pass `pdflatex`, 0 warnings, 0 overfull boxes).
- `verification/verify_multi_step_ceiling_descent.py` — Pure-integer, zero-division, argument-free, read-only Python verifier for Theorems 2.1, 2.2, 3.1, Corollary 3.2, and Table 1.
- `CITATION.cff` — Machine-readable citation metadata.
- `RUN_RECORD.md` — Verification and build record.
- `SHA256SUMS` — Cryptographic integrity manifest covering all package files.

## Reproduction

```bash
sha256sum -c SHA256SUMS
python3 -I -B verification/verify_multi_step_ceiling_descent.py
python3 -I -B -O verification/verify_multi_step_ceiling_descent.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25314047
