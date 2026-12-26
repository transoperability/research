# Exact Two-Sided Fourth-Moment Sandwich, Extremal Dual Polynomials, and Complete Ordering of Asymmetric Pinned Laws on [-L, M]

- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)
- **Sites:** https://www.transoperability.com/ · https://www.transoperability.org/
- **Version:** `1.0.1` (22 December 2026)

## Contents
- `paper.tex` — LaTeX source
- `fig1_asym_sandwich.png` — 300 DPI PNG figure
- `verify_asym_sandwich.py` — Pure exact-rational (`fractions.Fraction`, `sys`) dual-mode verifier
- `raw/make_fig1.py` — Figure generation script
- `README.md`, `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.txt` — Companion metadata
- `SHA256SUMS.txt` — SHA-256 checksums for all packaged entries including the compiled PDF

## Verification
- Dual-mode exact run: `python3 -I -B verify_asym_sandwich.py` and `python3 -O verify_asym_sandwich.py` (`SUMMARY=6/6`, `BOUNDARY_COLLAPSE_CHECKS=6/6`, byte-identical stdout)
- Negative control: `python3 -I -B verify_asym_sandwich.py --negative` (exit `1`)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25509005
