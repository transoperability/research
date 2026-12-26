# Universal Odd-Moment Sign-Lock Threshold and Exact Two-Point Attainment for Bounded Centered Distributions

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID https://orcid.org/0009-0007-6512-3326)
Version: 1.0.1 (22 December 2026)
Previous public version DOI: https://doi.org/10.5281/zenodo.25515354

## Contents
- `INTAKE-SELF-24961794-H130_1.0.1.pdf`: 2-page A4 manuscript.
- `paper.tex`: LaTeX source.
- `fig1_odd_sign_lock.pdf`: Vector figure (2 panels).
- `raw/make_fig1.py`: Script that generates `fig1_odd_sign_lock.pdf`.
- `verify_odd_sign_lock.py`: Pure exact-rational verifier (`fractions`, `sys`; zero floating-point literals, zero `assert` statements).
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.txt`, `SHA256SUMS`.

## Reproduction
```sh
python3 -I -B verify_odd_sign_lock.py
python3 -I -B -O verify_odd_sign_lock.py
python3 -I -B verify_odd_sign_lock.py --negative
```
Expected summary: `PASSED=11 FAILED=0` (exit 0) for both standard and optimized modes (byte-identical output); `PASSED=2 FAILED=9` (exit 2) for `--negative`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25547314
