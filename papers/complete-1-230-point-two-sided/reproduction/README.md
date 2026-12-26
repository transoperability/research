# Complete 1,230-Point Two-Sided Skewness Ledger via Kink-Contact Three-Point Duality

Version: 1.0.0 (20 December 2026)
Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
ORCID: 0009-0007-6512-3326

## Contents
- `paper.tex`: LaTeX source for the 2-page A4 manuscript.
- `fig1_complete_twosided.pdf`: Vector 2-panel figure showing the kink-contact closure curve and complete 1,230-point ledger breakdown.
- `verify_mmv_complete_twosided.py`: Standalone exact rational verifier (`fractions.Fraction`, `math.isqrt`, `sys`; zero floats, zero asserts).
- `CHANGELOG.md`: Version history.
- `CITATION.cff`: Machine-readable citation metadata.
- `RUN_RECORD.txt`: Verification run log summary.
- `SHA256SUMS`: SHA-256 digests of the packaged source and figure files.

## Reproduction
```bash
python3 verify_mmv_complete_twosided.py
python3 -O verify_mmv_complete_twosided.py
python3 verify_mmv_complete_twosided.py --negative   # expected exit code 2
pdflatex -interaction=nonstopmode paper.tex
```
Expected verifier summary: `SUMMARY PASSED=8 FAILED=0`, `GRID_TOTAL=1230 CLOSED_BOTH=1230 OPEN=0`, `KC_LOWER_CLOSED=626`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25423677
