# A certificate proof of EFX existence for seven chores and three agents

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `certificates/REPORT.md`
- `verification/EfxChoresSoundness.lean`
- `verification/m7_full_63_certs.json.gz`
- `verification/m8_m9_regime_certs.json.gz`
- `verification/mapping_efx_chores.md`
- `verification/verify_efx_chores.py`
- `witnesses/SHA256SUMS`

## Replay

Run from this folder:

- `$HOME/.elan/bin/lean verification/EfxChoresSoundness.lean`
- `/usr/bin/python3 -I -B -O verification/verify_efx_chores.py`
- `$HOME/.elan/bin/lean verification/EfxChoresSoundness.lean`
- `/usr/bin/python3 -I -B -O verification/verify_efx_chores.py`
