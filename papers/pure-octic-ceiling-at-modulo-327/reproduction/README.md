# Pure-octic truncation and block constancy modulo 3^(27)

Version 1.0.1 — January 1, 2027

Author: Henry Chan Jung  
B2AGI · TRANSOPERABILITY  
ORCID 0009-0007-6512-3326  
www.transoperability.com  

Concept archive: https://doi.org/10.5281/zenodo.25426122  
Companion 3^(26) study: https://doi.org/10.5281/zenodo.25424870

## Contents

- `paper/main.tex` — LaTeX source (A4)
- `paper/main.pdf` — Compiled PDF (5 pages, A4)
- `paper/fig_mod7625597484987_octic.pdf` — Figure asset
- `verification/verify_mod7625597484987_octic.py` — Pure standard-library exact verifier (`61/61 PASS`)
- `RUN_RECORD.md` — Verification commands, exit codes, and stdout digest
- `CITATION.cff` — Citation metadata
- `CHANGELOG.md` — Changes from Version 1.0.0 to Version 1.0.1
- `SHA256SUMS` — SHA-256 checksums for all files above

## Reproducing the verification

```bash
python3 -I -B verification/verify_mod7625597484987_octic.py
python3 -I -B -O verification/verify_mod7625597484987_octic.py
python3 -I -B verification/verify_mod7625597484987_octic.py --negative 1
python3 -I -B verification/verify_mod7625597484987_octic.py --negative 2
python3 -I -B verification/verify_mod7625597484987_octic.py --negative 3
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25869072
