# Simplified Algebraic Factorization, 6-Smooth Denominators, and Exact 2-Adic Valuation Laws for the Odd-Cycle Luce-Mixture Laurent Tower

- **Author:** Henry Chan Jung (ORCID: 0009-0007-6512-3326)
- **Affiliation:** B2AGI / TRANSOPERABILITY (`transoperability.com`, `transoperability.org`)
- **Version:** 1.0.0 (19 December 2026)

## Contents
- `paper/main.pdf` — 4-page A4 compiled manuscript
- `paper/main.tex` — LaTeX source
- `paper/fig_valuations.pdf` — Exact 2-adic and 3-adic valuation plots (1 <= k <= 29)
- `verification/verify_laurent_denom.py` — Read-only pure-stdlib exact rational verifier (`fractions`, `math`, `sys`; zero floating-point operations, zero file writes, Python 3.9+)
- `RUN_RECORD.md` — Verification commands, exit codes, and SHA-256 digests
- `CHANGELOG.md` — Version history
- `CITATION.cff` — Citation metadata
- `SHA256SUMS` — File integrity checksums

## Reproduction
Run from any directory (read-only, zero writes):
```bash
python3 -I -B verification/verify_laurent_denom.py
python3 -I -B -O verification/verify_laurent_denom.py
```
Expected: exit code `0`, empty `stderr`, `TOTAL_EXACT_CHECKS=474`, `VERIFY_STATUS=PASS`.

## Negative Controls
```bash
python3 -I -B verification/verify_laurent_denom.py neg1
python3 -I -B verification/verify_laurent_denom.py neg2
python3 -I -B verification/verify_laurent_denom.py neg3
```
Each negative control terminates with exit code `1` and reports `CHECK_FAILED`.

## Disclosure
Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25404877
