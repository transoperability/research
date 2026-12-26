# Changelog

## 1.0.1 (23 December 2026)
- Following post-release review, added Corollary 4.2 (all levels alpha in (0, 1)) using the reflection Y = 1 - X and the identity CVaR_alpha(X) = [mu - alpha + alpha * CVaR_{1-alpha}(Y)] / (1 - alpha), covering the small-alpha regime where the worst-case VaR lies below m_0.
- Added the explicit left-clamp condition (u*(alpha) > u_max with 1 - alpha <= p_2(u_max)) to Theorem 4.1.
- Added the worked small-alpha reflected example (m_0 = mu = 1/2, sigma^2 = 1/100, alpha = 1/10) giving sup CVaR_{1/10}(X) = 1/2 + 19*sqrt(19)/2700 and certified its exact squared-rational checks inside verification/verify_release.py.
- Added the previous public version DOI reference (doi:10.5281/zenodo.25385464), four-part Open Questions section (Settled., Open., Decisive step., Start here.), and standardized Acknowledgments and AI-use disclosure wording.
- Updated CITATION.cff (type: article, version: 1.0.1, omitted release-date field) and README.md.

## 1.0.0 (16 December 2026)
- Initial release establishing Theorem 2.1 (feasible region and mode-shifted variance floor), Theorem 3.1 (two-point Khinchine extremality for upper stop-loss), Theorem 4.1 (quadratic-root CVaR envelope in the tail regime), Table 1 rational witnesses (W1–W3), and negative controls (NC1–NC3).
