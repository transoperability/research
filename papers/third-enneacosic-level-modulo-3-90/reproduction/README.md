# Third Enneacosic Level Modulo 3^90 (M_D = 3^87, B_19 Promotion) — Version 1.0.2

Exact 3-adic Hensel power series progression at M_Y = 3^90 = 8727963568087712425891397479476727340041449 and M_D = 3^87 = 323257909929174534292273980721360271853387.

## Author
Henry Chan Jung  
B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326  
https://www.transoperability.com/ · https://www.transoperability.org/

## Contents
- `paper/main.tex`, `paper/main.pdf`: 5-page A4 manuscript
- `paper/fig1_enneacosic_3p90.pdf`: 2-panel vector figure
- `paper/generate_fig.py`: portable figure generator importing directly from `verification/`
- `verification/verify_mod8727963568087712425891397479476727340041449_enneacosic.py`: read-only pure-stdlib exact integer verifier (100/100 checks; `--skip-b` runs 94/94 fast checks)
- `README.md`, `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`

## Verification
```bash
python3 -I -B verification/verify_mod8727963568087712425891397479476727340041449_enneacosic.py
python3 -I -B -O verification/verify_mod8727963568087712425891397479476727340041449_enneacosic.py
python3 -I -B verification/verify_mod8727963568087712425891397479476727340041449_enneacosic.py --skip-b
sha256sum -c SHA256SUMS
```

Prior released version: https://doi.org/10.5281/zenodo.25543013  
Concept DOI: https://doi.org/10.5281/zenodo.25494337

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25622103
