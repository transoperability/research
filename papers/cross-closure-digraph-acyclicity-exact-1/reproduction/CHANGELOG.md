# Changelog

## Version 1.0.2 (December 2026)

Post-release review corrections relative to Version 1.0.1 (`doi:10.5281/zenodo.25551018`, concept `doi:10.5281/zenodo.25526547`):

1. **Optimal-center proofs (Theorems 4.1 & 4.2, `verify_trilevel18.py`):** Replaced the invalid $|U_0| > m_0/2$ inference and false uniqueness claim with complete all-$m_0$ and all-$h$ pair-count proofs showing $\max_C N_{m_0}(C) = |U_0|$ (identifying the second optimal center $6m_0 + 1$ in Theorem 4.1 with $u_0(6m_0+1) = -4$, and $5m_0$ in the odd case of Theorem 4.2), supported by direct verification for $20 \le m_0 \le 61$ (63 under `--full`).
2. **Doubled-reference formula proof (Proposition 2.2):** Supplied the complete proof of $d_{2m_0}(S) = \min_C \sum_w \min(|u_w(C)|, 2)$ and its equivalence with the existence of a tri-level optimal center, with formula verification in `verify_trilevel18.py`.
3. **Complete structural enumerations (Section 4):** Added the $r \neq r^*$ Kunz overshoot check, explicit reducible-element enumeration $\{w_4, w_7, w_{r^*-3}, c\}$, and all-residue maximality proof in Theorem 4.1; added the explicit greedy existence proof for $A_h$ and full $W_1 + W_1$ / height-overshoot classification in Theorem 4.2.
4. **Verification scope, prior-work boundary, and companion DOI:** Clarified finite verification scope in Abstract and Section 5, explicitly attributed the symmetry-drop and tri-level definitions to our companion series, and corrected `Jung2026NonMinGen` DOI to concept `10.5281/zenodo.25474179` (v1.0.3 `10.5281/zenodo.25554357`).
5. **Exposition and archive hygiene:** Added one-line justifications in Sections 2–4 (Apéry reducibility, $|W_1 \setminus \{c/2\}| = 2h$, Lemma 3.2 citation in Theorem 3.5, Remark 3.4 Sidon step, $T_{\max}^{\mathrm{tri}}(d)$ attainment, Figure 1(a) edge list), added concept DOI to `CITATION.cff`, and standardized `SHA256SUMS.txt`.

## Version 1.0.1 (December 2026)

- Post-release review corrections relative to Version 1.0.0 (`doi:10.5281/zenodo.25526548`): rigidity scope alignment, optimal-center characterization ("some" vs. "every"), height-4 label consistency.

## Version 1.0.0 (December 2026)

- Initial release (`doi:10.5281/zenodo.25526548`).
