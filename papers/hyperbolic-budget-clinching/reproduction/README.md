# Hyperbolic Budget Clinching: Finite-n Factors, a Sharper Lower Bound, and a Single-Item Bound for All Mechanisms

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
ORCID: https://orcid.org/0009-0007-6512-3326
Version: 1.0.0

## Contents
- `hyperbolic-budget-clinching-1.0.0.pdf` / `.tex` — Manuscript recording finite-n sharpenings of Ha (arXiv:2612.39433v1), a sharper lower bound for $H_{f^*}$ ($1.570963$ at $c=0.4705$), a single-item LP lower bound ($1.1018501$, $K=39$), and a conditional $8$-curve remark ($3000000/1951613$).
- `verification/check_independent_hbc.py` — Pure Python 3 verifier of record (exact rational and interval arithmetic).
- `verification/check_independent_hbc.out` — Reference output (`SUMMARY checks=17 unexpected=0 MUT=0`).
- `verification/check_independent_hbc_mutations.out` — Mutation test output (26/26 caught).
- `CITATION.cff` — Citation metadata.
- `SHA256SUMS` — SHA-256 checksums for all files in this package.

## Reproducing the Check
```bash
python3 -I -S -B -W error verification/check_independent_hbc.py
python3 -I -S -B -O -W error verification/check_independent_hbc.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25621264
