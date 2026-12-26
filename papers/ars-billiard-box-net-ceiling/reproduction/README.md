# The four-box bound for cyclic billiard strips with symmetric corner cuts

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `verification/BilliardBoxCeiling.lean`
- `verification/lean_scope.md`
- `verification/verify_symmetric_strip.py`
- `witnesses/billiard_box_witnesses.json`

## Replay

Run from this folder:

- `lean -DwarningAsError=true verification/BilliardBoxCeiling.lean`
- `python3 -I -B -O verification/verify_symmetric_strip.py`
