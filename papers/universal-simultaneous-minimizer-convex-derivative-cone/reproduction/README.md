# Universal Simultaneous Minimizer for the Convex-Derivative Cone (v1.0.1)

Author: Henry Chan Jung (ORCID: https://orcid.org/0009-0007-6512-3326)  
Affiliation: B2AGI / TRANSOPERABILITY (`transoperability.com` · `transoperability.org`)

## Contents
- `paper.tex`: LaTeX manuscript source (2 pages A4, Version 1.0.1).
- `verify_cone_minimizer.py`: Pure exact rational verifier (`fractions.Fraction`, `sys` only).
- `fig1_cone_minimizer.pdf` and `raw/make_fig1.py`: Two-panel figure and generator script.
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.txt`, `SHA256SUMS.txt`.

## Verification
```
python3 -I -B verify_cone_minimizer.py
python3 -O verify_cone_minimizer.py
```
Both commands print `SUMMARY=14/14` with byte-identical output and exit `0`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25497728
