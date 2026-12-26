# Minimum abelian Cayley host degrees of two graphs and a bound for a cubic family

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `certificates/d7_witnesses.json`
- `certificates/hnf_d3_to_d6.json`
- `inputs/PRESEAL.md`
- `inputs/PRESEAL.sha256`
- `inputs/extract_d7_witnesses.py`
- `proof_files/mapping_cayley_rho.md`
- `verification/CayleyRhoBounds.lean`
- `verification/verify_cayley_rho.py`

## Replay

Run from this folder:

- `lean -DwarningAsError=true verification/CayleyRhoBounds.lean`
- `python3 -I -B verification/verify_cayley_rho.py`
- `lean -DwarningAsError=true verification/CayleyRhoBounds.lean`
- `python3 -I -B verification/verify_cayley_rho.py`
- `lean -DwarningAsError=true verification/CayleyRhoBounds.lean`
