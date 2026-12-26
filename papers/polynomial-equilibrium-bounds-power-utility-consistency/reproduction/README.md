# Polynomial Equilibrium Bounds and Power-Utility Consistency in Resource-Dependent Weight-Scaled Congestion Games

Version: 1.0.1 (Previous public version 1.0.0: doi:10.5281/zenodo.25578829)
Author: Henry Chan Jung (ORCID 0009-0007-6512-3326)
License: CC-BY-4.0

## Contents

- `rdws_polynomial_consistency_1.0.1.pdf` — Compiled manuscript (8 pages, 459,362 bytes, SHA-256 `129128df5fd897cc8da6e799ccdbc5c780a3ddd4559a08d2ec933269b9e34d3d`)
- `main.tex` — LaTeX source (compiles cleanly with `pdflatex`, zero warnings)
- `CITATION.cff` — Machine-readable citation metadata
- `CHANGELOG.md` — Summary of changes from Version 1.0.0
- `scripts/verify_rdws_bounds.py` — Exact rational verifier (Python standard library only, zero floating-point operations)
- `RUN_RECORD.md` — Build and verification record
- `SHA256SUMS.txt` — SHA-256 checksums for all release files

## Reproducing the Verification

```bash
python3 -I -S -B -W error scripts/verify_rdws_bounds.py
python3 -O -I -S -B -W error scripts/verify_rdws_bounds.py
python3 -I -S -B -W error scripts/verify_rdws_bounds.py --negative
```

The first two commands exit with status `0` and produce byte-identical output confirming all four exact rational checks (polynomial kernel bounds and cubic minimum integer proof, `Phi_c` lower-bound family and `L = 15d` threshold checks, `q=8/9` vs `q=1` on `W89`, and `q=1/2` cycle + `q=2` restricted PNE failure). The `--negative` command perturbs each check past its threshold and exits with status `2`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25651351
