# Symmetric ±1 Subdivision Stability and Exact Horizon Shifts in Weighted Graph Burning

- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)
- **ORCID:** 0009-0007-6512-3326
- **Version:** 1.0.0 (December 26, 2026)
- **Related record:** https://doi.org/10.5281/zenodo.25064290

## Contents

- `paper/main.tex`: LaTeX source of the manuscript (3 pages).
- `paper/main.pdf`: Compiled PDF manuscript.
- `verification/verify.py`: Pure-integer dual-solver verifier (zero float, zero external imports, zero file I/O).
- `CHANGELOG.md`: Revision summary.
- `CITATION.cff`: Citation metadata.
- `RUN_RECORD.md`: Verification execution summary.
- `SHA256SUMS`: SHA-256 digests for all other entries in this archive.

## Reproduction

```bash
python3 -I -B verification/verify.py
python3 -I -B -O verification/verify.py
python3 -I -B verification/verify.py --negative
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25648024
