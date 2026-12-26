# Changelog

## 1.0.4 — 2026-12-16
- Released as 1.0.4: version 1.0.3 was already published (10.5281/zenodo.25260496); this is candidate 1.0.3-rc4 under the next version number.
- Added Proposition 1 (`prop:mincost`) and its Steinitz exchange proof in Section 2, showing that under distinct positive fixed facet costs and unit-dimension facet constraints ($\dim B_f \le 1$), cost-ordered independent selection yields a minimum-cost basis via the linear matroid minimum-cost basis theorem.
- Added Example 1 (`ex:bundle`) in Section 2, giving a minimal 3-facet abstract linear-row-bundle counterexample in $\mathbb{R}^2$ ($f_1=\{e_1\}$ at cost 2, $f_2=\{e_2\}$ at cost 4, $f_3=\{e_1,e_2\}$ at cost 5) where both cost-order and cost-per-marginal-rank greedy rules return cost 6 vs. optimal cost 5, and explicitly distinguishing abstract row bundles from physical origami placements.
- Added pure-integer verifier `verification/verify_weighted_matroid_counterexample.py` and rewrote `verification/verify_origami_cosheaf_v1.py`, `v2.py`, and `v3.py` using Python standard-library modules only (`argparse`, `fractions`, `json`, `pathlib`, `time`), replacing `numpy`, `scipy`, `sympy`, and `random` with exact rational sparse Gauss-Jordan elimination and an exact branch-and-bound set-cover solver; verified identical outputs in dual-mode (`-I -B` and `-I -B -O`).
- Added standard author metadata (`www.transoperability.com`, `transoperability.org`), `Theory of Transoperability, ToT` keywords, factual AI disclosure, cleaned author affiliation and version metadata, and refreshed `SHA256SUMS`.

## 1.0.2 — 2026-12-08
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.1.

## 1.0.0 — 2026-12-01
- First public release.
