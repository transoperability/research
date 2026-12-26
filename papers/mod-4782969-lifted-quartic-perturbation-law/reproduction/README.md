# Mod-4782969 Lifted Quartic Perturbation Law, Cracking of the d_3=1 Branch, and the Eight-Level Excess-5 Valuation Cascade

- **Version:** 1.0.0
- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326)
- **Date:** 2026-12-19
- **Status:** INTERNAL_ARCHIVE (EXTERNAL_RELEASE: HOLD)

## Contents

- `paper/main.tex` — LaTeX source (3-page A4 manuscript)
- `paper/main.pdf` — Compiled PDF
- `paper/fig_mod4782969_quartic.pdf` — Vector 3-panel figure of mod-4782969 valuations
- `verification/verify_mod4782969_quartic.py` — Standalone read-only Python 3.9+/3.12+ exact verifier (`fractions`, `sys` only; 66/66 checks PASS, dual-mode `DIFF=0`)
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS`

## Reproduction

```bash
python3 -I -B verification/verify_mod4782969_quartic.py
python3 -I -B -O verification/verify_mod4782969_quartic.py
```

Both modes produce byte-identical output (`DIFF=0`, 66/66 checks PASS, stdout SHA-256 `999f8eba369b633c8c8108ffceaedf49d71429ca0c7eacea089f5cc6dc4bee63`).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25413683
