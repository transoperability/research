# Sharp Noise Bounds for a Centered Regev-Style Decoder

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `verification/RegevLweKernel.lean`
- `verification/verify_regev_decoding.py`

## Replay

Run from this folder:

- `python3 -I -B -O verification/verify_regev_decoding.py`
- `lean -DwarningAsError=true verification/RegevLweKernel.lean`
