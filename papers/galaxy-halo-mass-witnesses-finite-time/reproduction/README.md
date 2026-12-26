# Galaxy-Halo Mass Witnesses with Finite Time Delays and Identical Stellar Spectra

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID: 0009-0007-6512-3326)
Websites: transoperability.com · transoperability.org
Status: Release candidate for Version 1.0.0 (DOI pending archival assignment)

## Contents
- `paper/main.tex` — Standalone LaTeX manuscript (A4, compiled with 3-pass `pdflatex`).
- `Jung_2026_galaxy-halo-mass-delay-witness.pdf` — Compiled PDF manuscript.
- `verification/verify_galaxy_mass_delay_witness.py` — Standalone arbitrary-precision integer interval-arithmetic verification suite (`46/46 PASS`, stdout-only, zero filesystem writes).
- `RUN_RECORD.md` — Build and dual-mode verification log.
- `SHA256SUMS.txt` — Cryptographic checksums for all archive files.

## Reproducibility
Run in both isolated modes and compare stdout:
```bash
python3 -I -B verification/verify_galaxy_mass_delay_witness.py
python3 -I -B -O verification/verify_galaxy_mass_delay_witness.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25543733
