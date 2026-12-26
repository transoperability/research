# Staggered-Horizon Fixed-Point Absorption in Weighted Graph Burning

- **Version**: `1.0.0` (16 December 2026)
- **Author**: Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)
- **Concept DOI**: `10.5281/zenodo.25064290`

## Overview
This package establishes and verifies the staggered-horizon fixed-point bottleneck absorption bound for weighted graph burning, strictly improving on the uniform-horizon fixed-point bound by incorporating the $(c_r - j)$ propagation lead of earlier star centers.

## Contents
- `paper/staggered_horizon_absorption_1.0.0.tex`, `paper/staggered_horizon_absorption_1.0.0.pdf`: Manuscript (2 pages).
- `verification/verify.py`: Pure-integer, AST-audited (`assert`-free) verifier.
- `witnesses/witnesses.json`: Exact multi-star witness records.
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`.

## Reproduction
```bash
python3 -I -B verification/verify.py
python3 -I -B -O verification/verify.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25625832
