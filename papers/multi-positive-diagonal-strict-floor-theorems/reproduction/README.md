# Multi-Positive Diagonal Strict-Floor Theorems, Universal (r+s)-Orbit Pair-Sum Determinants, and Exact Modular-Collapse Obstructions on the Lorentz Cut-Cone Boundary

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)

## Contents
- `main.pdf` — Typeset manuscript (7 pages, A4).
- `main.tex` — LaTeX source.
- `fig_multiposfloor.pdf` — Two-panel phase-transition and periodic modular-collapse spike figure.
- `verify_multiposfloor.py` — Pure standard-library (`fractions.Fraction`, `sys`) exact rational verifier (zero floats, zero asserts).
- `CITATION.cff` — Machine-readable citation metadata.
- `RUN_RECORD.txt` — Exact verification command outputs and environment record.
- `SHA256SUMS.txt` — SHA-256 digests of all bundled files.

## Verification
```bash
python3 -I -S -B verify_multiposfloor.py
python3 -I -S -B -O verify_multiposfloor.py
python3 -I -S -B verify_multiposfloor.py --negative
```
The first two commands produce identical exit-0 output; `--negative` exits with code 2 certifying the three sharp obstruction witnesses `(4^4; 4, 15)`, `(5^4; 5, 18)`, and `(4^5; 4, 25)`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25467213
