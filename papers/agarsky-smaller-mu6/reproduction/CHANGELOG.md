# Changelog

## Version 1.0.1 (2026-12-25)
- Resolved all 4 must-fix, 4 recommended, and 3 optional review items on 1.0.0:
  - Abstract: unified `G(20)/G(21)` notation; scoped `k >= 22` claim to verified full nonnegative-arm range `22 <= k <= 47`; clarified C enumerator scope.
  - Corollary 1 proof: defined `W = 176` and explicitly showed `W + a_M = 244 - k` violates Agarsky's Appendix B constraint after shortening; described core-reduction vs C enumerator cleanly; stated `mu` intersection evidence and explicitly listed both competing internal-endpoint paths (`DN` and `CD` chains, length `223 - k`).
  - Proposition 1 proof: replaced distance phrasing with route weights (`129, 138, 117`) and added `a >= 13`.
  - Distance-sum Remark & Corollary 1: defined `f(G, P)` and `d_6(G_c)` (EFKT `arXiv:1607.08850v2`, Theorem 11) and added the stronger bound `d_6(G_c) >= 1/279` from the six arm-to-arm paths of `G(21)`.
  - Introduction: strengthened Gallai (1966) / Walther (1969) / EFKT conjecture / `3 <= mu* <= 6` and bipartite `t = 2` attribution.
  - Table 2 caption: added path-length margin counts (`L-3, L-2, L-1, L`) and `k = 0..47` summary.
  - Bibliography/metadata: added `Discrete Math. 341 (2018), 1155--1159` to EFKT, expanded `pdfkeywords`, and added `transoperability.org` and `b2agi.com` to page 1.
  - Verification archive: made `verify_agarsky_arms.py` cwd-independent, added `GRAPH_k21_ARM_MDS` (`f=1`, `d_6>=1/279`) and `FULL_RANGE_k0_47` checks (`TOTAL_CHECKS=11 FAILS=0`, `FNV1A_64=b5b349ac3e4aef5f`), fixed `check_agarsky_arms.py` docstring filename, rejected `k < 0` in `gen_agarsky_graph.py`, converted `brute_all_simple_paths.c` to strict ISO C99 with bounds checks and removed unused `open_memstream`, and documented standalone checks and `--mutate 1..5` in `README.md`.

## Version 1.0.0 (2026-12-25)
- Initial preprint showing that uniform arm shortening on Agarsky's exact Figure 1 core (`arXiv:2612.39454v1`, `AJ = 16`, `BK = 16`) gives `G(20)` on 282 vertices (6 longest paths, `L = 204`, `mu = 6`, min distance sum `1`) and `G(21)` on 279 vertices (8 longest paths on 7 vertex sets, `L = 202`, `mu = 6`), while `k = 22` fails (`L = 201`, 2 longest paths, `mu = inf`).
