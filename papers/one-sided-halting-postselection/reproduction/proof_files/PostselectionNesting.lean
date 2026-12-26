/-
  PostselectionNesting.lean — Pure Init-only Lean 4 formalization for Round 24
  Target: arXiv:2611.20517v2 §6.1 Open Questions (Sampled halting-postselection oracles)
  Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
  Zero external dependencies, zero unfinished goals or axioms.
-/

namespace PostselectionNesting

/-- Cross-multiplied exact cancellation identity for one-sided sampled oracle `(0, a)`
    with false-zero probability `p = (d_a - n_a)^T`, total scale `D = d_a^T`,
    and flip rate `lambda = p / (D - p)` when `2 * p < D`. -/
theorem exact_cancellation_cleared (p D : Int) :
    p * (D - p) - (D - p) * p = 0 := by
  rw [Int.mul_comm (D - p) p]
  omega

/-- Net hit-branch weight numerator under exact cancellation:
    `(D - p) * (1 - p / (D - p)) = D - 2 * p`, positive whenever `2 * p < D`. -/
theorem exact_hit_numerator (p D : Int) (h : 2 * p < D) :
    0 < D - 2 * p := by
  omega

/-- Monotonicity of power threshold: if `2 * r < d`, then
    for all `T >= 1`, `2 * r^T < d^T`, ensuring `0 < lambda < 1`. -/
theorem two_mul_pow_lt (r d : Nat) (hrd : 2 * r < d) :
    ∀ T : Nat, 1 ≤ T → 2 * r ^ T < d ^ T := by
  intro T hT
  induction T with
  | zero => contradiction
  | succ k ih =>
    cases k with
    | zero =>
      simp [Nat.pow_one]
      exact hrd
    | succ m =>
      have hkm : 1 ≤ m + 1 := Nat.succ_le_succ (Nat.zero_le m)
      have ih' := ih hkm
      have hpos : 0 < d := by omega
      calc 2 * r ^ (m + 2)
          = 2 * (r ^ (m + 1) * r) := by rw [Nat.pow_succ]
        _ = (2 * r ^ (m + 1)) * r := by rw [Nat.mul_assoc]
        _ ≤ (2 * r ^ (m + 1)) * d := Nat.mul_le_mul_left _ (by omega)
        _ < d ^ (m + 1) * d := Nat.mul_lt_mul_of_pos_right ih' hpos
        _ = d ^ (m + 2) := by rw [← Nat.pow_succ]

/-- Signed alternating sum at scale `2^(c + 3)` for Theorem 3.2 weights `w_0 = 1/8`,
    `w_k = 3 / 2^(k + 3)` (`k >= 1`), summed up to mind-change count `c`. -/
def altTermScaled (c k : Nat) : Int :=
  if k = 0 then (2 ^ c : Int) else 3 * (2 ^ (c - k) : Int)

def altSign (k : Nat) : Int :=
  if k % 2 = 0 then 1 else -1

def sumUpTo (c : Nat) : Nat → Int
  | 0 => altSign 0 * altTermScaled c 0
  | k + 1 => sumUpTo c k + altSign (k + 1) * altTermScaled c (k + 1)

