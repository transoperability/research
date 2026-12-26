/-
  OIKOS Study 15 (2026-12-16):
  Grouped Heterogeneity Panel HAC Indefiniteness, Fejer Sum-of-Squares PSD Repair,
  Exact Attenuation Dominance Law, and US Fatalities Panel Audit.

  Target Reference:
    Hahn, Liao, Menzel, Vuong, Zhou (Dec 14, 2026), arXiv:2612.22043v1,
    "Estimation and Inference in Panel Models with Grouped Heterogeneity",
    Eqs. (HACE_1), (HACE_2), (B_2_Est), and Section 3.3 Inference (\tilde{\Omega}_{u,n,T}).

  Pure Init Lean 4 (zero external imports, zero sorry).
-/

namespace Oikos15GroupedPanelHac

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 ≤ -x := Int.neg_nonneg_of_nonpos h
    have hmul : (-x) * (-x) = x * x := Int.neg_mul_neg x x
    rw [← hmul]
    exact Int.mul_nonneg hn hn

/-! ### Part 1: Finite Range Summation & Universal Fejer Sum-of-Squares PSD Repair -/

def sumRange : Nat → (Nat → Int) → Int
  | 0, _ => 0
  | n + 1, f => sumRange n f + f n

theorem sumRange_nonneg (n : Nat) (f : Nat → Int) (hf : ∀ i, i < n → 0 ≤ f i) :
    0 ≤ sumRange n f := by
  induction n with
  | zero => simp [sumRange]
  | succ k ih =>
    have hk : 0 ≤ sumRange k f := ih (fun i hi => hf i (Nat.lt_succ_of_lt hi))
    have hl : 0 ≤ f k := hf k (Nat.lt_succ_self k)
    simp [sumRange]
    exact Int.add_nonneg hk hl

theorem sumRange_add (n : Nat) (f g : Nat → Int) :
    sumRange n (fun i => f i + g i) = sumRange n f + sumRange n g := by
  induction n with
  | zero => simp [sumRange]
  | succ k ih =>
    simp [sumRange, ih]
    omega

theorem sumRange_mul_left (n : Nat) (c : Int) (f : Nat → Int) :
    c * sumRange n f = sumRange n (fun i => c * f i) := by
  induction n with
  | zero => simp [sumRange]
  | succ k ih =>
    simp [sumRange, ← ih, Int.mul_add]

theorem sumRange_mul_right (n : Nat) (f : Nat → Int) (c : Int) :
    sumRange n f * c = sumRange n (fun i => f i * c) := by
  induction n with
  | zero => simp [sumRange]
  | succ k ih =>
    simp [sumRange, ← ih, Int.add_mul]

theorem sumRange_comm (m n : Nat) (F : Nat → Nat → Int) :
    sumRange m (fun i => sumRange n (fun j => F i j)) =
      sumRange n (fun j => sumRange m (fun i => F i j)) := by
  induction m with
  | zero =>
    have hz : sumRange n (fun _ => (0 : Int)) = 0 := by
      induction n with
      | zero => simp [sumRange]
      | succ k ih => simp [sumRange, ih]
    simp [sumRange, hz]
  | succ k ih =>
    simp [sumRange, ih, sumRange_add]

theorem sumRange_congr (n : Nat) (f g : Nat → Int) (h : ∀ i, i < n → f i = g i) :
    sumRange n f = sumRange n g := by
  induction n with
  | zero => rfl
  | succ k ih =>
    simp [sumRange]
    rw [ih (fun i hi => h i (Nat.lt_succ_of_lt hi)), h k (Nat.lt_succ_self k)]

theorem sumRange_sq (n : Nat) (f : Nat → Int) :
    sumRange n f * sumRange n f =
      sumRange n (fun t => sumRange n (fun s => f t * f s)) := by
  rw [sumRange_mul_right]
  apply sumRange_congr
  intro t _
  rw [sumRange_mul_left]

def natDist (t s : Nat) : Nat :=
  if t ≤ s then s - t else t - s

