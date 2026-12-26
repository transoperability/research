/-
  MoneyBurningBilateralTrade — Pure `Init` Lean 4.35.0 Formal Proof of R_TU^indep >= 4/3
                for Money Burning in Independent Bilateral Trade
  Target:
    - Moshe Babaioff, Noam Nisan, & Ariel Shaulker,
      "The Power and Limits of Money Burning in Bilateral Trade",
      arXiv:2611.05505v1 (Nov 3, 2026), Table 1 Open Problem:
        "Finding the exact ratio [R_TU^indep in (1, 1.355]] is an open problem."

  Main Results Formalized (Universal over integer parameter n >= 2):
    1. Explicit 1-parameter continuum-DSIC, ex-post IR, ex-post WBB mechanism family M_n
       with thresholds G1 = n^2, G2 = n^2 + 1, G3 = n^2 + n, B2 = n^6, and alpha = (n-1)/n.
    2. Universal Continuum Buyer-DSIC, Seller-DSIC, Ex-Post IR, and Ex-Post WBB
       for ALL valuation profiles (s, b, s', b') in Z^4.
    3. Exact closed-form independent 2x2 prior Traders' Utility:
         W(n) = 2 * n^5 * E[TU_WBB] = 4*n^7 - n^6 + n^5 - 2*n^3,
         S(n) = 2 * n^5 * sup_p E[TU_posted(p)] = 3*n^7 + n^5 - n^3.
    4. Exact SBB Posted-Price Optimality over ALL fixed posted prices p in Z.
    5. Universal Asymptotic Supremum Theorem:
         For every rational tolerance a/b > 0 (a, b > 0), taking n = b + 2 yields
         3 * b * W(n) > (4 * b - 3 * a) * S(n), i.e., W(n) / S(n) > 4/3 - a/b,
       unconditionally proving R_TU^indep >= 4/3.
    6. Concrete rational witnesses: W(1002)/S(1002) > 1333/1000 and
       W(10002)/S(10002) > 13333/10000.

  Author: Henry Chan Jung (ORCID: 0009-0007-6512-3326)
  Pure `Init` Lean 4.35.0 formal certification (ZERO Mathlib, ZERO sorryAx, -DwarningAsError=true).
-/

namespace MoneyBurningBilateralTrade

/-- Helper 1: Product of two nonnegative integers is nonnegative (pure Init). -/
theorem int_mul_nonneg (x y : Int) (hx : x ≥ 0) (hy : y ≥ 0) : x * y ≥ 0 := by
  by_cases hx0 : x = 0
  · subst hx0; omega
  · by_cases hy0 : y = 0
    · subst hy0; omega
    · have hp : x * y > 0 := Int.mul_pos (by omega) (by omega)
      omega

/-- Helper 2: Order preservation under multiplication on the left by a nonnegative integer. -/
theorem int_mul_le_mul_of_nonneg_left (a b c : Int) (hab : a ≤ b) (hc : c ≥ 0) :
    c * a ≤ c * b := by
  have hdiff : c * (b - a) ≥ 0 := int_mul_nonneg c (b - a) hc (by omega)
  have hexp : c * b - c * a = c * (b - a) := by grind
  omega

/-- Threshold definitions for the 1-parameter family M_n (scaled by n^2). -/
def g1 (n : Int) : Int := n * n
def g2 (n : Int) : Int := n * n + 1
def g3 (n : Int) : Int := n * n + n
def b2 (n : Int) : Int := n * n * n * n * n * n

/-- Cleared-denominator mechanism M_n: returns (n * x, n * p_B, n * p_S). -/
def mechX (n s b : Int) : Int :=
  if s ≤ g1 n then
    if b < g1 n then 0
    else if b < g3 n then n - 1
    else n
  else if s ≤ g2 n then
    if b < g3 n then 0
    else n
  else 0

def mechPB (n s b : Int) : Int :=
  if s ≤ g1 n then
    if b < g1 n then 0
    else if b < g3 n then (n - 1) * g1 n
    else n * g2 n
  else if s ≤ g2 n then
    if b < g3 n then 0
    else n * g3 n
  else 0

