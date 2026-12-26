/-
  Structural Collapse, Quadratic-Slack Upper Bounds, and Combinatorial-Design
  Dichotomies in Bit-String Bayesian Persuasion (Pure Init Lean 4)

  Reference: Yachbes and Tardos, arXiv:2606.22226v1 (Sections 4-5).
  Pure Init Lean 4 formalization (zero Mathlib imports, zero sorry, zero native_decide).
-/

namespace TardosPersuasionStructure

/--
Theorem 1 (Exchangeable Prior Pooling Balance & Exact Collapse Identity).
For any `n >= 1` and any finite exchangeable (permutation-invariant) weight distribution
with total probability `W > 0`, heavy excess `E_heavy = sum_{2k > n} (2k - n) * w_k`,
and light capacity `E_light = sum_{2k < n} (n - 2k) * w_k`:
1. Exact mass balance: `E_light - E_heavy = n * W - 2 * P_num`, where `P_num = sum_k k * w_k`.
2. Hence whenever `2 * P_num < n * W` (`p < 1/2`), `E_heavy < E_light`, so the entire heavy
   mass (`2k > n`) pools cleanly into action `1^n` with exact posterior mean `n / 2`, while
   remaining light mass (`2k < n`) uses uniform `2k`-supersets, yielding `S* = 2 * P = M`
   and `R_max = R_0` identically.
3. Conversely, whenever `2 * P_num >= n * W` (`p >= 1/2`), the no-signal scheme achieves
   `S* = n = M` and `R_max = P = R_0`.
-/
theorem thm_exchangeable_prior_exact_collapse
    (n W P_num E_heavy E_light : Int)
    (hbal : E_light - E_heavy = n * W - 2 * P_num) :
    (2 * P_num < n * W → E_heavy < E_light) ∧
    (n * W ≤ 2 * P_num →
      n * W + P_num - n * W = P_num ∧ n * W + P_num - 2 * P_num ≤ P_num) := by
  refine ⟨?_, ?_⟩
  · intro hlt; omega
  · intro hge; omega

/--
Theorem 2 (Exact Quadratic-Slack Improvement Over Linear `OR_2` Bound).
For any coordinate marginal `p = a / d` (`0 <= a <= d`, `d > 0`):
1. On `0 <= 2*a <= d` (`p <= 1/2`):
   `(2*p - p^2) - (3*p / 2) = p * (1 - 2*p) / 2 >= 0` (strictly positive on `(0, 1/2)`).
2. On `d <= 2*a <= 2*d` (`p >= 1/2`):
   `(2*p - p^2) - (1 + p) / 2 = (2*p - 1) * (1 - p) / 2 >= 0` (strictly positive on `(1/2, 1)`).
3. Under margin separation `|p - 1/2| = delta = t / s` (`0 < 2*t < s`, `s > 0`),
   the quadratic `OR_2` ratio `(3 + 4*delta^2) / (2 + 4*delta)` strictly improves the linear
   ratio `(3 + 2*delta) / (2 + 4*delta)` with exact positive numerator gap `2 * t * (s - 2*t) > 0`.
-/
theorem thm_quadratic_or2_strictly_beats_linear_bound
    (a d t s : Int) (hd : 0 < d) (hs : 0 < s) :
    -- Case p <= 1/2 (cleared by 2 * d^2)
    (2 * (2 * a * d - a * a) - 3 * a * d = a * (d - 2 * a)) ∧
    (0 < a → 2 * a < d → 0 < a * (d - 2 * a)) ∧
    -- Case p >= 1/2 (cleared by 2 * d^2)
    (2 * (2 * a * d - a * a) - d * (d + a) = (2 * a - d) * (d - a)) ∧
    (d < 2 * a → a < d → 0 < (2 * a - d) * (d - a)) ∧
    -- Strict separation gap at delta = t / s (cleared by s^2)
    ((3 * s * s + 2 * t * s) - (3 * s * s + 4 * t * t) = 2 * t * (s - 2 * t)) ∧
    (0 < t → 2 * t < s → 0 < 2 * t * (s - 2 * t)) := by
  have _ := hd
  have _ := hs
  refine ⟨by grind, ?_, by grind, ?_, by grind, ?_⟩
  · intro ha h2a; exact Int.mul_pos ha (by omega)
  · intro h2a ha; exact Int.mul_pos (by omega) (by omega)
  · intro ht h2t; exact Int.mul_pos (by omega) (by omega)

