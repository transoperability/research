# Changes

## 1.0.3 — 2026-12-23
- Following post-release review, corrected the Section 3.3 sign-model surplus summary after Proposition 4 to report the exact coordinate-averaged values $\mathbb{E}[S_i^2] - (\mathbb{E}[S_i u_i])^2 = 0.311719, 0.349716, 0.345539$ at $m = 6, 10, 14$.
- Removed the unshipped `DISCOVERY.md` references from Appendix A.1 and `verification/lean_scope.md`.
- Aligned Appendix A.2, `README.md`, and `verification/lean_scope.md` to the exact SHA-256 digest of the shipped `certificates/HadamardMaxDet3Mod4_0579.lean` (`42208a27c358fb08331729378ec2c703d95f09ec3883459aeeda2aabc7021613`) and documented that Lean exits 0 printing only the five `#print axioms` lines.
- Replaced the unproved asymptotic prose in Section 1 with the self-contained proof of the random-border benchmark $(7^{7/2}/11^3)\sqrt{2/\pi} = 0.544008\ldots$ and family ceiling $7^{7/2}/11^3$, removed the unproved Paley-convolution $0.681813$ sentence, and updated the Table 2 caption accordingly.
- Aligned `CITATION.cff` (`type: article`, version `1.0.3`, no `date-released`) and fixed `"circulant cores"` in the Abstract.

## 1.0.2 — 2026-12-15
Eight explicit bordered sign matrices yield exact determinants. The paper also computes the constants of one sign update and distinguishes witness bounds from global maxima.

Verification scripts were replayed in normal and optimized modes.
