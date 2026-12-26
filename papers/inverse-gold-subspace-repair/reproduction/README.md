# Restriction and Point-Deletion Costs for Inverse and Gold Maps

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `GIANTS.md`
- `verification/AffinePlaneChecks.lean`
- `verification/VERIFY.log`
- `verification/audit_rank_five.py`
- `verification/verify.py`

## Replay

Run from this folder:

- `python3 -I -B -O verification/verify.py`
- `python3 -I -B -O verification/audit_rank_five.py`
- `lean -DwarningAsError=true verification/AffinePlaneChecks.lean`
