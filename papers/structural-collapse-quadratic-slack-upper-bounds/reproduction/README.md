# Structural Collapse, Quadratic-Slack Upper Bounds, Combinatorial-Design Dichotomies, and a (77 - 8 sqrt(10))/41 Lower Bound in Bit-String Bayesian Persuasion

Author: Henry Chan Jung (ORCID: 0009-0007-6512-3326)
Date: December 18, 2026
Version: 1.0.0

## Contents
- `Jung_2026_tardos-yachbes-persuasion-dichotomy_1.0.0.pdf`: Typeset manuscript (A4, 5 pages).
- `main.tex`: LaTeX source.
- `TardosPersuasionStructureAndDesignDichotomyAddendum.lean`: Lean 4 formalization (pure `Init`, 10 theorems, zero `sorry`).
- `verify_tardos_persuasion_structure_and_design_dichotomy_addendum.py`: Exact rational stdlib Python verifier (695/695 checks).
- `TardosFibonacciRecord.lean`: Lean 4 formalization of the infinite `mu_(a,w)` lower-bound family and SOS identity.
- `verify_tardos_fibonacci.py`: Exact rational stdlib Python verifier (7/7 checks).
- `RUN_RECORD.md`: Build and verification record matching the PDF.
- `SHA256SUMS`: SHA-256 checksums for all package files.

## Reproduction
```bash
python3 -I -B verify_tardos_persuasion_structure_and_design_dichotomy_addendum.py
python3 -I -B -O verify_tardos_persuasion_structure_and_design_dichotomy_addendum.py
python3 -I -B verify_tardos_persuasion_structure_and_design_dichotomy_addendum.py --negative 1
python3 -I -B verify_tardos_fibonacci.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25452535
