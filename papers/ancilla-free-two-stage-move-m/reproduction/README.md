# Ancilla-Free Two-Stage Move_m Routing on 2D Grids with Near-Optimal Light-Cone Depth

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Version: 1.0.1 (December 21, 2026)
Websites: https://www.transoperability.com/ · https://www.transoperability.org/

## Contents
- `paper/main.tex`: LaTeX source
- `paper/main.pdf`: Compiled manuscript PDF
- `verification/verify_self_w2_p01_oq3.py`: Pure-integer standard-library verifier

## Verification
Run the verifier in normal, optimized, and negative-control modes:
- `python3 -I -B verification/verify_self_w2_p01_oq3.py`
- `python3 -I -B -O verification/verify_self_w2_p01_oq3.py`
- `python3 -I -B verification/verify_self_w2_p01_oq3.py --negative` (expected exit code 1)

## Revision Note (Version 1.0.1)
Updated following post-release review:
- In the Abstract, restricted the strict swap-saving statement to rectangular power-of-two grids ($r = 2^{d_1} > c = 2^{d_2}$) and noted explicitly that for general $r > c$ the saving can be zero or negative (verified firsthand on $4 \times 3$: $21$ swaps long-side-first vs. $19$ reversed).
- Updated date/version header to December 21, 2026 | Version 1.0.1, removed legacy `-rc` suffixes from citations, and normalized archive layout to 1 PDF and 1 SHA256SUMS.txt.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25498060
