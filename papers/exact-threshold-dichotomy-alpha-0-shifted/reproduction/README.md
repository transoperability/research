# Exact Threshold Dichotomy alpha* = 0 for the Shifted Scaled Peak Variance Family

Author: Henry Chan Jung (ORCID 0009-0007-6512-3326)
Affiliation: B2AGI · TRANSOPERABILITY (https://www.transoperability.com/ · https://www.transoperability.org/)
Version: 1.0.1 (21 December 2026)

## Contents
- `alpha_threshold_dichotomy_v1.0.1.pdf` — 2-page A4 compiled manuscript.
- `paper.tex` — LaTeX source (`extarticle` 8pt, single-column).
- `verify_alpha_threshold_dichotomy.py` — Pure-stdlib exact rational verifier (`fractions.Fraction`, `sys`).
- `raw/make_fig1.py` — Figure 1 generator (`pathlib.Path`, `numpy`, `matplotlib`).
- `raw/fig1_alpha_threshold_dichotomy.png` — 300 DPI PNG Figure 1.
- `RUN_RECORD.txt` — Verification execution record and AST-extracted imports.
- `CHANGELOG.md` — Version history.
- `CITATION.cff` — Machine-readable citation metadata.
- `SHA256SUMS` — SHA-256 checksums for all 9 package files.

## Reproduction
```bash
python3 -I -B verify_alpha_threshold_dichotomy.py
python3 -O verify_alpha_threshold_dichotomy.py
python3 -I -B verify_alpha_threshold_dichotomy.py --negative
python3 raw/make_fig1.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25473975

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25489155
