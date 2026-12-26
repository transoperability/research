# Sharp Support Complexity, Universal Height-One Classification, and Extremal Weight-Height Bounds on the Lorentz Cut-Cone Boundary (Version 1.0.1)

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY · https://www.transoperability.com/ · https://www.transoperability.org/ · ORCID: 0009-0007-6512-3326)
**Previous version:** https://doi.org/10.5281/zenodo.25467147

## Overview

This release package contains the complete LaTeX source, compiled 9-page A4 PDF manuscript (389193 bytes, SHA-256 `f232fce467857e48d17d7c6ad3372c61e1983388c839ec944e12476df8c8b7b2`), vector figure, and exact rational Python verifier establishing:
1. Exact minimal support complexity `m*(p; q) = r + s` across all openly realizable `(r, s)`-block partitions (Theorem 1);
2. Universal Height-One Classification `H*(p; q) = 1 <=> P = Q` across all signatures `(r, s)` with `r, s >= 1` and `r + s >= 3` (Theorem 2);
3. Unbounded divergence `H*/R -> infinity` via two exact infinite extremal families `(d, d; d+1, d)` and `(d, d; d+1, d+1)` (Theorem 3);
4. Minimal-Step Two-Star linear (`H* <= Q - 4`) and heavy-tail (`H* <= max(b_1 D_2, D_1)/g <= Q^2/8 + Q`, with `b_1 D_2 >= D_1` whenever `2 p_r <= P_1`) upper bounds (Theorem 4);
5. Exact forced zero-column, column-equality, and gap-2 height obstructions above `H_bal` (Proposition 1).

## Contents

- `main.pdf` / `height_complexity_1.0.1.pdf`: Compiled 9-page A4 manuscript.
- `main.tex`: Standalone LaTeX source.
- `fig_height_complexity_landscape.pdf`: Two-panel vector figure.
- `verify_height_complexity.py`: Standalone standard-library exact rational verifier (`fractions` and `sys` only; zero floats; zero `assert`; read-and-print only).
- `CITATION.cff`: Machine-readable citation metadata (`version: "1.0.1"`, `license: "CC-BY-4.0"`).
- `RUN_RECORD.txt`: Exact environment, build, and verification transcript.
- `SHA256SUMS.txt`: SHA-256 checksums of all bundled files (excluding `SHA256SUMS.txt` itself).

## Verification

```bash
python3 -I -S -B verify_height_complexity.py
python3 -O -I -S -B verify_height_complexity.py
python3 -I -S -B verify_height_complexity.py --negative
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25483615
