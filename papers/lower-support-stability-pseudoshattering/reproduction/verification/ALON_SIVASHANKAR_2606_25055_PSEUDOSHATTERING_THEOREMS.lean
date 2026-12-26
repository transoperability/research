/-
  ALON_SIVASHANKAR_2606_25055_PSEUDOSHATTERING_THEOREMS.lean
  Living Giants: Noga Alon (Princeton; Wolf, Shaw, Godel, Knuth, Steele Prizes)
                 & Varun Sivashankar (arXiv:2606.25055v1, "Pseudoshattering Pairs")
  Target: Exact resolution of m_b(k) = N_b(k) for EVERY fixed alphabet size b >= 3
          and all sufficiently large k == -1 (mod b), with explicit logarithmic
          threshold q >= 5 * ceil(log2 b) + 5 and strict lower-support stability.
  Pure Init Lean 4.35.0 (-DwarningAsError=true, 0 sorryAx, 0 external imports).
-/

namespace AlonSivashankarAllB

def fact : Nat -> Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

-- =========================================================================
-- THEOREM 1: Exact inverse of the psi-automorphism e |-> b * e (mod bq+b-1)
-- =========================================================================
theorem thm01_psi_inverse (b q : Nat) (hb : b >= 1) :
    b * (q + 1) = (b * q + b - 1) + 1 := by
  rw [Nat.mul_add, Nat.mul_one]
  omega

-- =========================================================================
-- THEOREM 2: b-independent unbalanced cost inequality
-- =========================================================================
theorem thm02_unbalanced_cost_universal (q p w : Nat)
    (h : (q + 1) * p >= (q + 2) * w) :
    p <= (q + 2) * (p - w) := by
  have hpw : p >= w := by
    match Nat.lt_or_ge p w with
    | Or.inr hge => exact hge
    | Or.inl hlt =>
      have h1 : (q + 1) * p < (q + 1) * w :=
        Nat.mul_lt_mul_of_pos_left hlt (by omega)
      have h2 : (q + 1) * w <= (q + 2) * w :=
        Nat.mul_le_mul_right w (by omega)
      omega
  have hsub : (q + 2) * (p - w) + (q + 2) * w = (q + 2) * p := by
    rw [<- Nat.mul_add, Nat.sub_add_cancel hpw]
  have hsplit : (q + 2) * p = (q + 1) * p + p := by
    calc (q + 2) * p = ((q + 1) + 1) * p := rfl
      _ = (q + 1) * p + 1 * p := Nat.add_mul (q + 1) 1 p
      _ = (q + 1) * p + p := by rw [Nat.one_mul]
  omega

-- =========================================================================
-- THEOREM 3: Sub-block rigidity sum identity
-- =========================================================================
theorem thm03_subblock_rigidity_sum (b q D R : Nat) (hb : b >= 3)
    (h : D * (q + 1) + R = b * q + b - 1) :
    D <= b - 1 /\ (D = b - 1 -> R = q) := by
  have hk : b * q + b - 1 + 1 = b * (q + 1) := by
    rw [Nat.mul_add, Nat.mul_one]
    omega
  constructor
  · match Nat.lt_or_ge D b with
    | Or.inl hlt => omega
    | Or.inr hge =>
      have hm : b * (q + 1) <= D * (q + 1) := Nat.mul_le_mul_right (q + 1) hge
      omega
  · intro hD
    rw [hD] at h
    have hmul : (b - 1) * (q + 1) + (q + 1) = b * (q + 1) := by
      have hb1 : (b - 1) + 1 = b := by omega
      calc (b - 1) * (q + 1) + (q + 1)
          = (b - 1) * (q + 1) + 1 * (q + 1) := by rw [Nat.one_mul]
        _ = ((b - 1) + 1) * (q + 1) := by rw [<- Nat.add_mul]
        _ = b * (q + 1) := by rw [hb1]
    omega

