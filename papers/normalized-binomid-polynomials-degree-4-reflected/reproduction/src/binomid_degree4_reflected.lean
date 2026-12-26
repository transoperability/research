/-
Lean 4.35.0, no imports.
Integer lemmas for "Polynomial binomid sequences of degree four and reflected binomid
polynomials of degree at most seven" (setting: S. Voloshyn, arXiv:2612.32680v1;
D. B. Shapiro, Integers 23 (2023), A57, Open Problem 27).

Scope: this file does not define a binomid polynomial, does not build a carry graph for any of
the listed polynomials and does not state the classification. It proves a telescoping lemma
for weighted paths (T01, T02), closure under products (T03), small lemmas on reflected factors
(T04-T06), two reflection identities (T07, T08) and finite evaluations (T09, T10).
T11 checks the hypotheses of T01 and T02 on a two-state toy relation.
T06 uses Classical.choice; the other theorems use at most propext and Quot.sound.
-/

namespace BinomidDegreeFour

/-- A finite directed path of weighted transitions in a carry-defect automaton. -/
inductive WPath {S : Type} (step : S → S → Int → Prop) : S → S → Int → Prop where
  | nil (s : S) : WPath step s s 0
  | cons {u v z : S} {w1 w2 : Int} :
      step u v w1 → WPath step v z w2 → WPath step u z (w1 + w2)

/-- T01 (potential inequality along paths):
    For any state space S, transition relation step, and integer potential phi,
    if phi(u) + w >= phi(v) on every transition step u v w, then for EVERY
    finite path of arbitrary length from u to z with total weight W,
    phi(u) + W >= phi(z). -/
theorem T01_potential_path_invariant
    {S : Type} {step : S → S → Int → Prop} (phi : S → Int)
    (hstep : ∀ u v w, step u v w → phi v ≤ phi u + w)
    {u z : S} {W : Int} (hp : WPath step u z W) :
    phi z ≤ phi u + W := by
  induction hp with
  | nil s => omega
  | cons h1 _ ih =>
    have hstep1 := hstep _ _ _ h1
    omega

/-- T02 (nonnegative total weight):
    If phi(start) = 0, phi(u) + w >= phi(v) on every transition, and phi(term) >= 0,
    then EVERY finite path from start to term has total weight >= 0. -/
theorem T02_automaton_terminal_nonneg
    {S : Type} {step : S → S → Int → Prop} (phi : S → Int)
    (hstep : ∀ u v w, step u v w → phi v ≤ phi u + w)
    {s0 t : S} {W : Int}
    (h0 : phi s0 = 0) (ht : 0 ≤ phi t) (hp : WPath step s0 t W) :
    0 ≤ W := by
  have h := T01_potential_path_invariant phi hstep hp
  omega

/-- T03 (Binomid Product Closure Theorem):
    If two integer sequences of prefix products d1, d2 satisfy binomid divisibility
    d1(i) * d1(j) ∣ d1(i+j) and d2(i) * d2(j) ∣ d2(i+j), then their pointwise product
    d(n) = d1(n) * d2(n) satisfies d(i) * d(j) ∣ d(i+j) for all i, j : Nat. -/
