# Passive-Bottleneck Absorption in Weighted Graph Burning: Closing the $s > W'$ Gap

- **Author**: Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)
- **Version**: `1.0.0` (December 26, 2026)

## Contents
- `paper/main.tex`, `paper/main.pdf`: 3-page manuscript
- `verification/verify.py`: Standalone read-only pure-integer Python 3 verifier (15 checks, `ast.Assert = 0`, no `os` import, no file writes, dual-mode `DIFF=0`)
- `witnesses/witnesses.json`: Exact-matching witness table (`5` instances)
- `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`

## Reproducing Verification
```bash
python3 -I -B verification/verify.py
python3 -I -B -O verification/verify.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25642733
