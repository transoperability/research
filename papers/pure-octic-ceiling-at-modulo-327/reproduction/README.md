# The Pure-Octic Ceiling at Modulo 3^27

Preprint archive package (`1.0.0`) for *The Pure-Octic Ceiling at Modulo 3^27: Activation of T_27 = 2*3^26, Mod-9 Expansion of t_8, and Exact m=14 Re-Convergence at 2*3^26*.

## Contents

- `paper/MOD7625597484987_OCTIC_1.0.0.pdf` — 3-page A4 manuscript.
- `paper/MOD7625597484987_OCTIC_1.0.0.tex` — LaTeX source.
- `paper/fig_mod7625597484987_octic.pdf` — Two-panel vector figure.
- `verification/verify_mod7625597484987_octic.py` — Read-only pure standard-library exact verifier (`52/52` checks).
- `SHA256SUMS` — SHA-256 digests of all package files.
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md` — Metadata and reproducibility records.

## Reproduction

```bash
python3 -I -B verification/verify_mod7625597484987_octic.py
python3 -I -B -O verification/verify_mod7625597484987_octic.py
```

Both invocations produce byte-identical stdout with zero floating-point operations.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25426123
