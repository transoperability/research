# Rational Bounds for Symmetric Spectra of 7x7 Locally Positive Semidefinite Matrices

Version: 1.0.0
Author: Henry Chan Jung (ORCID 0009-0007-6512-3326)
License: CC-BY-4.0

## Contents

- `n7_lpsd_rational_bounds_1.0.0.pdf` — Compiled manuscript (8 pages, 369,881 bytes, SHA-256 `086ea64bf123de3125f29d0f5ef90d8ad317a84c6e9eaefa712cb8b966d7369b`)
- `main.tex` — LaTeX source (compiles cleanly with `pdflatex`, zero warnings)
- `CITATION.cff` — Machine-readable citation metadata
- `scripts/verify_n7_lpsd_bounds.py` — Exact rational verifier (Python standard library only, zero floating-point operations)
- `RUN_RECORD.md` — Build and verification record

## Reproducing the Verification

```bash
python3 -I -S -B -W error scripts/verify_n7_lpsd_bounds.py
python3 -O -I -S -B -W error scripts/verify_n7_lpsd_bounds.py
python3 -I -S -B -W error scripts/verify_n7_lpsd_bounds.py --negative
```

The first two commands exit with status `0` and produce byte-identical output confirming all four exact rational checks (`(7,2,2)`, `(7,3,2)`, `(7,2,3)` cube-axes-and-diagonals frame, and `(7,2,3)` equal-norm degree-4 Delsarte bound). The `--negative` command perturbs each certificate past its certified threshold and exits with status `2`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25578799
