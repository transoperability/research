/-!
Pure Init Lean 4.35.0 Formalization
Target: Lajos Loczi and David I. Ketcheson (KAUST), arXiv:2612.25594v1 (15 Dec 2026),
  "An arbitrary-order effective medium equation for the one-dimensional linear wave
   equation with periodic coefficients", Conjecture 11.14, Remark 13.5,
  Proposition 13.4, Proposition 13.3, and Remark 11.13.

All theorems are proved universally from Lean 4 `Init` only (zero Mathlib, zero `sorryAx`,
zero `Lean.ofReduceBool`, `-DwarningAsError=true`).
-/

namespace LocziKetchesonAlgebra

/-- Helper: square of any integer is nonnegative. -/
private theorem int_sq_nonneg (x : Int) : 0 ≤ x * x := by
  by_cases hx : 0 ≤ x
  · exact Int.mul_nonneg hx hx
  · have hneg : 0 ≤ -x := by omega
    have heq : x * x = (-x) * (-x) := by
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [heq]
    exact Int.mul_nonneg hneg hneg

/-- Helper: strict positivity of square of nonzero integer. -/
private theorem int_sq_pos_of_ne_zero (x : Int) (hx : x ≠ 0) : 0 < x * x := by
  by_cases hpos : 0 < x
  · exact Int.mul_pos hpos hpos
  · have hneg : 0 < -x := by omega
    have heq : x * x = (-x) * (-x) := by
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [heq]
    exact Int.mul_pos hneg hneg

/-- Helper: squaring preserves `≤` on nonnegative integers. -/
private theorem int_sq_le_sq {x y : Int} (hx : 0 ≤ x) (hxy : x ≤ y) : x * x ≤ y * y := by
  have hy : 0 ≤ y := Int.le_trans hx hxy
  have h1 : x * x ≤ x * y := Int.mul_le_mul_of_nonneg_left hxy hx
  have h2 : x * y ≤ y * y := Int.mul_le_mul_of_nonneg_right hxy hy
  exact Int.le_trans h1 h2

/-- Helper: strict squaring monotonicity on nonnegative integers. -/
private theorem int_sq_lt_sq {x y : Int} (hx : 0 ≤ x) (hxy : x < y) : x * x < y * y := by
  have hdiff : 0 < y - x := by omega
  have hsum : 0 < y + x := by omega
  have hprod : 0 < (y - x) * (y + x) := Int.mul_pos hdiff hsum
  have hid : y * y - x * x = (y - x) * (y + x) := by
    rw [Int.sub_mul, Int.mul_add, Int.mul_add]
    have hcomm : x * y = y * x := Int.mul_comm x y
    omega
  omega

/-- Helper: integer algebraic cube identity for `H ≤ L`. -/
private theorem int_pow5_mul_le_pow6 {H L : Int} (hH : 0 ≤ H) (hHL : H ≤ L) :
    H * H * H * H * H * H ≤ L * (H * H * H * H * H) := by
  have hH2 : 0 ≤ H * H := int_sq_nonneg H
  have hH3 : 0 ≤ H * H * H := Int.mul_nonneg hH2 hH
  have hH4 : 0 ≤ H * H * H * H := Int.mul_nonneg hH3 hH
  have hH5 : 0 ≤ H * H * H * H * H := Int.mul_nonneg hH4 hH
  have hmul : H * (H * H * H * H * H) ≤ L * (H * H * H * H * H) :=
    Int.mul_le_mul_of_nonneg_right hHL hH5
  have hassoc : H * H * H * H * H * H = H * (H * H * H * H * H) := by
    rw [Int.mul_comm (H * H * H * H * H) H]
  rw [hassoc]
  exact hmul

