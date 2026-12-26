# Changelog

## 1.0.0 (2026-12-26)
- Replaced the `min` recurrence with the `max` recurrence matching Filmus, Hanneke, Mehalel, and Moran (arXiv:2302.13849), restoring hypothesis monotonicity ($H' \subseteq H \implies \mathrm{RL}_p(H') \le \mathrm{RL}_p(H)$) and validating Proposition 3's block-product lower bound.
- Updated Proposition 1's puncture defect for $1 \le k \le n-1$ to $\Delta_p(n,k) = 2p^k(1-p)^{n-k}\min(p,1-p)$ and corrected strict-suboptimality conditions (1)–(3) and the $\mathcal{U}_1(3)$ bifurcation.
- Recomputed all exact rational DP values and optimal root sets in Table 1 and `witnesses/asymmetric_rl_unions_witnesses.json` (e.g., $\mathrm{RL}_{1/2}(\mathcal{U}_1(4)) = 27/16$, $\mathrm{RL}_{1/2}(\mathcal{U}_1(5)) = 63/32$).
- Fixed Reference [1] to M. Daga and S. P. Ramu, "How many mistakes does it take to learn an interval? Exact Littlestone dimensions of intervals and their unions," arXiv:2611.28727 (2026).
- Made `verification/verify_asymmetric_rl_unions.py` strictly read-only (removed `os` and `json` imports and all file writes) and added a monotonicity test (`CHECKS=450 FAILURES=0`).
- Updated Acknowledgments AI-disclosure sentence and simplified hyperlink formatting.

## 1.0.0 (2026-12-15)
- Initial draft.
