# Cue Combination Under Correlation and the Decay of Recursive Binary Channels

This package accompanies the paper:

- **Title:** Cue Combination Under Correlation and the Decay of Recursive Binary Channels
- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
- **Version:** 1.0.1
- **Date:** December 22, 2026
- **DOI:** `doi:10.5281/zenodo.25545011`
- **Previous public version (1.0.0):** `doi:10.5281/zenodo.25522480`

## Contents

- `main.pdf`: Compiled PDF manuscript
- `main.tex`: LaTeX source
- `verify_cue_bsc.py`: Pure standard-library exact rational verifier (`fractions.Fraction`, read and print only)
- `CITATION.cff`: Citation metadata
- `CHANGELOG.md`: Revision history
- `RUN_RECORD.md`: Build and verification record
- `SHA256SUMS`: SHA-256 checksums for all package files

## Verification

Run the verifier with standard-library isolation:

```bash
python3 -I -B verify_cue_bsc.py
python3 -I -B -O verify_cue_bsc.py
```

Both modes exit with code `0` and print identical output confirming `100` inverse-variance optimality-gap checks, `45` correlated-cue consistency checks (including `3` degenerate zero-gain cases), exact `2x2` matrix powers for `BSC(1/8)` at depths `k=0..6`, and the `BSC(1/2)` collapse boundary.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25545011
