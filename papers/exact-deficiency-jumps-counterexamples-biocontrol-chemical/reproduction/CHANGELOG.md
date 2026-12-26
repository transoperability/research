# Changelog

## 1.0.1 — December 24, 2026
Revisions following post-release review of v1.0.0 (`10.5281/zenodo.25579046`):
- Corrected the scaling notation in the proof of Theorem A (`x_0 := (p_0 + p_d)/p_d = 1 + p_0/p_d >= 1`, multiplying the numerator by `p_d^d` with `p_0 + p_d` in place of `p_d x_0`).
- Completed three proof details in Theorem B: explicit reversal identification for Class 2a (`(1,j,3)->(1,j,2)`), exact reactant check excluding `(0,2,1)` from `V(N)` (negative `s`-dot terms involve `s^3` or `s^2` with `x >= 1`), and case note for the rank vector `(0,0,+-1)` when `A` has no positive exponents.
- Wrote out explicit partial-derivative formulas verifying (A1)-(A4) and (2.2) for the unbounded family `D^{(k)}`.
- Clarified the exact scope of `verification/audit_biocontrol_crn_independent.py` as auxiliary exact-integer checks of `1+|U|` and degree-1 witnesses (not an independent reconstruction of the canonical CRN).
- Clarified the Lean 4 formalization scope (integer core of Theorem A and arithmetic deductions of Theorems B and C; graph decomposition not formalized; not replayed in the build environment).
- Added Concept DOI (`10.5281/zenodo.25579045`), `www.transoperability.org`, and topical `pdfkeywords`.
- Updated `SHA256SUMS` and `README.md`.

## 1.0.0 — December 24, 2026
Initial release.
