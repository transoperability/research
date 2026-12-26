# common-bias-self-calibration (1.0.0) — Reproducibility Package

Title: Sharp 2m+1 Self-Calibration, Bias-Free Mode Counting, and Common-Offset Blackout Separation for Rational Stieltjes Responses
Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID: 0009-0007-6512-3326)
Websites: https://www.transoperability.com · https://www.transoperability.org
Version: 1.0.0 (review package rc2) (17 December 2026)

## Contents
- `paper.pdf` — compiled manuscript (6 pp., A4)
- `main.tex` — LaTeX source
- `fig_blackout_comparison.pdf` / `.png` — two-command minimax mass gap comparison figure
- `verify_flag05_vita.py` — pure Python stdlib exact rational verifier (no os, numpy, scipy, subprocess)
- `RUN_RECORD.md` — exact verification run output and hashes
- `CITATION.cff` — citation metadata
- `SHA256SUMS` — SHA-256 checksums for all package files

## Quick Replay
```bash
python3 -I -B verify_flag05_vita.py
python3 -I -B -O verify_flag05_vita.py
python3 -I -B verify_flag05_vita.py --negative   # expected exit code 1
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25332258
