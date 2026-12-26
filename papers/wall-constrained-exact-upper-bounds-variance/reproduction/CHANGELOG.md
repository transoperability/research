# Changelog

## 1.0.1 (23 December 2026)
- Post-release review repair: regenerated Figure 1 and updated its caption to separate the exact `H_4` region `[7/50, 48/325]` from the high-variance region `(48/325, 3/20]` where `W'_4` is exact (with dotted `H_4` where not attained and interior node `z(v)` plotted in the right panel).
- Added Remark 1 proving the exact high-variance upper bound `W'_{2k}` for all `k >= 1` on `(v_hi, d/2]`, and added exact-rational verifier check #9 (`HIGH_WP=192/192`, including the `(4/5, 1/5, 3/10, 3/20)` witness `W'_4 = 39/500 < H_4 = 20031/250000`).
- Corrected the seam inequality at `w = S` in Theorem 1's short-side proof (item 3) from `<` to `<=` and `h'(S) < 0` to `h'(S) <= 0`.
- Clarified definitions of `p_same` and `v_hi`, fixed `\omega_{R,d,v}` -> `\omega_{S,d,v}` in the proof, updated page-1 metadata with `Previous public version DOI: doi:10.5281/zenodo.25521929`, and aligned Acknowledgments and Use of AI tools text verbatim.

## 1.0.0 (22 December 2026)
- Initial release establishing the exact wall-constrained upper bound `W_{2k}(L,d,v)` for all even central moments (`k >= 1`) in the asymmetric region `v <= d - ST`.
