# Finite Spectral Measurements, Adaptive Indistinguishability, and the Resolving Power of the Full Line Profile

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID: 0009-0007-6512-3326)
Websites: transoperability.com · transoperability.org
Status: Release candidate for Version 1.0.0 (DOI pending archival assignment)

## Contents
- `paper/main.tex` — Standalone LaTeX manuscript (A4, compiled with 3-pass `pdflatex`).
- `Jung_2026_finite-spectral-measurements-full-line-profile.pdf` — Compiled PDF manuscript.
- `verification/verify_full_line_profile_edge.py` — Standalone deterministic verification suite (`40/40 PASS`, stdout-only, zero filesystem writes).
- `RUN_RECORD.md` — Build and dual-mode verification log.
- `SHA256SUMS.txt` — Cryptographic checksums for all archive files.

## Reproducibility
Run in both isolated modes and compare stdout:
```bash
python3 -I -B verification/verify_full_line_profile_edge.py
python3 -I -B -O verification/verify_full_line_profile_edge.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25543597
