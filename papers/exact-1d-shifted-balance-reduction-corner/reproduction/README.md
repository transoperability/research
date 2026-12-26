# Exact 1D Shifted-Balance Reduction, Corner Exclusion, and Upward-Detuned Hybrid Dominance for Generalized Amplitude-Damping Channels

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
ORCID: https://orcid.org/0009-0007-6512-3326
Websites: https://www.transoperability.com/ · https://www.transoperability.org/
Version: 1.0.0 (16 December 2026)
Parent Concept DOI: 10.5281/zenodo.24736977 (v1.0.1: 10.5281/zenodo.24980961)

## Contents
- `paper/main.tex`: LaTeX manuscript (US Letter, Paper Style v1.7.1).
- `paper/main.pdf`: Compiled 5-page manuscript.
- `evidence/verify.py`: Pure Python 3.9+ stdlib exact rational interval-arithmetic verifier (zero floating-point operations).
- `SHA256SUMS`: SHA-256 checksums for all tracked files.

## Reproducibility
```bash
sha256sum -c SHA256SUMS
/usr/bin/python3 -I -B evidence/verify.py
/usr/bin/python3 -I -B -O evidence/verify.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25288490
