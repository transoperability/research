# Changelog

## 1.0.2 — 2026-12-15
- Sharpened Theorem 1 residual discrepancy bound from 4*n*eta*(M + eta) to n*((M + eta)^2 - max(M - eta, 0)^2) (4*n*M*eta for M >= eta).
- Added Example 1 constructing explicit equality witnesses in both regimes (M >= eta and 0 <= M < eta) on sufficient-width intervals, and distinguished them from short fixed intervals and weighted IntCal20 data.
- Added exact integer verifier verification/verify_sharp_residual_bound.py (225 pairs (M, eta) in {0..14}^2 and equality witnesses, standard & -O identical).
- Clarified that Lean 4.35.0 declarations in PlateauIdentifiability.lean certify the earlier 4*n*eta*(M + eta) bound only; aligned author homepages and 4 common keywords.

## 1.0.1 — 2026-12-08
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.0.

## 1.0.0 — 2026-12-01
- First public release.
