# A four-cycle class in even cycle decompositions of circulants and products of odd cycles

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `certificates/circulant_witnesses.json`
- `certificates/torus_tiles.json`
- `inputs/PRESEAL.md`
- `inputs/PRESEAL.sha256`
- `inputs/solve_witnesses.py`
- `proof_files/mapping_circulant_ecd.md`
- `verification/CirculantEcdBounds.lean`
- `verification/CirculantEcdGluing.lean`
- `verification/CirculantEcdO4O5.lean`
- `verification/verify_circulant_ecd.py`

## Replay

Run from this folder:

- `$HOME/.elan/bin/lean -DwarningAsError=true verification/CirculantEcdBounds.lean`
- `$HOME/.elan/bin/lean -DwarningAsError=true verification/CirculantEcdGluing.lean`
- `$HOME/.elan/bin/lean -DwarningAsError=true verification/CirculantEcdO4O5.lean`
- `/usr/bin/python3 -I -B -O verification/verify_circulant_ecd.py`
- `$HOME/.elan/bin/lean -DwarningAsError=true verification/CirculantEcdBounds.lean`
- `$HOME/.elan/bin/lean -DwarningAsError=true verification/CirculantEcdGluing.lean`
- `$HOME/.elan/bin/lean -DwarningAsError=true verification/CirculantEcdO4O5.lean`
- `/usr/bin/python3 -I -B -O verification/verify_circulant_ecd.py`
- `$HOME/.elan/bin/lean -DwarningAsError=true verification/CirculantEcdBounds.lean`
- `$HOME/.elan/bin/lean -DwarningAsError=true verification/CirculantEcdO4O5.lean`
- `/usr/bin/python3 -I -B -O verification/verify_circulant_ecd.py`
