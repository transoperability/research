# Exact Parity Obstruction in Four Blocks and Universal Open Realizability for All k >= 5 Blocks on the Lorentz Cut-Cone Boundary

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID: 0009-0007-6512-3326)

## Contents

- `main.tex` — Complete LaTeX source of the manuscript (10 pages).
- `main.pdf` — Compiled PDF manuscript.
- `fig_kblock_classification.pdf` — Two-panel vector figure (global phase diagram and multi-block splitting engine).
- `verify_kblock_classification.py` — Standalone standard-library Python verifier (`fractions`, `sys` only; pure exact rational arithmetic; zero floats; zero `assert`).
- `CITATION.cff` — Citation metadata.
- `RUN_RECORD.txt` — Exact verification transcript and environment record.

## Reproducing the Exact Verification

```bash
python3 -I -S -B verify_kblock_classification.py
python3 -I -S -B -O verify_kblock_classification.py
python3 -I -S -B verify_kblock_classification.py --negative
```

The first two commands produce identical output certifying 1,555 exact rational witnesses with exit code 0. The `--negative` command executes deliberate falsification checks on the obstructed partition `(2; 3, 2, 2)` and the degenerate midpoint split `P = 4, R* = 2`, exiting with status code 2.

## AI Tools Disclosure

AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25467168
