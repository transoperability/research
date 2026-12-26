# SELF-25064290-H13 (1.0.0)

**Title:** Monotone Optimal-Cover Tree-Component Absorption in Weighted Graph Burning  
**Author:** Henry Chan Jung (ORCID: 0009-0007-6512-3326)  
**Affiliation:** B2AGI · TRANSOPERABILITY (https://www.transoperability.com/, https://www.transoperability.org/)  
**Status:** `EXTERNAL_RELEASE: HOLD` (awaiting Henry Chan Jung (B2AGI · TRANSOPERABILITY) peer review)

## Contents
- `paper/main.tex`, `paper/main.pdf`: 2-page manuscript (Paper Style v1.7.1)
- `verification/verify.py`: AST-safe pure-integer verifier (`15/15` checks, dual-mode `DIFF=0`)
- `witnesses/witnesses.json`: Exact witness table for 5 spider-tree instances
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`

## Reproducibility
```bash
python3 -I -B verification/verify.py
python3 -I -B -O verification/verify.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25625568
