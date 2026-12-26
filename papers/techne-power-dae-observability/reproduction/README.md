# Joint prolongation and PMU placement ranks on the WSCC 9-bus system

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `certificates/wscc9_dae_observability_proof.md`
- `inputs/case2a_wscc9_symbolic.m`
- `inputs/case2b_wscc9_symbolic.m`
- `proof_files/Wscc9DaeStructural.lean`
- `proof_files/wscc9_dae_observability_proof.md`
- `verification/Wscc9DaeStructural.lean`
- `verification/mapping_wscc9_dae.md`
- `verification/verify_wscc9_dae_v1.py`
- `witnesses/wscc9_512_observability.json`

## Replay

Run from this folder:

- `lean proof_files/Wscc9DaeStructural.lean && echo LEAN_OK`
- `python3 -I verification/verify_wscc9_dae_v1.py`