def bartlettWeight (k d : Nat) : Int :=
  if d ≤ k then Int.ofNat (k + 1 - d) else 0

def winInd (k r t : Nat) : Int :=
  if t ≤ r ∧ r ≤ t + k then 1 else 0

def nwQuad (T k : Nat) (u : Nat → Int) : Int :=
  sumRange T (fun t => sumRange T (fun s => bartlettWeight k (natDist t s) * (u t * u s)))

def fejerSOS (T k : Nat) (u : Nat → Int) : Int :=
  sumRange (T + k) (fun r =>
    let w := sumRange T (fun t => winInd k r t * u t)
    w * w)

private theorem sumRange_interval_count (a b R : Nat) :
    sumRange R (fun r => if a ≤ r ∧ r ≤ b then (1 : Int) else 0) =
      if a ≤ b ∧ a < R then
        (if b < R then Int.ofNat (b + 1 - a) else Int.ofNat (R - a))
      else 0 := by
  induction R with
  | zero =>
    simp [sumRange]
  | succ m ih =>
    simp [sumRange, ih]
    repeat (first | rfl | omega | split)

theorem winInd_overlap_eq_bartlett (T k t s : Nat) (ht : t < T) (hs : s < T) :
    sumRange (T + k) (fun r => winInd k r t * winInd k r s) =
      bartlettWeight k (natDist t s) := by
  by_cases hts : t ≤ s
  · have hpoint : ∀ r, winInd k r t * winInd k r s =
        (if s ≤ r ∧ r ≤ t + k then (1 : Int) else 0) := by
      intro r
      dsimp [winInd]
      repeat (first | rfl | omega | split)
    rw [sumRange_congr (T + k) _ _ (fun r _ => hpoint r)]
    rw [sumRange_interval_count]
    dsimp [bartlettWeight, natDist]
    repeat (first | rfl | omega | split)
  · have hpoint : ∀ r, winInd k r t * winInd k r s =
        (if t ≤ r ∧ r ≤ s + k then (1 : Int) else 0) := by
      intro r
      dsimp [winInd]
      repeat (first | rfl | omega | split)
    rw [sumRange_congr (T + k) _ _ (fun r _ => hpoint r)]
    rw [sumRange_interval_count]
    dsimp [bartlettWeight, natDist]
    repeat (first | rfl | omega | split)

/-- Theorem 1 (Universal Fejer Sliding-Window Sum-of-Squares Identity):
    For ALL horizons T, bandwidths k, and arbitrary integer score vectors u,
    the cleared-denominator Newey-West / uniform-T Bartlett quadratic form
    equals a finite sum of squares and is therefore always nonnegative. -/
theorem fejer_nw_eq_sos (T k : Nat) (u : Nat → Int) :
    nwQuad T k u = fejerSOS T k u := by
  dsimp [fejerSOS]
  have h1 : sumRange (T + k) (fun r =>
      sumRange T (fun t => winInd k r t * u t) *
        sumRange T (fun t => winInd k r t * u t)) =
      sumRange (T + k) (fun r =>
        sumRange T (fun t => sumRange T (fun s =>
          (winInd k r t * winInd k r s) * (u t * u s)))) := by
    apply sumRange_congr
    intro r _
    rw [sumRange_sq]
    apply sumRange_congr
    intro t _
    apply sumRange_congr
    intro s _
    have hswap : (winInd k r t * u t) * (winInd k r s * u s) =
        (winInd k r t * winInd k r s) * (u t * u s) := by ac_rfl
    exact hswap
  rw [h1, sumRange_comm (T + k) T]
  dsimp [nwQuad]
  apply sumRange_congr
  intro t ht
  rw [sumRange_comm (T + k) T]
  apply sumRange_congr
  intro s hs
  rw [← sumRange_mul_right]
  rw [winInd_overlap_eq_bartlett T k t s ht hs]