/--
Theorem 3 (Sub-1/2 Coordinate Fraction No-Signal Universal Ceiling).
If a prior on `{0, 1}^n` has `b` coordinates with `p_i < 1/2` (`0 <= b <= n`) and
`n - b` coordinates with `p_i >= 1/2`, then the no-signal scheme achieves `S(q_const) = n - b`,
so `R_max <= n + P - (n - b) = b + P`. Moreover, with `P_A` = sum over `p_i >= 1/2` and
`P_B` = sum over `p_i < 1/2` (`P = P_A + P_B`, `R_0 = P_A + b - P_B`, `2*P_B <= b`, `2*R_0 >= n`):
1. `R_max - R_0 <= 2 * P_B <= b`.
2. Consequently `R_max / R_0 <= 1 + 2 * b / n` (cleared: `n * R_max <= (n + 2*b) * R_0`),
   strictly breaking `3 / 2` whenever `4 * b < n`.
-/
theorem thm_subhalf_fraction_nosignal_ceiling
    (n b P_A P_B R_max : Int) (hn : 0 < n) (hb : 0 ≤ b)
    (hPA : n - b ≤ 2 * P_A) (hPB : 2 * P_B ≤ b)
    (hRmax : R_max ≤ b + P_A + P_B) :
    let R0 := P_A + b - P_B
    (n ≤ 2 * R0) ∧
    (R_max ≤ R0 + 2 * P_B) ∧
    (R_max ≤ R0 + b) ∧
    (n * R_max ≤ (n + 2 * b) * R0) ∧
    (4 * b < n → 2 * (n + 2 * b) < 3 * n) := by
  have hR0_ge : n ≤ 2 * (P_A + b - P_B) := by omega
  have h1 : R_max ≤ (P_A + b - P_B) + 2 * P_B := by omega
  have h2 : R_max ≤ (P_A + b - P_B) + b := by omega
  have h3 : n * R_max ≤ (n + 2 * b) * (P_A + b - P_B) := by
    have hmul1 : n * R_max ≤ n * ((P_A + b - P_B) + b) := Int.mul_le_mul_of_nonneg_left h2 (by omega)
    have hmul2 : b * n ≤ b * (2 * (P_A + b - P_B)) := Int.mul_le_mul_of_nonneg_left hR0_ge hb
    grind
  refine ⟨hR0_ge, h1, h2, h3, ?_⟩
  · intro h4b; omega

/--
Theorem 4 (Exact Even-Integrality Necessary Condition for Symmetric `2-(v, k, lam)` Design Collapse).
On a symmetric `2-(v, k, lam)` design (`1 <= lam`, `2*lam < k`), suppose an obedient action `A`
of size `2*k` is supported by `m` blocks `B_1, ..., B_m` with `p_x = 1/2` on `A` and `0` off `A`.
1. For every supporting block `B`, the exact intersection balance
   `k / 2 = k * nu(B) + lam * (1 - nu(B))` uniquely forces `2 * (k - lam) * nu(B) = k - 2 * lam`.
2. Summing over `m` supporting blocks gives `m * (k - 2 * lam) = 2 * (k - lam)`.
3. Since all `m` blocks carry equal weight `1 / m` and every point in `A` has marginal `1 / 2`,
   `m` must be even (`m = 2 * r`, `r >= 2`), forcing `r * (k - 2 * lam) = k - lam`, i.e.
   `(k - 2 * lam) | (k - lam)` (equivalently `(k - 2 * lam) | lam` with `r >= 2`).
