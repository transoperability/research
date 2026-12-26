# Universal Lorentzianity of Zonoid Projection-Area Matrices, Complete Bipartite Separation in Dimension n >= 5, and the n = 4 Cut-Cone Collapse

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID: 0009-0007-6512-3326)  
**Websites:** https://www.transoperability.com/ · https://www.transoperability.org/  
**Version:** 1.0.3  
**Concept DOI:** `doi:10.5281/zenodo.25404783`  
**Previous version:** `doi:10.5281/zenodo.25547679` (v1.0.2)  
**License:** CC-BY-4.0

## Summary

This package contains the manuscript (`main.tex`, `main.pdf`) and pure-rational verification script (`scripts/verify_zonoid_lorentzian.py`) establishing:

1. **Universal Lorentzianity of Zonoids (Theorem 2.1):** For every $n \ge 2$ and every zonotope $Z = \sum_{a=1}^m [0, v_a] \subset \mathbb{R}^n$, the coordinate $2$-projection area matrix satisfies $P_{ij}(Z) = m(m-1) V_m([0, r_i], [0, r_j], [0, 1]^m, \dots, [0, 1]^m)$, forcing $\overline{\mathcal{Z}_n^{\mathrm{full}}} \subseteq \mathcal{L}\mathrm{or}_n^+$ for all $n \ge 2$.
2. **Complete Bipartite Separation in $n \ge 5$ (Theorem 3.1):** The lattice polytope $K_{p,q}^{\mathrm{conv}} \subset \mathbb{R}^{p+q}$ realizes $2 d_{K_{p,q}}$ with inertia $(2, n-2)$, proving $d_{K_{p,q}} \in \mathcal{K}_n \setminus \mathcal{L}\mathrm{or}_n^+$, so $\mathcal{Z}_n^{\mathrm{full}} \subsetneq \mathcal{K}_n$, $\overline{\mathcal{Z}_n^{\mathrm{full}}} \subsetneq \overline{\mathcal{K}_n}$, and $\mathcal{K}_n \not\subseteq \overline{\mathcal{Z}_n^{\mathrm{full}}}$ for all $p, q \ge 2$ with $p+q \ge 5$.
3. **$S_2 \times S_q$ Phase Diagram and Non-Cut Metrics (Theorem 4.1, Corollary 4.2):** Constructive symmetry-breaking diagonal scaling proves $M_{2,q}(a, b, c) \in \mathcal{L}\mathrm{or}_{q+2}^+ \iff ab/c^2 \le 2q/(q-1) \iff M_{2,q} \in \mathcal{D}\mathrm{CUT}_{q+2}$; combined with the asymptotic $L \to \infty$ closure inclusion $\mathcal{D}\mathrm{CUT}_n \subseteq \overline{\mathcal{Z}_n^{\mathrm{full}}}$ ($n \ge 3$) of Jung (2026, `doi:10.5281/zenodo.25404798`, Theorem 2.1(a,b), Eq. (3)), this yields the fourth equivalent condition $M_{2,q} \in \overline{\mathcal{Z}_{q+2}^{\mathrm{full}}}$ and certifies rational non-cut metrics such as $M_{2,3}(5/3, 9/5, 1) \in \mathcal{M}\mathrm{et}_5 \setminus \mathrm{CUT}_5$ (exact boundary inertia $(1, 3, 1)$ at $ab/c^2 = 3$) inside $\overline{\mathcal{Z}_5^{\mathrm{full}}}$.
4. **Exact $n = 4$ Cut-Cone Collapse (Theorem 5.1):** Explicit fourth-root diagonal scaling proves $\mathcal{D}\mathrm{CUT}_4^{++} = \mathcal{D}\mathcal{M}\mathrm{et}_4^{++} = \mathcal{L}\mathrm{or}_4^{++}$, and together with Huang--Huh--Michałek--Wang--Wang (2025), Huh (2026), and the closure inclusion $\mathcal{D}\mathrm{CUT}_4 \subseteq \overline{\mathcal{Z}_4^{\mathrm{full}}}$ of Jung (2026, `doi:10.5281/zenodo.25404798`), establishes $\mathcal{D}\mathrm{CUT}_4^{++} = \mathcal{D}\mathcal{M}\mathrm{et}_4^{++} = \overline{\mathcal{Z}_4^{\mathrm{full}}}^{++} = \mathcal{K}_4^{++} = \mathcal{L}\mathrm{or}_4^{++}$.

## Changes from Version 1.0.2

Following post-release review of Version 1.0.2 (`doi:10.5281/zenodo.25547679`):

- Added the Zenodo Concept DOI (`10.5281/zenodo.25404797`) and Version DOI (`10.5281/zenodo.25404798`) for Reference [5] (`Jung26Zon`), and stated explicitly in the Abstract, Section 4, Theorem 4.1, and Theorem 5.1(c) that $\mathcal{D}\mathrm{CUT}_n \subseteq \overline{\mathcal{Z}_n^{\mathrm{full}}}$ ($n \ge 3$, $d \in \mathrm{CUT}_n$, positive diagonal $D$) is an asymptotic $L \to \infty$ closure inclusion from Theorem 2.1(a,b), Eq. (3) of Reference [5].
- Completed the final proof steps in Theorem 2.1 (Cauchy interlacing for the $x$-block principal submatrix and $\varepsilon[0,1]^n$ full-dimensional approximation), Theorem 3.1(a) (supporting-hyperplane proof that $V_{p,q}$ is the exact vertex set of $K_{p,q}^{\mathrm{conv}}$), Corollary 4.2 (explicit three-orbit triangle-inequality check confirming $(0,2]^2 \subset \mathcal{M}\mathrm{et}_5$ and pentagonal facet check), and Theorem 5.1(c) ($\mathcal{D}\mathcal{M}\mathrm{et}_4^{++} = \mathcal{D}\mathrm{CUT}_4^{++}$ and $\overline{\mathcal{K}_4} = \mathcal{L}\mathrm{or}_4^+$).
- Added the explicit discrete-Fourier eigenvalue derivation for $C_5(t) \in \mathcal{L}\mathrm{or}_5^+$, the citation to Reference [5] for $C_5(t) \in \mathcal{D}\mathrm{CUT}_5$, and the explicit orbit count $\sum_{i \in A, j \in B} \delta_{\{i,j\}} = M_{p,p}(2p, 2p, 2p-2)$ in Open Questions; cited `scripts/verify_zonoid_lorentzian.py` with its exact path; and synchronized the Concept DOI, PDF checksums, and manifest filenames across the release package. `scripts/verify_zonoid_lorentzian.py` is unchanged.

## Reproducing the Exact Rational Verification

```bash
python3 -I -S -B -W error scripts/verify_zonoid_lorentzian.py
python3 -I -S -B -O -W error scripts/verify_zonoid_lorentzian.py
python3 -I -S -B -W error scripts/verify_zonoid_lorentzian.py --negative   # expected exit code 2
sha256sum -c SHA256SUMS.txt
```

## Build Record

- **PDF file:** `main.pdf` (10 pages, A4, 503939 bytes)
- **PDF SHA-256:** `dad74af74109204524ab40fa92af069bd3c259807f804683426e046cacb40cf0`
- **Producer:** `pdfTeX-1.40.24`
- **Verifier SHA-256:** `8aa845efd96c0c58edad02a742cec6b99c3b5f055b48ced9799ab5f7f4708599` (unchanged from Version 1.0.2)
- **Verifier stdout SHA-256:** `453f6edeb8f890bb4c910414458bda2577d92ed5227eafa1ba4c8326b671ceaa`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25648252
