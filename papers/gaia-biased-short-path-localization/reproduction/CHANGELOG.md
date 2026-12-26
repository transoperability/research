# Changelog

## 1.0.3 — 2026-12-14
- Proved Proposition 4 (Fourier--Wirtinger universal ceiling): $\lambda_{\min}(H_0C[\tilde\gamma]H_0)\le \lambda_2^2/[\pi^2(1+4\rho^2)]$, lowering the isotropic ceiling from $1/24$ to $1/(5\pi^2)<1/49$ ($\approx 0.020264$) and strictly improving the trace ceiling for $\rho>0.2784$.
- Proved Proposition 5 (Six-leg isotropic improvement): symmetric Pythagorean six-leg path attaining $\lambda_{\min}(C)=78{,}067/4{,}439{,}040\approx 0.017586$, narrowing the open isotropic window ninefold to $[78{,}067/4{,}439{,}040,\,1/(5\pi^2)]$.
- Extended `verification/verify_biased_localization_20261202.py` (`checks=32 fails=0`, strict integer/rational AST, 0-byte `-I -B` vs `-I -B -O` diff).

## 1.0.2-rc1 — 2026-12-14
- Added Proposition 3 deriving exact diagonal covariance formulas for symmetric four-leg piecewise-linear unit-length paths and exhibiting three rational Pythagorean four-leg paths that strictly exceed the two-leg isotropic benchmark 1/60, reaching 344,644/19,921,875 (approx. 0.017300) and narrowing the open isotropic supremum bracket to [344,644/19,921,875, 1/24].
- Refactored `verification/verify_biased_localization_20261202.py` to use pure `fractions.Fraction` multiplicative inverses without division operators, expanded checks to 26 (6 positive controls, 5 negative controls), and updated `witnesses/biased_localization_witnesses_20261202.json`.
- Updated `paper/main.tex` hyperref metadata, author links, visible keywords, and Appendix A verification commands (`sha256sum -c SHA256SUMS`).

## 1.0.1 — 2026-12-09
- Updated author affiliation and DOI metadata.

## 1.0.0 — 2026-12-02
- Initial exact rational verification release for straight and two-leg biased localisation benchmarks.
