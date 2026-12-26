# Exact Free-XOR Verification of a Toy Full Adder

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `verification/YaoFreeXorKernel.lean`
- `verification/verify_freexor_adder.py`

## Replay

Run from this folder:

- `python3 -I -B -O verification/verify_freexor_adder.py`
- `lean -DwarningAsError=true verification/YaoFreeXorKernel.lean`