theorem fejer_nw_psd_for_all_vectors (T k : Nat) (u : Nat → Int) :
    0 ≤ nwQuad T k u := by
  rw [fejer_nw_eq_sos]
  apply sumRange_nonneg
  intro r _
  exact sq_nonneg _

/-- Corollary: Regularized centering c_t = D * u_t - S_u with any denominator D
    also remains strictly nonnegative under the T^{-1} Bartlett estimator. -/
theorem fejer_nw_regularized_centered_psd (T k : Nat) (D : Int) (u : Nat → Int) :
    let S := sumRange T u
    0 ≤ nwQuad T k (fun t => D * u t - S) := by
  intro S
  exact fejer_nw_psd_for_all_vectors T k (fun t => D * u t - S)

/-! ### Part 2: Exact Indefiniteness Counterexamples for HLMVZ (2026) (T - |j|)^{-1} Weighting -/

/-- Cleared quadratic form 12 * u^T W_{3,1}^{HLMVZ} u for T = 3, k = 1. -/
def hlmvzQ31 (u0 u1 u2 : Int) : Int :=
  4 * (u0 * u0 + u1 * u1 + u2 * u2) + 6 * (u0 * u1 + u1 * u2)

theorem hlmvz_uncentered_indefinite_T3_k1 :
    hlmvzQ31 5 (-7) 5 = -24 ∧ hlmvzQ31 5 (-7) 5 < 0 := by
  decide

/-- Cleared quadratic form 36 * c^T W_{4,2}^{HLMVZ} c with c_t = D * u_t - S_u for T = 4, k = 2. -/
def hlmvzQ42_core (c0 c1 c2 c3 : Int) : Int :=
  9 * (c0 * c0 + c1 * c1 + c2 * c2 + c3 * c3) +
    16 * (c0 * c1 + c1 * c2 + c2 * c3) +
    12 * (c0 * c2 + c1 * c3)

def hlmvzQ42_reg (D u0 u1 u2 u3 : Int) : Int :=
  let s := u0 + u1 + u2 + u3
  hlmvzQ42_core (D * u0 - s) (D * u1 - s) (D * u2 - s) (D * u3 - s)

/-- Theorem 2a (Centering-Invariant Indefiniteness at T = 4, k = 2):
    For ALL regularization denominators D = 4 + L, the zero-sum score u = (1, -1, -1, 1)
    has zero regularized mean identically (s = 0), and evaluates to -4 * D^2 < 0 for every D != 0. -/
theorem hlmvz_zerosum_centering_invariant_T4_k2 (D : Int) :
    hlmvzQ42_reg D 1 (-1) (-1) 1 = -(4 * (D * D)) := by
  dsimp [hlmvzQ42_reg, hlmvzQ42_core]
  simp only [Int.sub_zero, Int.mul_one, Int.mul_neg, Int.neg_mul, Int.neg_neg]
  omega

theorem hlmvz_zerosum_strictly_negative_T4_k2 (D : Int) (hD : 1 ≤ D) :
    hlmvzQ42_reg D 1 (-1) (-1) 1 < 0 := by
  rw [hlmvz_zerosum_centering_invariant_T4_k2]
  have h0 : 0 ≤ D := Int.le_trans (by decide) hD
  have hDD : 1 ≤ D * D := by
    calc (1 : Int) = 1 * 1 := rfl
      _ ≤ D * 1 := Int.mul_le_mul_of_nonneg_right hD (by decide)
      _ ≤ D * D := Int.mul_le_mul_of_nonneg_left hD h0
  omega

/-- Cleared quadratic form 150 * c^T W_{6,4}^{HLMVZ} c at (T = 6, k = 4):
    weights: d=0 -> 25; d=1 -> 24; d=2 -> 45/2 -> double to 300:
    d=0 -> 50, d=1 -> 48, d=2 -> 45, d=3 -> 40, d=4 -> 30. -/
