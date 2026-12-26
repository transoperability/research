# Polynomial Equilibrium Bounds and Power-Utility Consistency in Resource-Dependent Weight-Scaled Congestion Games

Version: 1.0.0
Author: Henry Chan Jung (ORCID 0009-0007-6512-3326)
License: CC-BY-4.0

## Contents

- `rdws_polynomial_consistency_1.0.0.pdf` — Compiled manuscript (7 pages, 438,230 bytes, SHA-256 `890fbd12d1ac8f2f1b74b70eae1cf0a32cba6d8ee4e9f8dd015687ab33159997`)
- `main.tex` — LaTeX source (compiles cleanly with `pdflatex`, zero warnings)
- `CITATION.cff` — Machine-readable citation metadata
- `scripts/verify_rdws_bounds.py` — Exact rational verifier (Python standard library only, zero floating-point operations)
- `RUN_RECORD.md` — Build and verification record

## Reproducing the Verification

```bash
python3 -I -S -B -W error scripts/verify_rdws_bounds.py
python3 -O -I -S -B -W error scripts/verify_rdws_bounds.py
python3 -I -S -B -W error scripts/verify_rdws_bounds.py --negative
```

The first two commands exit with status `0` and produce byte-identical output confirming all four exact rational checks (polynomial kernel bounds, `Phi_c` lower-bound family, `q=8/9` vs `q=1` on `W89`, and `q=1/2` cycle + `q=2` restricted PNE failure). The `--negative` command perturbs each check past its threshold and exits with status `2`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25578829
