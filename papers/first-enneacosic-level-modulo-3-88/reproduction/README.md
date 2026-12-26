# The First Enneacosic Level Modulo 3^88

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326)
Websites: https://www.transoperability.com/ · https://www.transoperability.org/
Version: 1.0.0
Date: December 21, 2026

## Contents
- `paper/main.tex`: LaTeX manuscript source.
- `paper/main.pdf`: Compiled 3-page A4 PDF manuscript.
- `paper/fig1_enneacosic_3p88.pdf`: Vector figure of valuation profiles.
- `paper/generate_fig.py`: Script that generates `fig1_enneacosic_3p88.pdf`.
- `verification/verify_mod969773729787523602876821942164080815560161_enneacosic.py`: Read-only pure-stdlib exact verifier.
- `SHA256SUMS`: SHA-256 digests of all package files.

## Reproduction
Run from the archive root using Python 3 standard library only:
```sh
python3 -I -B verification/verify_mod969773729787523602876821942164080815560161_enneacosic.py
python3 -I -B -O verification/verify_mod969773729787523602876821942164080815560161_enneacosic.py
```
Expected output for both modes: `PASSED=195 FAILED=0 VERIFY_STATUS=PASS` (0-byte diff).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25491103