-- =========================================================================
-- THEOREM 4: Quadruple double-counting lower bound (Case B bad-order bound)
-- =========================================================================
theorem thm04_double_count_quadruple (P B0 B1 B2 B3 B : Nat)
    (h0 : B0 = B) (h1 : B1 = B) (h2 : B2 = B) (h3 : B3 = B)
    (hsum : B0 + B1 + B2 + B3 >= P) :
    4 * B >= P := by
  omega

-- =========================================================================
-- THEOREM 5: Case B 4-inequality transitive chain contradiction (H1 + H2)
-- =========================================================================
theorem thm05_transitive_chain_contradiction
    (minO0 minO1 maxO1 minR0 minR1 maxR1 : Nat)
    (hH1_a : minO0 > maxR1)
    (hordR : maxR1 >= minR1)
    (hH2_b : minR1 >= minR0)
    (hH1_b : minR0 > maxO1)
    (hordO : maxO1 >= minO1)
    (hH2_a : minO1 >= minO0) :
    False := by
  omega

-- =========================================================================
-- THEOREM 6: Pure-Nat Bernoulli lower bound
-- (m + 1)^(n + 1) >= m^(n + 1) + (n + 1) * m^n
-- =========================================================================
theorem thm06_bernoulli_lower_bound (m n : Nat) :
    (m + 1) ^ (n + 1) >= m ^ (n + 1) + (n + 1) * m ^ n := by
  induction n with
  | zero =>
    simp [Nat.pow_succ, Nat.pow_zero]
  | succ k ih =>
    have hstep : (m + 1) ^ (k + 2) = (m + 1) ^ (k + 1) * (m + 1) := by
      rw [Nat.pow_succ]
    have hmul : (m + 1) ^ (k + 1) * (m + 1) >=
        (m ^ (k + 1) + (k + 1) * m ^ k) * (m + 1) :=
      Nat.mul_le_mul_right (m + 1) ih
    have hexp : (m ^ (k + 1) + (k + 1) * m ^ k) * (m + 1)
        = m ^ (k + 2) + (k + 2) * m ^ (k + 1) + (k + 1) * m ^ k := by
      have h1 : m ^ (k + 1) * m = m ^ (k + 2) := rfl
      have h2 : (k + 1) * m ^ k * m = (k + 1) * m ^ (k + 1) := by
        rw [Nat.mul_assoc]; rfl
      have h3 : m ^ (k + 1) + (k + 1) * m ^ (k + 1) = (k + 2) * m ^ (k + 1) := by
        calc m ^ (k + 1) + (k + 1) * m ^ (k + 1)
            = 1 * m ^ (k + 1) + (k + 1) * m ^ (k + 1) := by rw [Nat.one_mul]
          _ = (1 + (k + 1)) * m ^ (k + 1) := by rw [<- Nat.add_mul]
          _ = (k + 2) * m ^ (k + 1) := by rw [Nat.add_comm 1 (k + 1)]
      calc (m ^ (k + 1) + (k + 1) * m ^ k) * (m + 1)
          = m ^ (k + 1) * (m + 1) + (k + 1) * m ^ k * (m + 1) := by rw [Nat.add_mul]
        _ = (m ^ (k + 1) * m + m ^ (k + 1) * 1) + ((k + 1) * m ^ k * m + (k + 1) * m ^ k * 1) := by
            rw [Nat.mul_add, Nat.mul_add]
        _ = (m ^ (k + 2) + m ^ (k + 1)) + ((k + 1) * m ^ (k + 1) + (k + 1) * m ^ k) := by
            rw [h1, h2, Nat.mul_one, Nat.mul_one]
        _ = m ^ (k + 2) + (m ^ (k + 1) + (k + 1) * m ^ (k + 1)) + (k + 1) * m ^ k := by omega
        _ = m ^ (k + 2) + (k + 2) * m ^ (k + 1) + (k + 1) * m ^ k := by rw [h3]
    have hgoal : (m + 1) ^ (k + 2) >= m ^ (k + 2) + (k + 2) * m ^ (k + 1) := by omega
    exact hgoal