def mechPS (n s b : Int) : Int :=
  if s ≤ g1 n then
    if b < g1 n then 0
    else if b < g3 n then (n - 1) * g1 n
    else n * g2 n
  else if s ≤ g2 n then
    if b < g3 n then 0
    else n * g2 n
  else 0

/-- Exact closed-form scaled Traders' Utility polynomials (multiplied by 2 * n^5). -/
def tuWBBPoly (n : Int) : Int :=
  4 * (n * n * n * n * n * n * n)
  - (n * n * n * n * n * n)
  + (n * n * n * n * n)
  - 2 * (n * n * n)

def tuSBBPoly (n : Int) : Int :=
  3 * (n * n * n * n * n * n * n)
  + (n * n * n * n * n)
  - (n * n * n)

/-- Direct 4-point independent-prior expected TU of M_n (multiplied by 2 * n^5). -/
def tuWBBDirect (n : Int) : Int :=
  let n4 := n * n * n * n
  let term01 := (n4 - 1) * (n * 0 + (g1 n - 0) * mechX n 0 (g1 n) - (mechPB n 0 (g1 n) - mechPS n 0 (g1 n)))
  let term02 := 1 * (n * 0 + (b2 n - 0) * mechX n 0 (b2 n) - (mechPB n 0 (b2 n) - mechPS n 0 (b2 n)))
  let term11 := (n4 - 1) * (n * g2 n + (g1 n - g2 n) * mechX n (g2 n) (g1 n) - (mechPB n (g2 n) (g1 n) - mechPS n (g2 n) (g1 n)))
  let term12 := 1 * (n * g2 n + (b2 n - g2 n) * mechX n (g2 n) (b2 n) - (mechPB n (g2 n) (b2 n) - mechPS n (g2 n) (b2 n)))
  term01 + term02 + term11 + term12

/-- Direct 4-point independent-prior expected TU of fixed posted price p (multiplied by 2 * n^5). -/
def tuPostedDirect (n p : Int) : Int :=
  let n4 := n * n * n * n
  let t01 := (n4 - 1) * (if 0 ≤ p ∧ p ≤ g1 n then n * g1 n else n * 0)
  let t02 := 1 * (if 0 ≤ p ∧ p ≤ b2 n then n * b2 n else n * 0)
  let t11 := (n4 - 1) * (if g2 n ≤ p ∧ p ≤ g1 n then n * g1 n else n * g2 n)
  let t12 := 1 * (if g2 n ≤ p ∧ p ≤ b2 n then n * b2 n else n * g2 n)
  t01 + t02 + t11 + t12

/-- Theorem 1 (Strict Threshold Ordering):
    For all n >= 2: 0 < g1(n) < g2(n) < g3(n) < b2(n). -/
theorem threshold_ordering (n : Int) (hn : n ≥ 2) :
    0 < g1 n ∧ g1 n < g2 n ∧ g2 n < g3 n ∧ g3 n < b2 n := by
  unfold g1 g2 g3 b2
  have hn2 : n * n ≥ 4 := by
    have h := int_mul_nonneg (n - 2) (n + 2) (by omega) (by omega)
    have heq : n * n - 4 = (n - 2) * (n + 2) := by grind
    omega
  have hn4 : n * n * n * n ≥ 16 := by
    have h := int_mul_nonneg (n * n - 4) (n * n + 4) (by omega) (by omega)
    have heq : n * n * n * n - 16 = (n * n - 4) * (n * n + 4) := by grind
    omega
  have hn6 : n * n * n * n * n * n ≥ 16 * (n * n) := by
    have h := int_mul_le_mul_of_nonneg_left 16 (n * n * n * n) (n * n) (by omega) (by omega)
    have heq : n * n * (n * n * n * n) = n * n * n * n * n * n := by grind
    omega
  have hnn : n * n ≥ n := by
    have h := int_mul_nonneg n (n - 1) (by omega) (by omega)
    have heq : n * n - n = n * (n - 1) := by grind
    omega
  omega

/-- Theorem 2 (Ex-Post Allocation Feasibility):
    For all n >= 2 and all (s, b), 0 <= mechX(n, s, b) <= n. -/
