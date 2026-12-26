# Subquadratic Non-Redundancy of GroupBCK over Elementary Abelian Groups (v1.0.0)

Short remark-level note extending Brakensiek–Guruswami (STOC 2025, `arXiv:2411.03451`, Theorem 7.13) from prime-order groups $\mathbb{Z}/p\mathbb{Z}$ to elementary abelian groups $\mathbb{F}_p^r$ ($r \ge 2$) via the prime-subfield separating polynomial, alongside context from Brakensiek, Conlon, Guruswami, He, Nie, Sankar, and Yu (`arXiv:2610.38664v1`).

**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)  
**Version:** 1.0.0

## Contents
- `paper/main.tex`, `paper/main.pdf` — 4-page A4 manuscript.
- `verification/verify_cg_csp_ldc.py` — Pure standard-library checker (`60/60`, FNV1A-64 `585279d54665a295`).
- `verification/check_independent_csp_ldc.py` — Independent checker (`40/40`, 5/5 mutations rejected with exit code 1).
- `verification/verify_cg_csp_ldc_c99.c` — C99 source carried unmodified from the source archive (not re-compiled here).
- `verification/BrakensiekEtAlCspLdcTheory.lean` — Auxiliary arithmetic/identity Lean file (renamed to Brakensiek-first namespace and parenthesized `thm11`; not re-compiled here as Lean is absent).
- `CITATION.cff`, `CHANGELOG.md`, `SHA256SUMS`.

## Reproducing Python Checks
```bash
python3 -I -B verification/verify_cg_csp_ldc.py
python3 -I -B -O verification/verify_cg_csp_ldc.py
python3 -I -B verification/check_independent_csp_ldc.py
python3 -I -B verification/check_independent_csp_ldc.py --mutate 1
```
All main asymptotic bounds are proved by hand; the scripts verify finite algebraic identities and small instances only.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25625424
