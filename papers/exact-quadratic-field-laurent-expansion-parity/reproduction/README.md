# Exact Quadratic-Field Laurent Expansion and Parity Factorization of the Odd-Cycle Luce-Mixture Trisecant Curve

- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
- **Version:** 1.0.0 (19 December 2026)
- **Primary literature:** Elchin Suleymanov, *Identifiability of mixtures of Luce models*, arXiv:2612.24954v1 (15 December 2026).

## Contents
- `paper/main.tex` — LaTeX source (4 pp. A4)
- `paper/main.pdf` — Compiled PDF
- `paper/fig_laurent_convergence.pdf` — Vector plot of affine-gap convergence and partial-sum decay
- `verification/verify_laurent_q6.py` — Pure `fractions.Fraction` / `math.isqrt` dual-mode verifier (zero floating-point operations)
- `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`

## Reproduction
```bash
python3 -I -B verification/verify_laurent_q6.py
python3 -I -B -O verification/verify_laurent_q6.py
```
Expected: `TOTAL_EXACT_CHECKS=29`, `VERIFY_STATUS=PASS`, exit code `0`, empty `stderr`, identical `stdout` SHA-256 `264509ef955b1bbeb506f78fd66fa2700ea71742768c12aa357407143885a9eb`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25405013
