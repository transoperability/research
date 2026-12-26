# Universal Hermite Upper Bounds for Non-Integer and Exponential Absolute Moments Under Prescribed Mean, Mean Absolute Deviation, and Variance

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Version: 1.0.1
Date: 23 December 2026
Previous public version DOI: doi:10.5281/zenodo.25521983

## Contents
- `SELF-24961794-H135_1.0.1.pdf`: 2-page A4 manuscript.
- `paper.tex`: LaTeX source.
- `fig1_general_hermite.pdf`: Vector figure (2 panels).
- `raw/make_fig1.py`: Script that generates `fig1_general_hermite.pdf`.
- `verify_general_hermite.py`: Pure exact-rational verifier (`fractions`, `sys`; zero floating-point literals, zero `assert` statements).
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.txt`, `SHA256SUMS`.

## Reproduction
Run the verifier in both standard and optimized modes:
```sh
python3 -I -B verify_general_hermite.py
python3 -I -B -O verify_general_hermite.py
python3 -I -B verify_general_hermite.py --negative
```
Expected summary: `PASSED=8 FAILED=0` (exit 0) for both standard and optimized modes (byte-identical output); `PASSED=2 FAILED=6` (exit 2) for `--negative`.

Compile the manuscript:
```sh
pdflatex paper.tex && pdflatex paper.tex
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25547590
