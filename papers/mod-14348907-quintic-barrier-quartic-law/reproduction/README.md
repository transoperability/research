# Mod-14348907 Quintic-Barrier Quartic Law, Seventh-Lift Persistence of q'=46, and the Nine-Level Excess-5 Valuation Cascade

- **Version:** 1.0.0
- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326)
- **Date:** 2026-12-19
- **Status:** Preprint archive

## Contents

- `paper/main.tex` — LaTeX source (3-page A4 manuscript)
- `paper/main.pdf` — Compiled PDF
- `paper/fig_mod14348907_quartic.pdf` — Vector 3-panel figure of mod-14348907 valuations
- `verification/verify_mod14348907_quartic.py` — Standalone read-only Python 3.9+/3.12+ exact verifier (`fractions`, `sys` only; 59/59 checks PASS, dual-mode `DIFF=0`)
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS`

## Reproduction

```bash
python3 -I -B verification/verify_mod14348907_quartic.py
python3 -I -B -O verification/verify_mod14348907_quartic.py
```

Both modes produce byte-identical output (`DIFF=0`, 59/59 checks PASS, stdout SHA-256 `61077de3425cd0760b182fcb3a09e8225b81e93d2469c6517aed667e97aa219d`).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25415413
