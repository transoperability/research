# The Pure-Septic Ceiling at Modulo 3^25

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326)  
Sites: https://www.transoperability.com · https://www.transoperability.org  
Version: 1.0.0 (2026-12-20)  
Status: Preprint archive

## Contents
- `paper/MOD847288609443_SEPTIC_1.0.0.pdf` — 3-page A4 manuscript (0 Overfull/Underfull boxes)
- `paper/MOD847288609443_SEPTIC_1.0.0.tex` — LaTeX source
- `paper/fig_mod847288609443_septic.pdf` — Vector figure (mismatch growth & twin repunit tower)
- `verification/verify_mod847288609443_septic.py` — Read-only pure standard-library verifier (`fractions`, `sys`)
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`

## Reproducing Verification
```bash
python3 -I -B verification/verify_mod847288609443_septic.py
python3 -I -B -O verification/verify_mod847288609443_septic.py
```
Expected final line (identical in both modes): `ALL CHECKS PASSED: 50/50` (exit code `0`).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25424895
