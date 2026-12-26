# Helping cousins: optimal effort is ordered by relatedness, but not strictly

**Version:** 1.0.1 (2026-12-22)  
**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)  
**DOI:** `doi:10.5281/zenodo.25545056` (Previous version: `doi:10.5281/zenodo.25522545`)

## Contents
- `paper.tex` — LaTeX source for the manuscript.
- `INTAKE-HARV-2331_1.0.1.pdf` — compiled PDF.
- `verify_cousin_effort.py` — stdlib-only exact rational verifier (`python3 -I`, read-and-print only).
- `verify_cousin_effort.log` — recorded verification output (dual-mode and negative control).
- `raw/` — background reference script (not run during verification).
- `README.md`, `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`.

## Reproducing the verification
```bash
python3 -I verify_cousin_effort.py
python3 -I -O verify_cousin_effort.py
python3 -I verify_cousin_effort.py --negative-check
```
The first two commands print `COUSIN_EFFORT_PASS` with identical output and exit code `0`. The third command injects a false maximizer at $\rho=1/2$ and exits with nonzero status.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25545056
