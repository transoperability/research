# Exact Crossover Surface, Quadratic Lower-Boundary Inversion, and Global Ordering of the Pinned-Endpoint Kurtosis Minimizer

Version 1.0.1 (21 December 2026) — Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326).

## Contents
- `SELF-24961794-H101_v1.0.1.pdf`: compiled 2-page A4 manuscript.
- `paper.tex`: LaTeX source file.
- `fig1_kurt_cross_bound.pdf`: Figure 1 vector PDF.
- `raw/make_fig1.py`: Figure 1 generation script (strictly `pathlib.Path`).
- `verify_kurt_cross_bound.py`: exact rational verifier (`fractions`, `sys`; zero floats, zero asserts; dual-mode identical under `-I -B` and `-O`; `--negative` exits `1`).
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.txt`, `SHA256SUMS`.

## Verification
```bash
python3 -I -B verify_kurt_cross_bound.py
python3 -O verify_kurt_cross_bound.py
python3 -I -B verify_kurt_cross_bound.py --negative
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25466398

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25489837
