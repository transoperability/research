# Convex-Concave Structure of $\ln\gamma_{\mathrm{over}}(s^2)$ and Global Uniqueness of the Boundary-Locking Crossing

Companion package for `unimodality_convexity_v1.0.0.pdf` (version 1.0.0).

## Contents
- `unimodality_convexity_v1.0.0.pdf`: 2-page A4 manuscript.
- `paper.tex`: LaTeX source of the manuscript.
- `verify_unimodality_convexity.py`: Pure standard-library exact rational verifier (`fractions.Fraction` and `sys` only; zero floats, zero asserts).
- `raw/make_fig1.py`: Script generating Figure 1 (`matplotlib`, `numpy`, `pathlib`).
- `raw/fig1_unimodality_convexity.png`: 300 DPI two-panel Figure 1.
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.txt`, `SHA256SUMS.txt`.

## Verification
```bash
python3 -I -B verify_unimodality_convexity.py
python3 -O verify_unimodality_convexity.py
python3 -I -B verify_unimodality_convexity.py --negative  # exits with status 1
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25479168