theorem T03_binomid_product_closure
    (d1 d2 : Nat → Int)
    (h1 : ∀ i j : Nat, ∃ q : Int, d1 (i + j) = (d1 i * d1 j) * q)
    (h2 : ∀ i j : Nat, ∃ q : Int, d2 (i + j) = (d2 i * d2 j) * q) :
    ∀ i j : Nat, ∃ q : Int, d1 (i + j) * d2 (i + j) = ((d1 i * d2 i) * (d1 j * d2 j)) * q := by
  intro i j
  rcases h1 i j with ⟨q1, hq1⟩
  rcases h2 i j with ⟨q2, hq2⟩
  refine ⟨q1 * q2, ?_⟩
  rw [hq1, hq2]
  have mul_assoc4 : ∀ a b c d e f : Int, (a * b * c) * (d * e * f) = ((a * d) * (b * e)) * (c * f) := by
    intro a b c d e f
    simp only [Int.mul_assoc]
    have hbc : b * (c * (d * (e * f))) = d * (b * (e * (c * f))) := by
      have h1' : c * (d * (e * f)) = d * (e * (c * f)) := by
        rw [← Int.mul_assoc, Int.mul_comm c d, Int.mul_assoc]
        rw [← Int.mul_assoc c e f, Int.mul_comm c e, Int.mul_assoc]
      rw [h1']
      rw [← Int.mul_assoc, Int.mul_comm b d, Int.mul_assoc]
    rw [hbc]
  exact mul_assoc4 (d1 i) (d1 j) q1 (d2 i) (d2 j) q2

/-- T04 (Reflected Slope-1 Restriction):
    In any reflected binomid polynomial T(-1-x) = (-1)^p T(x), any linear factor x + b
    with no positive integer root (b >= 0) has reflected partner x + (1 - b) also with
    no positive integer root (1 - b >= 0), so b = 0 or b = 1. -/
theorem T04_reflected_slope1_restriction :
    ∀ b : Int, 0 ≤ b → 0 ≤ 1 - b → b = 0 ∨ b = 1 := by
  intro b h1 h2
  omega

/-- T05 (Reflected Self-Partner Root Uniqueness):
    For primitive linear factor a*x + b (a >= 1, coprime a and |b|), its reflected partner
    a*x + (a - b) coincides with a*x + b iff a = 2 and b = 1 (root -1/2). -/
theorem T05_reflected_self_partner_unique :
    ∀ a : Nat, ∀ b : Int, 1 ≤ a → b = (a : Int) - b →
      (∀ d : Nat, d ∣ a → d ∣ b.natAbs → d = 1) →
      a = 2 ∧ b = 1 := by
  intro a b ha hsym hcop
  cases b with
  | ofNat n =>
    change (n : Int) = (a : Int) - (n : Int) at hsym
    have ha_eq : a = 2 * n := by omega
    have hd1 : n ∣ a := ⟨2, by rw [ha_eq, Nat.mul_comm]⟩
    have hd2 : n ∣ n := ⟨1, by rw [Nat.mul_one]⟩
    have hm1 : n = 1 := hcop n hd1 hd2
    subst hm1
    exact ⟨by omega, rfl⟩
  | negSucc n =>
    change -((n : Int) + 1) = (a : Int) - (-((n : Int) + 1)) at hsym
    omega

/-- T06 (degree-4 reflected candidates): slope at most 2, a factor pair (a x + b)(a x + a - b)
    with b <= a - b and norm dividing 12 must be x (x + 1). -/
theorem T06_degree4_reflected_unique :
    ∀ a : Nat, ∀ b : Int,
      (a = 1 ∨ a = 2) →
      b ≤ (a : Int) - b →
      (a = 1 → 0 ≤ b) →
      (∀ d : Nat, d ∣ a → d ∣ b.natAbs → d = 1) →
      ((a : Int) + b) * (2 * (a : Int) - b) ≠ 0 →
      (((a : Int) + b) * (2 * (a : Int) - b)) ∣ 12 →
      a = 1 ∧ b = 0 := by
  intro a b ha hle ha1 hcop hne hdiv
  rcases ha with rfl | rfl
  · omega
  · exfalso
    have hsimp : ((2 : Nat) : Int) = 2 := rfl
    rw [hsimp] at hle hne hdiv
    have h22 : (2 : Int) * 2 = 4 := rfl
    rw [h22] at hne hdiv
    have hb_le : b ≤ 1 := by omega
    have hb_ge : -3 ≤ b := by
      if hge : -3 ≤ b then
        exact hge
      else
        exfalso
        have ht1 : (2 + b) * (4 - b - 8) ≤ 0 :=
          Int.mul_nonpos_of_nonpos_of_nonneg (by omega) (by omega)
        have hident : (2 + b) * (4 - b) = (2 + b) * (4 - b - 8) + (2 + b) * 8 := by
          rw [← Int.mul_add]
          have : (4 - b - 8) + 8 = 4 - b := by omega
          rw [this]
        have hneg : (2 + b) * (4 - b) ≤ -16 := by omega
        rcases hdiv with ⟨q, hq⟩
        generalize (2 + b) * (4 - b) = X at hneg hq
        if hq0 : q = 0 then
          rw [hq0, Int.mul_zero] at hq; omega
        else if hqp : 1 ≤ q then
          have h1 : X * (q - 1) ≤ 0 :=
            Int.mul_nonpos_of_nonpos_of_nonneg (by omega) (by omega)
          have h2 : X * q = X * (q - 1) + X := by
            rw [Int.mul_sub, Int.mul_one]; omega
          omega
        else
          have hqn : q ≤ -1 := by omega
          have h1 : X * (-q - 1) ≤ 0 :=
            Int.mul_nonpos_of_nonpos_of_nonneg (by omega) (by omega)
          have h2 : X * q = -(X * (-q - 1) + X) := by
            rw [Int.mul_sub, Int.mul_one, Int.mul_neg]; omega
          omega
    have hcases : b = -3 ∨ b = -2 ∨ b = -1 ∨ b = 0 ∨ b = 1 := by omega
    rcases hcases with rfl | rfl | rfl | rfl | rfl
    · rcases hdiv with ⟨q, hq⟩; omega
    · have h21 : (2 : Nat) = 1 := hcop 2 ⟨1, rfl⟩ ⟨1, rfl⟩
      exact absurd h21 (by decide)
    · rcases hdiv with ⟨q, hq⟩; omega
    · have h21 : (2 : Nat) = 1 := hcop 2 ⟨1, rfl⟩ ⟨0, rfl⟩
      exact absurd h21 (by decide)
    · rcases hdiv with ⟨q, hq⟩; omega

/-- T07 (Reflection Identity for Indecomposable Septic R_{7,2}):
    For all integers x, P_{7,2}(-1 - x) = -P_{7,2}(x) where
    P_{7,2}(x) = x^2 (x+1)^2 (2x-1) (2x+1) (2x+3), and P_{7,2}(1) = 60. -/
def P72 (x : Int) : Int :=
  x * x * (x + 1) * (x + 1) * (2 * x - 1) * (2 * x + 1) * (2 * x + 3)

theorem T07_R72_reflection_and_norm :
    (∀ x : Int, P72 (-1 - x) = -P72 x) ∧ P72 1 = 60 := by
  constructor
  · intro x
    unfold P72
    have h1 : (-1 - x) * (-1 - x) = (x + 1) * (x + 1) := by
      have : -1 - x = -(x + 1) := by omega
      rw [this, Int.neg_mul_neg]
    have h2 : (-1 - x + 1) = -x := by omega
    have h3 : 2 * (-1 - x) - 1 = -(2 * x + 3) := by omega
    have h4 : 2 * (-1 - x) + 1 = -(2 * x + 1) := by omega
    have h5 : 2 * (-1 - x) + 3 = -(2 * x - 1) := by omega
    rw [h1, h2, h3, h4, h5]
    simp only [Int.mul_neg, Int.neg_mul, Int.neg_neg]
    simp only [Int.mul_assoc]
    have hc1 : (x + 1) * ((x + 1) * (x * (x * ((2 * x + 3) * ((2 * x + 1) * (2 * x - 1)))))) =
               x * (x * ((x + 1) * ((x + 1) * ((2 * x - 1) * ((2 * x + 1) * (2 * x + 3)))))) := by
      have a1 : (2 * x + 3) * ((2 * x + 1) * (2 * x - 1)) = (2 * x - 1) * ((2 * x + 1) * (2 * x + 3)) := by
        rw [Int.mul_comm (2 * x + 1) (2 * x - 1), ← Int.mul_assoc, Int.mul_comm (2 * x + 3) (2 * x - 1),
            Int.mul_assoc, Int.mul_comm (2 * x + 3) (2 * x + 1)]
      rw [a1]
      generalize ((2 * x - 1) * ((2 * x + 1) * (2 * x + 3))) = Z
      rw [← Int.mul_assoc (x + 1) (x + 1), ← Int.mul_assoc x x,
          ← Int.mul_assoc ((x + 1) * (x + 1)) (x * x) Z,
          Int.mul_comm ((x + 1) * (x + 1)) (x * x),
          Int.mul_assoc (x * x) ((x + 1) * (x + 1)) Z,
          Int.mul_assoc x x, Int.mul_assoc (x + 1) (x + 1)]
    rw [hc1]
  · decide

/-- T08 (Reflection Identity for Indecomposable Septic R_{7,3}):
    For all integers x, P_{7,3}(-1 - x) = -P_{7,3}(x) where
    P_{7,3}(x) = x^2 (x+1)^2 (2x+1) (3x+1) (3x+2), and P_{7,3}(1) = 240. -/
def P73 (x : Int) : Int :=
  x * x * (x + 1) * (x + 1) * (2 * x + 1) * (3 * x + 1) * (3 * x + 2)

theorem T08_R73_reflection_and_norm :
    (∀ x : Int, P73 (-1 - x) = -P73 x) ∧ P73 1 = 240 := by
  constructor
  · intro x
    unfold P73
    have h1 : (-1 - x) * (-1 - x) = (x + 1) * (x + 1) := by
      have : -1 - x = -(x + 1) := by omega
      rw [this, Int.neg_mul_neg]
    have h2 : (-1 - x + 1) = -x := by omega
    have h3 : 2 * (-1 - x) + 1 = -(2 * x + 1) := by omega
    have h4 : 3 * (-1 - x) + 1 = -(3 * x + 2) := by omega
    have h5 : 3 * (-1 - x) + 2 = -(3 * x + 1) := by omega
    rw [h1, h2, h3, h4, h5]
    simp only [Int.mul_neg, Int.neg_mul, Int.neg_neg]
    simp only [Int.mul_assoc]
    have hc1 : (x + 1) * ((x + 1) * (x * (x * ((2 * x + 1) * ((3 * x + 2) * (3 * x + 1)))))) =
               x * (x * ((x + 1) * ((x + 1) * ((2 * x + 1) * ((3 * x + 1) * (3 * x + 2)))))) := by
      rw [Int.mul_comm (3 * x + 2) (3 * x + 1)]
      generalize ((2 * x + 1) * ((3 * x + 1) * (3 * x + 2))) = Z
      rw [← Int.mul_assoc (x + 1) (x + 1), ← Int.mul_assoc x x,
          ← Int.mul_assoc ((x + 1) * (x + 1)) (x * x) Z,
          Int.mul_comm ((x + 1) * (x + 1)) (x * x),
          Int.mul_assoc (x * x) ((x + 1) * (x + 1)) Z,
          Int.mul_assoc x x, Int.mul_assoc (x + 1) (x + 1)]
    rw [hc1]
  · decide

/-- T09 (Explicit Normalization and Initial Values for the 4 Double-Zero Indecomposable Quartics):
    Verifies T(1) = 1 and T(2), T(3) for #7, #11, #12, #16. -/
theorem T09_four_double_zero_indec_quartics :
    -- #7: x^2(x+1)(2x-5)/(-6)
    (1*1*2*(-3) = -6 ∧ 2*2*3*(-1) = 2 * (-6) ∧ 3*3*4*1 = (-6) * (-6)) ∧
    -- #11: x^2(x+2)(2x-1)/3
    (1*1*3*1 = 3 ∧ 2*2*4*3 = 16 * 3 ∧ 3*3*5*5 = 75 * 3) ∧
    -- #12: x^2(2x-5)(2x-1)/(-3)
    (1*1*(-3)*1 = -3 ∧ 2*2*(-1)*3 = 4 * (-3) ∧ 3*3*1*5 = (-15) * (-3)) ∧
    -- #16: x^2(2x-1)(2x+1)/3
    (1*1*1*3 = 3 ∧ 2*2*3*5 = 20 * 3 ∧ 3*3*5*7 = 105 * 3) := by
  decide

/-- T10 (Explicit Non-Binomid Witnesses for Degree-5 Quotients Q_{7,2} and Q_{7,3}):
    Proves directly that D_{Q7,2}(4,4) and D_{Q7,3}(2,2) are NOT integers
    (establishing full-monoid indecomposability of R_{7,2} and R_{7,3} given degree 2..4 lists). -/
def Q72 (k : Int) : Int := (k * (k + 1) * (2 * k - 1) * (2 * k + 1) * (2 * k + 3)) / 30
def Q73 (k : Int) : Int := (k * (k + 1) * (2 * k + 1) * (3 * k + 1) * (3 * k + 2)) / 120

theorem T10_quotients_fail_binomid_integrality :
    -- Q7,2: d_8 / (d_4)^2 is not an integer (the denominator is 7)
    (Q72 1 * Q72 2 * Q72 3 * Q72 4 * Q72 5 * Q72 6 * Q72 7 * Q72 8) %
      ((Q72 1 * Q72 2 * Q72 3 * Q72 4) * (Q72 1 * Q72 2 * Q72 3 * Q72 4)) ≠ 0 ∧
    -- Q7,3: d_4 / (d_2)^2 is not an integer (the denominator is 2)
    (Q73 1 * Q73 2 * Q73 3 * Q73 4) %
      ((Q73 1 * Q73 2) * (Q73 1 * Q73 2)) ≠ 0 := by
  decide

/-- T11 (the hypotheses of T01 and T02 are satisfiable):
    Exhibits a two-state toy relation
    satisfying all hypotheses of T01 and T02 with explicit potential phi(0) = 0, phi(1) = 0. -/
theorem T11_potential_theorem_nonvacuous :
    let step : Bool → Bool → Int → Prop := fun u v w =>
      (u = false ∧ v = false ∧ w = 0) ∨
      (u = false ∧ v = true ∧ w = 1) ∨
      (u = true ∧ v = false ∧ w = 0) ∨
      (u = true ∧ v = true ∧ w = 1)
    let phi : Bool → Int := fun _ => 0
    (∀ u v w, step u v w → phi v ≤ phi u + w) ∧ phi false = 0 ∧ 0 ≤ phi false := by
  dsimp only
  refine ⟨?_, rfl, by omega⟩
  intro u v w h
  rcases h with ⟨_, _, rfl⟩ | ⟨_, _, rfl⟩ | ⟨_, _, rfl⟩ | ⟨_, _, rfl⟩ <;> omega

end BinomidDegreeFour

#print axioms BinomidDegreeFour.T01_potential_path_invariant
#print axioms BinomidDegreeFour.T02_automaton_terminal_nonneg
#print axioms BinomidDegreeFour.T03_binomid_product_closure
#print axioms BinomidDegreeFour.T04_reflected_slope1_restriction
#print axioms BinomidDegreeFour.T05_reflected_self_partner_unique
#print axioms BinomidDegreeFour.T06_degree4_reflected_unique
#print axioms BinomidDegreeFour.T07_R72_reflection_and_norm
#print axioms BinomidDegreeFour.T08_R73_reflection_and_norm
#print axioms BinomidDegreeFour.T09_four_double_zero_indec_quartics
#print axioms BinomidDegreeFour.T10_quotients_fail_binomid_integrality
#print axioms BinomidDegreeFour.T11_potential_theorem_nonvacuous
