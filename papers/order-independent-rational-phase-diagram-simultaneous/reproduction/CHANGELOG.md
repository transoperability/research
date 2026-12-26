# Changelog

## 1.0.0 — 2026-12-20

- Proved that the complete four-regime phase diagram (B, S, C, Z), all rational boundary curves ($v_{\mathrm{low}} = d - sM$, $v_{\mathrm{high}} = M^2 d/(2M - d)$, $v_{\max} = d/2$), every extremal support point, and every probability weight are strictly independent of $k$ for all integers $k \ge 2$.
- Proved exact factorizations establishing $v_{\min} < v_{\mathrm{low}} < v_{\mathrm{high}} < v_{\max}$ for $s < d < 2sM$ and $d^2 - v_{\mathrm{low}} = (s - d)(M - d) \ge 0$ for $0 < d \le s$ (collapsing regime B).
- Certified exact strong duality for the single simultaneous extremal law $Y^*_{s,M,d,v}$ across all four regimes and $k \in \{2,3,4,5\}$ via `verify_mmv_universal_phase.py` (`11/11` checks passed, `240/240` primal-dual certificates).
- Added vector figure `fig1_universal_phase.pdf` with provenance generator stored in `raw/make_fig1.py`.
