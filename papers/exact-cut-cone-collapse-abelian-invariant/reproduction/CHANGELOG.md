# Changelog

## Version 1.0.3

Following post-release review of Version 1.0.2 (`doi:10.5281/zenodo.25655151`), Version 1.0.3 introduces four improvements:

### Mathematical Extensions & Rigor
- **General Finite-Abelian Boundary Non-Attainment (Proposition 4.2):** Extended strict boundary non-attainment of $P_{0,2a}(Z) = 2 P_{0,a}(Z)$ from cyclic groups to every finite abelian group $G$ of order $n \ge 3$ and every element $a \in G$ of order $m \ge 3$: equality forces the generating measure into a linear subspace $V_\sigma$ of dimension $n/m < n$, so no $G$-invariant zonoid with $\dim(Z) > n/m$ (in particular, no full-dimensional $G$-invariant zonoid) attains this boundary facet, while coset-indicator zonoids sharply attain it at $\dim(Z) = n/m$. This recovers Theorem 1.3 at $m = n$.
- **Open Question 3 Refinement, Measure Normalization & Citation:** Refined Open Question 3 to distinguish non-invariant cut-ray attainment (every $\delta(S)$ is attained exactly by the two-generator zonotope with generators $\tfrac12 \mathbf{1}_S$ and $\tfrac12 \mathbf{1}_{V\setminus S}$) and index-two coset-indicator attainment ($P(Z) = 4\delta(H)$) from the open questions of other $G$-orbit averages and full-dimensional hypermetric facet attainment; clarified the normalization of the atomic generating measure $\mu$ entering equation (7) in Corollary 4.1; and updated the citation of Averkov, von Dichter, Richard, and Soprunov (2026) in *Beiträge zur Algebra und Geometrie* with its published DOI (`10.1007/s13366-026-00863-9`).

### Verifier & Archive Hygiene
- **Verifier Extension & Exit-Code Separation:** Extended `verify_abelian_zonoid_cut.py` with exact rational verification of Proposition 4.2 on $\mathbb{Z}_2 \times \mathbb{Z}_4$ ($a = (0,1)$, mixed-sign defect and dimension-2 coset-indicator attainment) and $\mathbb{Z}_2 \times \mathbb{Z}_3$ ($a = (0,1)$, dimension-2 coset-indicator attainment), and separated the negative-control exit code (`--negative`, status `1`) from invalid CLI argument rejection (status `2`).
- **Programmatic Checksum & Build Parity Synchronization:** Synchronized compiled PDF byte size, SHA-256 digests, and manifest filename (`SHA256SUMS`) programmatically across `README.md`, `RUN_RECORD.md`, `CHANGELOG.md`, and `CITATION.cff` under a single authoritative deterministic three-pass `pdflatex` build.

## Version 1.0.2

- Published as `doi:10.5281/zenodo.25655151` under Concept DOI `10.5281/zenodo.25634919`.
- Corrected the five-point cone inclusion ($\mathrm{CUT}_n = \mathrm{HYP}_n \subsetneq \mathrm{MET}_n$ for $n \in \{5,6\}$), added Corollary 4.1 (general finite abelian triangle defect bound), added Minkowski ratio-interval continuity, and extended exact rational verification to $\mathbb{Z}_2 \times \mathbb{Z}_6$.

## Version 1.0.1

- Published as `doi:10.5281/zenodo.25634920` under Concept DOI `10.5281/zenodo.25634919`.
- Refined Lorentzian framing, transitivity scope, pullback orientation, and quantitative cut-lift constant $K(C)$; added Figure 1 and Table 1.

## Version 1.0.0

- Initial release (`doi:10.5281/zenodo.25515605`).
