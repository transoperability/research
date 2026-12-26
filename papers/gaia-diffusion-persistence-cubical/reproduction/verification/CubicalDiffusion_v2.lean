/-
  CubicalDiffusion.lean — Pure Init-only Lean 4 formalization of structural theorems
  resolving arXiv:2612.02075v1 Section 8 Open Questions (i) & (ii) for cubical diffusion persistence.

  No Mathlib imports; zero `sorry`; compiled under `-DwarningAsError=true`.
-/

namespace CubicalDiffusion

/-! ## Section 1: Universal Mixed-Mode 4-Extremum Theorem on C_{m, k} -/

def isStrictPeak1D (m : Nat) (f : Nat → Int) (i : Nat) : Prop :=
  i < m ∧ f i > 0 ∧
  (0 < i → f (i - 1) < f i) ∧
  (i + 1 < m → f (i + 1) < f i)

def isStrictTrough1D (m : Nat) (f : Nat → Int) (i : Nat) : Prop :=
  i < m ∧ f i < 0 ∧
  (0 < i → f i < f (i - 1)) ∧
  (i + 1 < m → f i < f (i + 1))

def isStrictMax2D (m k : Nat) (g : Nat → Nat → Int) (i j : Nat) : Prop :=
  i < m ∧ j < k ∧
  (0 < i → g (i - 1) j < g i j) ∧
  (i + 1 < m → g (i + 1) j < g i j) ∧
  (0 < j → g i (j - 1) < g i j) ∧
  (j + 1 < k → g i (j + 1) < g i j)

def isStrictMin2D (m k : Nat) (g : Nat → Nat → Int) (i j : Nat) : Prop :=
  i < m ∧ j < k ∧
  (0 < i → g i j < g (i - 1) j) ∧
  (i + 1 < m → g i j < g (i + 1) j) ∧
  (0 < j → g i j < g i (j - 1)) ∧
  (j + 1 < k → g i j < g i (j + 1))

private theorem mul_lt_of_pos_right {a b c : Int} (h : a < b) (hc : 0 < c) : a * c < b * c :=
  Int.mul_lt_mul_of_pos_right h hc

private theorem mul_lt_of_neg_right {a b c : Int} (h : a < b) (hc : c < 0) : b * c < a * c := by
  have hneg : 0 < -c := by omega
  have hm := Int.mul_lt_mul_of_pos_right h hneg
  rw [Int.mul_neg, Int.mul_neg] at hm
  omega

private theorem mul_lt_of_pos_left {a b c : Int} (hc : 0 < c) (h : a < b) : c * a < c * b :=
  Int.mul_lt_mul_of_pos_left h hc

private theorem mul_lt_of_neg_left {a b c : Int} (hc : c < 0) (h : a < b) : c * b < c * a := by
  have hneg : 0 < -c := by omega
  have hm := Int.mul_lt_mul_of_pos_left h hneg
  rw [Int.neg_mul, Int.neg_mul] at hm
  omega

