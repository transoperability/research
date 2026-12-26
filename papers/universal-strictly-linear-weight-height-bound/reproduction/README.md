# Universal Strictly Linear Weight-Height Bound on the Multi-Positive Lorentz Cut-Cone Boundary via Coprime-Tail Stars

Author: Henry Chan Jung (ORCID: 0009-0007-6512-3326)  
Version: 1.0.0  
Date: December 2026

## Contents

- `main.pdf` — Compiled 7-page manuscript.
- `main.tex` — Complete LaTeX source.
- `fig_linear_height.pdf` — Two-panel vector figure (elimination of quadratic barrier; complete regime tiling).
- `verify_linear_height.py` — Pure-rational standard-library verifier (`fractions`, `sys` only; zero floats, zero assertions, read-and-print only).
- `RUN_RECORD.txt` — Exact build and verification transcript.
- `SHA256SUMS.txt` — SHA-256 checksums for all package files.

## Verification

Run the standalone verifier in normal, optimized, and negative-control modes:

```bash
python3 -I -S -B verify_linear_height.py
python3 -O -I -S -B verify_linear_height.py
python3 -I -S -B verify_linear_height.py --negative
```

Expected results:
- Normal and `-O` modes print identical output (`1875` exact rational certificates across Suites 1--3, `ALL_SUITES_PASS`) and exit with code `0`.
- `--negative` confirms that applying the Coprime-Tail Star orbit at the excluded boundary `c = q_s` on `(4, 4; 5, 4)` produces `det = 0` (`singular_matrix`) and exits with code `2`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25467183
