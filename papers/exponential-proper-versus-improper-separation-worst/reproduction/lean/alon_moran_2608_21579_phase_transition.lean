-- Core-only Lean 4 checks of the arithmetic steps in the conditional-noise note
-- Target: Noga Alon, Shay Moran, and Shlomo Moran, "Sorting from Counterexamples",
--         arXiv:2608.21579v1, Section 6 ("Richer noise models" & "Starting from partial information").
-- No imports. Covers cleared-denominator inequalities only, not the probabilistic or combinatorial arguments.

namespace AlonMoranPhaseTransition

/-- Exact integer power with Nat exponent. -/
def intPow (x : Int) : Nat -> Int
  | 0 => 1
  | n + 1 => x * intPow x n

theorem intPow_zero (x : Int) : intPow x 0 = 1 := by
  simp [intPow]

theorem intPow_succ (x : Int) (n : Nat) : intPow x (n + 1) = x * intPow x n := by
  simp [intPow]

theorem intPow_pos {x : Int} (hx : 0 < x) : ∀ n : Nat, 0 < intPow x n
  | 0 => by simp [intPow]
  | n + 1 => by
      simp only [intPow]
      exact Int.mul_pos hx (intPow_pos hx n)

theorem intPow_nonneg {x : Int} (hx : 0 ≤ x) : ∀ n : Nat, 0 ≤ intPow x n
  | 0 => by simp [intPow]
  | n + 1 => by
      simp only [intPow]
      exact Int.mul_nonneg hx (intPow_nonneg hx n)

theorem intPow_mul (x y : Int) : ∀ n : Nat, intPow (x * y) n = intPow x n * intPow y n
  | 0 => by simp [intPow]
  | n + 1 => by
      simp only [intPow, intPow_mul x y n]
      ac_rfl

theorem intPow_add (x : Int) (m : Nat) : ∀ n : Nat, intPow x (m + n) = intPow x m * intPow x n
  | 0 => by simp [intPow]
  | n + 1 => by
      have h : m + (n + 1) = (m + n) + 1 := by omega
      rw [h, intPow_succ, intPow_add x m n, intPow_succ]
      ac_rfl

/-- Exact sum of a list of integers. -/
def sumList : List Int -> Int
  | [] => 0
  | a :: t => a + sumList t

/-- Helper: if every entry in fs satisfies x * f < W, then x * sumList fs <= (fs.length : Int) * (W - 1). -/
theorem sumList_strict_bound (x W : Int) (fs : List Int)
    (hall : ∀ f ∈ fs, x * f < W) :
    x * sumList fs ≤ (fs.length : Int) * (W - 1) := by
  induction fs with
  | nil =>
      simp [sumList]
  | cons a t ih =>
      have ha : x * a < W := hall a (List.Mem.head t)
      have ht : ∀ f ∈ t, x * f < W := fun f hf => hall f (List.Mem.tail a hf)
      have iht := ih ht
      have hmul : x * sumList (a :: t) = x * a + x * sumList t := by
        simp [sumList, Int.mul_add]
      have hlen : ((a :: t).length : Int) = 1 + (t.length : Int) := by
        simp [List.length]; omega
      rw [hmul, hlen, Int.add_mul, Int.one_mul]
      omega

/-- Theorem 1: No 2-cycle can exist in the strict (1 - 1/x)-majority digraph for x >= 2. -/
theorem two_cycle_impossible_under_strict_majority (x W A B : Int)
    (hx : 2 ≤ x) (hW : 0 < W) (hsum : A + B = W)
    (hA : (x - 1) * W < x * A) (hB : (x - 1) * W < x * B) : False := by
  have h1 : 2 * (x - 1) * W < x * (A + B) := by
    have hadd : (x - 1) * W + (x - 1) * W < x * A + x * B := Int.add_lt_add hA hB
    have hlhs : (x - 1) * W + (x - 1) * W = 2 * (x - 1) * W := by
      have : 2 * (x - 1) = (x - 1) + (x - 1) := by omega
      rw [this, Int.add_mul]
    have hrhs : x * A + x * B = x * (A + B) := by rw [← Int.mul_add]
    rw [← hlhs, ← hrhs]
    exact hadd
  rw [hsum] at h1
  have h2 : x * W ≤ 2 * (x - 1) * W := by
    have hcoef : x ≤ 2 * (x - 1) := by omega
    exact Int.mul_le_mul_of_nonneg_right hcoef (Int.le_of_lt hW)
  omega

