# LEAN SCOPE — `ALCHEMICA_GAC_DISSIPATION_CONE`

STATUS: COMPLETE

- Toolchain: Lean v4.35.0 (`Init`-only, `-DwarningAsError=true`, 0 sorry)
- Proved Theorems (`verification/GacDissipationConeChecked.lean`):
  1. `farkas_aff_obstruction_duality`: Universally proves in integer arithmetic that any explicit scaled affine-cone certificate `denom * a0 + u = sum mu_b b + w` (`mu >= 0`, `sum mu = denom > 0`, `w >= 0`, `u in span(S_I)`) blocks any `th >= 0` orthogonal to `S_I` from strictly separating `B` above `a0`.
  2. `stiemke_all_lin_obstruction`: Universally proves that any strictly positive `v in span(aff_lin)` blocks any nonzero `th >= 0` orthogonal to `aff_lin`.
  3. `net2d_conservation_and_non_endotactic`, `net2d_fails_wiuf_diamond_both_classes`, `net2d_F_aff_all_subsets`: Kernel-verified (`decide`) certificates on `Net2D` (`6B <-> 6A, A+4B+2C <-> 4A+2B+C`) establishing conservation `(1,1,1)`, non-strong-endotacticity (`w=(-1,-1,-10)`), failure of Wiuf's `(diamond)` on both embedded classes (`L_0 = empty`), and satisfaction of `(F_aff)` for all `I in {{0},{1},{0,1}}`.
  4. `net1_certified`: Kernel-verified certificates on `Net1` (`A+2B <-> 2A+B, 3A+C <-> 4A, 3B+C <-> 4B`) establishing non-strong-endotacticity (`w=(-1,-1,-2)`), `(diamond)` failure on `L_1`, and exact convex transfer `3*(1,2) = 1*(3,0) + 2*(0,3)` (`L_1 in L_1 \ L_0`).
  5. `prop43_sharpness_counter_ray`: Kernel-verified sharpness counter-ray `theta=(1,1)` falsifying Proposition 4.3 Eq. (11) when `(F_aff)` fails in the interior.
- Axioms: Standard Lean kernel axioms only (`propext`, `Classical.choice`, `Quot.sound`) or zero axioms.
