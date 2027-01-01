# Convex-Concave Criterion for Global Uniqueness of the Boundary-Locking Crossing, with Numerical Evidence for $\ln\gamma_{\mathrm{over}}(s^2)$

Companion package for `convex-concave-criterion-25479168-1.0.1.pdf` (version 1.0.1).

## Contents
- `convex-concave-criterion-25479168-1.0.1.pdf`: 2-page A4 manuscript.
- `paper.tex`: LaTeX source of the manuscript.
- `verify_unimodality_convexity.py`: Pure standard-library rational verifier (`fractions.Fraction` and `sys` only; zero floats, zero asserts).
- `raw/make_fig1.py`: Script generating Figure 1 (`matplotlib`, `numpy`, `pathlib`).
- `raw/fig1_unimodality_convexity.png`: 300 DPI two-panel Figure 1.
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.txt`, `SHA256SUMS`.

## Verification
```bash
python3 -I -S -B -W error verify_unimodality_convexity.py
python3 -O verify_unimodality_convexity.py
python3 -I -B verify_unimodality_convexity.py --negative       # exits with status 1
python3 -I -B verify_unimodality_convexity.py --negative-sign  # exits with status 1
python3 -I -B verify_unimodality_convexity.py --bogus          # exits with status 2
```

Prior published version (v1.0.0): https://doi.org/10.5281/zenodo.25479168
Concept DOI: https://doi.org/10.5281/zenodo.25479167

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25861035