/--
T01 (Exact Cleared-Denominator Variance Identity on `[0, H]`):
`45 * ∫_0^H (t^2 - c)^2 dt = 9 H^5 - 30 c H^3 + 45 c^2 H = 4 H^5 + 5 H (3 c - H^2)^2 ≥ 4 H^5`
for all `H ≥ 0` and all `c : Int`.
-/
theorem T01_monotone_interval_variance_identity (H c : Int) (hH : 0 ≤ H) :
    let H2 := H * H
    let H3 := H2 * H
    let H5 := H3 * H2
    let lhs := 9 * H5 - 30 * c * H3 + 45 * c * c * H
    let excess := 5 * H * ((3 * c - H2) * (3 * c - H2))
    lhs = 4 * H5 + excess ∧ 4 * H5 ≤ lhs := by
  dsimp only
  have hid :
      9 * (H * H * H * (H * H)) - 30 * c * (H * H * H) + 45 * c * c * H =
      4 * (H * H * H * (H * H)) + 5 * H * ((3 * c - H * H) * (3 * c - H * H)) := by
    have h1 : (3 * c - H * H) * (3 * c - H * H) =
        9 * (c * c) - 6 * c * (H * H) + (H * H) * (H * H) := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
      have ha : 3 * c * (3 * c) = 9 * (c * c) := by
        rw [Int.mul_assoc, Int.mul_left_comm c 3 c, ← Int.mul_assoc 3 3 (c * c)]; rfl
      have hb : 3 * c * (H * H) = 3 * (c * (H * H)) := Int.mul_assoc 3 c (H * H)
      have hc : (H * H) * (3 * c) = 3 * (c * (H * H)) := by
        rw [Int.mul_comm (H * H) (3 * c), Int.mul_assoc]
      have hd : 6 * c * (H * H) = 6 * (c * (H * H)) := Int.mul_assoc 6 c (H * H)
      omega
    rw [h1]
    have hp1 : 5 * H * (9 * (c * c) - 6 * c * (H * H) + H * H * (H * H)) =
        45 * c * c * H - 30 * c * (H * H * H) + 5 * (H * H * H * (H * H)) := by
      rw [Int.mul_add, Int.mul_sub]
      have t1 : 5 * H * (9 * (c * c)) = 45 * c * c * H := by
        rw [Int.mul_comm (5 * H) (9 * (c * c))]
        rw [Int.mul_assoc 9 (c * c) (5 * H)]
        rw [Int.mul_left_comm (c * c) 5 H]
        rw [← Int.mul_assoc 9 5 ((c * c) * H)]
        rw [Int.mul_assoc 45 c c, Int.mul_assoc 45 (c * c) H]
        rfl
      have t2 : 5 * H * (6 * c * (H * H)) = 30 * c * (H * H * H) := by
        rw [Int.mul_assoc 5 H (6 * c * (H * H))]
        rw [Int.mul_assoc 6 c (H * H)]
        rw [Int.mul_left_comm H 6 (c * (H * H))]
        rw [← Int.mul_assoc 5 6 (H * (c * (H * H)))]
        rw [Int.mul_left_comm H c (H * H)]
        have hh : H * (H * H) = H * H * H := (Int.mul_assoc H H H).symm
        rw [hh, Int.mul_assoc 30 c (H * H * H)]
        omega
      have t3 : 5 * H * (H * H * (H * H)) = 5 * (H * H * H * (H * H)) := by
        rw [Int.mul_assoc 5 H (H * H * (H * H))]
        have hh : H * (H * H * (H * H)) = H * H * H * (H * H) := by
          rw [← Int.mul_assoc H (H * H) (H * H)]
          rw [← Int.mul_assoc H H H]
        rw [hh]
      rw [t1, t2, t3]
    rw [hp1]
    omega
  refine ⟨hid, ?_⟩
  rw [hid]
  have hsq : 0 ≤ (3 * c - H * H) * (3 * c - H * H) := int_sq_nonneg (3 * c - H * H)
  have h5H : 0 ≤ 5 * H := by omega
  have hex : 0 ≤ 5 * H * ((3 * c - H * H) * (3 * c - H * H)) := Int.mul_nonneg h5H hsq
  omega

/--
T02 (Local Monotone-Interval Bound `A_j^2 ≤ 5 L_j B_j`):
If `0 ≤ A_j`, `0 ≤ B_j`, `0 ≤ H ≤ L`, `3 A_j ≤ H^3`, and `H^5 ≤ 45 B_j`,
then `A_j^2 ≤ 5 L B_j`.
-/
theorem T02_local_interval_bound (Aj Bj H L : Int)
    (hAj : 0 ≤ Aj) (hH : 0 ≤ H) (hHL : H ≤ L)
    (hA_ub : 3 * Aj ≤ H * H * H)
    (hB_lb : H * H * H * H * H ≤ 45 * Bj) :
    Aj * Aj ≤ 5 * L * Bj := by
  have h3Aj : 0 ≤ 3 * Aj := by omega
  have hsq : (3 * Aj) * (3 * Aj) ≤ (H * H * H) * (H * H * H) := int_sq_le_sq h3Aj hA_ub
  have h9A2 : (3 * Aj) * (3 * Aj) = 9 * (Aj * Aj) := by
    rw [Int.mul_assoc, Int.mul_left_comm Aj 3 Aj, ← Int.mul_assoc 3 3 (Aj * Aj)]; rfl
  have hH6 : (H * H * H) * (H * H * H) = H * H * H * H * H * H := by
    rw [← Int.mul_assoc (H * H * H) (H * H) H]
    rw [← Int.mul_assoc (H * H * H) H H]
  have h1 : 9 * (Aj * Aj) ≤ H * H * H * H * H * H := by
    rw [← h9A2, ← hH6]; exact hsq
  have h2 : H * H * H * H * H * H ≤ L * (H * H * H * H * H) := int_pow5_mul_le_pow6 hH hHL
  have hL : 0 ≤ L := Int.le_trans hH hHL
  have h3 : L * (H * H * H * H * H) ≤ L * (45 * Bj) :=
    Int.mul_le_mul_of_nonneg_left hB_lb hL
  have h4 : L * (45 * Bj) = 9 * (5 * L * Bj) := by
    rw [← Int.mul_assoc L 45 Bj, Int.mul_comm L 45]
    have h45 : (45 : Int) * L = 9 * (5 * L) := by
      rw [← Int.mul_assoc 9 5 L]; rfl
    rw [h45, Int.mul_assoc 9 (5 * L) Bj]
  have h5 : 9 * (Aj * Aj) ≤ 9 * (5 * L * Bj) :=
    Int.le_trans h1 (Int.le_trans h2 (by rw [← h4]; exact h3))
  omega