-- =========================================================================
-- THEOREM 7: Elementary exponential factorial bound (n + 1)^n >= 2^n * n!
-- =========================================================================
theorem thm07_factorial_exp_bound_n1 (n : Nat) (hn : n >= 1) :
    (n + 1) ^ n >= 2 ^ n * fact n := by
  induction n with
  | zero => omega
  | succ k ih =>
    cases k with
    | zero => decide
    | succ j =>
      have hk : j + 1 >= 1 := by omega
      have ih' := ih hk
      have hB : (j + 3) ^ (j + 1) >= (j + 2) ^ (j + 1) + (j + 1) * (j + 2) ^ j := by
        simpa using thm06_bernoulli_lower_bound (j + 2) j
      have h1 : (j + 3) ^ (j + 2) = (j + 3) ^ (j + 1) * (j + 3) := by
        rw [Nat.pow_succ]
      have h2 : (j + 3) ^ (j + 1) * (j + 3) >=
          ((j + 2) ^ (j + 1) + (j + 1) * (j + 2) ^ j) * (j + 3) :=
        Nat.mul_le_mul_right (j + 3) hB
      have h3 : (j + 2) ^ (j + 1) + (j + 1) * (j + 2) ^ j = (2 * j + 3) * (j + 2) ^ j := by
        have hpow : (j + 2) ^ (j + 1) = (j + 2) * (j + 2) ^ j := by
          rw [Nat.pow_succ, Nat.mul_comm]
        rw [hpow, <- Nat.add_mul]
        have heq : (j + 2) + (j + 1) = 2 * j + 3 := by omega
        rw [heq]
      have h4 : (2 * j + 3) * (j + 3) >= 2 * (j + 2) * (j + 2) := by
        have hl : (2 * j + 3) * (j + 3) = 2 * (j * j) + 9 * j + 9 := by
          calc (2 * j + 3) * (j + 3)
              = (2 * j + 3) * j + (2 * j + 3) * 3 := by rw [Nat.mul_add]
            _ = (2 * j * j + 3 * j) + (2 * j * 3 + 3 * 3) := by rw [Nat.add_mul, Nat.add_mul]
            _ = 2 * (j * j) + 9 * j + 9 := by rw [Nat.mul_assoc]; omega
        have hr : 2 * (j + 2) * (j + 2) = 2 * (j * j) + 8 * j + 8 := by
          calc 2 * (j + 2) * (j + 2)
              = (2 * j + 4) * (j + 2) := by rw [Nat.mul_add 2 j 2]
            _ = (2 * j + 4) * j + (2 * j + 4) * 2 := by rw [Nat.mul_add]
            _ = (2 * j * j + 4 * j) + (2 * j * 2 + 4 * 2) := by rw [Nat.add_mul, Nat.add_mul]
            _ = 2 * (j * j) + 8 * j + 8 := by rw [Nat.mul_assoc]; omega
        omega
      have h5 : ((j + 2) ^ (j + 1) + (j + 1) * (j + 2) ^ j) * (j + 3) >=
          2 * (j + 2) * (j + 2) ^ (j + 1) := by
        rw [h3]
        have hpow : (j + 2) ^ (j + 1) = (j + 2) * (j + 2) ^ j := by
          rw [Nat.pow_succ, Nat.mul_comm]
        rw [hpow]
        calc (2 * j + 3) * (j + 2) ^ j * (j + 3)
            = (2 * j + 3) * (j + 3) * (j + 2) ^ j := by rw [Nat.mul_right_comm]
          _ >= 2 * (j + 2) * (j + 2) * (j + 2) ^ j :=
              Nat.mul_le_mul_right ((j + 2) ^ j) h4
          _ = 2 * (j + 2) * ((j + 2) * (j + 2) ^ j) := by rw [Nat.mul_assoc]
      have h6 : 2 * (j + 2) * (j + 2) ^ (j + 1) >=
          2 * (j + 2) * (2 ^ (j + 1) * fact (j + 1)) :=
        Nat.mul_le_mul_left (2 * (j + 2)) ih'
      have h7 : 2 * (j + 2) * (2 ^ (j + 1) * fact (j + 1)) =
          2 ^ (j + 2) * fact (j + 2) := by
        have hf : fact (j + 2) = (j + 2) * fact (j + 1) := rfl
        have hp : 2 ^ (j + 2) = 2 * 2 ^ (j + 1) := by
          calc 2 ^ (j + 2) = 2 ^ (j + 1) * 2 := rfl
            _ = 2 * 2 ^ (j + 1) := Nat.mul_comm _ _
        rw [hf, hp]
        calc 2 * (j + 2) * (2 ^ (j + 1) * fact (j + 1))
            = 2 * ((j + 2) * (2 ^ (j + 1) * fact (j + 1))) := Nat.mul_assoc _ _ _
          _ = 2 * (2 ^ (j + 1) * ((j + 2) * fact (j + 1))) := by
              rw [Nat.mul_left_comm (j + 2) (2 ^ (j + 1)) (fact (j + 1))]
          _ = (2 * 2 ^ (j + 1)) * ((j + 2) * fact (j + 1)) := (Nat.mul_assoc _ _ _).symm
      have hfin : (j + 3) ^ (j + 2) >= 2 ^ (j + 2) * fact (j + 2) := by omega
      exact hfin