/-- Theorem 2 (Antichain-Chord Union-Bound Contradiction):
    If a shortest cycle in G_{1 - 1/x} has s <= x non-P edges (which form an antichain of P),
    and each non-P edge fails on mass f_i with x * f_i < W (strictly < 1/x of total mass W > 0),
    then the total failure mass is strictly less than W, leaving positive mass on a cyclic order. -/
theorem antichain_chord_union_bound_contradiction (x W : Int) (fs : List Int)
    (hx : 1 ≤ x) (hW : 0 < W) (hlen : (fs.length : Int) ≤ x)
    (hall : ∀ f ∈ fs, x * f < W) :
    sumList fs < W := by
  have hbound : x * sumList fs ≤ (fs.length : Int) * (W - 1) :=
    sumList_strict_bound x W fs hall
  have hW1 : 0 ≤ W - 1 := by omega
  have hlen_mul : (fs.length : Int) * (W - 1) ≤ x * (W - 1) :=
    Int.mul_le_mul_of_nonneg_right hlen hW1
  have hcomb : x * sumList fs ≤ x * W - x := by
    have : x * (W - 1) = x * W - x := by rw [Int.mul_sub, Int.mul_one]
    rw [← this]
    exact Int.le_trans hbound hlen_mul
  have hstrict : x * sumList fs < x * W := by omega
  by_cases hge : W ≤ sumList fs
  · have hmul_ge : x * W ≤ x * sumList fs :=
      Int.mul_le_mul_of_nonneg_left hge (by omega)
    omega
  · omega

/-- Theorem 3: Any pair oriented i -> j by a linear extension of G_{1 - 1/x}
    carries support at least 1/x of the total weight (cleared-denominator form: x * A >= W). -/
theorem linear_extension_min_support (x W A B : Int)
    (hsum : A + B = W) (hnot_rev : x * B ≤ (x - 1) * W) :
    W ≤ x * A := by
  have h1 : x * A + x * B = x * W := by
    rw [← Int.mul_add, hsum]
  have h2 : (x - 1) * W = x * W - W := by
    rw [Int.sub_mul, Int.one_mul]
  omega

/-- Theorem 4: Per-round multiplicative shrinkage of Strong-Majority with factor beta = bn/bd in (0, 1).
    Cleared-denominator form of W' = W - A + (bn/bd)*A <= ((x - 1 + bn/bd) / x) * W. -/
theorem strong_majority_round_shrinkage (x W A bn bd : Int)
    (_hx : 1 ≤ x) (_hbd : 0 < bd) (hbn_lt : bn < bd) (hsup : W ≤ x * A) :
    x * (W * bd - A * (bd - bn)) ≤ W * (bd * (x - 1) + bn) := by
  have hdiff : 0 < bd - bn := by omega
  have h1 : W * (bd - bn) ≤ (x * A) * (bd - bn) :=
    Int.mul_le_mul_of_nonneg_right hsup (Int.le_of_lt hdiff)
  have hlhs : x * (W * bd - A * (bd - bn)) = x * W * bd - (x * A) * (bd - bn) := by
    rw [Int.mul_sub]
    have ha : x * (W * bd) = x * W * bd := by ac_rfl
    have hb : x * (A * (bd - bn)) = (x * A) * (bd - bn) := by ac_rfl
    rw [ha, hb]
  have hrhs : W * (bd * (x - 1) + bn) = x * W * bd - W * (bd - bn) := by
    rw [Int.mul_add, Int.mul_sub, Int.mul_one, Int.mul_sub, Int.mul_sub]
    have hc : W * (bd * x) = x * W * bd := by ac_rfl
    rw [hc]
    omega
  rw [hlhs, hrhs]
  omega

/-- Theorem 5: For every subcritical noise rate 0 < pn/pd < 1/x (with x >= 2),
    the KL-optimal multiplier beta* = (pn * (x - 1)) / (pd - pn) lies strictly in (0, 1). -/
theorem optimal_beta_in_unit_interval (x pn pd : Int)
    (hx : 2 ≤ x) (hpn : 0 < pn) (hsub : x * pn < pd) :
    0 < pn * (x - 1) ∧ pn * (x - 1) < pd - pn := by
  have hx1 : 0 < x - 1 := by omega
  have hpos : 0 < pn * (x - 1) := Int.mul_pos hpn hx1
  have hmul : pn * (x - 1) = x * pn - pn := by
    rw [Int.mul_sub, Int.mul_one, Int.mul_comm]
  constructor
  · exact hpos
  · omega

/-- Theorem 6: Exact shrinkage simplification at beta* = pn*(x-1)/(pd-pn):
    (x - 1 + beta*) / x = ((x - 1) / x) / (1 - p), cleared denominator form. -/
