# MOD94143178827_SEPTIC 1.0.1

**Title:** Septic Activation, Universal Cancellation, and Re-Convergence Modulo $3^{23}$
**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326)
**Date:** January 1, 2027
**Version:** 1.0.1
**Web:** https://www.transoperability.com

## Contents
- `paper/main.tex` — LaTeX manuscript source (5 pages A4)
- `paper/fig_mod94143178827_septic.pdf` — Two-panel vector figure
- `paper/main.pdf` — Compiled PDF (518,932 bytes, SHA-256: `b967cda1e386c2ba42de2975f8117479ab7d459575a25972c3238ab7cc8dfdcf`)
- `verification/verify_mod94143178827_septic.py` — Read-only pure-stdlib Python verifier (74/74 checks, SHA-256: `594b62df5ccd13412647dd8f3f2c76fe1c1f348c1b6dd4e1b8868d27a6135f88`)
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS`

## Quick Verification
```bash
python3 -I -B verification/verify_mod94143178827_septic.py
python3 -I -B -O verification/verify_mod94143178827_septic.py
```
Expected result: `ALL CHECKS PASSED: 74/74` (byte-identical across both modes) with stdout SHA-256 `de99b0e0d8f01615ddf3270325fd67f89d0031a334a75584b21655dccad1f1fb`.

Built-in negative controls (each exits with code 1 and a `FAIL:` message):
- `--negative-drop-septic`
- `--negative-flip-t22`
- `--negative-wrong-m10`

Unknown arguments are rejected with exit code 2.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25876257
