# Nonuple Period-121 Lock-In, Swapped-Step Descent to Trough 7, and Tied +12 Whiplash to Width 19 Through Order 1657

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)  
ORCID: https://orcid.org/0009-0007-6512-3326  
Website: https://www.transoperability.com/  
Date: 2026-12-22  
Version: 1.0.0

## Contents

- `main.tex`: LaTeX source for the 3-page A4 manuscript extending the exact breakdown-staircase certification from `m = 1512` to `m = 1657` (`73` plateaus, `72` jumps).
- `main.pdf`: Compiled PDF (`pdflatex`, 3 passes).
- `fig1_h154.png`: Two-panel figure generated directly from `verify_h154.py`.
- `verify_h154.py`: Standalone pure standard-library verifier (`fractions`, `math`, `sys`; zero floats, zero `assert` statements; dual-mode byte-identical).
- `CITATION.cff`: Machine-readable citation metadata.
- `SHA256SUMS`: SHA-256 digests of the packaged files.

## Reproduction

```bash
python3 -I -S -B verify_h154.py
python3 -I -B -O verify_h154.py
```

Expected output: `5/5 checks PASSED` with byte-identical stdout in both modes.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25496657