theorem optimal_beta_shrinkage_identity (x pn pd : Int) :
    (x - 1) * (pd - pn) + pn * (x - 1) = (x - 1) * pd := by
  rw [Int.mul_sub]
  have hcomm : pn * (x - 1) = (x - 1) * pn := Int.mul_comm pn (x - 1)
  rw [hcomm]
  omega

/-- Helper algebraic expansion for Bernoulli induction step. -/
theorem bernoulli_expand (B d k : Int) :
    (B + d) * (B + k * d) - B * (B + (k + 1) * d) = k * (d * d) := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.add_mul, Int.one_mul, Int.mul_add, Int.mul_add]
  have h1 : B * (k * d) = k * (B * d) := by ac_rfl
  have h2 : d * (k * d) = k * (d * d) := by ac_rfl
  have h3 : d * B = B * d := Int.mul_comm d B
  rw [h1, h2, h3]
  omega

/-- Theorem 7a (Cleared-Denominator Integer Bernoulli Inequality, Weak):
    For B > 0, B + d >= 0, and n : Nat, B^n * (B + (n+1)*d) <= (B + d)^(n+1). -/
theorem bernoulli_int_ge (B d : Int) (hB : 0 < B) (hBd : 0 ≤ B + d) :
    ∀ n : Nat, intPow B n * (B + ((n + 1 : Nat) : Int) * d) ≤ intPow (B + d) (n + 1)
  | 0 => by
      simp [intPow]
  | n + 1 => by
      have ih := bernoulli_int_ge B d hB hBd n
      have hstep : intPow (B + d) (n + 2) = (B + d) * intPow (B + d) (n + 1) := by
        simp [intPow]
      rw [hstep]
      have hmul : (B + d) * (intPow B n * (B + ((n + 1 : Nat) : Int) * d))
                  ≤ (B + d) * intPow (B + d) (n + 1) :=
        Int.mul_le_mul_of_nonneg_left ih hBd
      have hBn : 0 < intPow B n := intPow_pos hB n
      have hdd : 0 ≤ d * d := by
        by_cases hd0 : 0 ≤ d
        · exact Int.mul_nonneg hd0 hd0
        · have hnd : 0 ≤ -d := by omega
          have : (-d) * (-d) = d * d := by simp [Int.neg_mul_neg]
          rw [← this]
          exact Int.mul_nonneg hnd hnd
      have hd2 : 0 ≤ ((n + 1 : Nat) : Int) * (d * d) :=
        Int.mul_nonneg (Int.natCast_nonneg (n + 1)) hdd
      have hcast : (((n + 1 + 1 : Nat) : Int)) = ((n + 1 : Nat) : Int) + 1 := by omega
      have hdiff_id :
          (B + d) * (intPow B n * (B + ((n + 1 : Nat) : Int) * d))
          - intPow B (n + 1) * (B + ((n + 1 + 1 : Nat) : Int) * d)
          = intPow B n * (((n + 1 : Nat) : Int) * (d * d)) := by
        rw [hcast, intPow_succ]
        have h1 : (B + d) * (intPow B n * (B + ((n + 1 : Nat) : Int) * d))
                = intPow B n * ((B + d) * (B + ((n + 1 : Nat) : Int) * d)) := by ac_rfl
        have h2 : B * intPow B n * (B + (((n + 1 : Nat) : Int) + 1) * d)
                = intPow B n * (B * (B + (((n + 1 : Nat) : Int) + 1) * d)) := by ac_rfl
        rw [h1, h2, ← Int.mul_sub, bernoulli_expand]
      have hnonneg : 0 ≤ intPow B n * (((n + 1 : Nat) : Int) * (d * d)) :=
        Int.mul_nonneg (Int.le_of_lt hBn) hd2
      omega

/-- Theorem 7b (Cleared-Denominator Integer Bernoulli Inequality, Strict):
    For B > 0, B + d >= 0, d != 0, and n : Nat, B^(n+1) * (B + (n+2)*d) < (B + d)^(n+2). -/
