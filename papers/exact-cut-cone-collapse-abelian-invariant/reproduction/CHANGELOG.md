# Changelog

## Version 1.0.1

### Mathematical & Logical Corrections
- **Lorentzian Cone & Dimension-Four Context (Abstract & Section 1):** Removed the unproved attribution of general non-symmetric $P(Z) \in \mathcal{L}\mathrm{or}_n^+$ to Brändén–Huh and removed the unproved dimension-four diagonal-congruence claim; framed $\mathcal{L}\mathrm{or}_n^+$ as a natural spectral outer cone (with $G$-invariant membership proved directly via $\mathrm{CUT}_n \subseteq \mathrm{NEG}_n$ in Section 2).
- **Transitivity Scope (Abstract, Theorem 1.4(c), Section 5):** Narrowed the transitivity claim to state precisely that unscaled cut-cone collapse fails without transitivity already for two-orbit actions.
- **Automorphism Pullback Fix (Proof of Theorem 1.3):** Corrected the coordinate-permutation orientation by defining the pullback $(\Pi_a w)_k := w_{ak \bmod n}$ (equivalently the pushforward by $\pi_{a^{-1}}$), satisfying $S_1 \Pi_a = \Pi_a S_a$, $P_{0,1}(\Pi_a(Z)) = P_{0,a}(Z)$, and $P_{0,2}(\Pi_a(Z)) = P_{0,2a}(Z)$.
- **Rigor Clarifications (Sections 1, 3, 4):** Added explicit one-line justifications that (i) any transitive abelian subgroup $G \subseteq S_n$ acts freely and regularly of order $n$, (ii) $P_{0,1}(Z) > 0$ for every non-degenerate $\mathbb{Z}_n$-invariant zonoid, and (iii) the generating measure satisfies $\int \|u\|\, d\mu(u) < \infty$ so the entrywise integral converges absolutely into the closed convex cone $\mathrm{CUT}_n$.
- **Open Question 1:** Removed the unsubstantiated remark about exploratory linear-programming searches and added the exact reference to Deza–Laurent for $\mathrm{CUT}_5 = \mathrm{MET}_5$.

### Additions, Citations & Presentation
- **Literature Citations:** Added Assouad–Deza (1980) for $\ell_1$-embeddability and cut cones, Averkov–Soprunov (2023) for Plücker-type mixed-area inequalities, and specific Deza–Laurent (1997) section references.
- **Quantitative Extensions:** Added an explicit cut-lift error constant $K(C) = \frac{1}{8}W^2 + 2W + 12$ in Proof of Theorem 1.1(b), Corollary 4.1 (quantitative triangle defect bound for atomic cyclic zonoids), and clarified $M_7' \in \mathrm{int}(\mathrm{MET}_7)$ in full $\mathrm{MET}_7$.
- **Visual & Tabular Aids:** Added Figure 1 ($C_5$-circulant chord-to-edge ratio hierarchy) and Table 1 (summary of exact separation witnesses).
- **Open Question 3:** Framed the concrete first test around whether any single cut ray $\delta(S)$ (or its orbit average) is attained by $P(Z)$.

### Verifier & Archive Hygiene
- Fixed `SyntaxWarning` on escape sequences in `verify_abelian_zonoid_cut.py` docstring (raw string `r"""..."""`) and added a strict CLI argument guard rejecting unknown flags with exit code 2.
- Extended `verify_abelian_zonoid_cut.py` to check the $\Pi_a$ pullback identity for all generators in $(\mathbb{Z}/5\mathbb{Z})^\times$ and $(\mathbb{Z}/7\mathbb{Z})^\times$, the atomic quantitative defect bound, and the explicit $K(C)$ bound.
- Replaced PDF metadata keywords with mathematical terms, synchronized all byte sizes and SHA-256 checksums across `README.md`, `RUN_RECORD.md`, and `SHA256SUMS.txt`, and removed placeholder DOI notes.

## Version 1.0.0

- Initial release (`doi:10.5281/zenodo.25515605`).
