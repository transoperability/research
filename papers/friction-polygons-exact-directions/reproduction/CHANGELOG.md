# Changelog

## 1.0.1 — 23 December 2026
Post-release review patch against version 1.0.0 (`doi:10.5281/zenodo.25524318`):
- **Section 2 (uniqueness remark after Theorem 1):** Replaced the false slack condition with the exact necessary and sufficient uniqueness criterion among optimal polygons with exactly `m` vertices on the unit circle containing `v_1,...,v_k`: `sum ceil(g_i/T_m) = m` and `g_i / ceil(g_i/T_m) = T_m` for every `i` with `ceil(g_i/T_m) >= 2`.
- **Proof of Corollary 1(3):** Replaced "mean value theorem" with "fundamental theorem of calculus" for `Delta_q = (1/4) int_q^{q+1} f'(x) dx`.
- **Open Questions:** Noted that the elliptic relative radial reach problem follows directly from Theorem 1 via `A = diag(1/mu_x, 1/mu_y)`, leaving the absolute Euclidean deficit problem open.
- **Metadata & packaging:** Updated `CITATION.cff` (`type: article`, `version: 1.0.1`, `doi: "10.5281/zenodo.25524318"`, no `date-released`), refreshed `SHA256SUMS`, and kept single top-level directory packaging.

## 1.0.0 — 22 December 2026
Initial release (`doi:10.5281/zenodo.25524318`).
