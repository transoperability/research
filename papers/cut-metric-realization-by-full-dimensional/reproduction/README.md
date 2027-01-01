# Full-Dimensional Zonotope Realizations of Diagonally Scaled Cut Metrics

**Author:** Henry Chan Jung · B2AGI · TRANSOPERABILITY · ORCID: 0009-0007-6512-3326  
**Version:** 1.0.1  
**Concept DOI:** https://doi.org/10.5281/zenodo.25404797  
**Previous Version (1.0.0):** https://doi.org/10.5281/zenodo.25404798  

## Overview
This reproduction package contains the manuscript (`main.tex`, `main.pdf`), exact rational verification suite (`scripts/verify_zonotope_metricity.py`), execution record (`RUN_RECORD.md`), version history (`CHANGELOG.md`), citation metadata (`CITATION.cff`), and cryptographic checksums (`SHA256SUMS`).

## Main Results
1. **Cut-Metric Realization and Diagonal Cut Cone Inclusion (Theorem 2.1):** Every cut semimetric $d \in \mathrm{CUT}_n$ is a rescaled limit of projection-area matrices of full-dimensional zonotopes in $\mathbb{R}^n$, with explicit expansion $P_{ij}(Z(d; L)) = L d_{ij} + C_{ij} + 2L^{-1} + O(L^{-2})$ ($i \ne j$), yielding $\mathcal{D}\mathrm{CUT}_n \subseteq \overline{\mathcal{Z}_n^{\mathrm{full}}} \subseteq \overline{\mathcal{K}_n}$ for all $n \ge 3$ (and $\mathcal{D}\mathcal{M}\mathrm{et}_4 \subseteq \overline{\mathcal{Z}_4^{\mathrm{full}}}$).
2. **Minimal $(n+1)$-Generator Odd-Cycle Attainment (Theorem 3.1):** For every odd $n = 2k+1 \ge 5$, the full-dimensional $(n+1)$-generator zonotope $Z_{2k+1}(L)$ achieves $T_i^{(n)}(P(Z_{2k+1}(L))) = 2 - \frac{2}{2L + 2k - 1} \to 2^-$, strictly exceeding the parallelotope Gini limit $2 - \frac{2}{k(k+1)}$ if and only if $L > \frac{k^2 - k + 1}{2}$.
3. **Even-Cycle Alternating-Ratio Attainment and Exact $\mathbb{R}^4$ Supremum (Theorem 4.1):** For every even $n = 2k \ge 4$ and every $\alpha > 0$, the antipodal cut-lift zonotope $Z_{2k}(L; \alpha)$ converges to $\alpha$ and $\alpha + \alpha^{-1}$, exceeding the Ptolemaic/ellipsoidal barrier for all sufficiently large $L$. In $\mathbb{R}^4$, combining the Pl\"ucker triangle inequality with an explicit closed-form continuous parameter sweep fixes the exact slice supremum at $\alpha(P) = \alpha$ over all full-dimensional zonotopes and all convex bodies in $\mathbb{R}^4$ to $\alpha + \alpha^{-1}$.
4. **Refutation of Width-Normalized Metricity (Proposition 5.1):** Explicit rational counterexamples in $\mathbb{R}^3$ (both a lattice tetrahedron with excess $1/24$ and a $5$-generator full-dimensional zonotope) disprove the naive triangle inequality on $P_{ij}(K)/(w_i w_j)$.

## Reproduction
From the extracted top folder, run:
```bash
python3 -I -B scripts/verify_zonotope_metricity.py
python3 -I -B -O scripts/verify_zonotope_metricity.py
python3 -I -B scripts/verify_zonotope_metricity.py --negative   # expected exit code 2
sha256sum -c SHA256SUMS
```

## Compiled Manuscript
- `main.pdf` — 8 pages, A4, 148653 bytes, SHA-256 `f7a3d9afe9b1ac81a13043274b370ab24258a4a88c80e5913f2a2af5f83c1bf8` (deterministic `pdflatex`, `pdfTeX-1.40.24`).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25878619
