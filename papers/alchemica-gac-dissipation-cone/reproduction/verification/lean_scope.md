# Lean 4 Formalization Scope — `GacDissipationConeChecked.lean`

- **Compiler:** Lean 4 (`-DwarningAsError=true`), `Init`-only (zero Mathlib imports, zero axioms beyond standard `propext`/`Quot.sound`).
- **Formalized Components:**
  1. `farkas_aff_obstruction_duality`: Exact Farkas dual obstruction over integer-scaled affine combinations of `S_I` and outside complexes `B`.
  2. `stiemke_all_lin_obstruction`: Global Stiemke positivity obstruction for `I = {1,...,R}`.
  3. `net2d_conservation_and_non_endotactic`, `net2d_fails_wiuf_diamond_both_classes`, `net2d_F_aff_all_subsets`: Kernel-verified certificates (`decide`) for the deficiency-0 non-endotactic witness `Net2D`.
  4. `net1_certified`: Kernel-verified certificates for the deficiency-1 non-endotactic witness `Net1` (`L_1 in L_1 \ L_0`).
  5. `prop43_sharpness_counter_ray`: Exact interior counter-ray certificate falsifying Proposition 4.3 Eq. (11) when `(F_aff)` fails via `theta = (1,1)`.
- **Analytic Bridge Outside Kernel:** Passing from discrete/rational cone bounds to ODE trajectories (`Hoffman's error bound` + Wiuf's Chetaev argument Lemma 4.2–Theorem 1.2) is documented analytically in `raw/REPORT.md` and numerically checked on exact rational points in `verify_gac_dissipation_cone_20261203.py`.