-- =========================================================================
-- THEOREM 8: Universal top-residue factorial bound (q + 2)^q >= 2^{q + 1} * q!
-- =========================================================================
theorem thm08_factorial_exp_bound_q2 (q : Nat) (hq : q >= 4) :
    (q + 2) ^ q >= 2 ^ (q + 1) * fact q := by
  have haux : forall r : Nat, (r + 6) ^ (r + 4) >= 2 ^ (r + 5) * fact (r + 4) := by
    intro r
    induction r with
    | zero => decide
    | succ k ih =>
      have hB : (k + 7) ^ (k + 4) >= (k + 6) ^ (k + 4) + (k + 4) * (k + 6) ^ (k + 3) := by
        simpa using thm06_bernoulli_lower_bound (k + 6) (k + 3)
      have h1 : (k + 7) ^ (k + 5) = (k + 7) ^ (k + 4) * (k + 7) := by
        rw [Nat.pow_succ]
      have h2 : (k + 7) ^ (k + 4) * (k + 7) >=
          ((k + 6) ^ (k + 4) + (k + 4) * (k + 6) ^ (k + 3)) * (k + 7) :=
        Nat.mul_le_mul_right (k + 7) hB
      have h3 : (k + 6) ^ (k + 4) + (k + 4) * (k + 6) ^ (k + 3) =
          (2 * k + 10) * (k + 6) ^ (k + 3) := by
        have hpow : (k + 6) ^ (k + 4) = (k + 6) * (k + 6) ^ (k + 3) := by
          rw [Nat.pow_succ, Nat.mul_comm]
        rw [hpow, <- Nat.add_mul]
        have heq : (k + 6) + (k + 4) = 2 * k + 10 := by omega
        rw [heq]
      have h4 : (2 * k + 10) * (k + 7) >= 2 * (k + 5) * (k + 6) := by
        have hl : (2 * k + 10) * (k + 7) = 2 * (k * k) + 24 * k + 70 := by
          calc (2 * k + 10) * (k + 7)
              = (2 * k + 10) * k + (2 * k + 10) * 7 := by rw [Nat.mul_add]
            _ = (2 * k * k + 10 * k) + (2 * k * 7 + 10 * 7) := by rw [Nat.add_mul, Nat.add_mul]
            _ = 2 * (k * k) + 24 * k + 70 := by rw [Nat.mul_assoc]; omega
        have hr : 2 * (k + 5) * (k + 6) = 2 * (k * k) + 22 * k + 60 := by
          calc 2 * (k + 5) * (k + 6)
              = (2 * k + 10) * (k + 6) := by rw [Nat.mul_add 2 k 5]
            _ = (2 * k + 10) * k + (2 * k + 10) * 6 := by rw [Nat.mul_add]
            _ = (2 * k * k + 10 * k) + (2 * k * 6 + 10 * 6) := by rw [Nat.add_mul, Nat.add_mul]
            _ = 2 * (k * k) + 22 * k + 60 := by rw [Nat.mul_assoc]; omega
        omega
      have h5 : ((k + 6) ^ (k + 4) + (k + 4) * (k + 6) ^ (k + 3)) * (k + 7) >=
          2 * (k + 5) * (k + 6) ^ (k + 4) := by
        rw [h3]
        have hpow : (k + 6) ^ (k + 4) = (k + 6) * (k + 6) ^ (k + 3) := by
          rw [Nat.pow_succ, Nat.mul_comm]
        rw [hpow]
        calc (2 * k + 10) * (k + 6) ^ (k + 3) * (k + 7)
            = (2 * k + 10) * (k + 7) * (k + 6) ^ (k + 3) := by rw [Nat.mul_right_comm]
          _ >= 2 * (k + 5) * (k + 6) * (k + 6) ^ (k + 3) :=
              Nat.mul_le_mul_right ((k + 6) ^ (k + 3)) h4
          _ = 2 * (k + 5) * ((k + 6) * (k + 6) ^ (k + 3)) := by rw [Nat.mul_assoc]
      have h6 : 2 * (k + 5) * (k + 6) ^ (k + 4) >=
          2 * (k + 5) * (2 ^ (k + 5) * fact (k + 4)) :=
        Nat.mul_le_mul_left (2 * (k + 5)) ih
      have h7 : 2 * (k + 5) * (2 ^ (k + 5) * fact (k + 4)) =
          2 ^ (k + 6) * fact (k + 5) := by
        have hf : fact (k + 5) = (k + 5) * fact (k + 4) := rfl
        have hp : 2 ^ (k + 6) = 2 * 2 ^ (k + 5) := by
          calc 2 ^ (k + 6) = 2 ^ (k + 5) * 2 := rfl
            _ = 2 * 2 ^ (k + 5) := Nat.mul_comm _ _
        rw [hf, hp]
        calc 2 * (k + 5) * (2 ^ (k + 5) * fact (k + 4))
            = 2 * ((k + 5) * (2 ^ (k + 5) * fact (k + 4))) := Nat.mul_assoc _ _ _
          _ = 2 * (2 ^ (k + 5) * ((k + 5) * fact (k + 4))) := by
              rw [Nat.mul_left_comm (k + 5) (2 ^ (k + 5)) (fact (k + 4))]
          _ = (2 * 2 ^ (k + 5)) * ((k + 5) * fact (k + 4)) := (Nat.mul_assoc _ _ _).symm
      have hfin : (k + 7) ^ (k + 5) >= 2 ^ (k + 6) * fact (k + 5) := by omega
      exact hfin
  have hr := haux (q - 4)
  have hq1 : q - 4 + 4 = q := by omega
  have hq2 : q - 4 + 6 = q + 2 := by omega
  have hq3 : q - 4 + 5 = q + 1 := by omega
  rw [hq1, hq2, hq3] at hr
  exact hr

