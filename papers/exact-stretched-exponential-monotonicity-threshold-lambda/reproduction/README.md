# Exact Stretched-Exponential Monotonicity Threshold lambda* = exp(-1/2) (v1.0.1)

Author: Henry Chan Jung (ORCID: https://orcid.org/0009-0007-6512-3326)  
Affiliation: B2AGI / TRANSOPERABILITY (`transoperability.com` · `transoperability.org`)

## Contents
- `paper.tex`: LaTeX manuscript source (2 pages A4, Version 1.0.1).
- `verify_stretched_exp_threshold.py`: Pure exact rational verifier (`fractions.Fraction`, `sys` only).
- `raw/fig1_stretched_exp_threshold.png` and `raw/make_fig1.py`: Two-panel figure and generator script.
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.txt`, `SHA256SUMS.txt`.

## Verification
```
python3 -I -B verify_stretched_exp_threshold.py
python3 -O verify_stretched_exp_threshold.py
python3 verify_stretched_exp_threshold.py --negative
```
The first two commands print `TOTAL_ERRORS=0` and `STATUS=PASS` with byte-identical output. The third exits `1`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25500276