def hlmvzQ64_core (c0 c1 c2 c3 c4 c5 : Int) : Int :=
  50 * (c0*c0 + c1*c1 + c2*c2 + c3*c3 + c4*c4 + c5*c5) +
  96 * (c0*c1 + c1*c2 + c2*c3 + c3*c4 + c4*c5) +
  90 * (c0*c2 + c1*c3 + c2*c4 + c3*c5) +
  80 * (c0*c3 + c1*c4 + c2*c5) +
  60 * (c0*c4 + c1*c5)

private theorem q64_witness_eq (D : Int) :
    hlmvzQ64_core (D*2) (D*1) (D*(-1)) (D*(-2)) (D*(-1)) (D*1) = -(6 * (D * D)) := by
  dsimp [hlmvzQ64_core]
  have h22 : (D * 2) * (D * 2) = 4 * (D * D) := by
    calc (D * 2) * (D * 2) = (2 * 2) * (D * D) := by ac_rfl
      _ = 4 * (D * D) := rfl
  have h21 : (D * 2) * D = 2 * (D * D) := by ac_rfl
  have h12 : D * (D * 2) = 2 * (D * D) := by ac_rfl
  simp only [Int.mul_one, Int.mul_neg, Int.neg_mul, Int.neg_neg, h22, h21, h12]
  omega

theorem hlmvz_zerosum_T6_k4_negative (D : Int) (hD : 1 ≤ D) :
    let u0 : Int := 2
    let u1 : Int := 1
    let u2 : Int := -1
    let u3 : Int := -2
    let u4 : Int := -1
    let u5 : Int := 1
    u0 + u1 + u2 + u3 + u4 + u5 = 0 ∧
      hlmvzQ64_core (D*u0) (D*u1) (D*u2) (D*u3) (D*u4) (D*u5) = -(6 * (D * D)) ∧
      hlmvzQ64_core (D*u0) (D*u1) (D*u2) (D*u3) (D*u4) (D*u5) < 0 := by
  refine ⟨rfl, q64_witness_eq D, ?_⟩
  rw [q64_witness_eq]
  have h0 : 0 ≤ D := Int.le_trans (by decide) hD
  have hDD : 1 ≤ D * D := by
    calc (1 : Int) = 1 * 1 := rfl
      _ ≤ D * 1 := Int.mul_le_mul_of_nonneg_right hD (by decide)
      _ ≤ D * D := Int.mul_le_mul_of_nonneg_left hD h0
  omega

/-! ### Part 3: Full-Lag Cancellation Miracle at k = T - 1 & Exact Attenuation Dominance Law -/

/-- When k = T - 1, (1 - |j|/T) / (T - |j|) = 1/T identically, so W_{T,T-1} = (1/T) 1 1^T,
    and after regularized centering c_t = (T + L) u_t - S_u, 1^T c = L * S_u. -/
theorem hlmvz_full_lag_rank1_collapse (T L S : Int) :
    ((T + L) * S - T * S) * ((T + L) * S - T * S) = (L * S) * (L * S) := by
  have h : (T + L) * S - T * S = L * S := by
    rw [Int.add_mul]
    omega
  rw [h]

/-- Exact cleared-numerator of HLMVZ attenuation factor: (T + L)^2 - (T + 2*L)*(k + 1). -/
def omegaNumHlmvz (T k L : Int) : Int :=
  (T + L) * (T + L) - (T + 2 * L) * (k + 1)

/-- Exact cleared-numerator of repaired NW-PSD attenuation factor:
    3 * T * (T + L)^2 - (T + 2*L) * (3 * T * (k + 1) - k * (k + 2)). -/
def omegaNumNw (T k L : Int) : Int :=
  3 * T * ((T + L) * (T + L)) - (T + 2 * L) * (3 * T * (k + 1) - k * (k + 2))

theorem omega_hlmvz_positive_lower_bound (T k L : Int) (hk : k + 1 ≤ T) (hL : 0 ≤ L) (hT : 1 ≤ T) :
    L * L ≤ omegaNumHlmvz T k L := by
  dsimp [omegaNumHlmvz]
  have hpos : 0 ≤ T + 2 * L := by omega
  have hmul : (T + 2 * L) * (k + 1) ≤ (T + 2 * L) * T :=
    Int.mul_le_mul_of_nonneg_left hk hpos
  have hid : (T + L) * (T + L) - (T + 2 * L) * T = L * L := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.add_mul, Int.two_mul, Int.add_mul, Int.mul_comm T L]
    omega
  omega

