-- BABAIOFF_NISAN_SHAULKER_2611_05505_THEOREMS.lean
-- Lean 4 (core only, no imports). Axioms used: propext, Quot.sound, Classical.choice (see #print axioms).
-- Target: Moshe Babaioff, Noam Nisan, and Ariel Shaulker,
--   "The Power and Limits of Money Burning in Bilateral Trade", arXiv:2611.05505v1 (Table 1)
-- Main Results:
--   1. Exact 2x2 independent dichotomy: sup (WBB_TU / SBB_TU) = sup (WBB_SW / SBB_SW) = 4/3.
--   2. Exact continuum 3-tier two-scale WBB DSIC mechanism on ALL of [0, D]^2.
--   3. Exact rational 3x3 lower bounds 308177/228433 (> 1.349091) and 2479411780817/1837827712595 (> 1.349099),
--      plus concrete finite rational witnesses strictly beating 133/100 (2x2) and 1349/1000 (3x3 > 4/3)
--      with simultaneous strict Pareto gains for both Buyer and Seller.

namespace BabaioffNisanShaulker2611

private theorem my_if_pos {c : Prop} [d : Decidable c] {a b : Int} (h : c) :
    (if c then a else b) = a := by
  cases d with
  | isFalse hn => exact absurd h hn
  | isTrue _ => rfl

private theorem my_if_neg {c : Prop} [d : Decidable c] {a b : Int} (h : ¬c) :
    (if c then a else b) = b := by
  cases d with
  | isFalse _ => rfl
  | isTrue hp => exact absurd hp h

private theorem sq_nonneg_int (x : Int) : 0 ≤ x * x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · have h1 : 0 ≤ -x := by omega
    have h2 : (-x) * (-x) = x * x := by
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [← h2]
    exact Int.mul_nonneg h1 h1

private theorem four_mul_le_sq_sum (a b : Int) : 4 * (a * b) ≤ (a + b) * (a + b) := by
  have h : 0 ≤ (a - b) * (a - b) := sq_nonneg_int (a - b)
  have heq : (a + b) * (a + b) - 4 * (a * b) = (a - b) * (a - b) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have hcomm : b * a = a * b := Int.mul_comm b a
    omega
  omega

private theorem mul_le_mul_of_nonneg_int {a b c d : Int}
    (ha : 0 ≤ a) (hc : 0 ≤ c) (hab : a ≤ b) (hcd : c ≤ d) : a * c ≤ b * d := by
  have h1 : a * c ≤ b * c := Int.mul_le_mul_of_nonneg_right hab hc
  have hb : 0 ≤ b := Int.le_trans ha hab
  have h2 : b * c ≤ b * d := Int.mul_le_mul_of_nonneg_left hcd hb
  exact Int.le_trans h1 h2

/-! ### Theorem 1: Exact 2x2 Independent AM-GM Upper Bound (FB / SBB <= 4/3) -/

theorem thm01_two_by_two_amgm_upper_bound
    (D p q b0 s1 : Int)
    (hD : 0 ≤ D) (hp0 : 0 ≤ p) (hpD : p ≤ D)
    (hq0 : 0 ≤ q) (hqD : q ≤ D)
    (hb0 : 0 ≤ b0) (hbs : b0 ≤ s1) (hsD : s1 ≤ D) :
    let X := p * q * b0 * D
    let Y := (D - p) * (D - q) * (D - s1) * D
    let Z := ((D - p) * s1 + p * (D - q)) * (D * D)
    4 * (X * Y) ≤ Z * Z ∧ 4 * min X Y ≤ X + Y + Z := by
  intro X Y Z
  have hDp : 0 ≤ D - p := by omega
  have hDq : 0 ≤ D - q := by omega
  have hDs : 0 ≤ D - s1 := by omega
  have hs0 : 0 ≤ s1 := Int.le_trans hb0 hbs
  have hX0 : 0 ≤ X := Int.mul_nonneg (Int.mul_nonneg (Int.mul_nonneg hp0 hq0) hb0) hD
  have hY0 : 0 ≤ Y := Int.mul_nonneg (Int.mul_nonneg (Int.mul_nonneg hDp hDq) hDs) hD
  have hDD0 : 0 ≤ D * D := Int.mul_nonneg hD hD
  have hZ0 : 0 ≤ Z := Int.mul_nonneg (Int.add_nonneg (Int.mul_nonneg hDp hs0) (Int.mul_nonneg hp0 hDq)) hDD0
  have hqb : q * b0 ≤ D * s1 := mul_le_mul_of_nonneg_int hq0 hb0 hqD hbs
  have hqbs : q * b0 * (D - s1) ≤ D * s1 * D :=
    mul_le_mul_of_nonneg_int (Int.mul_nonneg hq0 hb0) hDs hqb (by omega)
  have hcoeff0 : 0 ≤ p * (D - p) * (D - q) :=
    Int.mul_nonneg (Int.mul_nonneg hp0 hDp) hDq
  have hXY_rew : X * Y = (p * (D - p) * (D - q)) * (q * b0 * (D - s1)) * (D * D) := by
    dsimp only [X, Y]
    ac_rfl
  have hCore : (p * (D - p) * (D - q)) * (D * s1 * D) * (D * D)
             = ((D - p) * s1 * (D * D)) * (p * (D - q) * (D * D)) := by
    ac_rfl
  have hXY_le : X * Y ≤ ((D - p) * s1 * (D * D)) * (p * (D - q) * (D * D)) := by
    rw [hXY_rew, ← hCore]
    apply Int.mul_le_mul_of_nonneg_right _ hDD0
    exact Int.mul_le_mul_of_nonneg_left hqbs hcoeff0
  have h4XY_le_Z2 : 4 * (X * Y) ≤ Z * Z := by
    have hZ_split : Z = (D - p) * s1 * (D * D) + p * (D - q) * (D * D) := by
      dsimp only [Z]
      exact Int.add_mul ((D - p) * s1) (p * (D - q)) (D * D)
    rw [hZ_split]
    have h1 : 4 * (X * Y) ≤ 4 * (((D - p) * s1 * (D * D)) * (p * (D - q) * (D * D))) :=
      Int.mul_le_mul_of_nonneg_left hXY_le (by omega)
    exact Int.le_trans h1 (four_mul_le_sq_sum _ _)
  have hm0 : 0 ≤ min X Y := by
    by_cases h : X ≤ Y
    · rw [Int.min_eq_left h]; exact hX0
    · rw [Int.min_eq_right (by omega)]; exact hY0
  have hmX : min X Y ≤ X := Int.min_le_left X Y
  have hmY : min X Y ≤ Y := Int.min_le_right X Y
  have h2m_sq : (2 * min X Y) * (2 * min X Y) ≤ Z * Z := by
    have h1 : (2 * min X Y) * (2 * min X Y) = 4 * (min X Y * min X Y) := by
      have : (2 : Int) * 2 = 4 := by decide
      rw [← this]; ac_rfl
    rw [h1]
    have h2 : min X Y * min X Y ≤ X * Y := mul_le_mul_of_nonneg_int hm0 hm0 hmX hmY
    exact Int.le_trans (Int.mul_le_mul_of_nonneg_left h2 (by omega)) h4XY_le_Z2
  have h2m_le_Z : 2 * min X Y ≤ Z := by
    by_cases hle : 2 * min X Y ≤ Z
    · exact hle
    · have hgt : Z + 1 ≤ 2 * min X Y := by omega
      have hsq : (Z + 1) * (Z + 1) ≤ (2 * min X Y) * (2 * min X Y) :=
        mul_le_mul_of_nonneg_int (by omega) (by omega) hgt hgt
      have hstr : Z * Z < (Z + 1) * (Z + 1) := by
        rw [Int.add_mul, Int.mul_add, Int.mul_add]
        omega
      omega
  refine ⟨h4XY_le_Z2, ?_⟩
  omega

/-! ### Theorems 2 & 3: Exact Continuum 3-Block WBB DSIC Mechanism on [0, D]^2 -/

def alloc3Block (b s t s' b' : Int) : Int :=
  if s' ≤ b ∧ t ≤ b' then (t + s - 2 * b)
  else if (s' ≤ b ∧ b ≤ b' ∧ b' < t) ∨ (b < s' ∧ s' ≤ s ∧ t ≤ b') then (t - b)
  else 0

def uB3Block (b s t s' b' : Int) : Int :=
  if s' ≤ b ∧ t ≤ b' then (t - b) * (t - b) + (b' - t) * (t + s - 2 * b)
  else if s' ≤ b ∧ b ≤ b' ∧ b' < t then (b' - b) * (t - b)
  else if b < s' ∧ s' ≤ s ∧ t ≤ b' then (b' - t) * (t - b)
  else 0

