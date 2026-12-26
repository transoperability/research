# Unbounded Open-Realization Obstruction Gaps, Odd-Shift Congruence Cascades, and Dimensional Collapse on the Lorentz Cut-Cone Boundary

Author: Henry Chan Jung (ORCID: 0009-0007-6512-3326)  
Version: 1.0.0  
Date: December 2026

## Contents

- `main.pdf` — Compiled 8-page manuscript.
- `main.tex` — Complete LaTeX source.
- `fig_gap_cascade.pdf` — Two-panel vector figure (unbounded linear gap vs. collapse; two-parameter odd-shift cascade).
- `verify_gap_cascade.py` — Pure-rational standard-library verifier (`fractions`, `sys` only; zero floats, zero assertions, read-and-print only).
- `RUN_RECORD.txt` — Exact build and verification transcript.
- `SHA256SUMS.txt` — SHA-256 checksums for all package files.

## Verification

Run the standalone verifier in normal, optimized, and negative-control modes:

```bash
python3 -I -S -B verify_gap_cascade.py
python3 -O -I -S -B verify_gap_cascade.py
python3 -I -S -B verify_gap_cascade.py --negative
```

Expected results:
- Normal and `-O` modes print identical output (`517` exact rational certificates across Suites 1--3, `ALL_SUITES_PASS`) and exit with code `0`.
- `--negative` confirms that the globally balanced equal-anchor weight `u = (4, 3), v = (4, 1)` on `(9, 2; 10, 2)` forces both size-2 columns to vanish (`rank = 2 < 4`) and exits with code `2`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25467963
