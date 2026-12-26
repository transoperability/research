# Exact Closed-Form Monotonicity Boundary-Locking Exponent of the Stretched-Exponential Peak Variance Family

Concept family: `SELF-24961794-H119`
Version: `1.0.1`
Author: Henry Chan Jung (ORCID: 0009-0007-6512-3326), B2AGI - TRANSOPERABILITY

## Files
- `exact_gamma_mono_v1.0.1.pdf`: 2-page A4 manuscript PDF.
- `paper.tex`: Complete LaTeX source.
- `verify_exact_gamma_mono.py`: Pure standard-library exact rational verifier (`fractions.Fraction`, `sys`; zero floats, zero asserts).
- `raw/make_fig1.py`: Script that generates `raw/fig1_exact_gamma_mono.png` (300 DPI).
- `raw/fig1_exact_gamma_mono.png`: Figure 1 image.
- `RUN_RECORD.txt`: Exact verification run log and AST import audit.
- `CITATION.cff`: Citation metadata.
- `CHANGELOG.md`: Release history.
- `SHA256SUMS.txt`: SHA-256 digests for all 9 packaged companion files.

## Reproduction
```bash
python3 -I -B verify_exact_gamma_mono.py
python3 -O verify_exact_gamma_mono.py
python3 -I -B verify_exact_gamma_mono.py --negative
python3 raw/make_fig1.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25482891