theorem sumUpTo_double_step (c k : Nat) (hk : k ≤ c) :
    sumUpTo (c + 1) k = 2 * sumUpTo c k := by
  induction k with
  | zero =>
    simp [sumUpTo, altTermScaled, altSign]
    omega
  | succ m ih =>
    have hm : m ≤ c := Nat.le_of_succ_le hk
    have ih' := ih hm
    simp [sumUpTo, altTermScaled]
    have hpow : c - m = (c - (m + 1)) + 1 := by omega
    rw [ih', hpow, Int.pow_succ]
    have hcomm : 2 * (sumUpTo c m + altSign (m + 1) * (3 * (2 ^ (c - (m + 1)) : Int))) =
        2 * sumUpTo c m + altSign (m + 1) * (3 * ((2 ^ (c - (m + 1)) : Int) * 2)) := by
      rw [Int.mul_add]
      congr 1
      dsimp [altSign]
      by_cases h : (m + 1) % 2 = 0 <;> simp [h] <;> omega
    exact hcomm.symm

theorem exact_parity_alternating_sum (c : Nat) :
    sumUpTo c c = altSign c := by
  induction c with
  | zero =>
    simp [sumUpTo, altTermScaled, altSign]
  | succ m ih =>
    have hle : m ≤ m := Nat.le_refl m
    have hstep := sumUpTo_double_step m m hle
    have hsub : m + 1 - (m + 1) = 0 := Nat.sub_self (m + 1)
    calc sumUpTo (m + 1) (m + 1)
        = sumUpTo (m + 1) m + altSign (m + 1) * altTermScaled (m + 1) (m + 1) := rfl
      _ = 2 * sumUpTo m m + altSign (m + 1) * 3 := by
          rw [hstep]
          simp [altTermScaled, hsub]
      _ = 2 * altSign m + altSign (m + 1) * 3 := by rw [ih]
      _ = altSign (m + 1) := by
          by_cases hev : m % 2 = 0
          · have hmod : (m + 1) % 2 = 1 := by omega
            simp [altSign, hev, hmod]
          · have hodd : m % 2 = 1 := by omega
            have hmod : (m + 1) % 2 = 0 := by omega
            simp [altSign, hodd, hmod]

/-- Coin-weight budget bound at horizon `c`: with `w_0 = 1/8` and `w_k <= 4 / 2^(k+3)` (`W_k >= 3/4`),
    total budget up to `c` satisfies `budgetScaled c c < 5 * 2^c < 8 * 2^c`. -/
def budgetScaled (c : Nat) : Nat → Nat
  | 0 => 2 ^ c
  | k + 1 => budgetScaled c k + 4 * 2 ^ (c - (k + 1))

theorem budgetScaled_closed_form (c k : Nat) (hk : k ≤ c) :
    budgetScaled c k + 4 * 2 ^ (c - k) = 5 * 2 ^ c := by
  induction k with
  | zero =>
    simp [budgetScaled]
    omega
  | succ m ih =>
    have hm : m ≤ c := Nat.le_of_succ_le hk
    have ih' := ih hm
    have hsplit : c - m = (c - (m + 1)) + 1 := by omega
    simp [budgetScaled]
    rw [hsplit, Nat.pow_succ] at ih'
    omega

theorem budget_strictly_lt_one (c : Nat) :
    budgetScaled c c < 8 * 2 ^ c := by
  have h := budgetScaled_closed_form c c (Nat.le_refl c)
  have hpos : 0 < 2 ^ c := Nat.pow_pos (by omega)
  omega

/-- Side-channel theorem for `n(rho, eta) = 0`:
    For `eps = 1/m` (`m >= 5`), `rho = (m - 1) / m`, `a = (m - 1) / m`, `1 - a = 1 / m`,
    we have `rho * (a / (1 - a)) = (m - 1)^2 / m > 1`, so Theorem 4.7 forces `n(rho, eta) = 0`. -/
theorem n0_side_channel_threshold (m : Nat) (hm : 5 ≤ m) :
    m < (m - 1) * (m - 1) := by
  have hm1 : 4 ≤ m - 1 := by omega
  have hsq : 4 * (m - 1) ≤ (m - 1) * (m - 1) := Nat.mul_le_mul_right (m - 1) hm1
  omega

/-- Complementary margin check: `1/2 + (m - 2)/(2m) = (m - 1)/m`. -/
theorem side_channel_confidence_margin (m : Nat) (hm : 5 ≤ m) :
    m + (m - 2) = 2 * (m - 1) := by
  omega

/-- Strict-slack perturbation margin for Theorem 4.7 relativized to `0'`. -/
theorem strict_slack_positive_gap (rnum rden apow bpow : Nat)
    (h : rnum * apow < rden * bpow) :
    0 < rden * bpow - rnum * apow := by
  omega

theorem strict_slack_halved_gap (rnum rden apow bpow : Nat)
    (h : rnum * apow < rden * bpow) :
    2 * (rnum * apow) + (rden * bpow - rnum * apow) < 2 * (rden * bpow) := by
  omega

end PostselectionNesting

#print axioms PostselectionNesting.exact_cancellation_cleared
#print axioms PostselectionNesting.exact_hit_numerator
#print axioms PostselectionNesting.two_mul_pow_lt
#print axioms PostselectionNesting.sumUpTo_double_step
#print axioms PostselectionNesting.exact_parity_alternating_sum
#print axioms PostselectionNesting.budgetScaled_closed_form
#print axioms PostselectionNesting.budget_strictly_lt_one
#print axioms PostselectionNesting.n0_side_channel_threshold
#print axioms PostselectionNesting.side_channel_confidence_margin
#print axioms PostselectionNesting.strict_slack_positive_gap
#print axioms PostselectionNesting.strict_slack_halved_gap