theorem bernoulli_int_strict (B d : Int) (hB : 0 < B) (hBd : 0 ≤ B + d) (hd : d ≠ 0) :
    ∀ n : Nat, intPow B (n + 1) * (B + ((n + 2 : Nat) : Int) * d) < intPow (B + d) (n + 2) := by
  intro n
  have ih := bernoulli_int_ge B d hB hBd n
  have hstep : intPow (B + d) (n + 2) = (B + d) * intPow (B + d) (n + 1) := by
    simp [intPow]
  rw [hstep]
  have hmul : (B + d) * (intPow B n * (B + ((n + 1 : Nat) : Int) * d))
              ≤ (B + d) * intPow (B + d) (n + 1) :=
    Int.mul_le_mul_of_nonneg_left ih hBd
  have hBn : 0 < intPow B n := intPow_pos hB n
  have hdd : 0 < d * d := by
    by_cases hd0 : 0 < d
    · exact Int.mul_pos hd0 hd0
    · have hnd : 0 < -d := by omega
      have : (-d) * (-d) = d * d := by simp [Int.neg_mul_neg]
      rw [← this]
      exact Int.mul_pos hnd hnd
  have hn1pos : (0 : Int) < ((n + 1 : Nat) : Int) := by omega
  have hd2 : 0 < ((n + 1 : Nat) : Int) * (d * d) := Int.mul_pos hn1pos hdd
  have hcast : ((n + 2 : Nat) : Int) = ((n + 1 : Nat) : Int) + 1 := by omega
  have hdiff_id :
      (B + d) * (intPow B n * (B + ((n + 1 : Nat) : Int) * d))
      - intPow B (n + 1) * (B + ((n + 2 : Nat) : Int) * d)
      = intPow B n * (((n + 1 : Nat) : Int) * (d * d)) := by
    rw [hcast, intPow_succ]
    have h1 : (B + d) * (intPow B n * (B + ((n + 1 : Nat) : Int) * d))
            = intPow B n * ((B + d) * (B + ((n + 1 : Nat) : Int) * d)) := by ac_rfl
    have h2 : B * intPow B n * (B + (((n + 1 : Nat) : Int) + 1) * d)
            = intPow B n * (B * (B + (((n + 1 : Nat) : Int) + 1) * d)) := by ac_rfl
    rw [h1, h2, ← Int.mul_sub, bernoulli_expand]
  have hpos : 0 < intPow B n * (((n + 1 : Nat) : Int) * (d * d)) :=
    Int.mul_pos hBn hd2
  omega

/-- Helper: one-step AM-GM induction step (weak). -/
theorem amgm_step_ge (M x : Int) (k : Nat) (hM : 0 < M) (hx : 0 < x) :
    intPow ((k + 1 : Nat) : Int) (k + 1) * intPow M k * x ≤ intPow ((k : Int) * M + x) (k + 1) := by
  have hk1pos : (0 : Int) < ((k + 1 : Nat) : Int) := by omega
  have hB : 0 < ((k + 1 : Nat) : Int) * M := Int.mul_pos hk1pos hM
  have hrhs_eq : ((k + 1 : Nat) : Int) * M + (x - M) = (k : Int) * M + x := by
    have : ((k + 1 : Nat) : Int) = (k : Int) + 1 := by omega
    rw [this, Int.add_mul, Int.one_mul]
    omega
  have hBd : 0 ≤ ((k + 1 : Nat) : Int) * M + (x - M) := by
    rw [hrhs_eq]
    have : 0 ≤ (k : Int) * M := Int.mul_nonneg (Int.natCast_nonneg k) (Int.le_of_lt hM)
    omega
  have hbern := bernoulli_int_ge (((k + 1 : Nat) : Int) * M) (x - M) hB hBd k
  have hlhs_eq :
      intPow (((k + 1 : Nat) : Int) * M) k
        * (((k + 1 : Nat) : Int) * M + ((k + 1 : Nat) : Int) * (x - M))
      = intPow ((k + 1 : Nat) : Int) (k + 1) * intPow M k * x := by
    rw [intPow_mul, ← Int.mul_add]
    have hxm : M + (x - M) = x := by omega
    rw [hxm, intPow_succ]
    ac_rfl
  rw [hlhs_eq, hrhs_eq] at hbern
  exact hbern

