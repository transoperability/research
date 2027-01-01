# Global-in-gamma Root Separation, Exact Pivot Invariance, and Monotone Branch Structure of the Pinned-Endpoint Kurtosis Minimizer

Version 1.0.3 (January 2, 2027) — Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326).

## Contents
- `25857923_1.0.3.pdf`: compiled 2-page A4 manuscript.
- `paper.tex`: LaTeX source file.
- `fig1_kurt_global_ivt.pdf`: Figure 1 vector PDF.
- `raw/make_fig1.py`: Figure 1 generation script (strictly `pathlib.Path`).
- `verify_kurt_global_ivt.py`: exact rational verifier (`fractions`, `sys`; zero floats, zero asserts; dual-mode identical under `-I -B` and `-O`; `--negative` exits `1`; unknown args exit `2`).
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.txt`, `SHA256SUMS`.

## Verification
```bash
python3 -I -B verify_kurt_global_ivt.py
python3 -O verify_kurt_global_ivt.py
python3 -I -B verify_kurt_global_ivt.py --negative
```

Concept DOI: https://doi.org/10.5281/zenodo.25466355
Previous version (1.0.2): https://doi.org/10.5281/zenodo.25857923

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25872190
