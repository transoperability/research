# A local two-edge proof for a mixed covering split, with Lean checks

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `certificates/a3_5_3_19.cnf`
- `certificates/a3_5_3_19.drat`
- `inputs/PRESEAL.sha256`
- `proof_files/mapping_mixed_covering.md`
- `raw/solve_kolev.py`
- `verification/MixedCoveringBounds.lean`
- `verification/verify_mixed_covering.py`
- `witnesses/mixed_covering_witnesses.json`

## Replay

Run from this folder:

- `lean -DwarningAsError=true verification/MixedCoveringBounds.lean`
- `/usr/bin/python3 -I -B verification/verify_mixed_covering.py`
