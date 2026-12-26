# Cut-Metric Realization by Full-Dimensional Zonotopes: Exact Odd- and Even-Cycle Suprema and the Diagonally-Scaled Cut Cone

**Author:** Henry Chan Jung · B2AGI · TRANSOPERABILITY · ORCID: 0009-0007-6512-3326  
**External Release Status:** HOLD

## Overview
This release package contains the manuscript (`main.tex`), exact rational verification suite (`scripts/verify_zonotope_metricity.py`), execution record (`RUN_RECORD.txt`), citation metadata (`CITATION.cff`), and cryptographic manifest (`SHA256SUMS`) establishing the universal cut-metric lift for full-dimensional zonotopes and resolving the odd- and even-cycle zonotope supremum questions.

## Main Results
1. **Universal Cut-Metric Realization (Theorem 2.1):** Every cut semimetric $d \in \mathrm{CUT}_n$ is a rescaled limit of projection-area matrices of full-dimensional zonotopes in $\mathbb{R}^n$, yielding $\mathcal{D}\mathrm{CUT}_n \subseteq \overline{\mathcal{Z}_n^{\mathrm{full}}} \subseteq \overline{\mathcal{K}_n} \subseteq \mathcal{L}\mathrm{or}_n^+$ for all $n \ge 3$ (and $\mathcal{D}\mathcal{M}\mathrm{et}_4 \subseteq \overline{\mathcal{Z}_4^{\mathrm{full}}}$).
2. **Minimal $(n+1)$-Generator Odd-Cycle Attainment (Theorem 3.1):** For every odd $n = 2k+1 \ge 5$, the full-dimensional $(n+1)$-generator zonotope $Z_{2k+1}(L)$ achieves $T_i^{(n)}(P(Z_{2k+1}(L))) = 2 - \frac{2}{2L + 2k - 1} \to 2^-$.
3. **Even-Cycle Alternating-Ratio Attainment and Exact $\mathbb{R}^4$ Supremum (Theorem 4.1):** For every even $n = 2k \ge 4$ and every $\alpha > 0$, the antipodal cut-lift zonotope $Z_{2k}(L; \alpha)$ converges to $\alpha$ and $\alpha + \alpha^{-1}$, fixing the exact supremum over all zonotopes and convex bodies in $\mathbb{R}^4$ to $\alpha + \alpha^{-1}$.
4. **Refutation of Width-Normalized Metricity (Proposition 5.1):** Explicit rational counterexamples in $\mathbb{R}^3$ (both a lattice tetrahedron with excess $1/24$ and a $5$-generator full-dimensional zonotope) disprove the naive triangle inequality on $P_{ij}(K)/(w_i w_j)$.

## Reproduction
```bash
python3 -I -B scripts/verify_zonotope_metricity.py
python3 -I -B -O scripts/verify_zonotope_metricity.py
python3 -I -B scripts/verify_zonotope_metricity.py --negative   # expected exit code 2
sha256sum -c SHA256SUMS
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25404798
