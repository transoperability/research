# Changelog

## 1.0.0 (2026-12-25)
- Initial release addressing the two unnumbered Section 6 questions of Komusiewicz, Majumdar, Morawietz, and Sommer (arXiv:2612.39701v1): FPT algorithm for strict TST when a feedback connection set F of size k is given, unicyclic lifetime bounds, edge-frequency lower bound and 2n-1 static-tree collapse (with exhaustive max non-tree lifetime = n for n = 4, 5 stated as a conjecture), and polynomial-time TEXP DP for L <= n at fcn_strict = 0.
- Added targeted n=6 unit test `verification/check_parent_csp.py` isolating the G[U] Tree-CSP parent-colour constraint with negative control.

## 1.0.0 (2026-12-25, revision 2)
- Added explicit Lemma 1 (window-restricted unique bi-paths) in Section 2 before the Theorem 1 proof sketch.
- Narrowed Theorem 2 cleanly to match proved/verified scope: `L <= 2` proved for `k = 3` (all 24 non-constant triples), `L <= k` exhaustively verified for `k in {4, 5, 6}`, and an explicit proof of the sharp `L = k` construction for every even `k = 2r >= 4` (odd schedules verified for `k in {5, 7, 9, 15}`). General `L <= k` for `k >= 7` is left open.
- Narrowed Theorem 3(b) cleanly to the two proved static-tree collapse regimes: spanning-tree snapshots (`L >= n(n-2)+1`) and single chord on a static tree (`L >= 2n-1`, with full proof). General `L >= 2n-1` on arbitrary always connected graphs is left open (alongside Conjecture 1).
- Fixed Theorem 4 bounce-case indexing from `E(G_i) \cap E(G_{i+1})` to `E(G_{i+1}) \cap E(G_{i+2})` for 0-indexed prefix length `i in {0, ..., n-2}`, and added an explicit disjointness argument proving `V(P_1) \cap V(P_2) = {a}` via Lemma 3.3 of Komusiewicz et al. (2026).
- Aligned Abstract, Remark 4, Open Questions, and Section 5 line wrapping (`\allowbreak`) with the revised claims.
