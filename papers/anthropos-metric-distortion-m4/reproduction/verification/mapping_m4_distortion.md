# Verification Mapping — `METRIC_DISTORTION_M4`

STATUS: COMPLETE

- **Lean 4 (`Init`, `-DwarningAsError=true`, `0 sorryAx`) <-> Verifier Correspondence (`C1`, `C2`):**
  - `M4Distortion.metric_restrict_3_sound` (`propext`) <-> soundness of bounding any `M_4` metric `(d, x)` on `(S, c*)` by projecting onto any 3-candidate superset `T` containing `S u {c*}` <-> `tabA`, `tabB`, `tabC` projection index tuples in `verify_m4_distortion.py:build_base_and_rows`.
  - `M4Distortion.m3_star_param` + `m3_ray7_bound_tabA` / `m3_ray7_bound_tabB` / `m3_ray7_bound_tabC` (`propext`, `Quot.sound`; proved exhaustively across all `6 x 6` permutation and star orderings via `by omega`) <-> exact integer tables `tabA_int`, `tabB_int`, `tabC_int` (`SCALE = 60`, `gamma = 29/10`) in `exact_ray_tables()`.
  - `M4Distortion.dotL_le_zero_of_nonneg_nonpos` + `farkas_negates_all_pos` + `lsum_pos` <-> `verify_farkas_core()` validating `y_base >= 0, y_core >= 0, sum(y_core) > 0, sum_b y_b base[b,p] + sum_k y_k core[k,p] <= 0` across all `4,779` cores in `raw/m4_gamma29_all4_cores.json.xz`.
  - Pure-Python LRAT RUP/RAT replay `verify_lrat_lines()` <-> `raw/m4_gamma29_all4_farkas.lrat.xz` proving the `10` disjunction clauses + `4,779` negated Farkas cores derive the empty clause (`posctrl=2/2`, `negctrl=3/3`).
  - `M4Distortion.c1_veto_bound_poly` <-> `check_c1_veto()` (`r > 1/3` Weighted Veto `< 3` branch, combined with `METRIC_DISTORTION_UNIFORM2 C1`) <-> `C2` unconditional `m = 4` resolution.
