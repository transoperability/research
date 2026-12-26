# Pedersen Hiding and Binary Inner-Product Folding

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `verification/BulletproofIpaKernel.lean`
- `verification/verify_commitments_and_folding.py`

## Replay

Run from this folder:

- `python3 -I -B -O verification/verify_commitments_and_folding.py`
- `lean -DwarningAsError=true verification/BulletproofIpaKernel.lean`
