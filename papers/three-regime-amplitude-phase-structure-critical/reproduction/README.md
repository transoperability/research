# Three-Regime Amplitude Phase Structure of the Critical-Exponent Peak Variance Family

Author: Henry Chan Jung (ORCID 0009-0007-6512-3326)
Affiliation: B2AGI · TRANSOPERABILITY (https://www.transoperability.com/ · https://www.transoperability.org/)
Version: 1.0.0 (21 December 2026)

## Contents
- `three_regime_threshold_v1.0.0.pdf` — 2-page A4 compiled manuscript.
- `paper.tex` — LaTeX source (`extarticle` 8pt, single-column).
- `verify_three_regime_threshold.py` — Pure-stdlib exact rational verifier (`fractions.Fraction`, `sys`).
- `raw/make_fig1.py` — Figure 1 generator (`pathlib.Path`, `numpy`, `matplotlib`).
- `raw/fig1_three_regime_threshold.png` — 300 DPI PNG Figure 1.
- `RUN_RECORD.txt` — Verification execution record and AST-extracted imports.
- `CHANGELOG.md` — Version history.
- `CITATION.cff` — Machine-readable citation metadata.
- `SHA256SUMS.txt` — SHA-256 checksums for all 9 package files.

## Reproduction
```bash
python3 -I -B verify_three_regime_threshold.py
python3 -O verify_three_regime_threshold.py
python3 -I -B verify_three_regime_threshold.py --negative
python3 raw/make_fig1.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25471564