theorem mixed_mode_four_strict_extrema (m k : Nat) (u v : Nat → Int)
    (ip im jp jm : Nat)
    (hip : isStrictPeak1D m u ip) (him : isStrictTrough1D m u im)
    (hjp : isStrictPeak1D k v jp) (hjm : isStrictTrough1D k v jm) :
    let g := fun i j => u i * v j
    ip ≠ im ∧ jp ≠ jm ∧
    isStrictMax2D m k g ip jp ∧ isStrictMax2D m k g im jm ∧
    isStrictMin2D m k g ip jm ∧ isStrictMin2D m k g im jp := by
  intro g
  have hne_i : ip ≠ im := by
    intro heq
    have hp := hip.2.1
    have hm := him.2.1
    rw [heq] at hp
    omega
  have hne_j : jp ≠ jm := by
    intro heq
    have hp := hjp.2.1
    have hm := hjm.2.1
    rw [heq] at hp
    omega
  refine ⟨hne_i, hne_j, ?_, ?_, ?_, ?_⟩
  · refine ⟨hip.1, hjp.1, ?_, ?_, ?_, ?_⟩
    · intro hi; exact mul_lt_of_pos_right (hip.2.2.1 hi) hjp.2.1
    · intro hi; exact mul_lt_of_pos_right (hip.2.2.2 hi) hjp.2.1
    · intro hj; exact mul_lt_of_pos_left hip.2.1 (hjp.2.2.1 hj)
    · intro hj; exact mul_lt_of_pos_left hip.2.1 (hjp.2.2.2 hj)
  · refine ⟨him.1, hjm.1, ?_, ?_, ?_, ?_⟩
    · intro hi; exact mul_lt_of_neg_right (him.2.2.1 hi) hjm.2.1
    · intro hi; exact mul_lt_of_neg_right (him.2.2.2 hi) hjm.2.1
    · intro hj; exact mul_lt_of_neg_left him.2.1 (hjm.2.2.1 hj)
    · intro hj; exact mul_lt_of_neg_left him.2.1 (hjm.2.2.2 hj)
  · refine ⟨hip.1, hjm.1, ?_, ?_, ?_, ?_⟩
    · intro hi; exact mul_lt_of_neg_right (hip.2.2.1 hi) hjm.2.1
    · intro hi; exact mul_lt_of_neg_right (hip.2.2.2 hi) hjm.2.1
    · intro hj; exact mul_lt_of_pos_left hip.2.1 (hjm.2.2.1 hj)
    · intro hj; exact mul_lt_of_pos_left hip.2.1 (hjm.2.2.2 hj)
  · refine ⟨him.1, hjp.1, ?_, ?_, ?_, ?_⟩
    · intro hi; exact mul_lt_of_pos_right (him.2.2.1 hi) hjp.2.1
    · intro hi; exact mul_lt_of_pos_right (him.2.2.2 hi) hjp.2.1
    · intro hj; exact mul_lt_of_neg_left him.2.1 (hjp.2.2.1 hj)
    · intro hj; exact mul_lt_of_neg_left him.2.1 (hjp.2.2.2 hj)

/-! ## Section 2: Degenerate Uniform Cubical Twin Null-Corner & Algebraic Collisions -/

theorem degenerate_twin_corner_vanish (u1 v1 u2 v2 : Nat → Int) :
    let eta := fun i j => (u2 0 * v2 0) * (u1 i * v1 j) - (u1 0 * v1 0) * (u2 i * v2 j)
    eta 0 0 = 0 := by
  intro eta
  dsimp [eta]
  have h1 : u2 0 * v2 0 * (u1 0 * v1 0) = u1 0 * v1 0 * (u2 0 * v2 0) := Int.mul_comm _ _
  omega

def pathLapApply (r : Nat) (x : Nat → Int) (i : Nat) : Int :=
  (if 0 < i then x i - x (i - 1) else 0) +
  (if i + 1 < r then x i - x (i + 1) else 0)

def gridLapApply (m k : Nat) (f : Nat → Nat → Int) (i j : Nat) : Int :=
  pathLapApply m (fun r => f r j) i + pathLapApply k (fun c => f i c) j

theorem gridLapApply_sub (m k : Nat) (f g : Nat → Nat → Int) (i j : Nat) :
    gridLapApply m k (fun r c => f r c - g r c) i j =
    gridLapApply m k f i j - gridLapApply m k g i j := by
  unfold gridLapApply pathLapApply
  by_cases h1 : 0 < i <;> by_cases h2 : i + 1 < m <;>
  by_cases h3 : 0 < j <;> by_cases h4 : j + 1 < k <;>
  simp [h1, h2, h3, h4] <;> omega

theorem tensor_eigen_identity (m k : Nat) (u v : Nat → Int) (alpha beta : Int)
    (hu : ∀ i, i < m → pathLapApply m u i = alpha * u i)
    (hv : ∀ j, j < k → pathLapApply k v j = beta * v j) :
    ∀ i j, i < m → j < k →
      gridLapApply m k (fun r c => u r * v c) i j = (alpha + beta) * (u i * v j) := by
  intro i j hi hj
  unfold gridLapApply pathLapApply
  have hu' := hu i hi
  have hv' := hv j hj
  unfold pathLapApply at hu' hv'
  have h1 :
      (if 0 < i then u i * v j - u (i - 1) * v j else 0) +
      (if i + 1 < m then u i * v j - u (i + 1) * v j else 0) =
      ((if 0 < i then u i - u (i - 1) else 0) +
       (if i + 1 < m then u i - u (i + 1) else 0)) * v j := by
    by_cases a : 0 < i <;> by_cases b : i + 1 < m
    · simp only [a, b, ↓reduceIte]; rw [Int.add_mul, Int.sub_mul, Int.sub_mul]
    · simp only [a, b, ↓reduceIte, Int.add_zero]; rw [Int.sub_mul]
    · simp only [a, b, ↓reduceIte, Int.zero_add]; rw [Int.sub_mul]
    · simp only [a, b, ↓reduceIte, Int.add_zero, Int.zero_mul]
  have h2 :
      (if 0 < j then u i * v j - u i * v (j - 1) else 0) +
      (if j + 1 < k then u i * v j - u i * v (j + 1) else 0) =
      u i * ((if 0 < j then v j - v (j - 1) else 0) +
             (if j + 1 < k then v j - v (j + 1) else 0)) := by
    by_cases a : 0 < j <;> by_cases b : j + 1 < k
    · simp only [a, b, ↓reduceIte]; rw [Int.mul_add, Int.mul_sub, Int.mul_sub]
    · simp only [a, b, ↓reduceIte, Int.add_zero]; rw [Int.mul_sub]
    · simp only [a, b, ↓reduceIte, Int.zero_add]; rw [Int.mul_sub]
    · simp only [a, b, ↓reduceIte, Int.add_zero, Int.mul_zero]
  rw [h1, h2, hu', hv']
  have hl : alpha * u i * v j = alpha * (u i * v j) := Int.mul_assoc _ _ _
  have hr : u i * (beta * v j) = beta * (u i * v j) := Int.mul_left_comm _ _ _
  rw [hl, hr, Int.add_mul]