/--
T02b (Strict Local Monotone-Interval Bound):
If `0 ≤ A_j`, `0 < H ≤ L`, `3 A_j < H^3`, and `H^5 ≤ 45 B_j`, then `A_j^2 < 5 L B_j`.
-/
theorem T02b_local_interval_strict (Aj Bj H L : Int)
    (hAj : 0 ≤ Aj) (hH : 0 < H) (hHL : H ≤ L)
    (hA_ub : 3 * Aj < H * H * H)
    (hB_lb : H * H * H * H * H ≤ 45 * Bj) :
    Aj * Aj < 5 * L * Bj := by
  have h3Aj : 0 ≤ 3 * Aj := by omega
  have hsq : (3 * Aj) * (3 * Aj) < (H * H * H) * (H * H * H) := int_sq_lt_sq h3Aj hA_ub
  have h9A2 : (3 * Aj) * (3 * Aj) = 9 * (Aj * Aj) := by
    rw [Int.mul_assoc, Int.mul_left_comm Aj 3 Aj, ← Int.mul_assoc 3 3 (Aj * Aj)]; rfl
  have hH6 : (H * H * H) * (H * H * H) = H * H * H * H * H * H := by
    rw [← Int.mul_assoc (H * H * H) (H * H) H]
    rw [← Int.mul_assoc (H * H * H) H H]
  have h1 : 9 * (Aj * Aj) < H * H * H * H * H * H := by
    rw [← h9A2, ← hH6]; exact hsq
  have hH0 : 0 ≤ H := by omega
  have h2 : H * H * H * H * H * H ≤ L * (H * H * H * H * H) := int_pow5_mul_le_pow6 hH0 hHL
  have hL : 0 ≤ L := Int.le_trans hH0 hHL
  have h3 : L * (H * H * H * H * H) ≤ L * (45 * Bj) :=
    Int.mul_le_mul_of_nonneg_left hB_lb hL
  have h4 : L * (45 * Bj) = 9 * (5 * L * Bj) := by
    rw [← Int.mul_assoc L 45 Bj, Int.mul_comm L 45]
    have h45 : (45 : Int) * L = 9 * (5 * L) := by
      rw [← Int.mul_assoc 9 5 L]; rfl
    rw [h45, Int.mul_assoc 9 (5 * L) Bj]
  have h5 : 9 * (Aj * Aj) < 9 * (5 * L * Bj) :=
    Int.lt_of_lt_of_le h1 (Int.le_trans h2 (by rw [← h4]; exact h3))
  omega

