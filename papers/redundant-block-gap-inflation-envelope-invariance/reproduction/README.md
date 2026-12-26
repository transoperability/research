# Redundant-Block Gap Inflation and Envelope Invariance in Residual Product Grids

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Version: 1.0.3 (December 24, 2026)
Websites: https://www.transoperability.com/ · https://www.transoperability.org/

## Contents
- `paper/main.tex`: LaTeX source
- `paper/main.pdf`: Compiled manuscript PDF
- `verification/verify_self_w2_p01_oq45.py`: Pure-integer standard-library verifier

## Verification
Run the verifier in normal, optimized, and negative-control modes:
- `python3 -I -B verification/verify_self_w2_p01_oq45.py`
- `python3 -I -B -O verification/verify_self_w2_p01_oq45.py`
- `python3 -I -B verification/verify_self_w2_p01_oq45.py --negative` (expected exit code 1)

## Revision Note (Version 1.0.3)
Updated following post-release review:
- Explicitly defined the generator tuple `G_0 = (g_0, ..., g_{m-1})` in Section 1 Setup and replaced the set-argument coprimality notation `gcd(x, m_I B_0) = 1` with `gcd(x, m_I) = 1` (and matching notation in Corollary 1).
- Replaced the Corollary 1 proof with a self-contained single-block removal argument covering retained live blocks directly via the two maps of Theorem 1(2) and coordinatewise representation-set inclusion.
- Added the explicit strict-inflation step in Theorem 1(3) proof, corrected the Open Question 1 phrasing, removed the stale duplicate DOI line, and updated the date and version header.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25553474

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25603766
