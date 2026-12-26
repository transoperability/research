# Exact Global Diagonal Constant c*(r) for All r >= 2 on the Lorentz Cut-Cone Boundary

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Version: 1.0.0
DOI: 10.5281/zenodo.25466814
License: CC-BY-4.0

## Summary

This package contains the manuscript, vector figure, and standalone exact rational verifier establishing the complete closed-form classification of the global symmetric weight-height constant `c*(r)` on the Lorentz cut-cone boundary for every integer `r >= 2`:

- Sporadic regime: `c*(2) = 3/5`, `c*(3) = 3/7`, `c*(4) = 3/8`.
- Universal four-periodic regime (`r >= 5`): `c*(r) = 1/4 + alpha(r mod 4) / (12r)` with `(alpha(0), alpha(1), alpha(2), alpha(3)) = (0, 5, 2, 3)`.
- Odd-parity jump at `r = 1 (mod 4)`: total balance at `(3^r; 2, 2)` forces `sum u_i >= r + 1`, lifting `c*(r)` from the naive `d = 2` level `1/4 + 3/(12r)` to `1/4 + 5/(12r)` (e.g. `c*(5) = 1/3`, `c*(9) = 8/27`).

## Contents

- `main.pdf` (379,079 bytes, 9 pages A4, SHA-256 `071af19b2a847120468ed04d2e0ed10b14ef2dba8b558253f647fd51f60dee35`)
- `main.tex` — LaTeX source (compiles cleanly with `pdflatex`, zero warnings, zero overfull boxes)
- `fig_allrglobalconst.pdf` — 2-panel vector figure
- `verify_allrglobalconst.py` — Pure Python 3 standard-library exact rational verifier (`fractions.Fraction` and `sys` only; zero floats; zero `assert` statements)
- `CITATION.cff` — Citation metadata
- `RUN_RECORD.txt` — Exact build and verification record
- `SHA256SUMS.txt` — SHA-256 integrity manifest

## Reproducibility

```bash
python3 -I -S -B verify_allrglobalconst.py
python3 -I -S -B -O verify_allrglobalconst.py
python3 -I -S -B verify_allrglobalconst.py --negative
sha256sum -c SHA256SUMS.txt
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25466814