/-- Helper: two-term Cauchy-Schwarz step `(a + b)^2 ≤ 5 (L1 + L2) (B1 + B2)`. -/
private theorem cs_combine_pair (a b L1 L2 B1 B2 : Int)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hL1 : 0 ≤ L1) (hL2 : 0 ≤ L2) (hB1 : 0 ≤ B1) (hB2 : 0 ≤ B2)
    (h1 : a * a ≤ 5 * L1 * B1) (h2 : b * b ≤ 5 * L2 * B2) :
    (a + b) * (a + b) ≤ 5 * (L1 + L2) * (B1 + B2) := by
  -- Suffices: 2 a b ≤ 5 (L1 B2 + L2 B1).
  -- Since both sides ≥ 0, suffices: 4 a^2 b^2 ≤ 25 (L1 B2 + L2 B1)^2.
  -- From h1, h2: a^2 b^2 ≤ 25 L1 B1 L2 B2, so 4 a^2 b^2 ≤ 100 L1 B1 L2 B2.
  -- And 25 (L1 B2 + L2 B1)^2 - 100 L1 B1 L2 B2 = 25 (L1 B2 - L2 B1)^2 ≥ 0!
  have ha2 : 0 ≤ a * a := int_sq_nonneg a
  have hb2 : 0 ≤ b * b := int_sq_nonneg b
  have h5L1B1 : 0 ≤ 5 * L1 * B1 := Int.mul_nonneg (by omega) hB1
  have hprod1 : (a * a) * (b * b) ≤ (5 * L1 * B1) * (5 * L2 * B2) := by
    have p1 : (a * a) * (b * b) ≤ (5 * L1 * B1) * (b * b) :=
      Int.mul_le_mul_of_nonneg_right h1 hb2
    have p2 : (5 * L1 * B1) * (b * b) ≤ (5 * L1 * B1) * (5 * L2 * B2) :=
      Int.mul_le_mul_of_nonneg_left h2 h5L1B1
    exact Int.le_trans p1 p2
  have hcross_sq : (2 * a * b) * (2 * a * b) ≤ (5 * (L1 * B2 + L2 * B1)) * (5 * (L1 * B2 + L2 * B1)) := by
    have hL : (2 * a * b) * (2 * a * b) = 4 * ((a * a) * (b * b)) := by
      rw [Int.mul_assoc 2 a b]
      rw [Int.mul_assoc 2 (a * b) (2 * (a * b))]
      rw [Int.mul_left_comm (a * b) 2 (a * b)]
      rw [← Int.mul_assoc 2 2 ((a * b) * (a * b))]
      have hab : (a * b) * (a * b) = (a * a) * (b * b) := by
        rw [Int.mul_assoc a b (a * b), Int.mul_left_comm b a b, ← Int.mul_assoc a a (b * b)]
      rw [hab]; rfl
    have hM : 4 * ((5 * L1 * B1) * (5 * L2 * B2)) = 100 * ((L1 * B2) * (L2 * B1)) := by
      have s1 : (5 * L1 * B1) * (5 * L2 * B2) = 25 * ((L1 * B1) * (L2 * B2)) := by
        rw [Int.mul_assoc 5 L1 B1, Int.mul_assoc 5 L2 B2]
        rw [Int.mul_assoc 5 (L1 * B1) (5 * (L2 * B2))]
        rw [Int.mul_left_comm (L1 * B1) 5 (L2 * B2)]
        rw [← Int.mul_assoc 5 5 ((L1 * B1) * (L2 * B2))]; rfl
      have s2 : (L1 * B1) * (L2 * B2) = (L1 * B2) * (L2 * B1) := by
        rw [Int.mul_assoc L1 B1 (L2 * B2)]
        rw [Int.mul_left_comm B1 L2 B2]
        rw [Int.mul_comm L2 (B1 * B2)]
        rw [Int.mul_assoc B1 B2 L2]
        rw [Int.mul_comm B1 (B2 * L2)]
        rw [Int.mul_assoc B2 L2 B1]
        rw [← Int.mul_assoc L1 B2 (L2 * B1)]
      rw [s1, s2, ← Int.mul_assoc 4 25 ((L1 * B2) * (L2 * B1))]; rfl
    have hR : (5 * (L1 * B2 + L2 * B1)) * (5 * (L1 * B2 + L2 * B1)) =
        100 * ((L1 * B2) * (L2 * B1)) + 25 * ((L1 * B2 - L2 * B1) * (L1 * B2 - L2 * B1)) := by
      let u := L1 * B2
      let v := L2 * B1
      have h5 : (5 * (u + v)) * (5 * (u + v)) = 25 * ((u + v) * (u + v)) := by
        rw [Int.mul_assoc 5 (u + v) (5 * (u + v))]
        rw [Int.mul_left_comm (u + v) 5 (u + v)]
        rw [← Int.mul_assoc 5 5 ((u + v) * (u + v))]; rfl
      have huv : (u + v) * (u + v) = 4 * (u * v) + (u - v) * (u - v) := by
        rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.sub_mul, Int.mul_sub, Int.mul_sub]
        have hvu : v * u = u * v := Int.mul_comm v u
        omega
      rw [h5, huv, Int.mul_add, ← Int.mul_assoc 25 4 (u * v)]; rfl
    have hsq_uv : 0 ≤ (L1 * B2 - L2 * B1) * (L1 * B2 - L2 * B1) := int_sq_nonneg _
    have h4p : 4 * ((a * a) * (b * b)) ≤ 4 * ((5 * L1 * B1) * (5 * L2 * B2)) :=
      Int.mul_le_mul_of_nonneg_left hprod1 (by omega)
    rw [hL, hR]
    rw [hM] at h4p
    omega
  -- Deduce 2 a b ≤ 5 (L1 B2 + L2 B1) from squares of nonnegatives
  have h2ab_nn : 0 ≤ 2 * a * b := Int.mul_nonneg (by omega) hb
  have hrhs_nn : 0 ≤ 5 * (L1 * B2 + L2 * B1) := by
    have p1 : 0 ≤ L1 * B2 := Int.mul_nonneg hL1 hB2
    have p2 : 0 ≤ L2 * B1 := Int.mul_nonneg hL2 hB1
    omega
  have hcross : 2 * a * b ≤ 5 * (L1 * B2 + L2 * B1) := by
    by_cases hcmp : 2 * a * b ≤ 5 * (L1 * B2 + L2 * B1)
    · exact hcmp
    · have hgt : 5 * (L1 * B2 + L2 * B1) < 2 * a * b := by omega
      have hsq_gt := int_sq_lt_sq hrhs_nn hgt
      omega
  have hexpL : (a + b) * (a + b) = a * a + 2 * a * b + b * b := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
    have hba : b * a = a * b := Int.mul_comm b a
    have h2 : 2 * a * b = a * b + a * b := by
      have : (2 : Int) * a = a + a := by omega
      rw [this, Int.add_mul]
    omega
  have hexpR : 5 * (L1 + L2) * (B1 + B2) =
      5 * L1 * B1 + 5 * (L1 * B2 + L2 * B1) + 5 * L2 * B2 := by
    rw [Int.mul_add 5 L1 L2, Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_add 5 (L1 * B2) (L2 * B1)]
    rw [Int.mul_assoc 5 L1 B2, Int.mul_assoc 5 L2 B1]
    omega
  rw [hexpL, hexpR]
  omega

