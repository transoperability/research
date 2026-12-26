# Changelog

## 1.0.3 - December 2026
- Lower bound `m(G,d) >= m(G,1) + (d-1)(n-2)`, obtained by starting the induction of Cooper et al., Theorem 4, from the depth-one minimum of the graph, with a full proof of the propagation step. It gives `m(P_n,d) = 1 + (d+1)(n-2)` for all `n >= 4` and `d >= 1`, the bound `m(G,d) >= 1 + (d+1)(n-2)` for every connected `C_4`-free graph on `n >= 4` vertices, and `m(S+,2) = 16`.
- Edge-call multiplicities `(2,3,...,3,2)` in every shortest depth-two protocol on a path.
- New verifier `verification/verify_path_propagation.py`.
- The tables, protocols and DRAT certificates of 1.0.2 are unchanged.

## 1.0.2 — 2026-12-08
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.1.

## 1.0.0 — 2026-12-01
- First public release.
