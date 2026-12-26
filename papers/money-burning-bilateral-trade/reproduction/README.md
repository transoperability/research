# Money burning can raise traders' utility by a factor approaching 4/3 under independent values

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
ORCID: https://orcid.org/0009-0007-6512-3326

## Contents
- `paper.pdf` / `paper.tex` — Manuscript proving $R_{\mathrm{TU}}^{\mathrm{indep}} \ge 4/3$ for randomized DSIC, ex-post IR, ex-post WBB bilateral-trade mechanisms under independent values (building on Babaioff, Nisan, and Shaulker, arXiv:2611.05505v1).
- `verify_exact.py` — Pure Python 3 standard-library verifier using integer and `Fraction` arithmetic (no floats, no asserts, no true division, no `eval`/`exec`).
- `verify_exact.c` — ISO C99 integer-only verifier.
- `MoneyBurningBilateralTrade.lean` — Standalone Lean 4 formalization using only the standard `Init` library (zero `sorry`).
- `CITATION.cff` — Citation metadata.
- `LICENSE` — MIT License for verification code (manuscript text CC BY 4.0).
- `SHA256SUMS` — SHA-256 checksums for all files in this package.

## Reproducing the Checks
```bash
python3 -I -B verify_exact.py
python3 -I -B -O verify_exact.py
python3 -I -B verify_exact.py --negative   # expected exit code 1

gcc -std=c99 -O2 -Wall -Wextra -Werror verify_exact.c -o /tmp/verify_exact_c
/tmp/verify_exact_c
/tmp/verify_exact_c --negative             # expected exit code 1
```

Concept DOI: https://doi.org/10.5281/zenodo.25614577 (prior release v1.0.0: https://doi.org/10.5281/zenodo.25614578)
Version: 1.0.1

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25620363
