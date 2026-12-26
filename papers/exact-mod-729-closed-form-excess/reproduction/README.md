# Exact Mod-729 Closed Form, Excess-5 Middle-Term Cancellation, and Three-Index Drop to (3, 5, 3)

**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326`)
**Date:** December 19, 2026
**Version:** 1.0.0

## Overview
This package lifts the exact 3-adic closed form of the odd-cycle Luce-mixture Laurent square-root series `y(sigma)` from modulo 243 to modulo 729 = 3^6, proving:
- **Theorem 1:** `S_6 = -45291/16` is divisible by 3, leaving `y(sigma)^2` of degree 5 mod 729 and `delta_tilde(sigma) == (10 s^2 + 20 s^3 + 20 s^4 + 24 s^5) * gamma(sigma)^(-1) (mod 27)`.
- **Theorem 2:** For every `m == 5 (mod 9)`, `delta_tilde_{3m+1} == -9 * b_{m-1} (mod 27)` (`y_{3m+1} == gamma_{3m+1} - 243 * b_{m-1} (mod 729)`).
- **Theorem 3:** On excess-5 blocks `m = 729*q' + 122` (`q' in {0,1}_3^*`), `y_{3m+1} == 0 (mod 729)` giving `(3, >=6, 3)`; for all `t >= 6`, `gamma_{3m+1} == 0 (mod 729)` while `-243 * b_{m-1}` persists, forcing the exact permanent three-index drop `(3, 5, 3)`.

## Contents
- `paper/main.pdf`: 4-page typeset manuscript with vector figure (`paper/fig_mod729_tower.pdf`).
- `paper/main.tex`: LaTeX source.
- `verification/verify_mod729_tower.py`: Standalone read-only exact verifier (Python 3.9+/3.12+ stdlib only: `fractions`, `math`, `sys`; 97/97 exact checks; zero floats/asserts/eval/exec/file writes).
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`.

## Reproducibility
```bash
python3 verification/verify_mod729_tower.py
```
Expected stdout: `CHECKS_PASSED: 97/97`, exit code `0`, SHA-256 `d9c2ee9e8e7899df267586ed95a3dbf309d711692a49aed8c5d80e8723299b6f`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25497096