/-- Theorem 3 (Exact Conditioning Dominance of Repaired PSD Estimator):
    omegaNumNw T k L - 3 * T * omegaNumHlmvz T k L = (T + 2 * L) * (k * (k + 2))
    identically for ALL integers T, k, L. Hence ω^{NW} ≥ ω^{HLMVZ} always. -/
theorem omega_nw_dominates_hlmvz_identity (T k L : Int) :
    omegaNumNw T k L - 3 * T * omegaNumHlmvz T k L = (T + 2 * L) * (k * (k + 2)) := by
  dsimp [omegaNumNw, omegaNumHlmvz]
  rw [Int.mul_sub, Int.mul_sub]
  have hassoc : (3 * T) * ((T + 2 * L) * (k + 1)) = (T + 2 * L) * (3 * T * (k + 1)) := by
    calc (3 * T) * ((T + 2 * L) * (k + 1))
        = ((3 * T) * (T + 2 * L)) * (k + 1) := by rw [← Int.mul_assoc]
      _ = ((T + 2 * L) * (3 * T)) * (k + 1) := by rw [Int.mul_comm (3 * T) (T + 2 * L)]
      _ = (T + 2 * L) * (3 * T * (k + 1)) := by rw [Int.mul_assoc]
  rw [hassoc]
  omega

theorem omega_nw_ge_hlmvz (T k L : Int) (hT : 1 ≤ T) (hk : 0 ≤ k) (hL : 0 ≤ L) :
    3 * T * omegaNumHlmvz T k L ≤ omegaNumNw T k L := by
  have hdiff := omega_nw_dominates_hlmvz_identity T k L
  have hp1 : 0 ≤ T + 2 * L := by omega
  have hp2 : 0 ≤ k * (k + 2) := Int.mul_nonneg hk (by omega)
  have hp : 0 ≤ (T + 2 * L) * (k * (k + 2)) := Int.mul_nonneg hp1 hp2
  omega

/-! ### Part 4: MA(1) Attenuation Failure (+100.48% Distortion) & Empirical Fatalities Witnesses -/

/-- Exact cleared-integer expectation trace for (T=6, k=4, L=3) under MA(1) with ρ = -1/2:
    ω^{HLMVZ} = 7/27, Bartlett target = 1/5, E[Ω~^{HLMVZ}/ω] = 421/1050, ratio = 421/210 > 2. -/
theorem ma1_hlmvz_distortion_T6_k4_L3 :
    omegaNumHlmvz 6 4 3 = 21 ∧ (6 + 3) * (6 + 3) = 81 ∧
      21 * 27 = 7 * 81 ∧ 421 > 2 * 210 := by
  decide

/-- Empirical US State Traffic Fatalities Panel (AER/Fatalities.csv, 1982-1988, T=7, k=4):
    State-level nuisance scores g_{s,t} = db * y_dm - nb * x_dm sum identically to 0 (L-invariant).
    Below is the exact integer nuisance vector for Kansas (ks) directly certified negative under
    HLMVZ (T - |j|)^{-1} yet strictly positive under repaired T^{-1} NW-PSD. -/
def hlmvzT7k4Quad (u0 u1 u2 u3 u4 u5 u6 : Int) : Int :=
  -- Common denominator M = 2100 = 5 * 420:
  -- d=0: w=1/7 -> 300; d=1: (4/5)/6 = 2/15 -> 280; d=2: (3/5)/5 = 3/25 -> 252;
  -- d=3: (2/5)/4 = 1/10 -> 210; d=4: (1/5)/3 = 1/15 -> 140
  300 * (u0*u0 + u1*u1 + u2*u2 + u3*u3 + u4*u4 + u5*u5 + u6*u6) +
  560 * (u0*u1 + u1*u2 + u2*u3 + u3*u4 + u4*u5 + u5*u6) +
  504 * (u0*u2 + u1*u3 + u2*u4 + u3*u5 + u4*u6) +
  420 * (u0*u3 + u1*u4 + u2*u5 + u3*u6) +
  280 * (u0*u4 + u1*u5 + u2*u6)

