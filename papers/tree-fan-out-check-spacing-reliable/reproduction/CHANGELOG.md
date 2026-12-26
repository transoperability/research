# Changelog

## 1.0.3 — 2026-12-23
- Synchronized version metadata across `paper.tex`, `README.md`, `CITATION.cff`, and `CHANGELOG.md` (Version 1.0.3, previous version v1.0.2 `doi:10.5281/zenodo.25551952`, prior v1.0.1 `doi:10.5281/zenodo.25544949`, concept `doi:10.5281/zenodo.25523843`), and removed the placeholder DOI string from `CITATION.cff`.
- Added explicit unclipped pruning-window (`1/25 <= lo < 1/20 < hi <= 3/50`) and strict `s = 1/20` uniqueness checks for `rho != 1` inside `verification/verify_multicast_tree.py` (using `raise SystemExit` so checks remain active under `-O`).
- Added prior-art lineage for branching-factor optimization (Maihofer & Rothermel, 2001) and spatial loss correlation (Yajnik, Kurose, & Towsley, 1996), and clarified the physical meaning of `D` and leaf/parent independence assumptions in Section 2.

## 1.0.1 — 2026-12-23
- Post-release review repair: qualified the uniqueness claim for `(3, 6)` in the Abstract, Theorem 3.1, and Section 4 Scope to the five tested values of `rho` (noting that at `s = 0.05`, `(3, 6)` remains optimal at `rho = 1/10` and is no longer optimal at `rho = 1/4`).
- Clarified in the Abstract and Section 3 that the reported pairs are those optimal at `s = 0.05` and that the `[0.04, 0.06]` pruning argument applies to `rho in {0, 1/4, 1/2, 3/4}` while `rho = 1` is handled analytically by Proposition 3.2.
- Updated `README.md` to reference the exact PDF filename, `CITATION.cff` to version `1.0.1`, and `paper.tex` version header to `Version 1.0.1` with `Previous version: doi:10.5281/zenodo.25544949`.
- Retained the original verifier and added exact independent comparisons proving the five-share exclusion for all slot costs, plus the positive-share witness at rho = 1/10.

## 1.0.0 — 2026-12-22
- Initial release establishing exact global optimal `(D, k)` pairs and slot-cost intervals `L < s < U` for `N = 1024`, `k = 2..1024`, `D >= 0` across `rho in {0, 1/4, 1/2, 3/4, 1}`.
- Analytic proof of the global threshold `s = 1/45` for fully common shocks (`rho = 1`).
- Read-only exact rational verifier `verification/verify_multicast_tree.py` with independent DP cross-checks and negative control.
