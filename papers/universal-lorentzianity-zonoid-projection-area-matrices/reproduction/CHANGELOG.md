# Changelog

## Version 1.0.3 (December 2026)

Following post-release review of Version 1.0.2 (`doi:10.5281/zenodo.25547679`; Concept DOI `doi:10.5281/zenodo.25404783`):

- **Reference [5] DOI and closure/limit scope:** Added Concept DOI `10.5281/zenodo.25404797` and Version DOI `10.5281/zenodo.25404798` for `Jung26Zon`, and made explicit in the Abstract, Section 4, Theorem 4.1 `(iii) => (iv)`, and Theorem 5.1(c) that $\mathcal{D}\mathrm{CUT}_n \subseteq \overline{\mathcal{Z}_n^{\mathrm{full}}}$ ($n \ge 3$, $d \in \mathrm{CUT}_n$, positive diagonal $D$) is an asymptotic $L \to \infty$ closure inclusion from Theorem 2.1(a,b), Eq. (3) of Reference [5].
- **Proof completions:** Added Cauchy interlacing for principal submatrices and $\varepsilon[0,1]^n$ full-dimensional approximation to Theorem 2.1; added supporting-hyperplane extreme-point verification for $V_{p,q}$ in Theorem 3.1(a); expanded Corollary 4.2's proof to verify all three triangle-inequality orbits confirming $(0,2]^2 \subset \mathcal{M}\mathrm{et}_5$ and all pentagonal facets; and added the $\mathcal{D}\mathcal{M}\mathrm{et}_4^{++} = \mathcal{D}\mathrm{CUT}_4^{++}$ and $\overline{\mathcal{K}_4} = \mathcal{L}\mathrm{or}_4^+$ steps to Theorem 5.1(c).
- **Open Questions and package hygiene:** Structured Open Questions with explicit discrete-Fourier eigenvalues for $C_5(t) \in \mathcal{L}\mathrm{or}_5^+$, citation to Reference [5] for $C_5(t) \in \mathcal{D}\mathrm{CUT}_5$, and explicit orbit count $\sum_{i \in A, j \in B} \delta_{\{i,j\}} = M_{p,p}(2p, 2p, 2p-2)$ attaining $ab/c^2 = p^2/(p-1)^2$; cited exact script path `scripts/verify_zonoid_lorentzian.py`; and synchronized Concept DOI, PDF bytes/SHA-256, and `SHA256SUMS.txt` across all package files. `scripts/verify_zonoid_lorentzian.py` is unchanged.

## Version 1.0.2 (December 2026, `doi:10.5281/zenodo.25547679`)

- Replaced unproved $\overline{\mathcal{Z}_n^{\mathrm{full}}} \subsetneq \mathcal{K}_n$ with proved $\mathcal{Z}_n^{\mathrm{full}} \subsetneq \mathcal{K}_n$, $\overline{\mathcal{Z}_n^{\mathrm{full}}} \subsetneq \overline{\mathcal{K}_n}$, and $\mathcal{K}_n \not\subseteq \overline{\mathcal{Z}_n^{\mathrm{full}}}$ for all $n \ge 5$.
- Tightened Section 5 opening to positive matrices, harmonized Introduction fourth-root index, fixed Table 1 mixed-volume factor $m(m-1)V_m$, cleaned Open Question 1 and metadata keywords.

## Version 1.0.1 (`doi:10.5281/zenodo.25513322`) and Version 1.0.0

- Initial release and first post-release revision.
