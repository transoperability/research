# Changelog

## Version 1.0.3 (December 24, 2026)

Revisions applied following post-release review of Version 1.0.2:

- **At a Glance, Section 1, Theorem 1, Corollary 1 (pp. 1-2):** Explicitly defined the positive integer tuple `G_0 = (g_0, ..., g_{m-1})` in Section 1 Setup (with `B_0 = <G_0>`) and replaced the undefined set-argument notation `gcd(x, m_I B_0) = 1` with `gcd(x, m_I) = 1`, noting equivalence via `gcd(g_0, ..., g_{m-1}) = 1`.
- **Corollary 1 proof (p. 2):** Replaced the proof with a self-contained step-by-step removal argument applying the two envelope maps of Theorem 1(2) coordinatewise to the removed block and as the identity on all retained blocks, establishing envelope invariance and monotonic lower-bound drop directly.
- **Theorem 1(3) proof (p. 2):** Added the explicit justification for the strict-inflation branch (`min c_j >= q => lb_S(h_j) < lb_{S_0}(h_j)`).
- **Open Question 1 (p. 2):** Corrected `"coprime to x_t modulo x_t"` to `gcd(x_t, 42 * 50) = 1`.
- **Metadata:** Updated date and version label to `December 24, 2026 | Version 1.0.3` and removed the stale duplicate DOI line in `README.md`.

## Version 1.0.2 (December 2026)

Revisions applied following post-release review of Version 1.0.1:

- **Section 1 (p. 1):** Explicitly defined `H = (h_1, ..., h_{|H|})` as the indexed non-pivot generator tuple, distinguishing repeated numerical values from coordinate indices.
- **Section 2, Theorem 1(3) proof (p. 2):** Added the complete lower-bound proof for the zero-inflation branch (`q > max_j L_j`) using the Apéry summand `L_j h_j`, positivity, and expansion of `q h_i` (`i != j`) into `q` copies of `h_i`.
- **Corollary 1 proof (p. 2):** Clarified that the expansion argument leaves every retained coordinate, including other live blocks, unchanged.
- **Header:** Updated date and version label to December 22, 2026 | Version 1.0.2.