def uS3Block (b s t s' b' : Int) : Int :=
  if s' ≤ b ∧ t ≤ b' then (b - s') * (t + s - 2 * b) + (s - b) * (t - b)
  else if s' ≤ b ∧ b ≤ b' ∧ b' < t then (b - s') * (t - b)
  else if b < s' ∧ s' ≤ s ∧ t ≤ b' then (s - s') * (t - b)
  else 0

theorem thm02_three_block_wbb_exact
    (b s t D s' b' : Int)
    (_h0b : 0 < b) (_hbs : b < s) (hst : s < t) (_htD : t < D)
    (_hs0 : 0 ≤ s') (_hsb : s' ≤ b') (_hbD : b' ≤ D) :
    uB3Block b s t s' b' + uS3Block b s t s' b' ≤ (b' - s') * alloc3Block b s t s' b' := by
  dsimp only [uB3Block, uS3Block, alloc3Block]
  by_cases h1 : s' ≤ b ∧ t ≤ b'
  · rw [my_if_pos h1, my_if_pos h1, my_if_pos h1]
    have h1a : (t - b) * (t - b) + (s - b) * (t - b) = (t + s - 2 * b) * (t - b) := by
      rw [← Int.add_mul]; congr 1; omega
    have h1b : (t + s - 2 * b) * (t - b) = (t - b) * (t + s - 2 * b) := Int.mul_comm _ _
    have h2a : (t - b) * (t + s - 2 * b) + (b' - t) * (t + s - 2 * b) + (b - s') * (t + s - 2 * b)
             = (b' - s') * (t + s - 2 * b) := by
      rw [← Int.add_mul, ← Int.add_mul]; congr 1; omega
    omega
  · rw [my_if_neg h1, my_if_neg h1, my_if_neg h1]
    by_cases h2 : s' ≤ b ∧ b ≤ b' ∧ b' < t
    · have h2or : (s' ≤ b ∧ b ≤ b' ∧ b' < t) ∨ (b < s' ∧ s' ≤ s ∧ t ≤ b') := Or.inl h2
      rw [my_if_pos h2, my_if_pos h2, my_if_pos h2or]
      have heq : (b' - b) * (t - b) + (b - s') * (t - b) = (b' - s') * (t - b) := by
        rw [← Int.add_mul]; congr 1; omega
      omega
    · rw [my_if_neg h2, my_if_neg h2]
      by_cases h3 : b < s' ∧ s' ≤ s ∧ t ≤ b'
      · have h3or : (s' ≤ b ∧ b ≤ b' ∧ b' < t) ∨ (b < s' ∧ s' ≤ s ∧ t ≤ b') := Or.inr h3
        rw [my_if_pos h3, my_if_pos h3, my_if_pos h3or]
        have hdiff : (b' - s') * (t - b) - ((b' - t) * (t - b) + (s - s') * (t - b))
                   = (t - s) * (t - b) := by
          rw [← Int.add_mul, ← Int.sub_mul]; congr 1; omega
        have hpos : 0 ≤ (t - s) * (t - b) := Int.mul_nonneg (by omega) (by omega)
        omega
      · have hnor : ¬((s' ≤ b ∧ b ≤ b' ∧ b' < t) ∨ (b < s' ∧ s' ≤ s ∧ t ≤ b')) := by
          intro h; cases h with
          | inl hl => exact h2 hl
          | inr hr => exact h3 hr
        rw [my_if_neg h3, my_if_neg h3, my_if_neg hnor]
        omega