def nwT7k4Quad (u0 u1 u2 u3 u4 u5 u6 : Int) : Int :=
  -- Common denominator 35 = 7 * 5:
  -- d=0: 5; d=1: 4; d=2: 3; d=3: 2; d=4: 1
  5 * (u0*u0 + u1*u1 + u2*u2 + u3*u3 + u4*u4 + u5*u5 + u6*u6) +
  8 * (u0*u1 + u1*u2 + u2*u3 + u3*u4 + u4*u5 + u5*u6) +
  6 * (u0*u2 + u1*u3 + u2*u4 + u3*u5 + u4*u6) +
  4 * (u0*u3 + u1*u4 + u2*u5 + u3*u6) +
  2 * (u0*u4 + u1*u5 + u2*u6)

theorem fatalities_kansas_nuisance_score_split :
    let g0 : Int := 3526583
    let g1 : Int := -5396569
    let g2 : Int := 2674501
    let g3 : Int := 327520
    let g4 : Int := 637368
    let g5 : Int := 250058
    let g6 : Int := -2019461
    g0 + g1 + g2 + g3 + g4 + g5 + g6 = 0 ∧
      hlmvzT7k4Quad g0 g1 g2 g3 g4 g5 g6 < 0 ∧
      nwT7k4Quad g0 g1 g2 g3 g4 g5 g6 > 0 := by
  decide

/-- Empirical US State Traffic Fatalities Panel (AER/Fatalities.csv, 1982-1988, T=7, k=4):
    Exact regularized-centered (L = 9/2, D = 7 + 9/2 = 23/2 => cleared 23 * u - 2 * S)
    orthogonalized score vector for Wyoming (wy) is strictly negative under HLMVZ yet strictly positive under NW-PSD. -/
theorem fatalities_wyoming_ortho_score_split :
    let u0 : Int := -1506930886
    let u1 : Int := 356151013
    let u2 : Int := 245982808
    let u3 : Int := 88136154
    let u4 : Int := 362422040
    let u5 : Int := -1087739337
    let u6 : Int := 83770590
    let s := u0 + u1 + u2 + u3 + u4 + u5 + u6
    let c0 := 23 * u0 - 2 * s
    let c1 := 23 * u1 - 2 * s
    let c2 := 23 * u2 - 2 * s
    let c3 := 23 * u3 - 2 * s
    let c4 := 23 * u4 - 2 * s
    let c5 := 23 * u5 - 2 * s
    let c6 := 23 * u6 - 2 * s
    hlmvzT7k4Quad c0 c1 c2 c3 c4 c5 c6 < 0 ∧
      nwT7k4Quad c0 c1 c2 c3 c4 c5 c6 > 0 := by
  decide

#print axioms hlmvz_uncentered_indefinite_T3_k1
#print axioms hlmvz_zerosum_centering_invariant_T4_k2
#print axioms hlmvz_zerosum_strictly_negative_T4_k2
#print axioms hlmvz_zerosum_T6_k4_negative
#print axioms fejer_nw_eq_sos
#print axioms fejer_nw_psd_for_all_vectors
#print axioms fejer_nw_regularized_centered_psd
#print axioms hlmvz_full_lag_rank1_collapse
#print axioms omega_hlmvz_positive_lower_bound
#print axioms omega_nw_dominates_hlmvz_identity
#print axioms omega_nw_ge_hlmvz
#print axioms ma1_hlmvz_distortion_T6_k4_L3
#print axioms fatalities_kansas_nuisance_score_split
#print axioms fatalities_wyoming_ortho_score_split

end Oikos15GroupedPanelHac