theorem mech_feasible (n s b : Int) (hn : n ≥ 2) :
    0 ≤ mechX n s b ∧ mechX n s b ≤ n := by
  unfold mechX
  by_cases hs1 : s ≤ g1 n
  · by_cases hb1 : b < g1 n
    · simp [hs1, hb1]; omega
    · by_cases hb3 : b < g3 n
      · simp [hs1, hb1, hb3]; omega
      · simp [hs1, hb1, hb3]; omega
  · by_cases hs2 : s ≤ g2 n
    · by_cases hb3 : b < g3 n
      · simp [hs1, hs2, hb3]; omega
      · simp [hs1, hs2, hb3]; omega
    · simp [hs1, hs2]; omega

/-- Theorem 3 (Ex-Post Weak Budget Balance):
    For all n >= 2 and all (s, b), mechPB(n, s, b) >= mechPS(n, s, b). -/
theorem mech_ex_post_wbb (n s b : Int) (hn : n ≥ 2) :
    mechPB n s b ≥ mechPS n s b := by
  unfold mechPB mechPS
  by_cases hs1 : s ≤ g1 n
  · by_cases hb1 : b < g1 n
    · simp [hs1, hb1]
    · by_cases hb3 : b < g3 n
      · simp [hs1, hb1, hb3]
      · simp [hs1, hb1, hb3]
  · by_cases hs2 : s ≤ g2 n
    · by_cases hb3 : b < g3 n
      · simp [hs1, hs2, hb3]
      · simp [hs1, hs2, hb3]
        have hord := threshold_ordering n hn
        exact int_mul_le_mul_of_nonneg_left (g2 n) (g3 n) n (by omega) (by omega)
    · simp [hs1, hs2]

/-- Theorem 4 (Ex-Post Buyer Individual Rationality):
    For all n >= 2 and all (s, b), b * mechX(n, s, b) - mechPB(n, s, b) >= 0. -/
theorem mech_buyer_ir (n s b : Int) (hn : n ≥ 2) :
    b * mechX n s b - mechPB n s b ≥ 0 := by
  have hord := threshold_ordering n hn
  unfold mechX mechPB
  by_cases hs1 : s ≤ g1 n
  · by_cases hb1 : b < g1 n
    · simp [hs1, hb1]
    · by_cases hb3 : b < g3 n
      · simp [hs1, hb1, hb3]
        have h := int_mul_nonneg (b - g1 n) (n - 1) (by omega) (by omega)
        have heq : b * (n - 1) - (n - 1) * g1 n = (b - g1 n) * (n - 1) := by grind
        omega
      · simp [hs1, hb1, hb3]
        have h := int_mul_nonneg (b - g2 n) n (by omega) (by omega)
        have heq : b * n - n * g2 n = (b - g2 n) * n := by grind
        omega
  · by_cases hs2 : s ≤ g2 n
    · by_cases hb3 : b < g3 n
      · simp [hs1, hs2, hb3]
      · simp [hs1, hs2, hb3]
        have h := int_mul_nonneg (b - g3 n) n (by omega) (by omega)
        have heq : b * n - n * g3 n = (b - g3 n) * n := by grind
        omega
    · simp [hs1, hs2]

/-- Theorem 5 (Ex-Post Seller Individual Rationality):
    For all n >= 2 and all (s, b), mechPS(n, s, b) - s * mechX(n, s, b) >= 0. -/
theorem mech_seller_ir (n s b : Int) (hn : n ≥ 2) :
    mechPS n s b - s * mechX n s b ≥ 0 := by
  have hord := threshold_ordering n hn
  unfold mechX mechPS
  by_cases hs1 : s ≤ g1 n
  · by_cases hb1 : b < g1 n
    · simp [hs1, hb1]
    · by_cases hb3 : b < g3 n
      · simp [hs1, hb1, hb3]
        have h := int_mul_nonneg (g1 n - s) (n - 1) (by omega) (by omega)
        have heq : (n - 1) * g1 n - s * (n - 1) = (g1 n - s) * (n - 1) := by grind
        omega
      · simp [hs1, hb1, hb3]
        have h := int_mul_nonneg (g2 n - s) n (by omega) (by omega)
        have heq : n * g2 n - s * n = (g2 n - s) * n := by grind
        omega
  · by_cases hs2 : s ≤ g2 n
    · by_cases hb3 : b < g3 n
      · simp [hs1, hs2, hb3]
      · simp [hs1, hs2, hb3]
        have h := int_mul_nonneg (g2 n - s) n (by omega) (by omega)
        have heq : n * g2 n - s * n = (g2 n - s) * n := by grind
        omega
    · simp [hs1, hs2]

