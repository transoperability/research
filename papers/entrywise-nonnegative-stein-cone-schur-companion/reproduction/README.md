# The Entrywise-Nonnegative Stein Cone for Schur Companion Matrices

Version: 1.0.0
Author: Henry Chan Jung (ORCID 0009-0007-6512-3326)
License: CC-BY-4.0

## Contents

- `schur_companion_stein_cone_1.0.0.pdf` — Compiled manuscript (7 pages, 357,466 bytes, SHA-256 `5a7a68a462757c12716c7fc7283988e0181f22b94d9d9b7692d858e86e1c8b7a`)
- `main.tex` — LaTeX source (compiles cleanly with `pdflatex`, zero warnings)
- `CITATION.cff` — Machine-readable citation metadata
- `scripts/verify_schur_stein_cone.py` — Exact rational verifier (Python standard library only, zero floating-point operations)
- `RUN_RECORD.md` — Build and verification record

## Reproducing the Verification

```bash
python3 -I -S -B -W error scripts/verify_schur_stein_cone.py
python3 -O -I -S -B -W error scripts/verify_schur_stein_cone.py
python3 -I -S -B -W error scripts/verify_schur_stein_cone.py --negative
```

The first two commands exit with status `0` and produce byte-identical output confirming all four exact rational checks (`K_2` classification & non-containment, deadbeat obstruction for `n=2..5`, `K_3` strict interior witness, and all 553 step-1/5 Schur-3 lattice points with exact boundary nullvector). The `--negative` command perturbs each check past its threshold and exits with status `2`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25578996