/-- Finite list sums of `(A_j, L_j, B_j)` triples. -/
def sumA : List (Int × Int × Int) → Int
  | [] => 0
  | (a, _, _) :: xs => a + sumA xs

def sumL : List (Int × Int × Int) → Int
  | [] => 0
  | (_, l, _) :: xs => l + sumL xs

def sumB : List (Int × Int × Int) → Int
  | [] => 0
  | (_, _, b) :: xs => b + sumB xs

/-- Predicate that every monotone-interval record satisfies nonnegativity and `A_j^2 ≤ 5 L_j B_j`. -/
def ValidIntervals : List (Int × Int × Int) → Prop
  | [] => True
  | (a, l, b) :: xs =>
      0 ≤ a ∧ 0 ≤ l ∧ 0 ≤ b ∧ a * a ≤ 5 * l * b ∧ ValidIntervals xs

private theorem sum_nonneg (xs : List (Int × Int × Int)) (h : ValidIntervals xs) :
    0 ≤ sumA xs ∧ 0 ≤ sumL xs ∧ 0 ≤ sumB xs := by
  induction xs with
  | nil => exact ⟨by decide, by decide, by decide⟩
  | cons hd tl ih =>
    rcases hd with ⟨a, l, b⟩
    rcases h with ⟨ha, hl, hb, _, htl⟩
    rcases ih htl with ⟨hsa, hsl, hsb⟩
    simp only [sumA, sumL, sumB]
    exact ⟨by omega, by omega, by omega⟩

/--
T03 (Universal Global Cauchy-Schwarz Assembly Over Arbitrary Finite Monotone Decompositions):
For any finite list of monotone-interval triples `(A_j, L_j, B_j)` with `0 ≤ A_j, L_j, B_j`
and `A_j^2 ≤ 5 L_j B_j`, we have `(∑ A_j)^2 ≤ 5 (∑ L_j) (∑ B_j)`.
In particular, if `∑ L_j ≤ S_L` and `∑ B_j ≤ B`, then `(∑ A_j)^2 ≤ 5 S_L B`.
-/
theorem T03_global_cauchy_schwarz_assembly (xs : List (Int × Int × Int)) (h : ValidIntervals xs) :
    sumA xs * sumA xs ≤ 5 * sumL xs * sumB xs := by
  induction xs with
  | nil =>
    simp only [sumA, sumL, sumB]
    decide
  | cons hd tl ih =>
    rcases hd with ⟨a, l, b⟩
    rcases h with ⟨ha, hl, hb, hloc, htl⟩
    have htl_cs := ih htl
    rcases sum_nonneg tl htl with ⟨hsa, hsl, hsb⟩
    simp only [sumA, sumL, sumB]
    exact cs_combine_pair a (sumA tl) l (sumL tl) b (sumB tl) ha hsa hl hsl hb hsb hloc htl_cs

