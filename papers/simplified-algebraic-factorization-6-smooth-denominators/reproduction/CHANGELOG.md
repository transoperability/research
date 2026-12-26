# Changelog

## Version 1.0.0 — 19 December 2026
- Initial release.
- Proved Lemma 1 (exact algebraic odd-parity polynomial `P(r,t) = 0` and `q`-eliminated polynomial `F(r,a,b,t) = 0` with `F(r,2r,2,0) = 64 r^4 (r^2 - 4r - 2)`).
- Proved Theorem 2 (all-order `6`-smoothness: `r_k, c_k ∈ Z[1/6, sqrt(6)]` for all `k >= 0`, via the unit derivative `128 r_0^4 sqrt(6)` of norm `-2^19 * 3`).
- Verified `N = 30` exact terms (`0 <= k <= 29`), four exact `2`-adic valuation laws (`v_2(r_k^{(a)})`, `v_2(r_k^{(b)})`, `v_2(c_k^{(a)})`, `v_2(c_k^{(b)})`), and `3`-adic profiles (`15` extra cancellations in `sqrt(6)` terms).
- Included read-only pure-stdlib verifier `verification/verify_laurent_denom.py` (`474/474` exact checks, `3` negative controls) and `paper/fig_valuations.pdf`.