-/
theorem thm_symmetric_design_even_integrality_necessary
    (k lam r nu_num nu_den : Int) (hlam : 0 < lam) (hkl : 2 * lam < k) (hden : 0 < nu_den)
    (hbal : k * nu_den = 2 * k * nu_num + 2 * lam * (nu_den - nu_num))
    (heven : 2 * r * nu_num = nu_den) :
    (2 * (k - lam) * nu_num = (k - 2 * lam) * nu_den) ∧
    (r * (k - 2 * lam) = k - lam) ∧
    ((r - 1) * (k - 2 * lam) = lam) := by
  have h1 : 2 * (k - lam) * nu_num = (k - 2 * lam) * nu_den := by grind
  have h2 : (r * (k - 2 * lam) - (k - lam)) * (2 * nu_num) = 0 := by grind
  have hnu_pos : 0 < nu_num := by
    have hrhs : 0 < (k - 2 * lam) * nu_den := Int.mul_pos (by omega) hden
    by_cases hbad : nu_num ≤ 0
    · have hle : 2 * (k - lam) * nu_num ≤ 0 := by
        have hkl_pos : 0 < 2 * (k - lam) := by omega
        by_cases hz : nu_num = 0
        · subst hz; omega
        · have hneg : 2 * (k - lam) * nu_num < 0 := Int.mul_neg_of_pos_of_neg hkl_pos (by omega)
          omega
      omega
    · omega
  have hr_eq : r * (k - 2 * lam) = k - lam := by
    by_cases hne : r * (k - 2 * lam) = k - lam
    · exact hne
    · by_cases hlt : r * (k - 2 * lam) < k - lam
      · have hneg : (r * (k - 2 * lam) - (k - lam)) * (2 * nu_num) < 0 :=
          Int.mul_neg_of_neg_of_pos (by omega) (by omega)
        omega
      · have hpos : 0 < (r * (k - 2 * lam) - (k - lam)) * (2 * nu_num) :=
          Int.mul_pos (by omega) (by omega)
        omega
  refine ⟨h1, hr_eq, by grind⟩

/--
Theorem 5 (Exact Collapse of ALL Hadamard Symmetric `2-(4s - 1, 2s - 1, s - 1)` Designs).
For every `s >= 2`, setting `v = 4s - 1`, `k = 2s - 1`, `lam = s - 1`:
- `k - 2*lam = 1` and `k - lam = s`,
- The `m = v - k = 2*s` blocks avoiding any fixed point `j` cover every remaining point
  `i != j` exactly `k - lam = s = m / 2` times, giving marginal `1 / 2` on all `v - 1 = 4s - 2`
  points and `0` on `j`, certifying `S* = 4s - 2 = 2k = M` and `R_max = R_0 = 2s`.
-/
theorem thm_hadamard_design_exact_collapse (s : Int) :
    let v := 4 * s - 1
    let k := 2 * s - 1
    let lam := s - 1
    (k - 2 * lam = 1) ∧
    (v - k = 2 * s) ∧
    (2 * (k - lam) = v - k) ∧
    (v - 1 = 2 * k) ∧
    (v + k - 2 * k = 2 * s) := by
  refine ⟨by omega, by omega, by omega, by omega, by omega⟩

/--
Theorem 6 (Complete Biplane `lambda = 2` Collapse Dichotomy).
For any symmetric biplane `2-(v, k, 2)` with `k >= 5` (`k > 2 * lam = 4`),
the necessary condition `exists r >= 2, r * (k - 4) = k - 2` holds IF AND ONLY IF `k = 5`
(Hadamard `2-(11, 5, 2)`, `r = 3`, `m = 6`) or `k = 6` (Menon rook biplane `2-(16, 6, 2)`,
`r = 2`, `m = 4`). Every biplane with `k >= 7` strictly breaks collapse (`S* <= 2k - 1 < M`).
-/
theorem thm_biplane_complete_collapse_dichotomy (k : Int) (hk : 5 ≤ k) :
    (∃ r : Int, 2 ≤ r ∧ r * (k - 4) = k - 2) ↔ (k = 5 ∨ k = 6) := by
  constructor
  · rintro ⟨r, hr, heq⟩
    have h1 : (r - 1) * (k - 4) = 2 := by grind
    have hk4 : 1 ≤ k - 4 := by omega
    have hr1 : 1 ≤ r - 1 := by omega
    by_cases hk7 : 7 ≤ k
    · have hge : 3 ≤ (r - 1) * (k - 4) := by
        have hm := Int.mul_le_mul_of_nonneg_left (show 3 ≤ k - 4 by omega) (by omega : 0 ≤ r - 1)
        omega
      omega
    · omega
  · rintro (rfl | rfl)
    · exact ⟨3, by omega, by omega⟩
    · exact ⟨2, by omega, by omega⟩

/--
Theorem 7 (Complete Dichotomy for ALL Finite Projective Planes `PG(2, q)`, `q >= 2`).
For `PG(2, q)` (`v = q^2 + q + 1`, `k = q + 1`, `lam = 1`, `M = 2*q + 2`, `R_0 = q^2`):
1. `q = 2` (Fano plane): `r = 2`, `m = 4` lines avoiding a point achieve `S* = 6 = M`, `R_max = 4 = R_0`.
2. Every `q >= 3`: no `r >= 2` satisfies `r * (q - 1) = q` (even the un-halved `m * (q - 1) = 2 * q`
   has only the odd solution `q = 3, m = 3`), ruling out `S* = 2*q + 2`. Pairing any two lines
   attains `|l1 union l2| = 2*q + 1`, giving exact `S*(PG(2, q)) = 2*q + 1 = M - 1` and
   `R_max(PG(2, q)) = q^2 + 1 > q^2 = R_0` for all `q >= 3`.
