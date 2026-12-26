# Sharp Variance-Constrained Even Central Moment Lower Bounds and Simultaneous Three-Point Attainment

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Version: 1.0.0
Date: 22 December 2026

## Contents
- `SELF-24961794-H132_v1.0.0.pdf`: 2-page A4 manuscript.
- `paper.tex`: LaTeX source.
- `fig1_var_even_min.pdf`: Vector figure (2 panels).
- `raw/make_fig1.py`: Script that generates `fig1_var_even_min.pdf`.
- `verify_var_even_min.py`: Pure exact-rational verifier (`fractions`, `sys`; zero floating-point literals, zero `assert` statements).
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.txt`, `SHA256SUMS`.

## Reproduction
Run the verifier in both standard and optimized modes:
```sh
python3 -I -B verify_var_even_min.py
python3 -I -B -O verify_var_even_min.py
python3 -I -B verify_var_even_min.py --negative
```
Expected summary: `PASSED=8 FAILED=0` (exit 0) for both standard and optimized modes (byte-identical output); `PASSED=2 FAILED=6` (exit 2) for `--negative`.

Compile the manuscript:
```sh
pdflatex paper.tex && pdflatex paper.tex
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25516030