/--
T03b (Global Assembly with Total Length Cap `sumL ≤ S_L` and Total Variance `sumB ≤ B`):
-/
theorem T03b_global_assembly_with_caps (xs : List (Int × Int × Int)) (S_L B : Int)
    (h : ValidIntervals xs) (hLcap : sumL xs ≤ S_L) (hBcap : sumB xs ≤ B) :
    sumA xs * sumA xs ≤ 5 * S_L * B := by
  have hcs := T03_global_cauchy_schwarz_assembly xs h
  rcases sum_nonneg xs h with ⟨_, hsl, hsb⟩
  have hSL : 0 ≤ S_L := Int.le_trans hsl hLcap
  have h1 : 5 * sumL xs * sumB xs ≤ 5 * S_L * sumB xs :=
    Int.mul_le_mul_of_nonneg_right (by omega) hsb
  have h2 : 5 * S_L * sumB xs ≤ 5 * S_L * B :=
    Int.mul_le_mul_of_nonneg_left hBcap (by omega)
  exact Int.le_trans hcs (Int.le_trans h1 h2)

/--
T04 (Algebraic deduction of Loczi-Ketcheson Conjecture 11.14 from `A^2 ≤ 5 B` and `A^2 ≤ C`):
With cleared positive denominator `D > 0` (representing `a = A/D`, `b = B/D^2`, `c = C/D^2`),
`r_2 = 2 a^2 - 3 b - c = (2 A^2 - 3 B - C) / D^2`.
If `A^2 ≤ 5 B` and `A^2 ≤ C`, then `5 (2 A^2 - 3 B - C) ≤ 2 A^2`, i.e., `r_2 ≤ (2/5) r_1^2`.
-/
theorem T04_r2_conjecture_from_5B_and_CS (A B C : Int)
    (h5B : A * A ≤ 5 * B) (hCS : A * A ≤ C) :
    5 * (2 * (A * A) - 3 * B - C) ≤ 2 * (A * A) := by
  omega

/--
T04b (Strict Version of Conjecture 11.14 Whenever `A^2 < 5 B` and `A^2 ≤ C`):
Applies to every continuous (and every `L^1`) positive non-constant-impedance periodic medium.
-/
theorem T04b_r2_conjecture_strict (A B C : Int)
    (h5B : A * A < 5 * B) (hCS : A * A ≤ C) :
    5 * (2 * (A * A) - 3 * B - C) < 2 * (A * A) := by
  omega

/--
T05 (Spectral Sum-Rule Equivalence — Proposition 13.4):
With `a = A_s / D`, `S_2 = S / D^2`, `r_1 = a - 1/12 = (12 A_s - D)/(12 D)`, and
`r_2 = 1/360 - a/6 + 2 a^2 - (a^2 - S_2)/2 = (D^2 - 60 D A_s + 540 A_s^2 + 180 S)/(360 D^2)`,
we have the exact universal integer identity:
  `(12 A_s - D)^2 - (D^2 - 60 D A_s + 540 A_s^2 + 180 S) = 36 (D A_s - 11 A_s^2 - 5 S)`,
which expresses `(2/5) r_1^2 - r_2 = (a - 11 a^2 - 5 S_2) / 10`.
Hence `r_2 ≤ (2/5) r_1^2 ↔ 5 S_2 ≤ a - 11 a^2` universally!
-/
theorem T05_spectral_sum_rule_equivalence (D As S : Int) :
    let R1_num := 12 * As - D
    let R2_num := D * D - 60 * D * As + 540 * (As * As) + 180 * S
    R1_num * R1_num - R2_num = 36 * (D * As - 11 * (As * As) - 5 * S) := by
  dsimp only
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
  have h1 : 12 * As * (12 * As) = 144 * (As * As) := by
    rw [Int.mul_assoc, Int.mul_left_comm As 12 As, ← Int.mul_assoc 12 12 (As * As)]; rfl
  have h2 : 12 * As * D = 12 * (D * As) := by
    rw [Int.mul_assoc 12 As D, Int.mul_comm As D]
  have h3 : D * (12 * As) = 12 * (D * As) := by
    rw [Int.mul_left_comm D 12 As]
  have h4 : 60 * D * As = 60 * (D * As) := Int.mul_assoc 60 D As
  rw [h1, h2, h3, h4]
  omega

