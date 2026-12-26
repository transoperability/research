# Wall-Constrained Exact Upper Bounds for Variance-Constrained Even Central Moments

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Version: 1.0.1 (Previous public version DOI: doi:10.5281/zenodo.25521929)
Date: 23 December 2026

## Contents
- `INTAKE-SELF-24961794-H134_1.0.1.pdf`: 2-page A4 manuscript.
- `paper.tex`: LaTeX source.
- `fig1_wall_even_max.pdf`: Vector figure (2 panels covering all three exact upper regimes).
- `raw/make_fig1.py`: Script that generates `fig1_wall_even_max.pdf`.
- `verify_wall_even_max.py`: Pure exact-rational verifier (`fractions`, `sys`; zero floating-point literals, zero `assert` statements).
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.txt`, `SHA256SUMS`.

## Reproduction
Run the verifier in both standard and optimized modes:
```sh
python3 -I -B verify_wall_even_max.py
python3 -I -B -O verify_wall_even_max.py
python3 -I -B verify_wall_even_max.py --negative
```
Expected summary: `PASSED=9 FAILED=0` (exit 0) for both standard and optimized modes (byte-identical output); `PASSED=2 FAILED=7` (exit 2) for `--negative`.

Compile the manuscript:
```sh
pdflatex paper.tex && pdflatex paper.tex
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25547785
