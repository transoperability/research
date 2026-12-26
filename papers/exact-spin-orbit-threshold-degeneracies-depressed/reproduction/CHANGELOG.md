# Changelog

## 1.0.0 (2026-12-15)
- Dropped the non-degeneracy assumption $k_0 = 0$ from prior work (Concept DOI `10.5281/zenodo.24729774`) and solved all six exact spin-orbit threshold regimes $k_0 \in \{1, 2, 3\}$.
- Proved global factorization $P(\lambda) = \lambda^{k_0-1} Q_{6-k_0}(\lambda)$ with exact zero-root multiplicity $k_0 - 1$ and $\operatorname{sgn}(Q_{6-k_0}(0)) = (-1)^{k_-}$.
- Proved the depressed-cubic reduction $Q_3(\lambda) = \lambda^3 + \omega_{\mathrm{lib}}^2\lambda + \alpha_{\mathrm{tot}}$ at $k_0 = 3$ with closed-form unstable complex pair $\lambda_\pm = -\lambda_-/2 \pm i\sqrt{3\lambda_-^2/4 + \omega_{\mathrm{lib}}^2}$.
- Certified all 6 regimes (`pos_checks=48`, `pos_fails=0`) and 4 negative controls (`neg_rejected=4/4`) in `evidence/verify.py`.