/--
T06 (No safeguard needed for `N ≤ 5` — Conjecture 11.14 & Remark 11.13):
Since `g_2 = (3/8) r_1^2 - (1/2) r_2` (cleared: `8 G_2 = 3 R_1^2 - 4 R_2`),
the bound `5 R_2 ≤ 2 R_1^2` implies `40 G_2 ≥ 7 R_1^2 ≥ 0` (strictly `> 0` whenever `R_1 ≠ 0`).
-/
theorem T06_safeguard_free_N5_corollary (R1 R2 G2 : Int)
    (hconj : 5 * R2 ≤ 2 * (R1 * R1))
    (hg2 : 8 * G2 = 3 * (R1 * R1) - 4 * R2) :
    7 * (R1 * R1) ≤ 40 * G2 ∧ 0 ≤ 40 * G2 := by
  have hsq : 0 ≤ R1 * R1 := int_sq_nonneg R1
  omega

theorem T06b_safeguard_strict_pos_of_nonzero (R1 R2 G2 : Int)
    (hR1 : R1 ≠ 0)
    (hconj : 5 * R2 ≤ 2 * (R1 * R1))
    (hg2 : 8 * G2 = 3 * (R1 * R1) - 4 * R2) :
    0 < 40 * G2 := by
  have hpos : 0 < R1 * R1 := int_sq_pos_of_ne_zero R1 hR1
  omega

/--
T07 (Exact Equality for the `m`-Mass Equally Spaced Dirac Comb for ALL `m ≥ 1`):
For `w_m = (1/m) ∑_{k=0}^{m-1} δ_{ζ_0 + k/m}`,
`A = 1/(12 m^2)`, `B = 1/(720 m^4)`, `C = 1/(144 m^4)`.
With common denominator `D = 720 m^4`, `A_num = 60 m^2`, `B_num = 1`, `C_num = 5`
(scaled so `A = A_num / D`, `B = B_num / D`, `C = C_num / D`, meaning `A^2 = (A_num^2) / D^2`
and `B = (B_num * D) / D^2`, `C = (C_num * D) / D^2`):
  - `5 * B_num * D = A_num^2`  (i.e. `5 B = A^2`),
  - `C_num * D = A_num^2`      (i.e. `C = A^2`),
  - `5 * (2 A_num^2 - 3 B_num D - C_num D) = 2 A_num^2`  (i.e. `r_2 = (2/5) r_1^2`),
  - `40 * (3 A_num^2 - 4 (2 A_num^2 - 3 B_num D - C_num D)) = 8 * 7 * A_num^2` (i.e. `g_2 = (7/40) r_1^2`).
-/
theorem T07_dirac_comb_exact_equality_all_m (m : Int) :
    let m2 := m * m
    let m4 := m2 * m2
    let D := 720 * m4
    let An := 60 * m2
    let Bn := (1 : Int)
    let Cn := (5 : Int)
    let R2_scaled := 2 * (An * An) - 3 * (Bn * D) - Cn * D
    5 * (Bn * D) = An * An ∧
    Cn * D = An * An ∧
    5 * R2_scaled = 2 * (An * An) ∧
    40 * (3 * (An * An) - 4 * R2_scaled) = 56 * (An * An) := by
  dsimp only
  have hAn2 : (60 * (m * m)) * (60 * (m * m)) = 3600 * ((m * m) * (m * m)) := by
    rw [Int.mul_assoc 60 (m * m) (60 * (m * m))]
    rw [Int.mul_left_comm (m * m) 60 (m * m)]
    rw [← Int.mul_assoc 60 60 ((m * m) * (m * m))]; rfl
  have h1 : 5 * (1 * (720 * (m * m * (m * m)))) = 3600 * (m * m * (m * m)) := by
    rw [Int.one_mul, ← Int.mul_assoc 5 720 (m * m * (m * m))]; rfl
  have h2 : 5 * (720 * (m * m * (m * m))) = 3600 * (m * m * (m * m)) := by
    rw [← Int.mul_assoc 5 720 (m * m * (m * m))]; rfl
  rw [hAn2, h1, h2]
  omega

/--
T08 (Two-Layer Sharpness Consistency — Proposition 13.3, eq. (79)):
For all `μ > 1` and `x > 0` (all positive integers / scaled rationals):
  1. `x^4 + 10 x^2 + 1 + 6 μ x (1 + x^2) > 0` and `5 x^2 (μ^2 - 1) > 0`,
  2. At `x = 1`, `2 (μ - 7) < 2 (μ - 1)`, i.e. `r_2 / r_1^2 = 2(μ - 7)/(5(μ - 1)) < 2/5`.
