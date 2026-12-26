# Universal Strict Convexity and Unimodality of Inclusion-Switching Defect Ratios on Z_{>= 3}

**Concept DOI:** 10.5281/zenodo.25459547 (placeholder pending archiving)
**Version:** 1.0.0
**Date:** December 21, 2026
**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
**License:** CC-BY-4.0

## Contents
- `main.pdf` — Compiled manuscript (3 pages, A4)
- `main.tex` — LaTeX source
- `verify_h127.py` — Pure standard-library (`fractions.Fraction`, `math`) exact rational verifier
- `CITATION.cff` — Citation metadata
- `README.md` — Package overview
- `SHA256SUMS` — SHA-256 checksums for all files in this package

## Reproduction
Run the verifier in either isolation mode (no filesystem writes, no floating-point arithmetic, no external dependencies):

```bash
python3 -I -S -B verify_h127.py
python3 -I -B -O verify_h127.py
```

Both invocations produce byte-identical output and report `16/16 checks PASSED`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25459547
