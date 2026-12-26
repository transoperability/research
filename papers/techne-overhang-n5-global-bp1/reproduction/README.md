# The exact maximum overhang of five blocks on a single base

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `certificates/techne_bp1_certificates.md`
- `inputs/witness_n20_n22.json`
- `proof_files/mapping_overhang_n5_bp1.md`
- `verification/TechneOverhangN5Bp1.lean`
- `verification/TechneOverhangN5Bp1_v2.lean`
- `verification/verify_techne_n5_bp1.py`
- `verification/verify_techne_n5_bp1_v3.py`
- `witnesses/witness_n20_n22.json`

## Replay

Run from this folder:

- `"$HOME/.elan/bin/lean" -DwarningAsError=true verification/TechneOverhangN5Bp1_v2.lean`
- `python3 -I -B -O verification/verify_techne_n5_bp1_v3.py`
- `"$HOME/.elan/bin/lean" -DwarningAsError=true verification/TechneOverhangN5Bp1_v2.lean`
- `python3 -I -B -O verification/verify_techne_n5_bp1_v3.py`
- `python3 -I -B -O verification/verify_techne_n5_bp1_v3.py`
