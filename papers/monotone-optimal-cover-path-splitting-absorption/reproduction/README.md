# Monotone Optimal-Cover Path-Splitting Absorption in Weighted Graph Burning

- **Version**: `1.0.0` (16 December 2026)
- **Author**: Henry Chan Jung (ORCID: `0009-0007-6512-3326`)
- **Affiliation**: B2AGI · TRANSOPERABILITY (https://www.transoperability.com/, https://www.transoperability.org/)
- **Concept DOI**: `10.5281/zenodo.25064290`

## Contents
- `paper/optimal_cover_path_splitting_1.0.0.tex`, `paper/optimal_cover_path_splitting_1.0.0.pdf`: 2-page manuscript.
- `verification/verify.py`: AST-safe pure-integer verifier (`16/16` checks, dual-mode `DIFF=0`).
- `witnesses/witnesses.json`: Exact witness table for 5 interior-bridge instances.
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`.

## Reproducibility
```bash
python3 -I -B verification/verify.py
python3 -I -B -O verification/verify.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25625511