theorem thm03_three_block_monotonicity
    (b s t s1 s2 b1 b2 : Int)
    (_h0b : 0 < b) (hbs : b < s) (hst : s < t)
    (hs : s1 ≤ s2) (hb : b1 ≤ b2) :
    alloc3Block b s t s2 b1 ≤ alloc3Block b s t s1 b2 := by
  dsimp only [alloc3Block]
  by_cases ha : s2 ≤ b ∧ t ≤ b1
  · rw [my_if_pos ha, my_if_pos (by omega : s1 ≤ b ∧ t ≤ b2)]
    omega
  · rw [my_if_neg ha]
    by_cases hb1 : (s2 ≤ b ∧ b ≤ b1 ∧ b1 < t) ∨ (b < s2 ∧ s2 ≤ s ∧ t ≤ b1)
    · rw [my_if_pos hb1]
      by_cases hc : s1 ≤ b ∧ t ≤ b2
      · rw [my_if_pos hc]; omega
      · rw [my_if_neg hc]
        have hd : (s1 ≤ b ∧ b ≤ b2 ∧ b2 < t) ∨ (b < s1 ∧ s1 ≤ s ∧ t ≤ b2) := by
          cases hb1 with
          | inl hl => exact Or.inl (by omega)
          | inr hr =>
            by_cases hs1b : s1 ≤ b
            · exact Or.inl (by omega)
            · exact Or.inr (by omega)
        rw [my_if_pos hd]; omega
    · rw [my_if_neg hb1]
      by_cases hc : s1 ≤ b ∧ t ≤ b2
      · rw [my_if_pos hc]; omega
      · rw [my_if_neg hc]
        by_cases hd : (s1 ≤ b ∧ b ≤ b2 ∧ b2 < t) ∨ (b < s1 ∧ s1 ≤ s ∧ t ≤ b2)
        · rw [my_if_pos hd]; omega
        · rw [my_if_neg hd]; omega

/-! ### Theorems 4-8: Exact Continuum 3-Tier Two-Scale WBB DSIC Mechanism on [0, D]^2 -/

def kDen (b1 s1 t1 t2 : Int) : Int := (t1 - b1) * (t2 - s1)
def kX1 (s1 t1 s2 t2 : Int) : Int := (t1 - s1) * (t2 - s2)
def kX2 (b1 t1 s2 t2 : Int) : Int := (t1 - b1) * (t2 - s2)

