# An Exact Atlas of the Sixteen Optimal 4-Bit S-Box Classes

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `raw/affine_search_5.txt`
- `raw/atlas_metrics_16.txt`
- `verification/INDEP.log`
- `verification/LEAN.log`
- `verification/Optimal4BitPareto.lean`
- `verification/VERIFY.log`
- `verification/indep_sbox_pareto.py`
- `verification/lean_scope.md`
- `verification/verify_sbox_16classes_pareto.py`

## Replay

Run from this folder:

- `python3 -I -B verification/verify_sbox_16classes_pareto.py`
- `lean -DwarningAsError=true verification/Optimal4BitPareto.lean`
- `python3 -I -B verification/indep_sbox_pareto.py`
