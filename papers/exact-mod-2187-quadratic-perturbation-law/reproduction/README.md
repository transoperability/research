# Exact Mod-2187 Quadratic Perturbation Law, Universal Quadratic Residue, and Non-Uniform Excess-5 Splitting

**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326`)
**Date:** December 19, 2026
**Version:** 1.0.0

## Overview
This package lifts the exact 3-adic closed form of the odd-cycle Luce-mixture Laurent square-root series `y(sigma)` from modulo 729 = 3^6 to modulo 2187 = 3^7, proving:
- **Theorem 1:** `S_7 = 566193/32` is divisible by 3, yielding degree-6 truncation modulo 2187 and the exact quadratic perturbation law `d(sigma) == (Q_81(sigma) - 27*2^(-1)*d_0(sigma)^2)*gamma(sigma)^(-1) (mod 81)` with `Q_81 = [0, 0, 10, 47, 47, 51, 54]`.
- **Theorem 2:** Using `B(x)^2 = (1 - 4x)^(-1) == (1 - x)^(-1) (mod 3)`, the quadratic coefficient `quad_{3m+1} == 1 (mod 3)` unconditionally for every `m == 2 (mod 3)`, contributing a universal shift `+729 (mod 2187)` to `y_{3m+1}`.
- **Proposition 3:** Across all 12 excess-5 blocks `m = 729*q' + 122` (`q' in {0,1}_3^*`, `q' <= 31`), `y_{3m+1} == 729*(1 + b_{floor(q'/3)}) (mod 2187)`, refuting uniform `v_3(y_{3m+1}) = 6` (first counterexample `q' = 3, m = 2309` with `v_3 >= 7`).

## Contents
- `paper/main.pdf`: 4-page typeset manuscript with vector figure (`paper/fig_mod2187_exc5.pdf`).
- `paper/main.tex`: LaTeX source.
- `verification/verify_mod2187_exc5.py`: Standalone read-only exact verifier (Python 3.9+/3.12+ stdlib only: `fractions`, `math`, `sys`; 73/73 exact checks; zero floats/asserts/eval/exec/file writes).
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`.

## Reproducibility
```bash
python3 verification/verify_mod2187_exc5.py
```
Expected stdout: `CHECKS_PASSED: 73/73`, exit code `0`, SHA-256 `510d265fdf14d34c065283338e2ca7226b130fff2950d76fe18600283b6e95f4`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25406211
