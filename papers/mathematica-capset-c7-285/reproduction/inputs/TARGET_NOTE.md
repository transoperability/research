# TARGET_NOTE — CAPSET_C7_285

## Progression & Exact Phase-Transition Discovery
- Thackeray (`arXiv:2206.09804`, 2022): `c_7 <= 288`.
- `CAPSET_C7` (2026-12-01/02): `c_7 <= 287`.
- `CAPSET_C7_286` (2026-12-02 19:22, Iter 54): `c_7 <= 286`.
- **This Discovery (`CAPSET_C7_285`, 2026-12-02 20:03, Iter 56):** Eliminates `s = 286` completely, proving **`c_7 <= 285`** — **without adding a single new external theorem!**

## Structural Mechanism (`112`-Cap Uniqueness Inside Hyperplane Sums + Moment Duality)
1. At `s = 286`, the exact integer line `L_286` through `(96, 95, 95)` and `(111, 108, 67)` satisfies `1093 * L_286(P_Cr) = +156,793,320 > 0` while `L_286 <= 0` on all `224` partitions outside `S_10` (`(112,112,62)..(110,109,67)`).
2. Applying Potechin's `112`-cap uniqueness (`Thm 1.1`) not only to `M_{-1}` (`A in {110, 111, 112}`), but also to EVERY `6`-dimensional affine hyperplane `U_{i,j,k}` whose intersection size `a_i + b_j + c_k = 112` (forcing `{a_i, b_j, c_k} in {{22,45,45}, {36,36,40}}`), kills `(110, 109, 67)` and `(112, 108, 66)` alongside all `8` earlier cases.
3. The single universal 4-integer dual certificate `(D, l_{b2}, l_{b3}, l_{c2}, l_{c3}) = (1000, -918, -17, -75, -1)` eliminates **all `10` triples in `S_10`** simultaneously even under `tb = 0, tc = 0` (`min margin_z = +363,159` on `(110, 109, 67)`).
4. **Exact Wall Discovery (`s = 285`):** At `s = 285 = 95+95+95`, `(95,95,95)` sits at `(f_2, f_3) = (0, 0)`, so `P_Cr(285)` lies inside the convex hull of `a <= 109` alone — proving `c_7 <= 285` is the exact natural limit of `a >= 110` hyperplane methods.

