# DISCOVERY — `METRIC_DISTORTION_M4`

Resolves the **`m = 4` case** of Open Problem `METRIC_DISTORTION_UNIFORM2 C4` (Cai et al. EC'26 / Seddighin & Seddighin `arXiv:2611.39974v1`):

1. **Exact `m = 4, max_plu <= 1/3` Deterministic / Uniform-2 Bound `<= 29/10 = 2.90 < 3` (`C1`):**
   - Naive rules (`PluralityTop2`, `BordaTop2`, `CopelandTop2`, `MinimaxTop2`) all reach `>= 3.00` on `m = 4, max_plu <= 1/3`, and even 2-candidate singleton / 3-candidate pair relaxations (`c* in {a, b}` bounded only by `1/P(a>b)`) allow `gamma = 3.00` counterexamples.
   - Instead, evaluating **all `10` rules** (`4` singletons `{c}` and `6` uniform-2 pairs `{a, b}`) via their **3-candidate metric projections `M_3`** against **all `4` possible optimal candidates `c* in {0, 1, 2, 3}`** (`tabA` for singletons, `tabB` for `{a, b}` vs member `a` or `b`, and `tabC` for `{a, b}` vs non-member `k1, k2`) gives a sound `M_4 -> M_3` upper bound (`M4Distortion.metric_restrict_3_sound`).
   - By exact conic decomposition (`m3_star_param` + `m3_ray7_bound_tabA/B/C` in `Init`-only Lean 4, `0 sorryAx`), every `M_3` metric reduces completely to the `7` binary star extreme rays `RAYS7 = {0,1}^3 \ {0}`.
   - Over all `w in Delta_23` with `max_plu <= 1/3` (sorted `r_0 >= r_1 >= r_2 >= r_3`), `CDCL-modulo-Farkas` extracts **`4,779` exact integer Farkas dual certificates** (`raw/m4_gamma29_all4_cores.json.xz`, verified mod `1/60`) whose disjunction clauses yield an **LRAT refutation** (`raw/m4_gamma29_all4_farkas.lrat.xz`). Thus at every `m = 4, max_plu <= 1/3` profile, at least one singleton or uniform-2 pair guarantees distortion `<= 29/10 < 3` across all `M_4` metrics.
2. **Unconditional `m = 4` Resolution of Uniform-2 `< 3` (`C2`):**
   - Combining `C1` (`max_plu <= 1/3` -> `<= 29/10`) with `METRIC_DISTORTION_UNIFORM2 C1` (`max_plu > 1/3` -> `< 3` Weighted Veto), **every `4`-candidate election over arbitrary voter distributions admits a polynomial-time uniform-2 lottery with metric distortion `< 3`**.
