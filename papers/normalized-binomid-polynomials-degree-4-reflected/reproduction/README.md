# Normalized Binomid Polynomials of Degree 4 and Reflected Binomid Polynomials in Degrees 2–7

**Version:** 1.0.0  
**Date:** 26 December 2026  
**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`)  
**Sites:** https://www.transoperability.com/ · https://www.transoperability.org/  
**ORCID:** https://orcid.org/0009-0007-6512-3326

## Summary

Conditional on Theorem 1.1 of S. Voloshyn's unreviewed preprint (`arXiv:2612.32680v1`, 20 December 2026), this package presents:

1. **Degree 4 classification:** Exactly 24 normalized binomid polynomials ($T(1)=1$): 16 positive, 8 signed; 15 decomposable, 9 indecomposable (4 with a double zero at 0); 1 reflected ($x^2(x+1)^2/4$). Every one of the 24 passes the hit-list integrality test at each prime power individually.
2. **Reflected classification (degrees 2–7):** Counts $1, 1, 1, 1, 2, 3$. Degree 7 is the first degree containing new (non-product) reflected polynomials, both indecomposable in the full monoid: $R_{7,2}$ and $R_{7,3}$.
3. **Resolved follow-up questions:** Triple zero in an indecomposable quintic ($x^3(x+1)(x+3)/8$ and $x^3(3x-7)(3x-5)/8$), two signed reflected polynomials in degree 11 (denominators $-840$ and $-3240$), and failure of the higher-order Farey product family at $T(2)$ for all $4 \le N \le 200$.
4. **Independent verification:** Unrestricted box search over $3.28 \times 10^9$ integer-valued polynomials of degree $\le 4$ assuming no factorization finds no additional examples.

## Contents

- `paper/binomid-degree4-reflected_1.0.0.pdf` — 7-page A4 manuscript
- `paper/main.tex` — LaTeX source
- `src/verify_binomid_degree4_reflected.py` — Exact Python verifier (uses `assert`; do not pass `-O` as an independent check)
- `src/verify_binomid_degree4_reflected_c99.c` — Independent C99 verifier (byte-for-byte agreement, `FNV1A_64=7f861498c2f6e57a`)
- `src/binomid_degree4_reflected.lean` — Lean 4.35.0 helper formalization (`T01`–`T11` only; `T06` uses `Classical.choice`)
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`

## Reproduction

```bash
python3 -I -B src/verify_binomid_degree4_reflected.py
cc -O2 -Wall -Wextra -std=c99 src/verify_binomid_degree4_reflected_c99.c -o /tmp/verify_d4
/tmp/verify_d4
```

## AI Disclosure

AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25651168
