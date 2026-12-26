# Integer affine certificates for embedded mass-action networks

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `raw/REPORT.md`
- `verification/GacDissipationCone.lean`
- `verification/GacDissipationConeChecked.lean`
- `verification/lean_scope.md`
- `verification/lean_scope_v2.md`
- `verification/verify_gac_dissipation_cone_20261203.py`
- `witnesses/gac_cone_witnesses.json`

## Replay

Run from this folder:

- `lean -DwarningAsError=true verification/GacDissipationConeChecked.lean`
- `/usr/bin/python3 -I -B verification/verify_gac_dissipation_cone_20261203.py`
