# Friction Polygons That Keep Chosen Directions Exact: Optimal Placement of the Remaining Facets

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Version: 1.0.1
Date: 23 December 2026
Previous public version DOI: doi:10.5281/zenodo.25524318

## Contents
- `INTAKE-HARV-2324_1.0.1.pdf`: Manuscript PDF.
- `paper.tex`: LaTeX source.
- `fig1_friction_polygons.pdf`: Vector figure.
- `raw/make_fig1.py`: Script that generates `fig1_friction_polygons.pdf`.
- `verify_friction_polygons.py`: Pure exact-rational verifier (`fractions`, `sys`; zero floating-point literals, zero `assert` statements).
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.txt`, `SHA256SUMS`.

## Reproduction
```sh
python3 -I -B verify_friction_polygons.py
python3 -I -B -O verify_friction_polygons.py
python3 -I -B verify_friction_polygons.py --negative
```
Expected summary: `PASSED=7 FAILED=0` (exit 0) for both standard and optimized modes (byte-identical output); `PASSED=0 FAILED=7` (exit 2) for `--negative`.

Compile the manuscript:
```sh
pdflatex paper.tex && pdflatex paper.tex
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25547618
