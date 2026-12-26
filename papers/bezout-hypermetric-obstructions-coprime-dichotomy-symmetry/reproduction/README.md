# Bezout Hypermetric Obstructions and the Coprime Dichotomy for Symmetry Breaking in Diagonally Scaled Cut Cones

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY · ORCID: 0009-0007-6512-3326

## Contents
- `coprime-lorentzian-dcut.pdf`: Compiled manuscript (A4, pdfLaTeX).
- `coprime-lorentzian-dcut.tex`: LaTeX source.
- `verify_coprime_dcut.py`: Pure-rational verification script (`fractions.Fraction` only, zero floats, zero asserts).
- `RUN_RECORD.txt`: Exact verification and build log.
- `SHA256SUMS`: SHA-256 checksums of all package files.
- `CITATION.cff`, `LICENSE`: Citation metadata and MIT license.

## Reproducing the Exact Verification
```bash
python3 -I -S -B verify_coprime_dcut.py
python3 -I -S -B -O verify_coprime_dcut.py
```
Both commands exit with status 0 and produce byte-identical output and digest `VERIFICATION_SHA256=d32f1a7171c8ef4a46c61997403943036964101dcaf7863f1b5c3ea1ff854c98`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25404583
