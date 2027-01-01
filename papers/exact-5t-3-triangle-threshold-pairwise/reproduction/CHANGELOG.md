# Changelog

## 1.0.2 — January 1, 2027
- Replaced the erroneous 2024 citation with verified references to Klein and Olver (FOCS 2023, `arXiv:2304.07674`), Klein, Olver, and Yeoh (ICALP 2026, `arXiv:2605.12669`), and Lucas (1883) for Walecki's Hamiltonian cycle decomposition.
- Grounded the laminar cut-size threshold $3t/2$ directly in Lemma 1 ($m=2$) rather than an external citation.
- Removed the unverified chordal-bipartite companion premise from the Abstract.
- Corrected the Concept DOI to `10.5281/zenodo.25421484`.
- Defined the crossing graph $\mathcal{X}(G)$ and threshold subgraph $\mathcal{X}_L(G)$ explicitly in Section 1.
- Clarified the Lemma 1 edge-contribution argument (diagonal edges contribute $2$) and explicitly verified connectivity and edge count for the spanning trees $T_j$ in Theorems 2 and 3.
- Added the equality-characterization remark after Theorem 3 and sharpened Open Question 1 for $m > t$.
- Shortened the title to 9 words, added the visible Keywords line and Key idea callout box, standardized the 4-line `.com` author block, and removed unminted version DOIs (in the reviewed candidate; the release step adds the version DOI and its release records to the deposited archive).

## 1.0.1 — December 20, 2026
- Replaced the finite Venn-census proof of Theorem 1 with the two-coordinate projection proof (Lemma 1) and extended the bound to all $m$-cliques.
- Added the clique-number corollary below $2t$ and the standalone `verify_clique_threshold.py` script (`84/84` checks).

## 1.0.0 — December 2026
- Initial proof of the $5t/3$ triangle threshold via the $99$-configuration Venn census.