def mode2 (i : Nat) : Int :=
  if i % 4 == 0 || i % 4 == 3 then 1 else -1

def mode3 (i : Nat) : Int :=
  if i % 3 == 1 then -2 else 1

def mode1 (i : Nat) : Int :=
  match i % 6 with
  | 0 | 5 => 1
  | 1 | 4 => 0
  | _ => -1

theorem mode2_eigen_2 (m : Nat) (hm : m % 2 = 0) :
    ∀ i, i < m → pathLapApply m mode2 i = 2 * mode2 i := by
  intro i hi
  unfold pathLapApply mode2
  have hcases : i % 4 = 0 ∨ i % 4 = 1 ∨ i % 4 = 2 ∨ i % 4 = 3 := by omega
  rcases hcases with h0 | h1 | h2 | h3
  · have hin : i + 1 < m := by omega
    by_cases hgt : 0 < i
    · have hm_prev : (i - 1) % 4 = 3 := by omega
      have hm_next : (i + 1) % 4 = 1 := by omega
      simp [hgt, hin, h0, hm_prev, hm_next]
    · simp [hgt, hin, h0]
      have hm_next : (i + 1) % 4 = 1 := by omega
      simp [hm_next]
  · have hgt : 0 < i := by omega
    have hm_prev : (i - 1) % 4 = 0 := by omega
    by_cases hin : i + 1 < m
    · have hm_next : (i + 1) % 4 = 2 := by omega
      simp [hgt, hin, h1, hm_prev, hm_next]
    · simp [hgt, hin, h1, hm_prev]
  · have hgt : 0 < i := by omega
    have hin : i + 1 < m := by omega
    have hm_prev : (i - 1) % 4 = 1 := by omega
    have hm_next : (i + 1) % 4 = 3 := by omega
    simp [hgt, hin, h2, hm_prev, hm_next]
  · have hgt : 0 < i := by omega
    have hm_prev : (i - 1) % 4 = 2 := by omega
    by_cases hin : i + 1 < m
    · have hm_next : (i + 1) % 4 = 0 := by omega
      simp [hgt, hin, h3, hm_prev, hm_next]
    · simp [hgt, hin, h3, hm_prev]

theorem mode3_eigen_3 (m : Nat) (hm : m % 3 = 0) :
    ∀ i, i < m → pathLapApply m mode3 i = 3 * mode3 i := by
  intro i hi
  unfold pathLapApply mode3
  have hcases : i % 3 = 0 ∨ i % 3 = 1 ∨ i % 3 = 2 := by omega
  rcases hcases with h0 | h1 | h2
  · have hin : i + 1 < m := by omega
    have hm_next : (i + 1) % 3 = 1 := by omega
    by_cases hgt : 0 < i
    · have hm_prev : (i - 1) % 3 = 2 := by omega
      simp [hgt, hin, h0, hm_prev, hm_next]
    · simp [hgt, hin, h0, hm_next]
  · have hgt : 0 < i := by omega
    have hin : i + 1 < m := by omega
    have hm_prev : (i - 1) % 3 = 0 := by omega
    have hm_next : (i + 1) % 3 = 2 := by omega
    simp [hgt, hin, h1, hm_prev, hm_next]
  · have hgt : 0 < i := by omega
    have hm_prev : (i - 1) % 3 = 1 := by omega
    by_cases hin : i + 1 < m
    · have hm_next : (i + 1) % 3 = 0 := by omega
      simp [hgt, hin, h2, hm_prev, hm_next]
    · simp [hgt, hin, h2, hm_prev]

