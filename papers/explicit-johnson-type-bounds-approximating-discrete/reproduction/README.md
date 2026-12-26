# Explicit Johnson-type bounds for approximating the discrete logarithm, without Szemerédi's theorem

**Version:** 1.0.2  
**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, https://www.transoperability.com/, https://www.transoperability.org/, ORCID: `0009-0007-6512-3326`)  
**Date:** December 25, 2026  
**Concept DOI:** `doi:10.5281/zenodo.25548601`  
**Previous version (v1.0.1):** `doi:10.5281/zenodo.25614739`

## Contents
- `paper.tex` / `paper.pdf`: Manuscript source and compiled PDF.
- `verification/verify_dlog_b2c.py`: Integer-only Python 3 standard-library verifier (`python3 -I -B` and `python3 -I -B -O`).
- `verification/verify_rational_cstar.py`: Integer-only Python 3 verifier for rational `c* = max(d_P + d_R, 2*d_R)` (`(d_P,d_R) = (0,1), (0,2), (1,3)`, 5 cases, 100 shifts; `--negative` rejects old `c = d_P + d_R`).
- `verification/verify_dlog_b2c.c`: Integer-only ISO C99 verifier (`gcc -O2 -Wall -Wextra`).
- `proof_files/DlogB2c.lean`: Lean 4 proof source covering the `B_2[c]` counting core and arithmetic facts (not recompiled locally; Lean 4 is absent in this environment).
- `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`.

## Reproduction
```bash
python3 -I -B verification/verify_dlog_b2c.py
python3 -I -B -O verification/verify_dlog_b2c.py
python3 -I -B verification/verify_dlog_b2c.py --negative
python3 -I -B verification/verify_rational_cstar.py
python3 -I -B verification/verify_rational_cstar.py --negative
gcc -O2 -Wall -Wextra verification/verify_dlog_b2c.c -o /tmp/verify_dlog_b2c && /tmp/verify_dlog_b2c
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25618743