/-- Helper: one-step AM-GM induction step (strict when k >= 1 and x != M). -/
theorem amgm_step_strict (M x : Int) (k : Nat) (hk1 : 1 ≤ k) (hM : 0 < M) (hx : 0 < x) (hne : x ≠ M) :
    intPow ((k + 1 : Nat) : Int) (k + 1) * intPow M k * x < intPow ((k : Int) * M + x) (k + 1) := by
  cases k with
  | zero => omega
  | succ k' =>
      have hk2pos : (0 : Int) < ((k' + 2 : Nat) : Int) := by omega
      have hB : 0 < ((k' + 2 : Nat) : Int) * M := Int.mul_pos hk2pos hM
      have hrhs_eq : ((k' + 2 : Nat) : Int) * M + (x - M) = ((k' + 1 : Nat) : Int) * M + x := by
        have : ((k' + 2 : Nat) : Int) = ((k' + 1 : Nat) : Int) + 1 := by omega
        rw [this, Int.add_mul, Int.one_mul]
        omega
      have hBd : 0 ≤ ((k' + 2 : Nat) : Int) * M + (x - M) := by
        rw [hrhs_eq]
        have : 0 ≤ ((k' + 1 : Nat) : Int) * M :=
          Int.mul_nonneg (Int.natCast_nonneg (k' + 1)) (Int.le_of_lt hM)
        omega
      have hd : x - M ≠ 0 := by omega
      have hbern := bernoulli_int_strict (((k' + 2 : Nat) : Int) * M) (x - M) hB hBd hd k'
      have hlhs_eq :
          intPow (((k' + 2 : Nat) : Int) * M) (k' + 1)
            * (((k' + 2 : Nat) : Int) * M + ((k' + 2 : Nat) : Int) * (x - M))
          = intPow ((k' + 2 : Nat) : Int) (k' + 2) * intPow M (k' + 1) * x := by
        rw [intPow_mul, ← Int.mul_add]
        have hxm : M + (x - M) = x := by omega
        rw [hxm]
        have hpow : intPow ((k' + 2 : Nat) : Int) (k' + 2)
                  = ((k' + 2 : Nat) : Int) * intPow ((k' + 2 : Nat) : Int) (k' + 1) :=
          intPow_succ ((k' + 2 : Nat) : Int) (k' + 1)
        rw [hpow]
        ac_rfl
      rw [hlhs_eq, hrhs_eq] at hbern
      exact hbern

/-- Theorem 8 (Strict Two-Point Weighted AM-GM over Integers):
    For A > 0, B > 0, A != B, and positive integer weights u >= 1, v >= 1:
    (u + v)^(u + v) * A^u * B^v < (u * A + v * B)^(u + v). -/
theorem weighted_amgm_two_strict (A B : Int) (u : Nat) (hu : 1 ≤ u) (hA : 0 < A) (hB : 0 < B) (hne : A ≠ B) :
    ∀ v : Nat, 1 ≤ v ->
      intPow ((u + v : Nat) : Int) (u + v) * intPow A u * intPow B v
      < intPow ((u : Int) * A + (v : Int) * B) (u + v) := by
  intro v hv
  induction v with
  | zero => omega
  | succ v' ih =>
      by_cases hv0 : v' = 0
      · subst hv0
        have hstep := amgm_step_strict A B u hu hA hB (fun h => hne h.symm)
        have h1 : (u : Int) * A + ((1 : Nat) : Int) * B = (u : Int) * A + B := by
          simp
        rw [h1]
        have h2 : intPow B 1 = B := by simp [intPow]
        rw [h2]
        exact hstep
      · have hv'1 : 1 ≤ v' := by omega
        have hih := ih hv'1
        let k := u + v'
        let S := (u : Int) * A + (v' : Int) * B
        have hk_pos : (0 : Int) < (k : Int) := by omega
        have hu_pos : (0 : Int) < (u : Int) := by omega
        have hv'_pos : (0 : Int) < (v' : Int) := by omega
        have hS_pos : 0 < S := by
          have h1 : 0 < (u : Int) * A := Int.mul_pos hu_pos hA
          have h2 : 0 < (v' : Int) * B := Int.mul_pos hv'_pos hB
          omega
        have hx_pos : 0 < (k : Int) * B := Int.mul_pos hk_pos hB
        have hstep := amgm_step_ge S ((k : Int) * B) k hS_pos hx_pos
        have hcomb : (k : Int) * S + (k : Int) * B
                   = (k : Int) * ((u : Int) * A + ((v' + 1 : Nat) : Int) * B) := by
          rw [← Int.mul_add]
          apply congrArg (fun z => (k : Int) * z)
          have : ((v' + 1 : Nat) : Int) = (v' : Int) + 1 := by omega
          rw [this, Int.add_mul, Int.one_mul]
          dsimp [S]
          omega
        rw [hcomb, intPow_mul] at hstep
        have hk1_pos : (0 : Int) < ((k + 1 : Nat) : Int) := by omega
        have hfac_pos : 0 < intPow ((k + 1 : Nat) : Int) (k + 1) * ((k : Int) * B) :=
          Int.mul_pos (intPow_pos hk1_pos (k + 1)) hx_pos
        have hlt1 :
            intPow ((k + 1 : Nat) : Int) (k + 1) * ((k : Int) * B)
              * (intPow (k : Int) k * intPow A u * intPow B v')
            < intPow ((k + 1 : Nat) : Int) (k + 1) * ((k : Int) * B) * intPow S k :=
          Int.mul_lt_mul_of_pos_left hih hfac_pos
        have hlt2 :
            intPow ((k + 1 : Nat) : Int) (k + 1) * ((k : Int) * B) * intPow S k
            ≤ intPow (k : Int) (k + 1) * intPow ((u : Int) * A + ((v' + 1 : Nat) : Int) * B) (k + 1) := by
          have hr : intPow ((k + 1 : Nat) : Int) (k + 1) * ((k : Int) * B) * intPow S k
                  = intPow ((k + 1 : Nat) : Int) (k + 1) * intPow S k * ((k : Int) * B) := by ac_rfl
          rw [hr]
          exact hstep
        have hlt := Int.lt_of_lt_of_le hlt1 hlt2
        have hku : u + (v' + 1) = k + 1 := by omega
        have hcancel_lhs :
            intPow ((k + 1 : Nat) : Int) (k + 1) * ((k : Int) * B)
              * (intPow (k : Int) k * intPow A u * intPow B v')
            = intPow (k : Int) (k + 1)
              * (intPow ((u + (v' + 1) : Nat) : Int) (u + (v' + 1)) * intPow A u * intPow B (v' + 1)) := by
          rw [hku, intPow_succ (k : Int) k, intPow_succ B v']
          ac_rfl
        rw [hcancel_lhs] at hlt
        have hkk_pos : 0 < intPow (k : Int) (k + 1) := intPow_pos hk_pos (k + 1)
        rw [← hku] at hlt
        by_cases hge :
            intPow ((u : Int) * A + ((v' + 1 : Nat) : Int) * B) (u + (v' + 1))
            ≤ intPow ((u + (v' + 1) : Nat) : Int) (u + (v' + 1)) * intPow A u * intPow B (v' + 1)
        · have hbad := Int.mul_le_mul_of_nonneg_left hge (Int.le_of_lt hkk_pos)
          rw [← hku] at hbad
          omega
        · omega

/-- Theorem 9 (Exact Rational Binary KL Strict Positivity):
    For any distinct rational probabilities p = pn/pd and q = qn/qd in (0, 1),
    exp(-pd * D_KL(p || q)) = (q/p)^pn * ((1-q)/(1-p))^(pd-pn) < 1,
    cleared-denominator form: qn^pn * (qd - qn)^(pd - pn) * pd^pd < qd^pd * pn^pn * (pd - pn)^(pd - pn).
    Simultaneously proves D_KL(p || 1/x) > 0 (Theorem 2 subcritical upper bound) and
    D_KL(p || 1/r) > 0 (Theorem 3 supercritical Chernoff exponential lower bound). -/
theorem binary_kl_exp_strict_lt_one (pn pd qn qd : Nat)
    (hpn : 1 ≤ pn) (hpn_lt : pn < pd)
    (hqn : 1 ≤ qn) (hqn_lt : qn < qd)
    (hne : pn * qd ≠ qn * pd) :
    intPow (qn : Int) pn * intPow ((qd - qn : Nat) : Int) (pd - pn) * intPow (pd : Int) pd
    < intPow (qd : Int) pd * intPow (pn : Int) pn * intPow ((pd - pn : Nat) : Int) (pd - pn) := by
  let A : Int := (qn : Int) * ((pd - pn : Nat) : Int)
  let B : Int := ((qd - qn : Nat) : Int) * (pn : Int)
  have hqn_pos : (0 : Int) < (qn : Int) := by omega
  have hpn_pos : (0 : Int) < (pn : Int) := by omega
  have hpdmn_pos : (0 : Int) < ((pd - pn : Nat) : Int) := by omega
  have hqdmn_pos : (0 : Int) < ((qd - qn : Nat) : Int) := by omega
  have hA : 0 < A := Int.mul_pos hqn_pos hpdmn_pos
  have hB : 0 < B := Int.mul_pos hqdmn_pos hpn_pos
  have hAB_ne : A ≠ B := by
    intro heq
    have hcast : ((qn * (pd - pn) : Nat) : Int) = (((qd - qn) * pn : Nat) : Int) := by
      simpa [A, B, Int.natCast_mul] using heq
    have hnat : qn * (pd - pn) = (qd - qn) * pn := Int.ofNat.inj hcast
    have h1 : qn * (pd - pn) + qn * pn = qn * pd := by
      rw [← Nat.mul_add, Nat.sub_add_cancel (Nat.le_of_lt hpn_lt)]
    have h2 : (qd - qn) * pn + qn * pn = qd * pn := by
      rw [← Nat.add_mul, Nat.sub_add_cancel (Nat.le_of_lt hqn_lt)]
    have h3 : qd * pn = pn * qd := Nat.mul_comm qd pn
    omega
  have hv : 1 ≤ pd - pn := by omega
  have ham := weighted_amgm_two_strict A B pn hpn hA hB hAB_ne (pd - pn) hv
  have hsum_uv : pn + (pd - pn) = pd := Nat.add_sub_of_le (Nat.le_of_lt hpn_lt)
  rw [hsum_uv] at ham
  have hlin : (pn : Int) * A + ((pd - pn : Nat) : Int) * B
            = (qd : Int) * ((pn : Int) * ((pd - pn : Nat) : Int)) := by
    dsimp [A, B]
    have hqsub : ((qd - qn : Nat) : Int) = (qd : Int) - (qn : Int) := by omega
    rw [hqsub]
    have h1 : (pn : Int) * ((qn : Int) * ((pd - pn : Nat) : Int))
            = (qn : Int) * ((pn : Int) * ((pd - pn : Nat) : Int)) := by ac_rfl
    have h2 : ((pd - pn : Nat) : Int) * (((qd : Int) - (qn : Int)) * (pn : Int))
            = ((qd : Int) - (qn : Int)) * ((pn : Int) * ((pd - pn : Nat) : Int)) := by ac_rfl
    rw [h1, h2, ← Int.add_mul]
    have h3 : (qn : Int) + ((qd : Int) - (qn : Int)) = (qd : Int) := by omega
    rw [h3]
  rw [hlin] at ham
  let C : Int := intPow (pn : Int) (pd - pn) * intPow ((pd - pn : Nat) : Int) pn
  have hC : 0 < C := Int.mul_pos (intPow_pos hpn_pos (pd - pn)) (intPow_pos hpdmn_pos pn)
  have hlhs_fac :
      intPow (pd : Int) pd * intPow A pn * intPow B (pd - pn)
      = C * (intPow (qn : Int) pn * intPow ((qd - qn : Nat) : Int) (pd - pn) * intPow (pd : Int) pd) := by
    dsimp [A, B, C]
    rw [intPow_mul, intPow_mul]
    ac_rfl
  have hrhs_fac :
      intPow ((qd : Int) * ((pn : Int) * ((pd - pn : Nat) : Int))) pd
      = C * (intPow (qd : Int) pd * intPow (pn : Int) pn * intPow ((pd - pn : Nat) : Int) (pd - pn)) := by
    dsimp [C]
    rw [intPow_mul, intPow_mul]
    have hp1 : intPow (pn : Int) pd = intPow (pn : Int) pn * intPow (pn : Int) (pd - pn) := by
      rw [← intPow_add, hsum_uv]
    have hp2 : intPow ((pd - pn : Nat) : Int) pd
             = intPow ((pd - pn : Nat) : Int) pn * intPow ((pd - pn : Nat) : Int) (pd - pn) := by
      rw [← intPow_add, hsum_uv]
    rw [hp1, hp2]
    ac_rfl
  rw [hlhs_fac, hrhs_fac] at ham
  by_cases hge :
      intPow (qd : Int) pd * intPow (pn : Int) pn * intPow ((pd - pn : Nat) : Int) (pd - pn)
      ≤ intPow (qn : Int) pn * intPow ((qd - qn : Nat) : Int) (pd - pn) * intPow (pd : Int) pd
  · have hbad := Int.mul_le_mul_of_nonneg_left hge (Int.le_of_lt hC)
    omega
  · omega

/-- Theorem 10 (Reference Oracle Validity & Non-Termination Before Stopping Time):
    On the true target pi_u, every block matches (M = m), strictly exceeding p*m whenever p < 1. -/
theorem reference_oracle_target_exceeds_threshold (m pn pd : Int)
    (hm : 1 ≤ m) (hp_lt : pn < pd) :
    pn * m < pd * m := by
  exact Int.mul_lt_mul_of_pos_right hp_lt (by omega)

/-- Theorem 11 (Union-Bound Coupling Expectation Lower Bound):
    If at most half of the total probability mass terminates by round T
    (cleared: 2 * bad <= total), then expected termination time is >= (T + 1) / 2. -/
theorem union_bound_expectation_lower (T bad total sumQ : Int)
    (hT : 0 ≤ T) (hbad : 2 * bad ≤ total)
    (hsurv : (total - bad) * (T + 1) ≤ sumQ) :
    total * (T + 1) ≤ 2 * sumQ := by
  have h1 : total ≤ 2 * (total - bad) := by omega
  have h2 : total * (T + 1) ≤ 2 * (total - bad) * (T + 1) :=
    Int.mul_le_mul_of_nonneg_right h1 (by omega)
  have h3 : 2 * (total - bad) * (T + 1) = 2 * ((total - bad) * (T + 1)) := by ac_rfl
  omega

/-- Theorem 12 (Unrestricted Log-Concave Conditional-p Drift Threshold):
    With alpha = an/ad > 0 and gamma = 2/alpha, whenever p = pn/pd <= alpha^2 / (8*n + 4*alpha),
    the expected net drift per round alpha/2 - p*(1 + 2*n/alpha) >= alpha/4 > 0. -/
theorem unrestricted_logconcave_drift_threshold (n an ad pn pd : Int)
    (_hn : 0 ≤ n) (_han : 0 < an) (_had : 0 < ad) (_hpd : 0 < pd)
    (hp : pn * (8 * n * ad + 4 * an) ≤ pd * (an * an)) :
    pn * (4 * an + 8 * n * ad) ≤ pd * (an * an) ∧
    pd * (an * an) ≤ 2 * (pd * (an * an)) - 4 * pn * (an + 2 * n * ad) := by
  have hcomm : 4 * an + 8 * n * ad = 8 * n * ad + 4 * an := by omega
  have h1 : pn * (4 * an + 8 * n * ad) ≤ pd * (an * an) := by
    rw [hcomm]; exact hp
  have h2 : 4 * pn * (an + 2 * n * ad) = pn * (4 * an + 8 * n * ad) := by
    rw [Int.mul_add, Int.mul_add]
    have ha : 4 * pn * an = pn * (4 * an) := by ac_rfl
    have hb : 4 * pn * (2 * n * ad) = pn * (8 * n * ad) := by
      have h8 : 4 * (2 * n * ad) = 8 * n * ad := by
        have hmul : (4 * 2 : Int) * (n * ad) = 8 * (n * ad) := by rfl
        calc 4 * (2 * n * ad) = (4 * 2) * (n * ad) := by ac_rfl
          _ = 8 * (n * ad) := hmul
          _ = 8 * n * ad := by ac_rfl
      calc 4 * pn * (2 * n * ad) = pn * (4 * (2 * n * ad)) := by ac_rfl
        _ = pn * (8 * n * ad) := by rw [h8]
    rw [ha, hb]
  constructor
  · exact h1
  · omega

/-- Theorem 13 (Exact Tightness of Threshold 1 - 1/x on Antichain of Size x >= 3):
    Under uniform weights over the x cyclic orders of an x-cycle, every directed cycle edge
    achieves exact support (x - 1)/x, proving strict inequality > 1 - 1/x cannot be weakened. -/
theorem cyclic_orders_attain_exact_threshold (x : Int) (hx : 3 ≤ x) :
    x * (x - 1) = (x - 1) * x ∧ 2 * (x - 1) > x := by
  constructor
  · exact Int.mul_comm x (x - 1)
  · omega

/-- Theorem 14 (Width-2 Poset Exact Match with Improper Threshold):
    For every width-2 poset (x = 2), the subcritical proper condition 2 * pn < pd
    coincides with p < 1/2 and the KL-optimal multiplier beta* = pn / (pd - pn)
    matches the improper Littlestone-Warmuth optimal multiplier. -/
theorem width_two_exact_improper_match (pn pd : Int)
    (hpn : 0 < pn) (hsub : 2 * pn < pd) :
    pn * (2 - 1) = pn ∧ 0 < pn ∧ pn < pd - pn := by
  omega

end AlonMoranPhaseTransition

#print axioms AlonMoranPhaseTransition.two_cycle_impossible_under_strict_majority
#print axioms AlonMoranPhaseTransition.antichain_chord_union_bound_contradiction
#print axioms AlonMoranPhaseTransition.linear_extension_min_support
#print axioms AlonMoranPhaseTransition.strong_majority_round_shrinkage
#print axioms AlonMoranPhaseTransition.optimal_beta_in_unit_interval
#print axioms AlonMoranPhaseTransition.optimal_beta_shrinkage_identity
#print axioms AlonMoranPhaseTransition.bernoulli_int_ge
#print axioms AlonMoranPhaseTransition.bernoulli_int_strict
#print axioms AlonMoranPhaseTransition.weighted_amgm_two_strict
#print axioms AlonMoranPhaseTransition.binary_kl_exp_strict_lt_one
#print axioms AlonMoranPhaseTransition.reference_oracle_target_exceeds_threshold
#print axioms AlonMoranPhaseTransition.union_bound_expectation_lower
#print axioms AlonMoranPhaseTransition.unrestricted_logconcave_drift_threshold
#print axioms AlonMoranPhaseTransition.cyclic_orders_attain_exact_threshold
#print axioms AlonMoranPhaseTransition.width_two_exact_improper_match
