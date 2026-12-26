# Quadratic coercivity and a positive-drift ray in a two-species switch network

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `verification/MultiSpeciesMMatrix.lean`
- `verification/lean_scope.md`
- `verification/verify_mmatrix_2d.py`
- `witnesses/mmatrix_witnesses.json`

## Replay

Run from this folder:

- `"$HOME/.elan/bin/lean" -DwarningAsError=true verification/MultiSpeciesMMatrix.lean`
- `/usr/bin/python3 -I -B verification/verify_mmatrix_2d.py`