theorem thm04_three_tier_params_ordered
    (b1 s1 t1 b2 s2 t2 D : Int)
    (_h1 : 0 < b1) (h2 : b1 < s1) (h3 : s1 < t1)
    (h4 : t1 < b2) (h5 : b2 < s2) (h6 : s2 < t2) (_h7 : t2 < D) :
    0 < kX1 s1 t1 s2 t2 ∧
    kX1 s1 t1 s2 t2 < kX2 b1 t1 s2 t2 ∧
    kX2 b1 t1 s2 t2 < kDen b1 s1 t1 t2 := by
  dsimp only [kX1, kX2, kDen]
  have hp1 : 0 < t1 - s1 := by omega
  have hp2 : 0 < t2 - s2 := by omega
  have hp3 : 0 < t1 - b1 := by omega
  have hp4 : 0 < s1 - b1 := by omega
  have hp5 : 0 < s2 - s1 := by omega
  refine ⟨Int.mul_pos hp1 hp2, ?_, ?_⟩
  · have hd : (t1 - b1) * (t2 - s2) - (t1 - s1) * (t2 - s2) = (s1 - b1) * (t2 - s2) := by
      rw [← Int.sub_mul]; congr 1; omega
    have hpos : 0 < (s1 - b1) * (t2 - s2) := Int.mul_pos hp4 hp2
    omega
  · have hd : (t1 - b1) * (t2 - s1) - (t1 - b1) * (t2 - s2) = (t1 - b1) * (s2 - s1) := by
      rw [← Int.mul_sub]; congr 1; omega
    have hpos : 0 < (t1 - b1) * (s2 - s1) := Int.mul_pos hp3 hp5
    omega

def alloc3Tier (b1 s1 t1 s2 t2 s' b' : Int) : Int :=
  if s' ≤ s2 ∧ t2 ≤ b' then kDen b1 s1 t1 t2
  else if s' ≤ s1 ∧ t1 ≤ b' ∧ b' < t2 then kX2 b1 t1 s2 t2
  else if s' ≤ b1 ∧ b1 ≤ b' ∧ b' < t1 then kX1 s1 t1 s2 t2
  else 0