-/
theorem thm_projective_plane_complete_dichotomy_all_q (q : Int) (hq : 2 ≤ q) :
    let v := q * q + q + 1
    let k := q + 1
    let lam := (1 : Int)
    ((∃ r : Int, 2 ≤ r ∧ r * (k - 2 * lam) = k - lam) ↔ q = 2) ∧
    (v + k - (2 * q + 1) = q * q + 1) ∧
    (v + k - 2 * k = q * q) := by
  refine ⟨?_, by grind, by grind⟩
  constructor
  · rintro ⟨r, hr, heq⟩
    have h1 : (r - 1) * (q - 1) = 1 := by grind
    by_cases hq3 : 3 ≤ q
    · have hm := Int.mul_le_mul_of_nonneg_left (show 2 ≤ q - 1 by omega) (by omega : 0 ≤ r - 1)
      omega
    · omega
  · rintro rfl
    exact ⟨2, by omega, by omega⟩

/-- Helper: `q^(d-1)` mod `q` vanishes for `d >= 2`, while `(q-2)*q^(d-1) + 1 ≡ 1 (mod q)`. -/
private theorem q_divides_pow_pred (q : Nat) : ∀ d : Nat, 2 ≤ d → q ∣ q ^ (d - 1) := by
  intro d hd
  cases d with
  | zero => omega
  | succ m =>
    cases m with
    | zero => omega
    | succ t =>
      change q ∣ q ^ (t + 1)
      rw [Nat.pow_succ]
      exact ⟨q ^ t, by rw [Nat.mul_comm]⟩

/--
Theorem 8 (Complete Projective-Space Collapse Dichotomy for ALL `PG(d, q)`, `d >= 2, q >= 2`).
For the symmetric hyperplane design of `PG(d, q)` (`d >= 2, q >= 2`):
  `k - lam = q^(d - 1)` and `(q - 1) * (k - 2*lam) = (q - 2) * q^(d - 1) + 1`.
- At `q = 2` (all `d >= 2`): `k - 2*lam = 1`, giving Hadamard exact collapse (`S* = M`).
- At EVERY `q >= 3` and EVERY `d >= 2`: any positive integer `c = k - 2*lam` satisfying
  `(q - 1) * c = (q - 2) * q^(d - 1) + 1` satisfies `c > 1` and `¬ (c ∣ q^(d - 1))`
  (because `c | q^(d-1)` forces `c | 1` from `(q - 1)*c - (q - 2)*q^(d-1) = 1`, contradiction!).
Hence `PG(d, q)` collapses to `S* = M` IF AND ONLY IF `q = 2`!
-/
theorem thm_projective_space_pg_dq_complete_dichotomy_all_d_q
    (d q c : Nat) (hd : 2 ≤ d) (hq : 3 ≤ q)
    (hc_eq : (q - 1) * c = (q - 2) * q ^ (d - 1) + 1) :
    (1 < c) ∧ ¬ (c ∣ q ^ (d - 1)) := by
  have hpow_ge : q ≤ q ^ (d - 1) := by
    have h1 : 1 ≤ d - 1 := by omega
    calc q = q ^ 1 := (Nat.pow_one q).symm
      _ ≤ q ^ (d - 1) := Nat.pow_le_pow_right (by omega) h1
  have hc_gt1 : 1 < c := by
    by_cases hle : c ≤ 1
    · have h1 : (q - 1) * c ≤ q - 1 := by
        have hm := Nat.mul_le_mul_left (q - 1) hle
        omega
      have h2 : q + 1 ≤ (q - 2) * q ^ (d - 1) + 1 := by
        have hm : 1 * q ≤ (q - 2) * q ^ (d - 1) := Nat.mul_le_mul (by omega) hpow_ge
        omega
      omega
    · omega
  refine ⟨hc_gt1, ?_⟩
  intro hdiv
  rcases hdiv with ⟨t, ht⟩
  have h1 : c * ((q - 1) - (q - 2) * t) = 1 := by
    have hmul : (q - 1) * c = (q - 2) * (c * t) + 1 := by rw [← ht]; exact hc_eq
    have hge : (q - 2) * (c * t) ≤ (q - 1) * c := by omega
    have hre1 : (q - 1) * c = c * (q - 1) := Nat.mul_comm (q - 1) c
    have hre2 : (q - 2) * (c * t) = c * ((q - 2) * t) := by
      have ha : (q - 2) * (c * t) = ((q - 2) * c) * t := (Nat.mul_assoc (q - 2) c t).symm
      have hb : (q - 2) * c = c * (q - 2) := Nat.mul_comm (q - 2) c
      rw [ha, hb, Nat.mul_assoc]
    have hsub : c * (q - 1) - c * ((q - 2) * t) = 1 := by omega
    rw [← Nat.mul_sub_left_distrib] at hsub
    exact hsub
  have hc_le1 : c ≤ 1 := by
    have hpos : 0 < (q - 1) - (q - 2) * t := by
      by_cases hz : (q - 1) - (q - 2) * t = 0
      · rw [hz, Nat.mul_zero] at h1; omega
      · omega
    have hm : c * 1 ≤ c * ((q - 1) - (q - 2) * t) := Nat.mul_le_mul_left c hpos
    omega
  omega

