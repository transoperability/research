# LEAN SCOPE — `GAIA_STOMMEL_GLOBAL_IDENTIFIABILITY`

STATUS: COMPLETE

- Toolchain: Lean v4.35.0 (`Init`-only, `-DwarningAsError=true`, `0 sorryAx`)
- Proved Theorems (`verification/StommelNonsmoothIdentifiability.lean`):
  1. `stommel_differential_elimination_universal` (`∀ T V th1 th2 th3 u1 u2 s`, `s*s = 1`)
  2. `amoc_reflection_twin_full_dT` & `amoc_reflection_twin_full_dV` (nonsmooth piecewise `absDiff`, holds globally across all `T = V` switchings without sign hypotheses)
  3. `darboux_line_dT_match`, `darboux_line_invariance_sys1`, `darboux_line_invariance_sys2` (`∀ th1 th3 T : Int`, exact cleared-denominator Darboux line collision)
  4. `positive_orthant_3way_reflected_branch_invariant` & `positive_orthant_3way_params_distinct_pos` (positive-orthant 3-way collision `B1, B2, B3`)
  5. `zero_salinity_invariant` (`V = 0` decoupling + `(2*th1, -2*th1, -1)` collision)
  6. `E_linear_in_th2_th3` & `switching_pinning_and_jump` (cubic-in-`th1` Negative L-SERC elimination + switching pinning jump)
  7. `negative_l_serc_separation_witnesses` (`det J_5 != 0` strict local-vs-global separation)
- Axioms: Standard Lean kernel axioms only (`propext`, `Classical.choice`, `Quot.sound`).
