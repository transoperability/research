# Explicit Fundamental Triangles of Determinant +-c, Unconditional Odd-Sum Non-Collinearity, and Complete Unshifted Single-Lift Classification for Two-Block Diagonal Partitions on the Lorentz Cut-Cone Boundary (Version 1.0.1)

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Previous version: https://doi.org/10.5281/zenodo.25467993

## Contents

- `main.pdf` / `noncollinear_1.0.1.pdf`: 6-page compiled manuscript (A4, 443275 bytes, SHA-256 `b81c6505a1f78a09f0faf6934b33ec8ab6c20166bb6c2a2d5e5df82db527b8ee`).
- `main.tex`: LaTeX source for the manuscript.
- `fig_noncollinear.pdf`: Two-panel vector figure (fundamental triangle at d=7, c=7, r=2 vs. r=6 collinear collapse, and distribution of all 845 verified triangles).
- `verify_noncollinear.py`: Pure-rational Python standard-library verifier (`fractions.Fraction` and `sys` only; zero floating-point arithmetic, zero `assert` statements).
- `CITATION.cff`: Citation metadata (`version: "1.0.1"`, `license: "CC-BY-4.0"`).
- `RUN_RECORD.txt`: Exact build and verification command log.
- `SHA256SUMS.txt`: SHA-256 checksums for all bundled files (excluding `SHA256SUMS.txt` itself).

## Verification

Run the pure-rational verifier in normal, optimized, and falsification-control modes:

```bash
python3 -I -S -B verify_noncollinear.py
python3 -O -I -S -B verify_noncollinear.py
python3 -I -S -B verify_noncollinear.py --negative
```

- Normal and optimized runs produce byte-identical stdout, empty stderr, and exit with code 0.
- Suite 1 audits 845 closed-form fundamental triangles (`d in [4, 20]`, `2d < Q <= 3d + 15`).
- Suite 2 cross-verifies exact Q-rank 4 on all 100 odd-S instances (`d in [4, 12]`, `2d < Q <= 2d + 15`, `c` dividing neither `u_1` nor `u_2`).
- Suite 3 audits Theorem 2 on all 168 divisibility-locus partitions (`d in [4, 12]`, `2d < Q <= 2d + 15`): 96 even + 59 odd (`c >= 3`: 11 at `c = 3`, 48 at `c >= 4`) cleared, 13 odd with `c = 2` not clearable, and exact rank 4 at `t = 1` on all 168/168.
- The `--negative` falsification control verifies collinear collapse at `r = c - 1` (`d = 7, q = (7, 12), u = (6, 7), v = (1, 7)`, all 6 coupled starting points on `x = 5`, `rank = 3 < 4`) and exits with code 2.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25483743
