# Changelog

## 1.0.1 (2026-12-25)
- Scoped title, abstract, §2, Table 1, Figure 1 caption, and Open Questions to window-relative counts on `[66,119]` / `[2m,119]`: replaced "full closure" with "window closure", clarified `10/54` denominator is `[66,119]`, and listed the 5 untruncated `Q_3(sigma)^33 mod 3` entries beyond the window (`(120,2),(123,2),(126,1),(129,1),(132,2)`).
- Replaced self-comparison truncation check in the verifier with independent comparison against `d_direct = ((y - gamma) mod 3^101) // 27` computed from `y^2 = A(sigma)`, and added the untruncated 15-term `Q_3(sigma)^33` check (`75/75` total checks).
- Added strict CLI argument validation (`--mutate {1,2,3}` and `--negative` exit `1`; invalid flags such as `--mutate 99`, `--mutate x`, `--bogus` exit `2`).
- Added explicit definitions of the monic quartic Hensel system for `S`, `gamma, y, d, Q, Q_a, P_0, S_1, e_2, d_21`, and block-lift linkage (`lift_block_polys`).
- Qualified `T_102 = q_102 = 0` as forced by the `3^{k-1}` factor modulo `M_Y`/`M_D`.
- Distinguished the 10 in-window entries of `Q_3(sigma)^33` from the 36 mismatch entries of `c_33 Q^33 gamma^{-65}` (split `(12,12,12)`), scoped Zhao (2008) and Rosen (2013), mentioned Legendre's formula, fixed stale `README.md` figure name, and updated `CITATION.cff` and PDF metadata.

## 1.0.0 (2026-12-22)
- Initial release.
