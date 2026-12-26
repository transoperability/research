# Two-by-Two Mixed-Minor Cancellation Across Signed Cycles and Full Signed Rows in Stone's Conjecture

- Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
- Version: 1.0.0
- Companion baseline: doi:10.5281/zenodo.24985259 (Concept DOI: 10.5281/zenodo.24807311)

## Contents

- `paper/main.tex`, `paper/main.pdf`: Manuscript (5 pages, deterministic 3-pass pdflatex).
- `verification/verify.py`: Pure-integer, division-free Python 3 verifier (6,484 checks, 0 failures).
- `witnesses/signed_cycle_2x2_witnesses.json`: Exhaustive enumeration summary.
- `SHA256SUMS`: SHA-256 checksums for all archive files.

## Verification

```bash
sha256sum -c SHA256SUMS
python3 -I -B verification/verify.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25290408
