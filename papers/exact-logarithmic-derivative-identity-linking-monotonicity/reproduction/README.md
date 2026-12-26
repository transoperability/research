# Exact Logarithmic-Derivative Identity Linking the Exponents

Companion release package for *An Exact Logarithmic-Derivative Identity Linking Monotonicity and Overshooting Boundary-Locking Exponents* (Version 1.0.3, 23 December 2026).

- **Previous public version DOI:** `doi:10.5281/zenodo.25527741`
- **Prior version 1.0.1 DOI:** `doi:10.5281/zenodo.25509998`

## Contents

- `exact-logarithmic-derivative-identity-linking-monotonicity-1.0.3.pdf`: Compiled A4 manuscript PDF.
- `paper.tex`: LaTeX source.
- `verify_exact_gap_identity.py`: Pure exact rational verifier (`fractions.Fraction`, `sys`).
- `raw/make_fig1.py`: Script that generates Figure 1.
- `raw/fig1_exact_gap_identity.png`: 300 DPI two-panel figure.
- `CITATION.cff`: Citation metadata.
- `CHANGELOG.md`: Version history.
- `RUN_RECORD.txt`: Verification run log and AST import record.
- `out_norm.txt`, `out_opt.txt`: Captured dual-mode verifier outputs.
- `SHA256SUMS`: SHA-256 checksums for all files in this package.

## Reproduction

```bash
python3 -I -S -B -W error verify_exact_gap_identity.py
python3 -I -S -B -O -W error verify_exact_gap_identity.py
python3 -I -S -B -W error verify_exact_gap_identity.py --negative
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25554656

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25648814
