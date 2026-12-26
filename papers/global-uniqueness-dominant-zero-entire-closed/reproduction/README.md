# Global Uniqueness of the Dominant Zero on the Entire Closed Unit Disk (v1.0.0)

Author: Henry Chan Jung (ORCID: https://orcid.org/0009-0007-6512-3326)  
Affiliation: B2AGI / TRANSOPERABILITY (`transoperability.com` · `transoperability.org`)

## Contents
- `paper.tex`: LaTeX manuscript source (2 pages A4).
- `verify_closed_disk_rouche.py`: Exact rational verifier (`fractions.Fraction`, `math.comb`, `sys` only).
- `raw/make_fig1.py`: Script that generates `raw/fig1_closed_disk_rouche.png`.
- `raw/fig1_closed_disk_rouche.png`: Two-panel figure (unit-circle modulus margin and Bernstein control polygons).
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.txt`, `SHA256SUMS.txt`.

## Verification
Run the verifier in both standard and optimized Python modes:
```
python3 -I -B verify_closed_disk_rouche.py
python3 -O verify_closed_disk_rouche.py
python3 verify_closed_disk_rouche.py --negative
```
The first two commands print `TOTAL_ERRORS=0` and `STATUS=PASS` with byte-identical output. The third perturbs the tail bound and exits with status `1`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25496747
