# Mod-43,046,721 (3^16) Quintic Perturbation Law, One-Line Excess-5 Cancellation, and Resolution of v_3(y_100969) = 15

**Author:** Henry Chan Jung  
**Affiliation:** B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326  
**Web:** transoperability.com · transoperability.org  
**Version:** 1.0.0  
**Date:** December 19, 2026  
**Status:** Preprint archive

## Contents
- `paper/main.pdf` — Compiled 3-page A4 preprint manuscript.
- `paper/main.tex` — Complete LaTeX source.
- `paper/fig_mod43046721_quintic.pdf` — Vector figure (Panel A: quintic support & `9r+7` cancellation; Panel B: resolution of all 21 blocks at `v_3 = 15`).
- `verification/verify_mod43046721_quintic.py` — Standalone read-only exact-arithmetic verifier (Python 3.9+/3.12+ standard library only: `fractions`, `sys`).
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS` — Metadata, history, run record, and checksums.

## Verification
Run from package root:
```bash
python3 verification/verify_mod43046721_quintic.py
```
Expected result: `TOTAL: 50/50 PASS` (exit code `0`, ~2.80 s).
Stdout SHA-256: `a689adb457bba68d04bf944210fa8f99132c2b78ddb5c91c36356ecc3388c432`.

## AI Disclosure
Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25416611
