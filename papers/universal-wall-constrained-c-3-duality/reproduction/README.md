# Universal Wall-Constrained C3 Duality and Simultaneous Three-Point Extremal Attainment

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Websites: https://www.b2agi.com | https://www.transoperability.com | https://www.transoperability.org
Version: 1.0.1
Date: 25 December 2026

## Contents
- `universal-wall-constrained-c-3-duality-1.0.1.pdf`: Revised A4 manuscript.
- `paper.tex`: LaTeX source.
- `fig1_wall_general_c3.pdf`: Vector figure (2 panels).
- `raw/make_fig1.py`: Script that generates `fig1_wall_general_c3.pdf`.
- `verify_wall_general_c3.py`: Pure exact-rational verifier (`fractions`, `sys`; zero floating-point literals, zero `assert` statements).
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.txt`, `SHA256SUMS`.

## Reproduction
Run the verifier in both standard and optimized modes:
```sh
python3 -I -B verify_wall_general_c3.py
python3 -I -B -O verify_wall_general_c3.py
python3 -I -B verify_wall_general_c3.py --negative
```
Expected summary: `PASSED=8 FAILED=0` (exit 0) for both standard and optimized modes (byte-identical output); `PASSED=2 FAILED=6` (exit 2) for `--negative`. Unsupported CLI flags are rejected with exit status 2.

Compile the manuscript:
```sh
pdflatex paper.tex && pdflatex paper.tex && pdflatex paper.tex
```

Paper and reproduction archive (concept DOI): https://doi.org/10.5281/zenodo.25522909

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25626498
