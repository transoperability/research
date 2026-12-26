# SHA-256 Boundary Checks and HMAC Message Authentication

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `verification/MdJouxKernel.lean`
- `verification/verify_hash_and_hmac.py`

## Replay

Run from this folder:

- `python3 -I -B -O verification/verify_hash_and_hmac.py`
- `lean -DwarningAsError=true verification/MdJouxKernel.lean`