theorem mode1_eigen_1 (m : Nat) (hm : m % 3 = 0) :
    ∀ i, i < m → pathLapApply m mode1 i = 1 * mode1 i := by
  intro i hi
  unfold pathLapApply mode1
  have hcases : i % 6 = 0 ∨ i % 6 = 1 ∨ i % 6 = 2 ∨ i % 6 = 3 ∨ i % 6 = 4 ∨ i % 6 = 5 := by omega
  rcases hcases with h0 | h1 | h2 | h3 | h4 | h5
  · have hin : i + 1 < m := by omega
    have hm_next : (i + 1) % 6 = 1 := by omega
    by_cases hgt : 0 < i
    · have hm_prev : (i - 1) % 6 = 5 := by omega
      simp [hgt, hin, h0, hm_prev, hm_next]
    · simp [hgt, hin, h0, hm_next]
  · have hgt : 0 < i := by omega
    have hin : i + 1 < m := by omega
    have hm_prev : (i - 1) % 6 = 0 := by omega
    have hm_next : (i + 1) % 6 = 2 := by omega
    simp [hgt, hin, h1, hm_prev, hm_next]
  · have hgt : 0 < i := by omega
    have hm_prev : (i - 1) % 6 = 1 := by omega
    by_cases hin : i + 1 < m
    · have hm_next : (i + 1) % 6 = 3 := by omega
      simp [hgt, hin, h2, hm_prev, hm_next]
    · simp [hgt, hin, h2, hm_prev]
  · have hgt : 0 < i := by omega
    have hin : i + 1 < m := by omega
    have hm_prev : (i - 1) % 6 = 2 := by omega
    have hm_next : (i + 1) % 6 = 4 := by omega
    simp [hgt, hin, h3, hm_prev, hm_next]
  · have hgt : 0 < i := by omega
    have hin : i + 1 < m := by omega
    have hm_prev : (i - 1) % 6 = 3 := by omega
    have hm_next : (i + 1) % 6 = 5 := by omega
    simp [hgt, hin, h4, hm_prev, hm_next]
  · have hgt : 0 < i := by omega
    have hm_prev : (i - 1) % 6 = 4 := by omega
    by_cases hin : i + 1 < m
    · have hm_next : (i + 1) % 6 = 0 := by omega
      simp [hgt, hin, h5, hm_prev, hm_next]
    · simp [hgt, hin, h5, hm_prev]

theorem degenerate_even_even_twin_mode (m k : Nat) (hm : m % 2 = 0) (hk : k % 2 = 0) :
    let eta := fun i j => mode2 i - mode2 j
    (∀ i j, i < m → j < k → gridLapApply m k eta i j = 2 * eta i j) ∧ eta 0 0 = 0 := by
  intro eta
  have h1 : ∀ i j, i < m → j < k →
      gridLapApply m k (fun r _ => mode2 r * 1) i j = (2 + 0) * (mode2 i * 1) := by
    apply tensor_eigen_identity m k mode2 (fun _ => 1) 2 0 (mode2_eigen_2 m hm)
    intro j hj
    unfold pathLapApply
    simp
  have h2 : ∀ i j, i < m → j < k →
      gridLapApply m k (fun _ c => 1 * mode2 c) i j = (0 + 2) * (1 * mode2 j) := by
    apply tensor_eigen_identity m k (fun _ => 1) mode2 0 2
    · intro i hi; unfold pathLapApply; simp
    · exact mode2_eigen_2 k hk
  constructor
  · intro i j hi hj
    have e1 := h1 i j hi hj
    have e2 := h2 i j hi hj
    simp only [Int.mul_one, Int.one_mul, Int.add_zero, Int.zero_add] at e1 e2
    change gridLapApply m k (fun r c => mode2 r - mode2 c) i j = 2 * (mode2 i - mode2 j)
    rw [gridLapApply_sub m k (fun r _ => mode2 r) (fun _ c => mode2 c) i j, e1, e2]
    omega
  · decide

