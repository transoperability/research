# Asymmetric-Mode Unimodal Mean--Variance Bounded-Support Risk Envelopes (Version 1.0.1)

**Title:** Asymmetric-Mode Unimodal Mean--Variance Bounded-Support Risk Envelopes: Mode-Shifted Variance Floor, Two-Point Khinchine Extremality, and Quadratic-Root CVaR  
**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID: `0009-0007-6512-3326`)  
**Version:** `1.0.1, 23 December 2026`  
**Previous public version DOI:** `doi:10.5281/zenodo.25385464`  
**Series:** Companion to Concept DOI `10.5281/zenodo.24961794`

## Contents
- `paper/main.tex` — LaTeX source
- `paper/main.pdf` — Compiled manuscript
- `verification/verify_release.py` — Pure-rational verification script (`divs=0, floats=0, asserts=0, evals=0`)
- `CITATION.cff` — Citation metadata
- `CHANGELOG.md` — Revision history
- `RUN_RECORD.txt` — Build and verification summary
- `SHA256SUMS` — SHA-256 checksums

## Verification
```bash
python3 -I -S -B -W error verification/verify_release.py
python3 -I -S -B -O -W error verification/verify_release.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25549017
