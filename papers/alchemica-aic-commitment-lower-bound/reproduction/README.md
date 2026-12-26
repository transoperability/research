# Mark counting and Lyapunov drift for a leaky antithetic integral controller

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `PROOF.md`
- `verification/AicCommitmentLowerBound.lean`
- `verification/lean_scope.md`
- `verification/verify_aic_commitment.py`
- `witnesses/aic_witnesses.json`

## Replay

Run from this folder:

- `"$HOME/.elan/bin/lean" -DwarningAsError=true verification/AicCommitmentLowerBound.lean`
- `/usr/bin/python3 -I -B -O verification/verify_aic_commitment.py`
