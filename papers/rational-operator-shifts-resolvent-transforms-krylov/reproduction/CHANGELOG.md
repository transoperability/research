# Changelog

## 1.0.2 (2026-12-24)

Revisions addressing post-release review:

- **Classical bibliography added:** Added Y. Saad, *Iterative Methods for Sparse Linear Systems* (2nd ed., SIAM, 2003) and N. J. Higham, *Functions of Matrices: Theory and Computation* (SIAM, 2008); updated Section 1, Open Questions, and Acknowledgments to frame the contribution against classical Krylov shift-and-invert and Jordan-block matrix-function theory.
- **Verification token and negative controls printed:** Printed the exact success token `RATIONAL_SHIFT_KRYLOV_PASS total=38 T1=19 T2=14 T3=3 boundary=2` and the negative/boundary control count (`2/2` caught) in Section 3 and Table 1. The verifier script `verification/verify_rational_shift_krylov_20261215.py` is unchanged (byte-identical to v1.0.1).
- **Proof of Theorem 1(1) completed:** Added the explicit coprimality and B\'ezout step showing that $(aI - cM(T))^{-1}|_{\mathcal{K}(T,v)}$ is a polynomial in $M(T)|_{\mathcal{K}(T,v)}$.
- **Table 1 accounting clarified:** Explicitly broke down the 14 cases of `T2` (5 general rational, 4 $J_m(0)$ resolvents, 4 $J_m(0)^2$, 1 spectral-collapse witness) and marked the illustrative witness row as included in `T2` ($19+14+3+2=38$).
- **Abstract and Section 1 alignment:** Reworded the polynomial-shift preservation characterization in the Abstract as a recalled fact and added a brief explanation in Section 1.
- **Front matter and metadata:** Added `https://www.transoperability.org/` alongside `https://www.transoperability.com/` on page 1; updated `CITATION.cff` (`license`, `doi` placeholder, keywords) and PDF metadata keywords to topic-only terms.

## 1.0.1 (2026-12-23)

- Added pairwise distinctness hypothesis and Jordan counterexample in Theorem 2(3); strengthened Theorem 1(2) proof; corrected `[1]` attribution and Theorem 1 notation; added house sections and `CITATION.cff` (`10.5281/zenodo.25548086`).

## 1.0.0 (2026-12-15)

- Initial release (`10.5281/zenodo.25313985`).
