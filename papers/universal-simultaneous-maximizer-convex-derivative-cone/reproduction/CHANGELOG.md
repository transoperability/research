## 1.0.1 (2026-12-20)
- Resolved Section 5(i) (incorporating the post-release reviews of 20 December 2026, including `REVIEW-20261220-1300`): added the fixed-total-length objective classification theorem (nonnegative third divided differences on `[0, L]`; for $C^2$, $g''$ non-decreasing), Lagrange short/long-side test sketch, and exact witness `s=1/5`, `(2/5,1/2,3/5,4/5)`, `g(t)=t^3-t^4` (`d=16/55`, `v=6/55`, gap `13/13750`).
- Refined Corollary 1 with the divided-difference and positive-mollification justification for pointwise limits.
- Updated References [21]–[24] to archived Zenodo DOIs (`25432241`, `25432919`, `25436354`, `25437431`).

# Changelog

## 1.0.0 — 2026-12-20

- Extended four-point impossibility, discriminant-free dual admissibility, and the order-independent three-point maximizer $Y^*_{s,M,d,v}$ from even monomials $t^{2k}$ to the entire convex-derivative cone $\{g \in C^2([0, M]) : g'' \text{ strictly increasing on } (0, M)\}$.
- Proved the universal master interval $g''(u) < 2a_2(r,u) < g''(r)$ (Theorem 1), Cauchy-MVT four-point impossibility (Theorem 2), and simultaneous unique optimality across all four regimes B, S, C, Z (Theorem 3), plus closure to non-smooth limits (Corollary 1).
- Verified with `verify_mmv_convex_deriv_cone.py` across six exact polynomial members ($u^3, u^4, u^5, u^3+u^6, u^3-u^2, e^u_5$): `6/6` checks passed, `24/24` master intervals, `6/6` impossibility gaps, `288/288` primal-dual certificates.
- Added vector figure `fig1_convex_deriv_cone.pdf` with provenance generator stored in `raw/make_fig1.py`.