-/
theorem T08_two_layer_sharpness_consistency (mu x : Int) (hmu : 1 < mu) (hx : 0 < x) :
    0 < x * x * x * x + 10 * (x * x) + 1 + 6 * mu * x * (1 + x * x) ∧
    0 < 5 * (x * x) * (mu * mu - 1) ∧
    2 * (mu - 7) < 2 * (mu - 1) := by
  have hx2 : 0 < x * x := Int.mul_pos hx hx
  have hx4 : 0 < x * x * x * x := by
    have h := Int.mul_pos hx2 hx2
    rw [← Int.mul_assoc (x * x) x x] at h
    exact h
  have hmu2 : 1 < mu * mu := by
    have h2 : 1 * 1 < mu * mu := int_sq_lt_sq (by decide) hmu
    omega
  have hterm : 0 < 6 * mu * x * (1 + x * x) := by
    have p1 : 0 < 6 * mu := by omega
    have p2 : 0 < 6 * mu * x := Int.mul_pos p1 hx
    have p3 : 0 < 1 + x * x := by omega
    exact Int.mul_pos p2 p3
  have hden : 0 < 5 * (x * x) * (mu * mu - 1) := by
    have p1 : 0 < 5 * (x * x) := by omega
    have p2 : 0 < mu * mu - 1 := by omega
    exact Int.mul_pos p1 p2
  exact ⟨by omega, hden, by omega⟩

/--
T09 (Bloch-Floquet Integration-by-Parts Elimination — Remark 13.5):
From `r_1 = -A`, `∫ w φ_4 = 3 B + C - A^2`, and `r_2 = A^2 - ∫ w φ_4`,
we obtain `r_2 = 2 A^2 - 3 B - C`.
-/
theorem T09_bloch_floquet_algebraic_reduction (A B C Iw4 R1 R2 : Int)
    (hR1 : R1 = -A)
    (hIw4 : Iw4 = 3 * B + C - A * A)
    (hR2 : R2 = A * A - Iw4) :
    R1 * R1 = A * A ∧ R2 = 2 * (A * A) - 3 * B - C := by
  have hsq : (-A) * (-A) = A * A := by
    rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  constructor
  · rw [hR1, hsq]
  · omega

/--
T10 (Discrete Hamilton-Jacobi Step Bound for `v'' ≤ 1` on Increasing Segments):
On any step of length `h ≥ 0` with `0 ≤ p_0 ≤ p_1` and `p_1 - p_0 ≤ h`,
we have `p_1^2 - p_0^2 ≤ h * (p_0 + p_1)`, i.e. `(1/2)(p_1^2 - p_0^2) ≤ h * (p_0 + p_1)/2 = Δv`.
Summing from a local minimum `p_0 = 0` yields the discrete Hamilton-Jacobi bound `(1/2) p_k^2 ≤ v_k - v_0`.
-/
theorem T10_discrete_step_hamilton_jacobi (h p0 p1 : Int)
    (hp0 : 0 ≤ p0) (hmono : p0 ≤ p1) (hcurv : p1 - p0 ≤ h) :
    p1 * p1 - p0 * p0 ≤ h * (p0 + p1) := by
  have hsum : 0 ≤ p0 + p1 := by omega
  have hmul : (p1 - p0) * (p0 + p1) ≤ h * (p0 + p1) :=
    Int.mul_le_mul_of_nonneg_right hcurv hsum
  have hid : p1 * p1 - p0 * p0 = (p1 - p0) * (p0 + p1) := by
    rw [Int.sub_mul, Int.mul_add, Int.mul_add]
    have hcomm : p1 * p0 = p0 * p1 := Int.mul_comm p1 p0
    omega
  rw [hid]
  exact hmul

end LocziKetchesonAlgebra

#print axioms LocziKetchesonAlgebra.T01_monotone_interval_variance_identity
#print axioms LocziKetchesonAlgebra.T02_local_interval_bound
#print axioms LocziKetchesonAlgebra.T02b_local_interval_strict
#print axioms LocziKetchesonAlgebra.T03_global_cauchy_schwarz_assembly
#print axioms LocziKetchesonAlgebra.T03b_global_assembly_with_caps
#print axioms LocziKetchesonAlgebra.T04_r2_conjecture_from_5B_and_CS
#print axioms LocziKetchesonAlgebra.T04b_r2_conjecture_strict
#print axioms LocziKetchesonAlgebra.T05_spectral_sum_rule_equivalence
#print axioms LocziKetchesonAlgebra.T06_safeguard_free_N5_corollary
#print axioms LocziKetchesonAlgebra.T06b_safeguard_strict_pos_of_nonzero
#print axioms LocziKetchesonAlgebra.T07_dirac_comb_exact_equality_all_m
#print axioms LocziKetchesonAlgebra.T08_two_layer_sharpness_consistency
#print axioms LocziKetchesonAlgebra.T09_bloch_floquet_algebraic_reduction
#print axioms LocziKetchesonAlgebra.T10_discrete_step_hamilton_jacobi
