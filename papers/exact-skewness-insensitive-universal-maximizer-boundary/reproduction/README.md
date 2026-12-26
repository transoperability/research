# Exact Skewness-Insensitive Universal Maximizer and Boundary Failure of Minimum Universality Under Fixed Support, Mean Absolute Deviation, and Variance

Version 1.0.0 (20 December 2026) — Henry Chan Jung (`B2AGI · TRANSOPERABILITY`)

## Contents
- `SELF-24961794-H86_1.0.0.pdf`: Standalone 2-page A4 manuscript.
- `paper.tex`, `fig1_phase_dual.pdf`: LaTeX source and vector figure.
- `verify_skew_boundary.py`: Pure Python standard-library exact rational verifier (`fractions.Fraction`, `sys`; zero floats, zero assertions).
- `raw/make_fig1.py`: Standalone vector figure generator (kept separate from top-level verifier).
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.txt`, `SHA256SUMS`: Release metadata and checksums.

## Reproduction
```bash
python3 verify_skew_boundary.py
python3 raw/make_fig1.py
pdflatex -interaction=nonstopmode paper.tex
pdflatex -interaction=nonstopmode paper.tex
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25460657
