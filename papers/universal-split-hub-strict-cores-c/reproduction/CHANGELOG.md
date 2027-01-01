# Changelog

## v1.0.3 (2027-01-01)

Revision addressing post-release review findings:

- **Canonical path cut orientation (Required 1):** Updated Definition 1 to state explicitly that an orientation of each residual path is fixed (either endpoint as start; both `min(ends)` and `max(ends)` are checked by the verifier) and updated Conjecture 1 to state the generalized theta-graph conjecture for both orientations.
- **$G_{22}$ cut-independence proof (Required 2):** Replaced the terse one-line claim with the complete payoff-drop argument showing that splitting any residual $P_2 = \{a,b\}$ drops $u_a, u_b$ from $N$ to $0$ while leaving hub blocks unchanged, and verified all $2^3 = 8$ cut combinations directly in `verify_sparse_hub_avg_eq.py`.
- **Model attribution (Required 3):** Revised Section 1 to credit Nguyen et al. (2016) for introducing altruistic hedonic games and Kerkmann et al. (2022, Eq. 9) for developing them in journal form, on the friend-oriented base valuation of Dimitrov et al. (2006).
- **Counterexample scope & table (Recommended 1–2):** Clarified in Table 1 that only $G_{22}$ defeats every residual-path cut while $G_{17}$ and $\Theta(6,6,31)$ defeat the looser v1.0.0 cut; verified $G_{17}$ lies in $\mathrm{SC}(G)$ under both canonical orientations; added Table 2 listing all 17 exhaustive instances and sizes $N$.
- **Precision fixes (Recommended 3 & Optional 1–3):** Fixed the typo $v_z(H_w)+v_z(H_w)$ to $v_x(H_w)+v_y(H_w)$ in Lemma 2(2); explicitly excluded $y=t$ in Proposition 1's proof; changed "tree-like network" to "tree" in the abstract; labeled `10.5281/zenodo.25469051` as v1.0.1 and `10.5281/zenodo.25828465` as v1.0.2; explained `barbell_p5_blocked=1`; added `pdfauthor={Henry Chan Jung}`; simplified the DOI header line.
- **Verifier update:** Added `orientation` parameter (`"forward"` / `"reverse"`) to `split_hub_partition`, checking both orientations on all 17 exhaustive instances (`orientations=2`), $G_{17}$ canonical strict core (`ce17_canonical_ok=2`), and all 8 residual-$P_2$ cut choices on $G_{22}$ (`ce22_all_cuts_blocked=8`).

## v1.0.2 (2026-12-31)

- Corrected bibliography entry for `arXiv:2511.22370` (Rothe and Schlotter, 2025), added Crossref DOIs for Dimitrov et al. (2006), Nguyen et al. (2016), and Kerkmann et al. (2022), and added Acknowledgements.
