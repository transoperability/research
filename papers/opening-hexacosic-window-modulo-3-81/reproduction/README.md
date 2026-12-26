# Hexacosic Expansion Modulo 3^81

Standalone computation and verification package opening the hexacosic ($m=26$) Catalan expansion window modulo $3^{81} = 443426488243037769948249630619149892803$ (defect modulus $3^{78}$).

## Author
Henry Chan Jung · B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326  
https://www.transoperability.com/ · https://www.transoperability.org/

## Contents
- `paper/main.tex`, `paper/main.pdf`: manuscript with Setup & Definitions, tables, and Figure 1.
- `paper/generate_fig.py`, `paper/fig1_hexacosic_3p81.pdf`: reproducible figure generator computing support and valuation sets directly from the verification module (run from package root).
- `verification/verify_mod443426488243037769948249630619149892803_hexacosic.py`: pure-integer/`Fraction` read-only verifier (`fractions` and `sys` only; `passed=97 failed=0`, deterministic under `-I -B` and `-I -B -O`).
- `CHANGELOG.md`, `RUN_RECORD.md`, `CITATION.cff`, `SHA256SUMS`.

## Reproduce
```bash
python3 -I -B verification/verify_mod443426488243037769948249630619149892803_hexacosic.py
python3 -I -B verification/verify_mod443426488243037769948249630619149892803_hexacosic.py --skip-b
python3 -I -B verification/verify_mod443426488243037769948249630619149892803_hexacosic.py --negative
python3 -I -B paper/generate_fig.py
```

Concept DOI: https://doi.org/10.5281/zenodo.25541866  
Prior v1.0.0: https://doi.org/10.5281/zenodo.25541867

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25621786
