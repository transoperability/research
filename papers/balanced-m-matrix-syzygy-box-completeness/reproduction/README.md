# Balanced M-Matrix Syzygy-Box Completeness, Monotone (s-1)-Ray Lattice Walks, and Full Palindromic Set Equality for Bresinsky-Komeda and Higher-Dimensional Numerical Semigroups

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)  
**Version:** 1.0.0  
**DOI:** `10.5281/zenodo.25451449`  
**License:** CC-BY-4.0

## Contents

- `mmatrixbox_frob_boundary_1.0.0.pdf` — Compiled manuscript (PDF).
- `main.tex` — LaTeX source of the manuscript.
- `fig_mmatrixbox_frob.pdf` — Publication figure illustrating the Monotone 3-Ray Walk and 4-face boundary sharpness.
- `verify_mmatrixbox_frob.py` — Standalone exact integer/rational Python verification script (standard library only: `fractions`, `sys`; zero floats, zero `assert` statements).
- `CITATION.cff` — Citation metadata.
- `SHA256SUMS` — SHA-256 checksums for all bundled files.

## Verification

Run the standalone verifier in isolated dual mode and negative-control mode:

```bash
python3 -I -S -B verify_mmatrixbox_frob.py
python3 -I -S -B -O verify_mmatrixbox_frob.py
python3 -I -S -B verify_mmatrixbox_frob.py --negative   # exits with code 2
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25451449
