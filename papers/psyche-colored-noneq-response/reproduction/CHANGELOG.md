# Changelog

## 1.0.2 — 2026-12-15
- Added Theorem 1 proving strict contraction of both the unweighted ($J$) and lag-weighted ($\Omega$) squared skew lag covariance integrals with increasing Ornstein--Uhlenbeck correlation time $\tau_c$ at fixed integrated noise covariance $2D$ for any real Hurwitz-stable linear system (reciprocal or directed/nonnormal), together with the zero-skew equivalence across all finite $\tau_c \ge 0$.
- Added Remark 1 (exact rational two-rate scalar example including resonant correlation times $\tau_c = 1, 2$) and Remark 2 (explicit scope boundaries for componentwise distinct correlation times, fixed instantaneous input variance, and initial flux $F$).
- Added pure-rational verifier `verification/verify_skew_contraction.py` (135 adjacent comparisons, 60 zero-skew controls, 12 mode-pair rational identity checks).
- Preserved the 16-vertex hierarchy benchmark (`Proposition 1`, `Table 1`, `verify_psyche_colored_ou_v2.py`, and `witnesses/psyche_lyapunov_n16.json`), Acknowledgements, and source coverage.
- Aligned first-page metadata, visible keywords, PDF metadata, and homepages (`https://www.transoperability.com/` and `https://www.transoperability.org/`).

## 1.0.1 — 2026-12-08
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.0.

## 1.0.0 — 2026-12-01
- First public release.