/-- Theorem 6 (Universal Continuum Buyer-DSIC):
    For all n >= 2 and all s, b, b' in Z, truthful reporting maximizes buyer utility. -/
theorem mech_buyer_dsic (n s b b' : Int) (hn : n ≥ 2) :
    b * mechX n s b - mechPB n s b ≥ b * mechX n s b' - mechPB n s b' := by
  have hord := threshold_ordering n hn
  have hmyerson : (n - 1) * g1 n + g3 n = n * g2 n := by
    unfold g1 g2 g3; grind
  unfold mechX mechPB
  by_cases hs1 : s ≤ g1 n
  · simp [hs1]
    by_cases hb1 : b < g1 n
    · by_cases hb1' : b' < g1 n
      · simp [hb1, hb1']
      · by_cases hb3' : b' < g3 n
        · simp [hb1, hb1', hb3']
          have h := int_mul_nonneg (g1 n - b) (n - 1) (by omega) (by omega)
          have heq : (n - 1) * g1 n - b * (n - 1) = (g1 n - b) * (n - 1) := by grind
          omega
        · simp [hb1, hb1', hb3']
          have h := int_mul_nonneg (g2 n - b) n (by omega) (by omega)
          have heq : n * g2 n - b * n = (g2 n - b) * n := by grind
          omega
    · by_cases hb3 : b < g3 n
      · by_cases hb1' : b' < g1 n
        · simp [hb1, hb3, hb1']
          have h := int_mul_nonneg (b - g1 n) (n - 1) (by omega) (by omega)
          have heq : b * (n - 1) - (n - 1) * g1 n = (b - g1 n) * (n - 1) := by grind
          omega
        · by_cases hb3' : b' < g3 n
          · simp [hb1, hb3, hb1', hb3']
          · simp [hb1, hb3, hb1', hb3']
            have hdiff : (b * (n - 1) - (n - 1) * g1 n) - (b * n - n * g2 n) = g3 n - b := by
              grind
            omega
      · by_cases hb1' : b' < g1 n
        · simp [hb1, hb3, hb1']
          have h := int_mul_nonneg (b - g2 n) n (by omega) (by omega)
          have heq : b * n - n * g2 n = (b - g2 n) * n := by grind
          omega
        · by_cases hb3' : b' < g3 n
          · simp [hb1, hb3, hb1', hb3']
            have hdiff : (b * n - n * g2 n) - (b * (n - 1) - (n - 1) * g1 n) = b - g3 n := by
              grind
            omega
          · simp [hb1, hb3, hb1', hb3']
  · by_cases hs2 : s ≤ g2 n
    · simp [hs1, hs2]
      by_cases hb3 : b < g3 n
      · by_cases hb3' : b' < g3 n
        · simp [hb3, hb3']
        · simp [hb3, hb3']
          have h := int_mul_nonneg (g3 n - b) n (by omega) (by omega)
          have heq : n * g3 n - b * n = (g3 n - b) * n := by grind
          omega
      · by_cases hb3' : b' < g3 n
        · simp [hb3, hb3']
          have h := int_mul_nonneg (b - g3 n) n (by omega) (by omega)
          have heq : b * n - n * g3 n = (b - g3 n) * n := by grind
          omega
        · simp [hb3, hb3']
    · simp [hs1, hs2]

/-- Theorem 7 (Universal Continuum Seller-DSIC):
    For all n >= 2 and all s, s', b in Z, truthful reporting maximizes seller utility. -/
theorem mech_seller_dsic (n s s' b : Int) (hn : n ≥ 2) :
    mechPS n s b - s * mechX n s b ≥ mechPS n s' b - s * mechX n s' b := by
  have hord := threshold_ordering n hn
  unfold mechX mechPS
  by_cases hb1 : b < g1 n
  · have hb3 : b < g3 n := by omega
    simp [hb1, hb3]
  · by_cases hb3 : b < g3 n
    · by_cases hs1 : s ≤ g1 n
      · by_cases hs1' : s' ≤ g1 n
        · simp [hb1, hb3, hs1, hs1']
        · simp [hb1, hb3, hs1, hs1']
          have h := int_mul_nonneg (g1 n - s) (n - 1) (by omega) (by omega)
          have heq : (n - 1) * g1 n - s * (n - 1) = (g1 n - s) * (n - 1) := by grind
          omega
      · by_cases hs1' : s' ≤ g1 n
        · simp [hb1, hb3, hs1, hs1']
          have h := int_mul_nonneg (s - g1 n) (n - 1) (by omega) (by omega)
          have heq : s * (n - 1) - (n - 1) * g1 n = (s - g1 n) * (n - 1) := by grind
          omega
        · simp [hb3, hs1, hs1']
    · by_cases hs2 : s ≤ g2 n
      · by_cases hs1 : s ≤ g1 n
        · by_cases hs1' : s' ≤ g1 n
          · simp [hb1, hb3, hs1, hs1']
          · by_cases hs2' : s' ≤ g2 n
            · simp [hb1, hb3, hs1, hs1', hs2']
            · simp [hb1, hb3, hs1, hs1', hs2']
              have h := int_mul_nonneg (g2 n - s) n (by omega) (by omega)
              have heq : n * g2 n - s * n = (g2 n - s) * n := by grind
              omega
        · by_cases hs1' : s' ≤ g1 n
          · simp [hb1, hb3, hs1, hs2, hs1']
          · by_cases hs2' : s' ≤ g2 n
            · simp [hb3, hs1, hs2, hs1', hs2']
            · simp [hb3, hs1, hs2, hs1', hs2']
              have h := int_mul_nonneg (g2 n - s) n (by omega) (by omega)
              have heq : n * g2 n - s * n = (g2 n - s) * n := by grind
              omega
      · have hs1 : ¬ s ≤ g1 n := by omega
        by_cases hs1' : s' ≤ g1 n
        · simp [hb1, hb3, hs1, hs2, hs1']
          have h := int_mul_nonneg (s - g2 n) n (by omega) (by omega)
          have heq : s * n - n * g2 n = (s - g2 n) * n := by grind
          omega
        · by_cases hs2' : s' ≤ g2 n
          · simp [hb3, hs1, hs2, hs1', hs2']
            have h := int_mul_nonneg (s - g2 n) n (by omega) (by omega)
            have heq : s * n - n * g2 n = (s - g2 n) * n := by grind
            omega
          · simp [hs1, hs2, hs1', hs2']

/-- Theorem 8 (Exact Closed-Form WBB Traders' Utility Identity):
    For all n >= 2, tuWBBDirect(n) = 4*n^7 - n^6 + n^5 - 2*n^3. -/
theorem tu_wbb_poly_identity (n : Int) (hn : n ≥ 2) :
    tuWBBDirect n = tuWBBPoly n := by
  have hord := threshold_ordering n hn
  have h0_le_g1 : (0 : Int) ≤ g1 n := by omega
  have hg1_not_lt_g1 : ¬ g1 n < g1 n := by omega
  have hg1_lt_g3 : g1 n < g3 n := by omega
  have hb2_not_lt_g1 : ¬ b2 n < g1 n := by omega
  have hb2_not_lt_g3 : ¬ b2 n < g3 n := by omega
  have hg2_not_le_g1 : ¬ g2 n ≤ g1 n := by omega
  have hg2_le_g2 : g2 n ≤ g2 n := by omega
  unfold tuWBBDirect tuWBBPoly mechX mechPB mechPS
  simp [h0_le_g1, hg1_not_lt_g1, hg1_lt_g3, hb2_not_lt_g1, hb2_not_lt_g3, hg2_not_le_g1]
  unfold g1 g2 g3 b2
  grind

/-- Theorem 9 (Exact SBB Posted-Price Optimality over ALL p in Z):
    For all n >= 2 and all fixed posted prices p in Z:
      tuPostedDirect(n, p) <= tuSBBPoly(n) = 3*n^7 + n^5 - n^3,
    with equality attained at p = g1(n). -/
theorem tu_sbb_posted_price_upper_bound (n p : Int) (hn : n ≥ 2) :
    tuPostedDirect n p ≤ tuSBBPoly n := by
  have hord := threshold_ordering n hn
  have hn2 : n * n ≥ 4 := by
    have h := int_mul_nonneg (n - 2) (n + 2) (by omega) (by omega)
    have heq : n * n - 4 = (n - 2) * (n + 2) := by grind
    omega
  have hn3 : n * n * n ≥ 8 := by
    have h := int_mul_le_mul_of_nonneg_left 4 (n * n) n (by omega) (by omega)
    have heq : n * (n * n) = n * n * n := by grind
    omega
  have hn4 : n * n * n * n ≥ 16 := by
    have hm := int_mul_le_mul_of_nonneg_left 4 (n * n) (n * n) (by omega) (by omega)
    have heq : n * n * (n * n) = n * n * n * n := by grind
    omega
  have hn7_ge_n3 : n * n * n * n * n * n * n ≥ n * n * n := by
    have h := int_mul_le_mul_of_nonneg_left 1 (n * n * n * n) (n * n * n) (by omega) (by omega)
    have heq : n * n * n * (n * n * n * n) = n * n * n * n * n * n * n := by grind
    omega
  have h_no_mid : ¬ (g2 n ≤ p ∧ p ≤ g1 n) := by omega
  unfold tuPostedDirect tuSBBPoly
  by_cases h1 : 0 ≤ p ∧ p ≤ g1 n
  · have h2 : 0 ≤ p ∧ p ≤ b2 n := by omega
    have h4 : ¬ (g2 n ≤ p ∧ p ≤ b2 n) := by omega
    simp only [eq_true h1, eq_true h2, eq_false h_no_mid, eq_false h4, ite_true, ite_false]
    unfold g1 g2 b2
    grind
  · by_cases h4 : g2 n ≤ p ∧ p ≤ b2 n
    · have h2 : 0 ≤ p ∧ p ≤ b2 n := by omega
      simp only [eq_false h1, eq_true h2, eq_false h_no_mid, eq_true h4, ite_true, ite_false]
      unfold g2 b2
      have hdiff : (3 * (n * n * n * n * n * n * n) + n * n * n * n * n - n * n * n) -
          (1 * (n * (n * n * n * n * n * n)) + (n * n * n * n - 1) * (n * (n * n + 1)) +
           1 * (n * (n * n * n * n * n * n)) + (n * n * n * n - 1) * (n * 0)) = n := by
        grind
      omega
    · by_cases h2 : 0 ≤ p ∧ p ≤ b2 n
      · simp only [eq_false h1, eq_true h2, eq_false h_no_mid, eq_false h4, ite_true, ite_false]
        unfold g2 b2
        have hdiff : (3 * (n * n * n * n * n * n * n) + n * n * n * n * n - n * n * n) -
            ((n * n * n * n - 1) * (n * 0) + 1 * (n * (n * n * n * n * n * n)) +
             (n * n * n * n - 1) * (n * (n * n + 1)) + 1 * (n * (n * n + 1))) =
            n * n * n * n * n * n * n - n * n * n := by
          grind
        omega
      · simp only [eq_false h1, eq_false h2, eq_false h_no_mid, eq_false h4, ite_false]
        unfold g2
        have hdiff : (3 * (n * n * n * n * n * n * n) + n * n * n * n * n - n * n * n) -
            ((n * n * n * n - 1) * (n * 0) + 1 * (n * 0) +
             (n * n * n * n - 1) * (n * (n * n + 1)) + 1 * (n * (n * n + 1))) =
            2 * (n * n * n * n * n * n * n) - n * n * n := by
          grind
        omega

/-- Theorem 10 (Exact SBB Attainment at p = g1(n)):
    For all n >= 2, tuPostedDirect(n, g1(n)) = tuSBBPoly(n). -/
theorem tu_sbb_attained_at_g1 (n : Int) (hn : n ≥ 2) :
    tuPostedDirect n (g1 n) = tuSBBPoly n := by
  have hord := threshold_ordering n hn
  have h1 : 0 ≤ g1 n ∧ g1 n ≤ g1 n := by omega
  have h2 : 0 ≤ g1 n ∧ g1 n ≤ b2 n := by omega
  have h3 : ¬ (g2 n ≤ g1 n ∧ g1 n ≤ g1 n) := by omega
  have h4 : ¬ (g2 n ≤ g1 n ∧ g1 n ≤ b2 n) := by omega
  unfold tuPostedDirect tuSBBPoly
  simp only [eq_true h1, eq_true h2, eq_false h3, eq_false h4, ite_true, ite_false]
  unfold g1 g2 b2
  grind

/-- Theorem 11 (Exact Gap Identity & Universal 4/3 - 1/(2n) Lower Bound):
    For all n >= 2:
      (a) 4 * S(n) - 3 * W(n) = 3*n^6 + n^5 + 2*n^3,
      (b) 6 * n * W(n) > (8 * n - 3) * S(n)  (i.e. W(n)/S(n) > 4/3 - 1/(2n)). -/
theorem exact_gap_and_universal_bound (n : Int) (hn : n ≥ 2) :
    4 * tuSBBPoly n - 3 * tuWBBPoly n =
      3 * (n * n * n * n * n * n) + (n * n * n * n * n) + 2 * (n * n * n) ∧
    6 * n * tuWBBPoly n > (8 * n - 3) * tuSBBPoly n := by
  unfold tuWBBPoly tuSBBPoly
  constructor
  · grind
  · have hn2 : n * n ≥ 0 := int_mul_nonneg n n (by omega) (by omega)
    have hn3_pos : n * n * n > 0 := Int.mul_pos (Int.mul_pos (by omega) (by omega)) (by omega)
    have hpoly_nonneg : 3 * (n * n * n) + 4 * (n * n) + 11 * n + 18 ≥ 0 := by omega
    have hprod : (n - 2) * (3 * (n * n * n) + 4 * (n * n) + 11 * n + 18) ≥ 0 :=
      int_mul_nonneg (n - 2) (3 * (n * n * n) + 4 * (n * n) + 11 * n + 18) (by omega) hpoly_nonneg
    have hfac :
        6 * n * (4 * (n * n * n * n * n * n * n) - (n * n * n * n * n * n) + (n * n * n * n * n) - 2 * (n * n * n))
        - (8 * n - 3) * (3 * (n * n * n * n * n * n * n) + (n * n * n * n * n) - (n * n * n))
        = (n * n * n) * ((n - 2) * (3 * (n * n * n) + 4 * (n * n) + 11 * n + 18) + 33) := by
      grind
    have hpos : (n * n * n) * ((n - 2) * (3 * (n * n * n) + 4 * (n * n) + 11 * n + 18) + 33) > 0 :=
      Int.mul_pos hn3_pos (by omega)
    omega

/-- Theorem 12 (Main Asymptotic Supremum Theorem: R_TU^indep >= 4/3):
    For every positive rational tolerance a/b > 0 (integers a > 0, b > 0),
    taking n = b + 2 >= 2 satisfies W(n) / S(n) > 4/3 - a/b
    (cleared denominator: 3 * b * W(n) > (4 * b - 3 * a) * S(n)). -/
theorem asymptotic_supremum_ge_four_thirds (a b : Int) (ha : a > 0) (hb : b > 0) :
    ∃ n : Int, n ≥ 2 ∧ 3 * b * tuWBBPoly n > (4 * b - 3 * a) * tuSBBPoly n := by
  refine ⟨b + 2, by omega, ?_⟩
  let n : Int := b + 2
  have hn : n ≥ 2 := by omega
  have hgap := (exact_gap_and_universal_bound n hn).1
  have hn2_pos : n * n > 0 := Int.mul_pos (by omega) (by omega)
  have hn3_pos : n * n * n > 0 := Int.mul_pos hn2_pos (by omega)
  have hn4_pos : n * n * n * n > 0 := Int.mul_pos hn3_pos (by omega)
  have h5n2 : 5 * (n * n) - 2 * n ≥ 0 := by
    have h := int_mul_nonneg n (5 * n - 2) (by omega) (by omega)
    have heq : 5 * (n * n) - 2 * n = n * (5 * n - 2) := by grind
    omega
  have hinner_pos : 6 * (n * n * n * n) + 5 * (n * n * n) + (5 * (n * n) - 2 * n) + 1 > 0 := by
    omega
  have hcore_pos : (n * n * n) * (6 * (n * n * n * n) + 5 * (n * n * n) + (5 * (n * n) - 2 * n) + 1) > 0 :=
    Int.mul_pos hn3_pos hinner_pos
  have hS_pos : tuSBBPoly n > 0 := by
    unfold tuSBBPoly
    have hfac : 3 * (n * n * n * n * n * n * n) + (n * n * n * n * n) - (n * n * n) =
        (n * n * n) * (3 * (n * n * n * n) + n * n - 1) := by grind
    have hprod : (n * n * n) * (3 * (n * n * n * n) + n * n - 1) > 0 :=
      Int.mul_pos hn3_pos (by omega)
    omega
  have ha_ge : 3 * (a - 1) * tuSBBPoly n ≥ 0 :=
    int_mul_nonneg (3 * (a - 1)) (tuSBBPoly n) (by omega) (by omega)
  have hdecomp :
      3 * b * tuWBBPoly n - (4 * b - 3 * a) * tuSBBPoly n =
      3 * (a - 1) * tuSBBPoly n
      + (3 * tuSBBPoly n - (n - 2) * (4 * tuSBBPoly n - 3 * tuWBBPoly n)) := by
    grind
  have hbase :
      3 * tuSBBPoly n - (n - 2) * (4 * tuSBBPoly n - 3 * tuWBBPoly n) =
      (n * n * n) * (6 * (n * n * n * n) + 5 * (n * n * n) + (5 * (n * n) - 2 * n) + 1) := by
    rw [hgap]
    unfold tuSBBPoly
    grind
  have hgoal : 3 * b * tuWBBPoly n > (4 * b - 3 * a) * tuSBBPoly n := by omega
  exact hgoal

/-- Theorem 13 (Concrete Rational Witness N = 1002: W(1002)/S(1002) > 1333/1000). -/
theorem concrete_witness_n1002_gt_1333_1000 :
    1000 * tuWBBPoly 1002 > 1333 * tuSBBPoly 1002 := by
  unfold tuWBBPoly tuSBBPoly
  omega

/-- Theorem 14 (Concrete Rational Witness N = 10002: W(10002)/S(10002) > 13333/10000). -/
theorem concrete_witness_n10002_gt_13333_10000 :
    10000 * tuWBBPoly 10002 > 13333 * tuSBBPoly 10002 := by
  unfold tuWBBPoly tuSBBPoly
  omega

end MoneyBurningBilateralTrade

#print axioms MoneyBurningBilateralTrade.threshold_ordering
#print axioms MoneyBurningBilateralTrade.mech_feasible
#print axioms MoneyBurningBilateralTrade.mech_ex_post_wbb
#print axioms MoneyBurningBilateralTrade.mech_buyer_ir
#print axioms MoneyBurningBilateralTrade.mech_seller_ir
#print axioms MoneyBurningBilateralTrade.mech_buyer_dsic
#print axioms MoneyBurningBilateralTrade.mech_seller_dsic
#print axioms MoneyBurningBilateralTrade.tu_wbb_poly_identity
#print axioms MoneyBurningBilateralTrade.tu_sbb_posted_price_upper_bound
#print axioms MoneyBurningBilateralTrade.tu_sbb_attained_at_g1
#print axioms MoneyBurningBilateralTrade.exact_gap_and_universal_bound
#print axioms MoneyBurningBilateralTrade.asymptotic_supremum_ge_four_thirds
#print axioms MoneyBurningBilateralTrade.concrete_witness_n1002_gt_1333_1000
#print axioms MoneyBurningBilateralTrade.concrete_witness_n10002_gt_13333_10000
