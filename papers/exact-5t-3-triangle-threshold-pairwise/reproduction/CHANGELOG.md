# Changelog

## 1.0.1 (2026-12-20)
- **Editorial correction (Theorem 2, edge count clarification):** Explicitly distinguished the union of the `t` selected spanning trees (`|E(G_t)| = t(5(2t+1)-1)`, giving `102` edges at `t=3`) from retaining all five full reservoir cliques `K_{2t+1}` plus the `4t` cross-clique edges (`5 * C(2t+1, 2) + 4t`, giving `117` edges at `t=3`).
- **Simplified proof (Lemma 1 & Theorem 1):** Replaced the finite 99-configuration case analysis with a direct two-coordinate projection proof showing that in any packed spanning tree, at most one crossing shore contributes `1` and all others contribute at least `2`.
- **New Section 3 (Theorem 3 & Corollary 4):** Generalized the exact lower bound and sharp simple-graph Walecki construction to all `m >= 2` pairwise crossing shores (`sum >= (2m-1)t`, `max >= ceil((2m-1)t/m) = 2t - floor(t/m)`), together with the clique-number bound `omega(X_L(G)) <= floor(t/(2t-L))` for `t <= L < 2t`.
- **Added Figure 1, Table 2, and `verification/verify_clique_threshold.py`:** Pure-integer read-only verifier checking the 99-configuration census, all 80 positive witnesses (`m=2..9, t=1..10`), 80 missing-overlap controls, anchors `(3,3)` and `(4,1)`, and all 55 corollary pairs (`84/84 PASS`, dual-mode 0-byte diff).
- **Updated Open Questions** (Section 4, standalone page) to reflect the resolved `L < 2t` clique-number problem.

## 1.0.0 (2026-12-18)
- Initial release (`doi:10.5281/zenodo.25421485`): exact `5t/3` triangle threshold for `m=3` pairwise crossing cuts under tree packing.
