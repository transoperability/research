# Changelog — Three-generator Type-II isonemal prefabrics

## 1.0.2 (2026-12-23)
- **Verifier fix (post-release review):** Corrected `full_aut_info` in `verification/verify_type2_3gen_h1.py` via `inv_sym` to record the true inverse automorphism `g = L^{-1} o t(a,b)` instead of `L(r,c) + (a,b)`, added the explicit block-parity check `(a mod 4 < 2) == (b mod 4 < 2)`, and replaced hard-coded summary literals with computed counts. All reported counts and invariants remain unchanged (`78/78` non-2-generator checks pass).
- **Proof & wording clarifications:** Stated the block-parity condition `(a mod 4 < 2) <=> (b mod 4 < 2)` explicitly in the proof of Theorem 1 and clarified Section 3 wording for single exchanging symmetry exhaustion.
- **Formatting & packaging:** Updated cover author links, added `Previous public version DOI: doi:10.5281/zenodo.25288269`, added the four-part `Open Questions` section (`Settled.`, `Open.`, `Decisive step.`, `Start here.`), standardized `Acknowledgments` and `CITATION.cff` (`type: article`, no `date-released`), and wrapped the archive in a single top-level folder.

## 1.0.1 (2026-12-17)
- Replaced the Frattini-quotient F2-rank claim in Theorem 1 with the direct surjection onto Z2^3 (valid for non-2-group stabilizers such as |H| = 48 at order 24).
- Added Open questions section and clean 3-pass `pdflatex` rebuild.
