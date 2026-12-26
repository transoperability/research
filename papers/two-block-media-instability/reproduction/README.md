# The antisymmetric instability threshold in a two-block bounded-confidence media model

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `paper/main.tex` — LaTeX source.
- `certificates/lingua_hand_proofs_v2.md`
- `proof_files/LinguaMediaDrift.lean`
- `raw/lingua_abm_out.txt`
- `raw/lingua_drift_out.txt`
- `verification/mapping_lingua_v2.md`
- `verification/verify_lingua.py`
- `verification/verify_lingua_v2.py`
- `verification/verify_eigenmode_v3.py`
- `witnesses/lingua_witnesses.json`

## Replay

Run from this folder:

- `shasum -a 256 -c SHA256SUMS`
- `lean proof_files/LinguaMediaDrift.lean`
- `python3 -I verification/verify_lingua_v2.py --all`
- `python3 -I -B verification/verify_eigenmode_v3.py`
- `python3 -I -B -O verification/verify_eigenmode_v3.py`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25244272
