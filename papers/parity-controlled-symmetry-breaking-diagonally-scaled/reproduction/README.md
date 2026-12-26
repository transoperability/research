# Parity-Controlled Symmetry Breaking in Diagonally Scaled Cut Cones

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY · ORCID: 0009-0007-6512-3326

## Contents
- `symbreak-lorentzian-dcut.pdf`: Compiled manuscript (A4, pdfLaTeX).
- `symbreak-lorentzian-dcut.tex`: LaTeX source.
- `verify_symbreak_dcut.py`: Pure-rational verification script (`fractions.Fraction` only, zero floats, zero asserts).
- `RUN_RECORD.txt`: Exact verification and build log.
- `SHA256SUMS`: SHA-256 checksums of all package files.
- `CITATION.cff`, `LICENSE`: Citation metadata and MIT license.

## Reproducing the Exact Verification
```bash
python3 -I -S -B verify_symbreak_dcut.py
python3 -I -S -B -O verify_symbreak_dcut.py
```
Both commands exit with status 0 and produce byte-identical output and digest `VERIFICATION_SHA256=6ee0a41c7dcaacd9a267988356bbe57616be5b05c330bbe2a726bf87f2b76537`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25404767
