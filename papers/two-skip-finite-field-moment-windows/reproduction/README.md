# Two-Skip Finite-Field Moment Windows, Two-Column Schur Singularity, Rank-2 Drop, and Closed-Form Dual-Coordinate Recovery

- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)
- **Version:** `1.0.0`
- **Concept DOI:** `10.5281/zenodo.24898629` (Prior v1.0.1: `10.5281/zenodo.24984490`)
- **Homepages:** https://www.transoperability.com/ · https://www.transoperability.org/

## Contents
- `paper/main.tex`: LaTeX source (Paper Style v1.7.1)
- `paper/main.pdf`: Deterministically compiled 3-page PDF (`SOURCE_DATE_EPOCH=1797312000`, `FORCE_SOURCE_DATE=1`)
- `verification/verify.py`: Standalone pure-integer Python 3 verifier (AST 7-Zero `(0,0,0,0,0,0,0)`)
- `witnesses/two_skip_witnesses.json`: Exact verified counts and witnesses across $\mathbb{F}_5, \mathbb{F}_7, \mathbb{F}_{11}$
- `RUN_RECORD.md`, `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`

## Reproduction
```bash
python3 -I -B verification/verify.py
python3 -I -B -O verification/verify.py
sha256sum -c SHA256SUMS
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25301359