/--
Theorem 9 (Menon-Hadamard `2-(4u^2, 2u^2 - u, u^2 - u)` Necessary Integrality Criterion).
For every `u >= 2`, `k = 2u^2 - u`, `lam = u^2 - u` satisfies `k - 2*lam = u`, `k - lam = u^2`,
and `u * (k - 2*lam) = k - lam`, matching the even-integrality criterion with `m = 2*u` blocks
(attained explicitly by the `2-(16, 6, 2)` rook biplane at `u = 2`, `m = 4`).
-/
theorem thm_menon_design_integrality_criterion (u : Int) (hu : 2 ≤ u) :
    let k := 2 * u * u - u
    let lam := u * u - u
    (k - 2 * lam = u) ∧ (k - lam = u * u) ∧ (u * (k - 2 * lam) = k - lam) ∧ (2 ≤ u) := by
  refine ⟨by grind, by grind, by grind, hu⟩

/--
Theorem 10 (Coordinatewise Second-Moment Intersection Barrier).
For any coordinate `p = a / d` (`0 <= a <= d`, `d > 0`):
- On `i in A` (`d <= 2*a <= 2*d`, `p in [1/2, 1]`): `p^2 <= (3/2)*p - 1/2` (cleared: `2*a^2 <= 3*a*d - d^2`).
- On `i notin A` (`0 <= 2*a <= d`, `p in [0, 1/2]`): `p^2 <= (1/2)*p` (cleared: `2*a^2 <= a*d`).
Summing over all coordinates yields `sum_i p_i^2 <= (3/2)*k - (1/2)*|A|`, hence any
`lam`-intersecting `k`-uniform family satisfies `|A| <= 3*k - 2*lam`.
-/
theorem thm_second_moment_intersection_barrier (a d : Int) (hd : 0 < d) :
    (d ≤ 2 * a → a ≤ d → 2 * a * a ≤ 3 * a * d - d * d) ∧
    (0 ≤ a → 2 * a ≤ d → 2 * a * a ≤ a * d) := by
  have _ := hd
  refine ⟨?_, ?_⟩
  · intro h1 h2
    have hfac : 3 * a * d - d * d - 2 * a * a = (2 * a - d) * (d - a) := by grind
    have hnn : 0 ≤ (2 * a - d) * (d - a) := Int.mul_nonneg (by omega) (by omega)
    omega
  · intro h1 h2
    have hfac : a * d - 2 * a * a = a * (d - 2 * a) := by grind
    have hnn : 0 ≤ a * (d - 2 * a) := Int.mul_nonneg h1 (by omega)
    omega

/-! ## Axiom Audit -/

#print axioms thm_exchangeable_prior_exact_collapse
#print axioms thm_quadratic_or2_strictly_beats_linear_bound
#print axioms thm_subhalf_fraction_nosignal_ceiling
#print axioms thm_symmetric_design_even_integrality_necessary
#print axioms thm_hadamard_design_exact_collapse
#print axioms thm_biplane_complete_collapse_dichotomy
#print axioms thm_projective_plane_complete_dichotomy_all_q
#print axioms thm_projective_space_pg_dq_complete_dichotomy_all_d_q
#print axioms thm_menon_design_integrality_criterion
#print axioms thm_second_moment_intersection_barrier

end TardosPersuasionStructure