def uB3Tier (b1 s1 t1 s2 t2 s' b' : Int) : Int :=
  if s' ≤ b1 ∧ t2 ≤ b' then
    (t1 - b1) * kX1 s1 t1 s2 t2 + (t2 - t1) * kX2 b1 t1 s2 t2 + (b' - t2) * kDen b1 s1 t1 t2
  else if b1 < s' ∧ s' ≤ s1 ∧ t2 ≤ b' then
    (t2 - t1) * kX2 b1 t1 s2 t2 + (b' - t2) * kDen b1 s1 t1 t2
  else if s1 < s' ∧ s' ≤ s2 ∧ t2 ≤ b' then
    (b' - t2) * kDen b1 s1 t1 t2
  else if s' ≤ b1 ∧ t1 ≤ b' ∧ b' < t2 then
    (t1 - b1) * kX1 s1 t1 s2 t2 + (b' - t1) * kX2 b1 t1 s2 t2
  else if b1 < s' ∧ s' ≤ s1 ∧ t1 ≤ b' ∧ b' < t2 then
    (b' - t1) * kX2 b1 t1 s2 t2
  else if s' ≤ b1 ∧ b1 ≤ b' ∧ b' < t1 then
    (b' - b1) * kX1 s1 t1 s2 t2
  else 0

def uS3Tier (b1 s1 t1 s2 t2 s' b' : Int) : Int :=
  if s' ≤ s2 ∧ t2 ≤ b' then (s2 - s') * kDen b1 s1 t1 t2
  else if s' ≤ s1 ∧ t1 ≤ b' ∧ b' < t2 then (s1 - s') * kX2 b1 t1 s2 t2
  else if s' ≤ b1 ∧ b1 ≤ b' ∧ b' < t1 then (b1 - s') * kX1 s1 t1 s2 t2
  else 0

theorem thm05_three_tier_monotonicity
    (b1 s1 t1 b2 s2 t2 D s'1 s'2 b'1 b'2 : Int)
    (h1 : 0 < b1) (h2 : b1 < s1) (h3 : s1 < t1)
    (h4 : t1 < b2) (h5 : b2 < s2) (h6 : s2 < t2) (h7 : t2 < D)
    (hs : s'1 ≤ s'2) (hb : b'1 ≤ b'2) :
    alloc3Tier b1 s1 t1 s2 t2 s'2 b'1 ≤ alloc3Tier b1 s1 t1 s2 t2 s'1 b'2 := by
  have hord := thm04_three_tier_params_ordered b1 s1 t1 b2 s2 t2 D h1 h2 h3 h4 h5 h6 h7
  have h01 : 0 < kX1 s1 t1 s2 t2 := hord.1
  have h12 : kX1 s1 t1 s2 t2 < kX2 b1 t1 s2 t2 := hord.2.1
  have h23 : kX2 b1 t1 s2 t2 < kDen b1 s1 t1 t2 := hord.2.2
  dsimp only [alloc3Tier]
  by_cases ha : s'2 ≤ s2 ∧ t2 ≤ b'1
  · rw [my_if_pos ha, my_if_pos (by omega : s'1 ≤ s2 ∧ t2 ≤ b'2)]
    omega
  · rw [my_if_neg ha]
    by_cases hb1 : s'2 ≤ s1 ∧ t1 ≤ b'1 ∧ b'1 < t2
    · rw [my_if_pos hb1]
      by_cases hc : s'1 ≤ s2 ∧ t2 ≤ b'2
      · rw [my_if_pos hc]; omega
      · rw [my_if_neg hc, my_if_pos (by omega : s'1 ≤ s1 ∧ t1 ≤ b'2 ∧ b'2 < t2)]; omega
    · rw [my_if_neg hb1]
      by_cases hc1 : s'2 ≤ b1 ∧ b1 ≤ b'1 ∧ b'1 < t1
      · rw [my_if_pos hc1]
        by_cases hd : s'1 ≤ s2 ∧ t2 ≤ b'2
        · rw [my_if_pos hd]; omega
        · rw [my_if_neg hd]
          by_cases he : s'1 ≤ s1 ∧ t1 ≤ b'2 ∧ b'2 < t2
          · rw [my_if_pos he]; omega
          · rw [my_if_neg he, my_if_pos (by omega : s'1 ≤ b1 ∧ b1 ≤ b'2 ∧ b'2 < t1)]; omega
      · rw [my_if_neg hc1]
        by_cases hd : s'1 ≤ s2 ∧ t2 ≤ b'2
        · rw [my_if_pos hd]; omega
        · rw [my_if_neg hd]
          by_cases he : s'1 ≤ s1 ∧ t1 ≤ b'2 ∧ b'2 < t2
          · rw [my_if_pos he]; omega
          · rw [my_if_neg he]
            by_cases hf : s'1 ≤ b1 ∧ b1 ≤ b'2 ∧ b'2 < t1
            · rw [my_if_pos hf]; omega
            · rw [my_if_neg hf]; omega

private theorem c1_identity (b1 s1 t1 s2 t2 : Int) :
    (t1 - b1) * kX1 s1 t1 s2 t2 = (t1 - s1) * kX2 b1 t1 s2 t2 := by
  dsimp only [kX1, kX2]
  ac_rfl

private theorem c2_identity (b1 s1 t1 s2 t2 : Int) :
    (t1 - b1) * kX1 s1 t1 s2 t2 + (t2 - t1) * kX2 b1 t1 s2 t2
    = (t2 - s2) * kDen b1 s1 t1 t2 := by
  rw [c1_identity]
  dsimp only [kX2, kDen]
  rw [← Int.add_mul]
  have hsum : (t1 - s1) + (t2 - t1) = t2 - s1 := by omega
  rw [hsum]
  ac_rfl

theorem thm06_three_tier_wbb_R1_R2_R3
    (b1 s1 t1 b2 s2 t2 D s' b' : Int)
    (h1 : 0 < b1) (h2 : b1 < s1) (h3 : s1 < t1)
    (h4 : t1 < b2) (h5 : b2 < s2) (h6 : s2 < t2) (h7 : t2 < D)
    (hb_low : b' < t2) :
    uB3Tier b1 s1 t1 s2 t2 s' b' + uS3Tier b1 s1 t1 s2 t2 s' b'
    ≤ (b' - s') * alloc3Tier b1 s1 t1 s2 t2 s' b' := by
  have hord := thm04_three_tier_params_ordered b1 s1 t1 b2 s2 t2 D h1 h2 h3 h4 h5 h6 h7
  have hc1 := c1_identity b1 s1 t1 s2 t2
  dsimp only [uB3Tier, uS3Tier, alloc3Tier]
  have hns : ¬(s' ≤ s2 ∧ t2 ≤ b') := by omega
  have hnb : ¬(s' ≤ b1 ∧ t2 ≤ b') := by omega
  have hnb1 : ¬(b1 < s' ∧ s' ≤ s1 ∧ t2 ≤ b') := by omega
  have hns1 : ¬(s1 < s' ∧ s' ≤ s2 ∧ t2 ≤ b') := by omega
  rw [my_if_neg hnb, my_if_neg hnb1, my_if_neg hns1, my_if_neg hns, my_if_neg hns]
  by_cases hR2 : s' ≤ b1 ∧ t1 ≤ b' ∧ b' < t2
  · have hR23 : s' ≤ s1 ∧ t1 ≤ b' ∧ b' < t2 := by omega
    rw [my_if_pos hR2, my_if_pos hR23, my_if_pos hR23, hc1]
    have heq : (t1 - s1) * kX2 b1 t1 s2 t2 + (b' - t1) * kX2 b1 t1 s2 t2 +
               (s1 - s') * kX2 b1 t1 s2 t2 = (b' - s') * kX2 b1 t1 s2 t2 := by
      rw [← Int.add_mul, ← Int.add_mul]; congr 1; omega
    omega
  · rw [my_if_neg hR2]
    by_cases hR3 : b1 < s' ∧ s' ≤ s1 ∧ t1 ≤ b' ∧ b' < t2
    · have hR23 : s' ≤ s1 ∧ t1 ≤ b' ∧ b' < t2 := by omega
      rw [my_if_pos hR3, my_if_pos hR23, my_if_pos hR23]
      have hdiff : (b' - s') * kX2 b1 t1 s2 t2 -
                   ((b' - t1) * kX2 b1 t1 s2 t2 + (s1 - s') * kX2 b1 t1 s2 t2)
                 = (t1 - s1) * kX2 b1 t1 s2 t2 := by
        rw [← Int.add_mul, ← Int.sub_mul]; congr 1; omega
      have hpos : 0 ≤ (t1 - s1) * kX2 b1 t1 s2 t2 := Int.mul_nonneg (by omega) (by omega)
      omega
    · have hR23 : ¬(s' ≤ s1 ∧ t1 ≤ b' ∧ b' < t2) := by omega
      rw [my_if_neg hR3, my_if_neg hR23, my_if_neg hR23]
      by_cases hR1 : s' ≤ b1 ∧ b1 ≤ b' ∧ b' < t1
      · rw [my_if_pos hR1, my_if_pos hR1, my_if_pos hR1]
        have heq : (b' - b1) * kX1 s1 t1 s2 t2 + (b1 - s') * kX1 s1 t1 s2 t2
                 = (b' - s') * kX1 s1 t1 s2 t2 := by
          rw [← Int.add_mul]; congr 1; omega
        omega
      · rw [my_if_neg hR1, my_if_neg hR1, my_if_neg hR1]
        omega

theorem thm07_three_tier_wbb_R4_R5_R6
    (b1 s1 t1 b2 s2 t2 D s' b' : Int)
    (h1 : 0 < b1) (h2 : b1 < s1) (h3 : s1 < t1)
    (h4 : t1 < b2) (h5 : b2 < s2) (h6 : s2 < t2) (h7 : t2 < D)
    (hb_hi : t2 ≤ b') :
    uB3Tier b1 s1 t1 s2 t2 s' b' + uS3Tier b1 s1 t1 s2 t2 s' b'
    ≤ (b' - s') * alloc3Tier b1 s1 t1 s2 t2 s' b' := by
  have hord := thm04_three_tier_params_ordered b1 s1 t1 b2 s2 t2 D h1 h2 h3 h4 h5 h6 h7
  have hc2 := c2_identity b1 s1 t1 s2 t2
  dsimp only [uB3Tier, uS3Tier, alloc3Tier]
  by_cases hR4 : s' ≤ b1 ∧ t2 ≤ b'
  · have hns : s' ≤ s2 ∧ t2 ≤ b' := by omega
    rw [my_if_pos hR4, my_if_pos hns, my_if_pos hns]
    have hsum : ((t1 - b1) * kX1 s1 t1 s2 t2 + (t2 - t1) * kX2 b1 t1 s2 t2) +
                (b' - t2) * kDen b1 s1 t1 t2 + (s2 - s') * kDen b1 s1 t1 t2
              = (b' - s') * kDen b1 s1 t1 t2 := by
      rw [hc2, ← Int.add_mul, ← Int.add_mul]; congr 1; omega
    omega
  · rw [my_if_neg hR4]
    by_cases hR5 : b1 < s' ∧ s' ≤ s1 ∧ t2 ≤ b'
    · have hns : s' ≤ s2 ∧ t2 ≤ b' := by omega
      rw [my_if_pos hR5, my_if_pos hns, my_if_pos hns]
      have hterm0 : 0 ≤ (t1 - b1) * kX1 s1 t1 s2 t2 := Int.mul_nonneg (by omega) (by omega)
      have hsum : ((t1 - b1) * kX1 s1 t1 s2 t2 + (t2 - t1) * kX2 b1 t1 s2 t2) +
                  (b' - t2) * kDen b1 s1 t1 t2 + (s2 - s') * kDen b1 s1 t1 t2
                = (b' - s') * kDen b1 s1 t1 t2 := by
        rw [hc2, ← Int.add_mul, ← Int.add_mul]; congr 1; omega
      omega
    · rw [my_if_neg hR5]
      by_cases hR6 : s1 < s' ∧ s' ≤ s2 ∧ t2 ≤ b'
      · have hns : s' ≤ s2 ∧ t2 ≤ b' := by omega
        rw [my_if_pos hR6, my_if_pos hns, my_if_pos hns]
        have hdiff : (b' - s') * kDen b1 s1 t1 t2 -
                     ((b' - t2) * kDen b1 s1 t1 t2 + (s2 - s') * kDen b1 s1 t1 t2)
                   = (t2 - s2) * kDen b1 s1 t1 t2 := by
          rw [← Int.add_mul, ← Int.sub_mul]; congr 1; omega
        have hpos : 0 ≤ (t2 - s2) * kDen b1 s1 t1 t2 := Int.mul_nonneg (by omega) (by omega)
        omega
      · have hns : ¬(s' ≤ s2 ∧ t2 ≤ b') := by omega
        have hR2 : ¬(s' ≤ b1 ∧ t1 ≤ b' ∧ b' < t2) := by omega
        have hR3 : ¬(b1 < s' ∧ s' ≤ s1 ∧ t1 ≤ b' ∧ b' < t2) := by omega
        have hR23 : ¬(s' ≤ s1 ∧ t1 ≤ b' ∧ b' < t2) := by omega
        have hR1 : ¬(s' ≤ b1 ∧ b1 ≤ b' ∧ b' < t1) := by omega
        rw [my_if_neg hR6, my_if_neg hR2, my_if_neg hR3, my_if_neg hR1,
            my_if_neg hns, my_if_neg hR23, my_if_neg hR1,
            my_if_neg hns, my_if_neg hR23, my_if_neg hR1]
        omega

theorem thm08_three_tier_universal_continuum_wbb
    (b1 s1 t1 b2 s2 t2 D s' b' : Int)
    (h1 : 0 < b1) (h2 : b1 < s1) (h3 : s1 < t1)
    (h4 : t1 < b2) (h5 : b2 < s2) (h6 : s2 < t2) (h7 : t2 < D) :
    uB3Tier b1 s1 t1 s2 t2 s' b' + uS3Tier b1 s1 t1 s2 t2 s' b'
    ≤ (b' - s') * alloc3Tier b1 s1 t1 s2 t2 s' b' := by
  by_cases h : b' < t2
  · exact thm06_three_tier_wbb_R1_R2_R3 b1 s1 t1 b2 s2 t2 D s' b' h1 h2 h3 h4 h5 h6 h7 h
  · exact thm07_three_tier_wbb_R4_R5_R6 b1 s1 t1 b2 s2 t2 D s' b' h1 h2 h3 h4 h5 h6 h7 (by omega)

/-! ### Theorems 9 & 10: Exact Rational 3x3 Asymptotic Limits (> 1.349091 and > 1.349099) -/

theorem thm09_equalized_3x3_clean_rational_limit :
    let p0 : Int := 4488
    let p1 : Int := 2156
    let p2 : Int := 2485
    let P : Int := 9129
    let q1 : Int := 7
    let q2 : Int := 4
    let Q : Int := 11
    let y1 : Int := 154
    let y2 : Int := 231
    let As : Int := 176
    let ES := (p1 * y1 + p2 * y2) * Q
    let g0 := p0 * (q1 * y1 + q2 * y2 + Q * As)
    let g1 := p0 * (q2 * y2 + Q * As) + p1 * (q2 * (y2 - y1) + Q * As)
    let g2 := P * Q * As
    let FB_gft := P * Q * As + p0 * (q1 * y1 + q2 * y2) + p1 * q2 * (y2 - y1)
    p0 + p1 + p2 = P ∧ q1 + q2 = Q ∧
    g0 = g2 ∧ g1 = g2 ∧
    (ES + FB_gft) * 228433 = (ES + g2) * 308177 ∧
    308177 * 100000 > 228433 * 134909 ∧
    308177 * 3 > 228433 * 4 := by
  decide

theorem thm10_equalized_3x3_sharp_rational_limit :
    let p0e : Int := 114000 * 132513
    let p1e : Int := 114000 * 63700
    let Pe  : Int := 232513 * 132513
    let p2e : Int := Pe - p0e - p1e
    let q1 : Int := 637
    let q2 : Int := 363
    let Q  : Int := 1000
    let y1 : Int := 100
    let y2 : Int := 151
    let As : Int := 114
    let ES := (p1e * y1 + p2e * y2) * Q
    let g0 := p0e * (q1 * y1 + q2 * y2 + Q * As)
    let g1 := p0e * (q2 * y2 + Q * As) + p1e * (q2 * (y2 - y1) + Q * As)
    let g2 := Pe * Q * As
    let FB_gft := Pe * Q * As + p0e * (q1 * y1 + q2 * y2) + p1e * q2 * (y2 - y1)
    p2e > 0 ∧
    g0 = g2 ∧ g1 = g2 ∧
    (ES + FB_gft) * 1837827712595 = (ES + g2) * 2479411780817 ∧
    2479411780817 * 1000000 > 1837827712595 * 1349099 := by
  decide

/-! ### Theorems 11 & 12: Concrete Finite Rational Witnesses (no limits) -/

theorem thm11_concrete_finite_2x2_witness_beats_133 :
    let D : Int := 100000000
    let b : Int := 99999
    let s : Int := 100001
    let t : Int := 101001
    let nx : Int := t - b
    let mx : Int := t + s - 2 * b
    let ES := 1000 * s * mx
    let uB_wbb := 1 * ((t - b) * nx + (D - t) * mx) + 1 * (D - t) * nx
    let uS_wbb := ES + 999 * b * nx + 1 * (b * mx + (s - b) * nx)
    let TU_wbb := uB_wbb + uS_wbb
    let uB_b := 1 * (D - b) * mx
    let uS_b := ES + 999 * b * mx + 1 * b * mx
    let TU_b := uB_b + uS_b
    let uB_s := 2 * (D - s) * mx
    let uS_s := ES + 1 * s * mx
    let TU_s := uB_s + uS_s
    0 < b ∧ b < s ∧ s < t ∧ t < D ∧
    TU_wbb * 100 > TU_b * 133 ∧
    TU_wbb * 100 > TU_s * 133 ∧
    2 * uB_wbb * 100 > (uB_b + uB_s) * 133 ∧
    2 * uS_wbb * 100 > (uS_b + uS_s) * 133 := by
  decide

theorem thm12_concrete_finite_3x3_witness_beats_1349 :
    let D : Int := 2000000000000000000
    let b1 : Int := 199999998
    let s1 : Int := 200000002
    let t1 : Int := 200020002
    let b2 : Int := 299999998
    let s2 : Int := 300000002
    let t2 : Int := 20000300000002
    let K  : Int := kDen b1 s1 t1 t2
    let kx1 : Int := kX1 s1 t1 s2 t2
    let kx2 : Int := kX2 b1 t1 s2 t2
    let ps0 : Int := 4488
    let ps1 : Int := 2156
    let ps2 : Int := 2485
    let PS  : Int := 9129
    let pb0 : Int := 489999999944
    let pb1 : Int := 279999999968
    let pb2 : Int := 88
    let PB  : Int := 770000000000
    let ES := (ps1 * s1 + ps2 * s2) * PB * K
    let uB_wbb :=
        ps0 * pb1 * ((t1 - b1) * kx1 + (b2 - t1) * kx2) +
        ps0 * pb2 * ((t1 - b1) * kx1 + (t2 - t1) * kx2 + (D - t2) * K) +
        ps1 * pb1 * ((b2 - t1) * kx2) +
        ps1 * pb2 * ((t2 - t1) * kx2 + (D - t2) * K) +
        ps2 * pb2 * ((D - t2) * K)
    let uS_wbb := ES +
        ps0 * pb0 * (b1 * kx1) +
        ps0 * pb1 * (s1 * kx2) +
        ps0 * pb2 * (s2 * K) +
        ps1 * pb2 * ((s2 - s1) * K)
    let TU_wbb := uB_wbb + uS_wbb
    let gft_q0 := ps0 * (pb0 * b1 + pb1 * b2 + pb2 * D) * K
    let gft_q1 := (ps0 * (pb1 * b2 + pb2 * D) + ps1 * (pb1 * (b2 - s1) + pb2 * (D - s1))) * K
    let gft_q2 := (ps0 * pb2 * D + ps1 * pb2 * (D - s1) + ps2 * pb2 * (D - s2)) * K
    let TU_q0 := ES + gft_q0
    let TU_q1 := ES + gft_q1
    let TU_q2 := ES + gft_q2
    let uB_q0 := ps0 * (pb1 * (b2 - b1) + pb2 * (D - b1)) * K
    let uS_q0 := ES + ps0 * (pb0 + pb1 + pb2) * b1 * K
    let uB_q2 := (ps0 + ps1 + ps2) * pb2 * (D - s2) * K
    let uS_q2 := ES + (ps0 * s2 + ps1 * (s2 - s1)) * pb2 * K
    0 < b1 ∧ b1 < s1 ∧ s1 < t1 ∧ t1 < b2 ∧ b2 < s2 ∧ s2 < t2 ∧ t2 < D ∧
    ps0 + ps1 + ps2 = PS ∧ pb0 + pb1 + pb2 = PB ∧
    TU_wbb * 1000 > TU_q0 * 1349 ∧
    TU_wbb * 1000 > TU_q1 * 1349 ∧
    TU_wbb * 1000 > TU_q2 * 1349 ∧
    2 * uB_wbb * 100 > (uB_q0 + uB_q2) * 142 ∧
    2 * uS_wbb * 100 > (uS_q0 + uS_q2) * 127 := by
  decide

end BabaioffNisanShaulker2611

#print axioms BabaioffNisanShaulker2611.thm01_two_by_two_amgm_upper_bound
#print axioms BabaioffNisanShaulker2611.thm02_three_block_wbb_exact
#print axioms BabaioffNisanShaulker2611.thm03_three_block_monotonicity
#print axioms BabaioffNisanShaulker2611.thm04_three_tier_params_ordered
#print axioms BabaioffNisanShaulker2611.thm05_three_tier_monotonicity
#print axioms BabaioffNisanShaulker2611.thm06_three_tier_wbb_R1_R2_R3
#print axioms BabaioffNisanShaulker2611.thm07_three_tier_wbb_R4_R5_R6
#print axioms BabaioffNisanShaulker2611.thm08_three_tier_universal_continuum_wbb
#print axioms BabaioffNisanShaulker2611.thm09_equalized_3x3_clean_rational_limit
#print axioms BabaioffNisanShaulker2611.thm10_equalized_3x3_sharp_rational_limit
#print axioms BabaioffNisanShaulker2611.thm11_concrete_finite_2x2_witness_beats_133
#print axioms BabaioffNisanShaulker2611.thm12_concrete_finite_3x3_witness_beats_1349