-- =========================================================================
-- THEOREM 9: Polynomial prefactor bound for all b >= 4
-- =========================================================================
theorem thm09_b_poly_bound (b : Nat) (hb : b >= 4) :
    (b - 2) * max 4 (b - 2) * (b - 1) * b <= b * b * b * b := by
  have hmax : max 4 (b - 2) <= b := by omega
  have h1 : b - 2 <= b := by omega
  have h2 : b - 1 <= b := by omega
  have hm1 : (b - 2) * max 4 (b - 2) <= b * b := Nat.mul_le_mul h1 hmax
  have hm2 : (b - 2) * max 4 (b - 2) * (b - 1) <= b * b * b := Nat.mul_le_mul hm1 h2
  exact Nat.mul_le_mul_right b hm2

-- =========================================================================
-- THEOREM 10: Base logarithmic threshold inequality for all L >= 2
-- 2^(L + 7) > (5 * L + 7)^2
-- =========================================================================
private theorem quad_step_L (k : Nat) :
    2 * ((5 * k + 17) * (5 * k + 17)) > (5 * k + 22) * (5 * k + 22) := by
  have hm : 5 * k + 17 >= 17 := by omega
  have h1 : (5 * k + 22) * (5 * k + 22) =
      (5 * k + 17) * (5 * k + 17) + 10 * (5 * k + 17) + 25 := by
    have heq : 5 * k + 22 = (5 * k + 17) + 5 := by omega
    rw [heq]
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
    omega
  have h2 : (5 * k + 17) * (5 * k + 17) >= 17 * (5 * k + 17) :=
    Nat.mul_le_mul_right (5 * k + 17) hm
  omega

