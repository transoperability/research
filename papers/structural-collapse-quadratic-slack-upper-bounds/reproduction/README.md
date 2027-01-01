# Design Dichotomies and Small-Support Bounds in Bit-String Bayesian Persuasion

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326, https://www.transoperability.com)
Date: January 2, 2027
Version: 1.0.5
License: CC-BY-4.0
Concept DOI: https://doi.org/10.5281/zenodo.25452534

## Changes in v1.0.5
Updated following post-release review:
- **Theorem 4(1) dual optimality bridge:** Added the complete signaling-LP dual bridge directly in the text (joint distribution `pi(s,A)`, three-branch closed-form multiplier rule for `Y_0, Y_1, Y_2, C_3`, four certificate inequalities, coordinate multipliers `y_i`, and averaging bound `S <= 3a + w`).
- **Boundary `b = 0` inequality:** Weakened `< 1 + 2b/n` to `<= 1 + 2b/n` (strict when `b >= 1`) across the Abstract, Section 1, Theorem 2(2), and its proof.
- **Theorem 1 & Theorem 3 edge cases:** Added the zero-mass pool remark in Theorem 1 and explicit point-omission counting (`v - k = 2^d`, `k - lambda = 2^(d-1)`, and Paley biplane `3` of `6`) in Theorem 3.
- **Verification scope:** Clarified in the Verification Summary that the archived Lean 4 files are unchanged since v1.0.0 and were not re-compiled for v1.0.5, and that the Python verifier checks Paley and rook biplanes (the other two `2-(16,6,2)` biplane constructions are outside the Python verifier).
- All Python verifiers and Lean 4 files are bit-identical to v1.0.4.

## Contents
- `main.pdf`: Manuscript (7 pages, A4 PDF, 135225 bytes, SHA-256 `8b1a95d3ae140297dbd3967245103f98eb5ca545356c90aa8a53f47c8905d2d2`).
- `main.tex`: LaTeX source (SHA-256 `6c11497ff3a96a8b901e603529ea9e145a2782b2b0a8c9e1a59da56e7c104ff9`).
- `verify_tardos_persuasion_structure_and_design_dichotomy_addendum.py`: Structure & design dichotomy verifier (SHA-256 `618e933ca7a902aad9b1e88fa1cf784dadc42195b09c4c863c1cb0a02610d5cd`).
- `verify_tardos_fibonacci.py`: Four-block family verifier (SHA-256 `65e5b09e35f55c07a072046ccc4860770ff8e031a82f3caad2c693ee729bdd6f`).
- `TardosPersuasionStructureAndDesignDichotomyAddendum.lean`: Archived Lean 4 kernel (unchanged since v1.0.0).
- `TardosFibonacciRecord.lean`: Archived Lean 4 kernel (unchanged since v1.0.0).
- `CITATION.cff`: Citation metadata.
- `RUN_RECORD.md`: Recorded dual-mode verification outputs and build metadata.
- `SHA256SUMS`: SHA-256 digests for all files.

## Verification
```
python3 -I -B verify_tardos_persuasion_structure_and_design_dichotomy_addendum.py
python3 -I -B -O verify_tardos_persuasion_structure_and_design_dichotomy_addendum.py
python3 -I -B verify_tardos_fibonacci.py
python3 -I -B -O verify_tardos_fibonacci.py
```
Verify digests with `sha256sum -c SHA256SUMS`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25874543
