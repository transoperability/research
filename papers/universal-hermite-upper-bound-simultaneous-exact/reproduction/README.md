# A Universal Hermite Upper Bound and Simultaneous Exact Attainment for Variance-Constrained Even Central Moments

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID https://orcid.org/0009-0007-6512-3326)
Version: 1.0.1 (22 December 2026)
Previous public version DOI: https://doi.org/10.5281/zenodo.25516780

## Contents
- `INTAKE-SELF-24961794-H133_1.0.1.pdf`: 2-page A4 manuscript.
- `paper.tex`: LaTeX source.
- `fig1_hermite_even_max.pdf`: Vector figure (2 panels; left panel updated to show $H_4$ exact on $[1/25,16/175]$, dotted above $16/175$, and $H^*_4$ exact on $(16/175,1/10]$).
- `raw/make_fig1.py`: Script that generates `fig1_hermite_even_max.pdf`.
- `verify_hermite_even_max.py`: Pure exact-rational verifier (`fractions`, `sys`; zero floating-point literals, zero `assert` statements).
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.txt`, `SHA256SUMS`.

## Reproduction
```sh
python3 -I -B verify_hermite_even_max.py
python3 -I -B -O verify_hermite_even_max.py
python3 -I -B verify_hermite_even_max.py --negative
```
Expected summary: `PASSED=8 FAILED=0` (exit 0) for both standard and optimized modes (byte-identical output); `PASSED=2 FAILED=6` (exit 2) for `--negative`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25547568
