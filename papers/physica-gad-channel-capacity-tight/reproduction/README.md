# Tighter two-way capacity bounds for seven generalized amplitude-damping channels

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326  
Website: https://www.transoperability.com · https://www.transoperability.org  
DOI: https://doi.org/10.5281/zenodo.25234690  
Version: 1.0.2

- `paper/main.pdf` — the paper.
- `paper/main.tex` — LaTeX source of the paper.
- `verification/verify_gad_capacity_20261202.py` — exact rational interval arithmetic verifier.
- `witnesses/gad_capacity_witnesses_20261202.json` — channel parameters and mixture witnesses.

## Replay

Run from this folder:

- `/usr/bin/python3 -I -B verification/verify_gad_capacity_20261202.py`
- `/usr/bin/python3 -I -B -O verification/verify_gad_capacity_20261202.py`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25234690
