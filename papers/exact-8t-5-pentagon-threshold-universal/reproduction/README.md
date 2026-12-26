# The Exact 8t/5 Pentagon Threshold and Universal Odd-Cycle Hierarchy for Crossing Cuts Under Tree Packing

Version: 1.0.1
Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Predecessor paper (concept DOI): 10.5281/zenodo.24805442

## Contents
- `paper/main.tex`: LaTeX source
- `paper/main.pdf`: Compiled 3-page PDF (deterministic 3-pass `pdflatex`)
- `verification/verify.py`: Pure-integer, division-free Python 3 verifier
- `CITATION.cff`: Citation metadata
- `RUN_RECORD.md`: Deterministic build and verification record
- `SHA256SUMS`: SHA-256 checksums for all bundle files

## Reproducibility
```bash
sha256sum -c SHA256SUMS
python3 -I -B verification/verify.py
python3 -I -B -O verification/verify.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25642218
