# Phasor placement bounds for joint prolongation of non-Kron power system models

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `inputs/case39.m`
- `inputs/case3_ieee39_symbolic.m`
- `proof_files/Ieee39DaeStructural.lean`
- `proof_files/ieee39_dae_observability_proof.md`
- `verification/mapping_ieee39_dae.md`
- `verification/verify_ieee39_dae_v1.py`
- `witnesses/ieee39_dae_observability.json`

## Replay

Run from this folder:

- `lean proof_files/Ieee39DaeStructural.lean && echo LEAN_OK`
- `python3 -I verification/verify_ieee39_dae_v1.py`