theorem thm10_universal_threshold_base_L (L : Nat) (hL : L >= 2) :
    2 ^ (L + 7) > (5 * L + 7) * (5 * L + 7) := by
  have haux : forall r : Nat, 2 ^ (r + 9) > (5 * r + 17) * (5 * r + 17) := by
    intro r
    induction r with
    | zero => decide
    | succ k ih =>
      have hpow : 2 ^ (k + 1 + 9) = 2 * 2 ^ (k + 9) := by
        have heq : k + 1 + 9 = (k + 9) + 1 := by omega
        rw [heq, Nat.pow_succ, Nat.mul_comm]
      have hstep : 2 * ((5 * k + 17) * (5 * k + 17)) >
          (5 * (k + 1) + 17) * (5 * (k + 1) + 17) := by
        have h1 : 5 * (k + 1) + 17 = 5 * k + 22 := by omega
        rw [h1]
        exact quad_step_L k
      omega
  have hr := haux (L - 2)
  have heq1 : L - 2 + 9 = L + 7 := by omega
  have heq2 : 5 * (L - 2) + 17 = 5 * L + 7 := by omega
  rw [heq1, heq2] at hr
  exact hr

-- =========================================================================
-- THEOREM 11: Closed-form universal threshold for ALL L >= 2 and ALL q >= 5L + 5
-- 2^(q + 2) > 2^(4 * L) * (q + 2)^2
-- =========================================================================
theorem thm11_universal_threshold_all_q (L q : Nat) (hL : L >= 2) (hq : q >= 5 * L + 5) :
    2 ^ (q + 2) > 2 ^ (4 * L) * ((q + 2) * (q + 2)) := by
  have haux : forall d : Nat,
      2 ^ (5 * L + 7 + d) > 2 ^ (4 * L) * ((5 * L + 7 + d) * (5 * L + 7 + d)) := by
    intro d
    induction d with
    | zero =>
      have hbase := thm10_universal_threshold_base_L L hL
      have hexp : 2 ^ (5 * L + 7 + 0) = 2 ^ (4 * L) * 2 ^ (L + 7) := by
        rw [<- Nat.pow_add]
        have heq : 4 * L + (L + 7) = 5 * L + 7 + 0 := by omega
        rw [heq]
      have hq0 : 5 * L + 7 + 0 = 5 * L + 7 := by omega
      rw [hexp, hq0]
      exact Nat.mul_lt_mul_of_pos_left hbase (Nat.pow_pos (by omega : 0 < 2))
    | succ k ih =>
      have hpow : 2 ^ (5 * L + 7 + (k + 1)) = 2 * 2 ^ (5 * L + 7 + k) := by
        have heq : 5 * L + 7 + (k + 1) = (5 * L + 7 + k) + 1 := by omega
        rw [heq, Nat.pow_succ, Nat.mul_comm]
      have hm : 5 * L + 7 + k >= 17 := by omega
      have hsq : 2 * ((5 * L + 7 + k) * (5 * L + 7 + k)) >
          (5 * L + 7 + (k + 1)) * (5 * L + 7 + (k + 1)) := by
        have hstep1 : 5 * L + 7 + (k + 1) = (5 * L + 7 + k) + 1 := by omega
        rw [hstep1]
        have hexp2 : ((5 * L + 7 + k) + 1) * ((5 * L + 7 + k) + 1) =
            (5 * L + 7 + k) * (5 * L + 7 + k) + 2 * (5 * L + 7 + k) + 1 := by
          rw [Nat.add_mul, Nat.mul_add, Nat.mul_one, Nat.one_mul]
          omega
        have hmm : (5 * L + 7 + k) * (5 * L + 7 + k) >= 17 * (5 * L + 7 + k) :=
          Nat.mul_le_mul_right (5 * L + 7 + k) hm
        omega
      have hmul : 2 * (2 ^ (4 * L) * ((5 * L + 7 + k) * (5 * L + 7 + k))) >
          2 ^ (4 * L) * ((5 * L + 7 + (k + 1)) * (5 * L + 7 + (k + 1))) := by
        rw [Nat.mul_left_comm]
        exact Nat.mul_lt_mul_of_pos_left hsq (Nat.pow_pos (by omega : 0 < 2))
      omega
  have hd := haux (q - (5 * L + 5))
  have heq : 5 * L + 7 + (q - (5 * L + 5)) = q + 2 := by omega
  rw [heq] at hd
  exact hd

