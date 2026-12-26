# LEAN SCOPE — `MULTIPLANE_LENSING_BOUND`

STATUS: COMPLETE

- Toolchain: Lean v4.35.0 (`Init`-only, `-DwarningAsError=true`, `0 sorryAx`)
- Proved Theorems (`verification/MultiplaneLensingBound.lean`):
  1. `tridiagDP_eq_bkkUpperBound` (`∀ gs : List Nat`, exact equivalence of the stated three-state numerical recurrence with the `2 × 2` transfer matrix `T(g) = [[1 + g^2, g], [2g, 1]]`)
  2. `bkk_strictly_lt_perry_all_ge2` (`∀ gOuter gInner >= 1, rest`, universal strict domination `bkkUpperBound (gOuter :: gInner :: rest) < perryUpperBound (gOuter :: gInner :: rest)` over `arXiv:1911.01454v1` Eq. 5 for all `K >= 2`)
  3. `k2_exact_gap` (`∀ g1 g2 : Nat`, closed-form exact gap `bkkUpperBound [g2, g1] + 2 * g1 * g2 = perryUpperBound [g2, g1]`)
  4. `unit_mass_exact` (`∀ k : Nat`, `bkkUpperBound (replicate (k + 1) 1) = 2 * 3 ^ k`, exact transfer value `2 * 3^(K-1)` compared with Perry `2 * 4^(K-1)`)
  5. `unit_mass_beats_petters` (`∀ k >= 2`, `bkkUpperBound (replicate (k + 1) 1) < 2 * (4 ^ k - 1)`, strictly smaller than the Petters expression for all `K >= 3`)
  6. `uniform_envelope` (`∀ g k : Nat`, `bkkUpperBound (replicate (k + 1) g) ≤ (1 + g^2) * (g^2 + 3)^k`)
  7. `uniform_base_lt_perry_base` (`∀ g >= 2`, `g^2 + 3 < (g + 1)^2`, proving strict exponential base reduction for all uniform `g >= 2`)
  8. `k2_g2_witness` (`bkkUpperBound [2, 2] = 33 ∧ perryUpperBound [2, 2] = 41`)
- Scope boundary: Lean proves equalities and inequalities for numerical recurrences over natural numbers. The independently enumerated subset-pair interpretation covers 52 finite profiles. The paper gives the Jacobian reduction and states the additional support-containment and mixed-volume questions needed to turn the transfer number into an image bound.
- Axioms: Standard Lean kernel axioms only (`propext`, `Quot.sound`) or zero axioms.