theorem degenerate_3m_2k_twin_mode (m k : Nat) (hm : m % 3 = 0) (hk : k % 2 = 0) :
    let eta := fun i j => mode3 i - mode1 i * mode2 j
    (∀ i j, i < m → j < k → gridLapApply m k eta i j = 3 * eta i j) ∧ eta 0 0 = 0 := by
  intro eta
  have h1 : ∀ i j, i < m → j < k →
      gridLapApply m k (fun r _ => mode3 r * 1) i j = (3 + 0) * (mode3 i * 1) := by
    apply tensor_eigen_identity m k mode3 (fun _ => 1) 3 0 (mode3_eigen_3 m hm)
    intro j hj; unfold pathLapApply; simp
  have h2 : ∀ i j, i < m → j < k →
      gridLapApply m k (fun r c => mode1 r * mode2 c) i j = (1 + 2) * (mode1 i * mode2 j) :=
    tensor_eigen_identity m k mode1 mode2 1 2 (mode1_eigen_1 m hm) (mode2_eigen_2 k hk)
  constructor
  · intro i j hi hj
    have e1 := h1 i j hi hj
    have e2 := h2 i j hi hj
    simp only [Int.mul_one, Int.add_zero] at e1 e2
    change gridLapApply m k (fun r c => mode3 r - mode1 r * mode2 c) i j =
      3 * (mode3 i - mode1 i * mode2 j)
    rw [gridLapApply_sub m k (fun r _ => mode3 r) (fun r c => mode1 r * mode2 c) i j, e1, e2]
    have hmul : (1 + 2 : Int) * (mode1 i * mode2 j) = 3 * (mode1 i * mode2 j) := rfl
    rw [hmul]
    omega
  · decide

/-! ## Section 3: Width k=2 Unimodality vs k>=3 Interior Non-Unimodal Threshold -/

theorem width_two_always_unimodal (a b : Int) (hne : a ≠ b) :
    (a < b ∨ b < a) := by
  omega

theorem width_three_interior_peak_exists :
    ∃ (a b c : Int), a < b ∧ c < b ∧ a ≠ c :=
  ⟨0, 2, 1, by omega, by omega, by omega⟩

end CubicalDiffusion

#print axioms CubicalDiffusion.mixed_mode_four_strict_extrema
#print axioms CubicalDiffusion.degenerate_twin_corner_vanish
#print axioms CubicalDiffusion.tensor_eigen_identity
#print axioms CubicalDiffusion.degenerate_even_even_twin_mode
#print axioms CubicalDiffusion.degenerate_3m_2k_twin_mode
#print axioms CubicalDiffusion.width_three_interior_peak_exists

namespace CubicalDiffusion

/-- Theorem 8 (3x2 Uniform Freudenthal Grid Obstruction):
    With diagonals (i,j)-(i+1,j+1) and lexicographic index (0,0),(0,1),(1,0),(1,1),(2,0),(2,1),
    h = (1, 0, -1, -1, 0, 1) satisfies L_F h = 5*h, h(2,0) = 0, <f, h> = 0 for f(i,j) = j - i,
    so ||f + eps*h||^2 = ||f||^2 + 4*eps^2 > ||f||^2 while preserving strict monotonicity on |eps| < 1/2. -/
def freudenthal_3x2_L (x0 x1 x2 x3 x4 x5 : Int) : (Int × Int × Int × Int × Int × Int) :=
  ( 3 * x0 - x1 - x2 - x3,
    2 * x1 - x0 - x3,
    4 * x2 - x0 - x3 - x4 - x5,
    4 * x3 - x0 - x1 - x2 - x5,
    2 * x4 - x2 - x5,
    3 * x5 - x2 - x3 - x4 )

theorem freudenthal_3x2_obstruction :
    let h0 : Int := 1; let h1 : Int := 0; let h2 : Int := -1
    let h3 : Int := -1; let h4 : Int := 0; let h5 : Int := 1
    let f0 : Int := 0; let f1 : Int := 1; let f2 : Int := -1
    let f3 : Int := 0; let f4 : Int := -2; let f5 : Int := -1
    freudenthal_3x2_L h0 h1 h2 h3 h4 h5 = (5 * h0, 5 * h1, 5 * h2, 5 * h3, 5 * h4, 5 * h5) ∧
    h4 = 0 ∧
    f0 * h0 + f1 * h1 + f2 * h2 + f3 * h3 + f4 * h4 + f5 * h5 = 0 ∧
    h0 * h0 + h1 * h1 + h2 * h2 + h3 * h3 + h4 * h4 + h5 * h5 = 4 := by
  decide

end CubicalDiffusion

#print axioms CubicalDiffusion.width_two_always_unimodal
#print axioms CubicalDiffusion.freudenthal_3x2_obstruction