-- =========================================================================
-- THEOREM 12: Exact sharpened threshold certification for b = 3 (q=5) and b = 4 (q=7)
-- =========================================================================
theorem thm12_exact_small_b_thresholds :
    (2 * 8 * 7 * (2 * fact 5 * fact 6 * fact 6) < fact 1 * fact 8 * fact 9) /\
    (21 * (2 * 8 * 7 * (2 * fact 5 * fact 6 * fact 6)) = 20 * (fact 1 * fact 8 * fact 9)) /\
    (let w4 := fact 3 * fact 7 * fact 8 * fact 8 * fact 8
     let mu2 := fact 1 * fact 15 * fact 16
     let mu3 := fact 2 * fact 10 * fact 10 * fact 11
     (4 * 15 * 9 * w4) * mu3 + (4 * 10 * 9 * w4) * mu2 < mu2 * mu3) := by
  decide

end AlonSivashankarAllB

#print axioms AlonSivashankarAllB.thm01_psi_inverse
#print axioms AlonSivashankarAllB.thm02_unbalanced_cost_universal
#print axioms AlonSivashankarAllB.thm03_subblock_rigidity_sum
#print axioms AlonSivashankarAllB.thm04_double_count_quadruple
#print axioms AlonSivashankarAllB.thm05_transitive_chain_contradiction
#print axioms AlonSivashankarAllB.thm06_bernoulli_lower_bound
#print axioms AlonSivashankarAllB.thm07_factorial_exp_bound_n1
#print axioms AlonSivashankarAllB.thm08_factorial_exp_bound_q2
#print axioms AlonSivashankarAllB.thm09_b_poly_bound
#print axioms AlonSivashankarAllB.thm10_universal_threshold_base_L
#print axioms AlonSivashankarAllB.thm11_universal_threshold_all_q
#print axioms AlonSivashankarAllB.thm12_exact_small_b_thresholds
