# Weighted M-Matrix Syzygy Systems, Bezout Conic Lattice Generation, and Unrestricted Positivity-Preserving Greedy Walks for Non-Symmetric and Higher-Dimensional Numerical Semigroups

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)  
**Version:** 1.0.0  
**DOI:** `10.5281/zenodo.25452489`  
**License:** CC-BY-4.0

## Contents

- `weighted_mmatrix_frob_1.0.0.pdf` — Compiled manuscript (PDF).
- `main.tex` — LaTeX source of the manuscript.
- `fig_weighted_mmatrix_frob.pdf` — Publication figure illustrating the Unrestricted Greedy Walk and 4-face sharpness for `W4-ALL2`.
- `verify_weighted_mmatrix_frob.py` — Standalone exact integer/rational Python verification script (standard library only: `fractions`, `sys`; zero floats, zero `assert` statements).
- `CITATION.cff` — Citation metadata.
- `SHA256SUMS` — SHA-256 checksums for all bundled files.

## Verification

Run the standalone verifier in isolated dual mode and negative-control mode:

```bash
python3 -I -S -B verify_weighted_mmatrix_frob.py
python3 -I -S -B -O verify_weighted_mmatrix_frob.py
python3 -I -S -B verify_weighted_mmatrix_frob.py --negative   # exits with code 2
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25452489
