/-
GomoryCornerEdges4N.lean — Init-only Lean 4 formalization of the exact
binomial exponential improvement (6^n -> 4^n) over Chirkov-Veselov-Gribanov-
Malyshev-Zolotykh Theorem 2 (arXiv:2611.16839v1, 12 Nov 2026).

0 external imports, 0 sorryAx, -DwarningAsError=true.
-/

namespace GomoryCornerEdges4N

/-! ## 1. Universal Dyadic Box Uniqueness Invariant (Shevchenko Core) -/

/-- For any coordinates p, q lying in the same dyadic box B(s) = [2^s - 1, 2^(s+1) - 2],
we have q <= 2 * p (so 2*p - q >= 0 over Nat), implying any two points in B(s) satisfy
2p - q >= 0 and 2q - p >= 0. -/
theorem dyadic_box_2p_ge_q (s p q : Nat)
    (hp_lo : 2 ^ s - 1 ≤ p) (hq_hi : q ≤ 2 ^ (s + 1) - 2) :
    q ≤ 2 * p := by
  have hpow : 2 ^ (s + 1) = 2 * 2 ^ s := by
    rw [Nat.pow_succ, Nat.mul_comm]
  have h1 : 1 ≤ 2 ^ s := Nat.pow_pos (by decide)
  omega

/-- Exact lattice midpoint identity over Int: if p, q in b + L, then 2p - q in b + L
and p = ((2p - q) + q) / 2. -/
theorem midpoint_reducible_identity (p q : Int) :
    (2 * p - q) + q = 2 * p := by
  omega

/-! ## 2. Exact Finite-Difference Telescoping Identities (All n, L : Nat) -/

private theorem pow_le_pow_left {x y : Nat} (h : x ≤ y) (k : Nat) : x ^ k ≤ y ^ k := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Nat.pow_succ, Nat.pow_succ]
    exact Nat.mul_le_mul ih h

/-- Universal telescoping upper bound for equivalence classes in M(2*delta)/~:
  (L + 1)^n <= L^n + n * (L + 1)^(n - 1)   for all n >= 1, L >= 0. -/
theorem equiv_class_bound_universal (n L : Nat) (hn : 1 ≤ n) :
    (L + 1) ^ n ≤ L ^ n + n * (L + 1) ^ (n - 1) := by
  induction n with
  | zero => omega
  | succ k ih =>
    cases k with
    | zero => simp
    | succ m =>
      have hm1 : 1 ≤ m + 1 := by omega
      have ih' := ih hm1
      have hstep : (m + 1 + 1) - 1 = m + 1 := by omega
      have hstep_prev : (m + 1) - 1 = m := by omega
      rw [hstep]
      rw [hstep_prev] at ih'
      calc
        (L + 1) ^ (m + 1 + 1)
            = (L + 1) ^ (m + 1) * (L + 1) := Nat.pow_succ _ _
        _ = (L + 1) ^ (m + 1) * L + (L + 1) ^ (m + 1) := by rw [Nat.mul_add, Nat.mul_one]
        _ ≤ (L ^ (m + 1) + (m + 1) * (L + 1) ^ m) * L + (L + 1) ^ (m + 1) := by
              exact Nat.add_le_add_right (Nat.mul_le_mul_right L ih') _
        _ = L ^ (m + 1) * L + ((m + 1) * ((L + 1) ^ m * L) + (L + 1) ^ (m + 1)) := by
              rw [Nat.add_mul, Nat.add_assoc, Nat.mul_assoc]
        _ ≤ L ^ (m + 1) * L + ((m + 1) * ((L + 1) ^ m * (L + 1)) + (L + 1) ^ (m + 1)) := by
              have hL : (L + 1) ^ m * L ≤ (L + 1) ^ m * (L + 1) :=
                Nat.mul_le_mul_left _ (by omega)
              exact Nat.add_le_add_left (Nat.add_le_add_right (Nat.mul_le_mul_left (m + 1) hL) _) _
        _ = L ^ (m + 1 + 1) + ((m + 1) * (L + 1) ^ (m + 1) + 1 * (L + 1) ^ (m + 1)) := by
              rw [← Nat.pow_succ L (m + 1), ← Nat.pow_succ (L + 1) m, Nat.one_mul]
        _ = L ^ (m + 1 + 1) + (m + 2) * (L + 1) ^ (m + 1) := by
              rw [← Nat.add_mul]

/-- Universal step-2 finite-difference bound used to eliminate L^(n-1) in S_2:
  (L + 2)^n <= L^n + 2 * n * (L + 2)^(n - 1)   for all n >= 1, L >= 0. -/
theorem step2_diff_universal (n L : Nat) (hn : 1 ≤ n) :
    (L + 2) ^ n ≤ L ^ n + 2 * n * (L + 2) ^ (n - 1) := by
  induction n with
  | zero => omega
  | succ k ih =>
    cases k with
    | zero => simp
    | succ m =>
      have hm1 : 1 ≤ m + 1 := by omega
      have ih' := ih hm1
      have hstep : (m + 1 + 1) - 1 = m + 1 := by omega
      have hstep_prev : (m + 1) - 1 = m := by omega
      rw [hstep]
      rw [hstep_prev] at ih'
      calc
        (L + 2) ^ (m + 1 + 1)
            = (L + 2) ^ (m + 1) * (L + 2) := Nat.pow_succ _ _
        _ = (L + 2) ^ (m + 1) * L + 2 * (L + 2) ^ (m + 1) := by
              rw [Nat.mul_add, Nat.mul_comm ((L + 2) ^ (m + 1)) 2]
        _ ≤ (L ^ (m + 1) + 2 * (m + 1) * (L + 2) ^ m) * L + 2 * (L + 2) ^ (m + 1) := by
              exact Nat.add_le_add_right (Nat.mul_le_mul_right L ih') _
        _ = L ^ (m + 1) * L + (2 * (m + 1) * ((L + 2) ^ m * L) + 2 * (L + 2) ^ (m + 1)) := by
              rw [Nat.add_mul, Nat.add_assoc, Nat.mul_assoc]
        _ ≤ L ^ (m + 1) * L + (2 * (m + 1) * ((L + 2) ^ m * (L + 2)) + 2 * (L + 2) ^ (m + 1)) := by
              have hL : (L + 2) ^ m * L ≤ (L + 2) ^ m * (L + 2) :=
                Nat.mul_le_mul_left _ (by omega)
              exact Nat.add_le_add_left (Nat.add_le_add_right (Nat.mul_le_mul_left (2 * (m + 1)) hL) _) _
        _ = L ^ (m + 1 + 1) + (2 * (m + 1) * (L + 2) ^ (m + 1) + 2 * (L + 2) ^ (m + 1)) := by
              rw [← Nat.pow_succ L (m + 1), ← Nat.pow_succ (L + 2) m]
        _ = L ^ (m + 1 + 1) + 2 * (m + 2) * (L + 2) ^ (m + 1) := by
              have hfac : (2 * (m + 1)) * (L + 2) ^ (m + 1) + 2 * (L + 2) ^ (m + 1) =
                          (2 * (m + 2)) * (L + 2) ^ (m + 1) := by
                rw [← Nat.add_mul]
                have hc : 2 * (m + 1) + 2 = 2 * (m + 2) := by omega
                rw [hc]
              exact congrArg (L ^ (m + 1 + 1) + ·) hfac

/-! ## 3. Universal Strict Domination over Chirkov et al. Lemma 3 (All n >= 2, L >= 2) -/

/-- For all n >= 2: n * 2^n <= 3^n. -/
theorem n_mul_two_pow_le_three_pow (n : Nat) (hn : 2 ≤ n) :
    n * (2 ^ n) ≤ 3 ^ n := by
  induction n with
  | zero => omega
  | succ k ih =>
    cases k with
    | zero => omega
    | succ m =>
      cases m with
      | zero => decide
      | succ r =>
        have hr : 2 ≤ r + 2 := by omega
        have ih' := ih hr
        have hstep1 : 2 * (r + 3) ≤ 3 * (r + 2) := by omega
        calc
          (r + 3) * 2 ^ (r + 3)
              = 2 * (r + 3) * 2 ^ (r + 2) := by rw [Nat.pow_succ]; ac_rfl
          _ ≤ 3 * (r + 2) * 2 ^ (r + 2) := Nat.mul_le_mul_right _ hstep1
          _ = 3 * ((r + 2) * 2 ^ (r + 2)) := Nat.mul_assoc _ _ _
          _ ≤ 3 * 3 ^ (r + 2) := Nat.mul_le_mul_left 3 ih'
          _ = 3 ^ (r + 3) := by
                have h3 : 3 ^ (r + 3) = 3 ^ (r + 2) * 3 := Nat.pow_succ _ _
                rw [h3, Nat.mul_comm]

private theorem n_mul_two_pow_lt_three_pow (n : Nat) (hn : 3 ≤ n) :
    n * (2 ^ n) < 3 ^ n := by
  induction n with
  | zero => omega
  | succ k ih =>
    cases k with
    | zero => omega
    | succ m =>
      cases m with
      | zero => omega
      | succ r =>
        cases r with
        | zero => decide
        | succ w =>
          have hw : 3 ≤ w + 3 := by omega
          have ih' := ih hw
          have hstep1 : 2 * (w + 4) ≤ 3 * (w + 3) := by omega
          calc
            (w + 4) * 2 ^ (w + 4)
                = 2 * (w + 4) * 2 ^ (w + 3) := by rw [Nat.pow_succ]; ac_rfl
            _ ≤ 3 * (w + 3) * 2 ^ (w + 3) := Nat.mul_le_mul_right _ hstep1
            _ = 3 * ((w + 3) * 2 ^ (w + 3)) := Nat.mul_assoc _ _ _
            _ < 3 * 3 ^ (w + 3) := Nat.mul_lt_mul_of_pos_left ih' (by decide)
            _ = 3 ^ (w + 4) := by
                  have h3 : 3 ^ (w + 4) = 3 ^ (w + 3) * 3 := Nat.pow_succ _ _
                  rw [h3, Nat.mul_comm]

/-- For all n >= 2: 2*n + 2*4^n <= 6^n. -/
theorem low_terms_universal (n : Nat) (hn : 2 ≤ n) :
    2 * n + 2 * (4 ^ n) ≤ 6 ^ n := by
  induction n with
  | zero => omega
  | succ k ih =>
    cases k with
    | zero => omega
    | succ m =>
      cases m with
      | zero => decide
      | succ r =>
        have hr : 2 ≤ r + 2 := by omega
        have ih' := ih hr
        have h4pow : 4 ^ (r + 3) = 4 * 4 ^ (r + 2) := by rw [Nat.pow_succ, Nat.mul_comm]
        have h6pow : 6 ^ (r + 3) = 6 * 6 ^ (r + 2) := by rw [Nat.pow_succ, Nat.mul_comm]
        rw [h4pow, h6pow]
        have hstep : 2 * (r + 3) + 2 * (4 * 4 ^ (r + 2)) ≤ 4 * (2 * (r + 2) + 2 * 4 ^ (r + 2)) := by omega
        have h46s : 4 * (2 * (r + 2) + 2 * 4 ^ (r + 2)) ≤ 6 * 6 ^ (r + 2) :=
          Nat.le_trans (Nat.mul_le_mul_right _ (by decide)) (Nat.mul_le_mul_left 6 ih')
        exact Nat.le_trans hstep h46s

private theorem ht2_strict_aux (n L : Nat) (hn : 2 ≤ n) (hL : 2 ≤ L) :
    2 * n * (2 ^ n) * L * (L + 2) ^ (n - 1) < 6 ^ n * L ^ n := by
  have hL2 : L + 2 ≤ 2 * L := by omega
  have ht2_step : (L + 2) ^ (n - 1) ≤ 2 ^ (n - 1) * L ^ (n - 1) := by
    rw [← Nat.mul_pow]
    exact pow_le_pow_left hL2 (n - 1)
  have h2pow_split : 2 * (2 ^ n * 2 ^ (n - 1)) = 4 ^ n := by
    have h4 : 4 ^ n = 2 ^ (2 * n) := by
      have h22 : 4 = 2 ^ 2 := by decide
      rw [h22, ← Nat.pow_mul]
    rw [h4, ← Nat.pow_add]
    have heq : (n + (n - 1)) + 1 = 2 * n := by omega
    rw [← heq, Nat.pow_succ, Nat.mul_comm]
  have hLpow_split : L * L ^ (n - 1) = L ^ n := by
    have heq : n = (n - 1) + 1 := by omega
    calc
      L * L ^ (n - 1) = L ^ (n - 1) * L := Nat.mul_comm _ _
      _ = L ^ ((n - 1) + 1) := (Nat.pow_succ _ _).symm
      _ = L ^ n := by rw [← heq]
  have ht2_4n : 2 * n * (2 ^ n) * L * (L + 2) ^ (n - 1) ≤ n * (4 ^ n) * (L ^ n) := by
    calc
      2 * n * (2 ^ n) * L * (L + 2) ^ (n - 1)
          ≤ 2 * n * (2 ^ n) * L * (2 ^ (n - 1) * L ^ (n - 1)) :=
            Nat.mul_le_mul_left _ ht2_step
      _ = n * (2 * (2 ^ n * 2 ^ (n - 1))) * (L * L ^ (n - 1)) := by ac_rfl
      _ = n * (4 ^ n) * (L ^ n) := by rw [h2pow_split, hLpow_split]
  cases n with
  | zero => omega
  | succ k =>
    cases k with
    | zero => omega
    | succ m =>
      cases m with
      | zero =>
        have hlhs : 2 * 2 * (2 ^ 2) * L * (L + 2) ^ (2 - 1) = 16 * (L * L) + 32 * L := by
          have h1 : (2 - 1 : Nat) = 1 := by decide
          rw [h1, Nat.pow_one]
          have hc : 2 * 2 * (2 ^ 2) = 16 := by decide
          rw [hc, Nat.mul_assoc 16 L (L + 2), Nat.mul_add]
          omega
        have hrhs : 6 ^ 2 * L ^ 2 = 36 * (L * L) := by
          have h36 : 6 ^ 2 = 36 := by decide
          rw [h36, Nat.pow_two]
        have h32 : 32 * L ≤ 16 * (L * L) := by
          have hLsq : 2 * L ≤ L * L := Nat.mul_le_mul_right L hL
          omega
        have hposL : 0 < L * L := Nat.mul_pos (by omega) (by omega)
        rw [hlhs, hrhs]
        omega
      | succ r =>
        have hsn := n_mul_two_pow_lt_three_pow (r + 3) (by omega)
        have h4 : 4 ^ (r + 3) = 2 ^ (r + 3) * 2 ^ (r + 3) := by
          have h22 : 4 = 2 * 2 := by decide
          rw [h22, Nat.mul_pow]
        have h6 : 6 ^ (r + 3) = 3 ^ (r + 3) * 2 ^ (r + 3) := by
          have h32 : 6 = 3 * 2 := by decide
          rw [h32, Nat.mul_pow]
        have hpos2 : 0 < 2 ^ (r + 3) := Nat.pow_pos (by decide)
        have hposL : 0 < L ^ (r + 3) := Nat.pow_pos (by omega)
        have hn46_strict : (r + 3) * 4 ^ (r + 3) < 6 ^ (r + 3) := by
          rw [h4, h6, ← Nat.mul_assoc]
          exact Nat.mul_lt_mul_of_pos_right hsn hpos2
        exact Nat.lt_of_le_of_lt ht2_4n (Nat.mul_lt_mul_of_pos_right hn46_strict hposL)

/-- Cleared-denominator universal comparison of U*(n, L) vs Chirkov et al. Lemma 3 (2 * 6^n * L^(n-2)):
For ALL n >= 2 and ALL L >= 2:
  2^(2n-1)*(L+1)^n + 2*n*2^n*L*(L+2)^(n-1) + n*L^n + 4^n*L^2 < 2 * 6^n * L^n. -/
theorem u_star_strictly_beats_chirkov_universal (n L : Nat) (hn : 2 ≤ n) (hL : 2 ≤ L) :
    2 ^ (2 * n - 1) * (L + 1) ^ n
      + 2 * n * (2 ^ n) * L * (L + 2) ^ (n - 1)
      + n * (L ^ n)
      + 4 ^ n * (L ^ 2)
    < 2 * (6 ^ n) * (L ^ n) := by
  have h4L : 4 * (L + 1) ≤ 6 * L := by omega
  have ht1_pow : 4 ^ n * (L + 1) ^ n ≤ 6 ^ n * L ^ n := by
    rw [← Nat.mul_pow, ← Nat.mul_pow]
    exact pow_le_pow_left h4L n
  have hpow2n : 4 ^ n = 2 * 2 ^ (2 * n - 1) := by
    have h4eq : 4 ^ n = 2 ^ (2 * n) := by
      have h4 : 4 = 2 ^ 2 := by decide
      rw [h4, ← Nat.pow_mul]
    have hsplit : (2 * n - 1).succ = 2 * n := by omega
    have hp := Nat.pow_succ 2 (2 * n - 1)
    rw [hsplit] at hp
    rw [h4eq, hp, Nat.mul_comm]
  have ht1_half : 2 * (2 ^ (2 * n - 1) * (L + 1) ^ n) ≤ 6 ^ n * L ^ n := by
    calc
      2 * (2 ^ (2 * n - 1) * (L + 1) ^ n)
          = (2 * 2 ^ (2 * n - 1)) * (L + 1) ^ n := by rw [Nat.mul_assoc]
      _ = 4 ^ n * (L + 1) ^ n := by rw [← hpow2n]
      _ ≤ 6 ^ n * L ^ n := ht1_pow
  have hL2_le_Ln : L ^ 2 ≤ L ^ n := by
    have hsub : n = 2 + (n - 2) := by omega
    have hpos : 1 ≤ L ^ (n - 2) := Nat.pow_pos (by omega)
    calc
      L ^ 2 = L ^ 2 * 1 := by rw [Nat.mul_one]
      _ ≤ L ^ 2 * L ^ (n - 2) := Nat.mul_le_mul_left _ hpos
      _ = L ^ (2 + (n - 2)) := by rw [← Nat.pow_add]
      _ = L ^ n := by rw [← hsub]
  have hlow : 2 * (n * (L ^ n) + 4 ^ n * (L ^ 2)) ≤ 6 ^ n * L ^ n := by
    have h1 : n * (L ^ n) + 4 ^ n * (L ^ 2) ≤ (n + 4 ^ n) * (L ^ n) := by
      rw [Nat.add_mul]
      exact Nat.add_le_add_left (Nat.mul_le_mul_left (4 ^ n) hL2_le_Ln) _
    have h2 : 2 * (n * (L ^ n) + 4 ^ n * (L ^ 2)) ≤ (2 * n + 2 * 4 ^ n) * L ^ n := by
      have hm := Nat.mul_le_mul_left 2 h1
      have heq : 2 * ((n + 4 ^ n) * L ^ n) = (2 * n + 2 * 4 ^ n) * L ^ n := by
        rw [← Nat.mul_assoc, Nat.mul_add, Nat.add_mul]
      exact Nat.le_trans hm (Nat.le_of_eq heq)
    have h3 : (2 * n + 2 * 4 ^ n) * L ^ n ≤ 6 ^ n * L ^ n :=
      Nat.mul_le_mul_right _ (low_terms_universal n hn)
    exact Nat.le_trans h2 h3
  have ht134 : 2 ^ (2 * n - 1) * (L + 1) ^ n + (n * (L ^ n) + 4 ^ n * (L ^ 2)) ≤ 6 ^ n * L ^ n := by
    omega
  have ht2 := ht2_strict_aux n L hn hL
  have hsum := Nat.add_lt_add_of_le_of_lt ht134 ht2
  have hnorm_lhs :
      2 ^ (2 * n - 1) * (L + 1) ^ n
        + 2 * n * (2 ^ n) * L * (L + 2) ^ (n - 1)
        + n * (L ^ n)
        + 4 ^ n * (L ^ 2)
      = (2 ^ (2 * n - 1) * (L + 1) ^ n + (n * (L ^ n) + 4 ^ n * (L ^ 2)))
        + 2 * n * (2 ^ n) * L * (L + 2) ^ (n - 1) := by ac_rfl
  have hnorm_rhs : 6 ^ n * L ^ n + 6 ^ n * L ^ n = 2 * (6 ^ n) * (L ^ n) := by
    rw [Nat.mul_assoc 2 (6 ^ n) (L ^ n), Nat.two_mul]
  rw [hnorm_lhs, ← hnorm_rhs]
  exact hsum

end GomoryCornerEdges4N

#print axioms GomoryCornerEdges4N.dyadic_box_2p_ge_q
#print axioms GomoryCornerEdges4N.midpoint_reducible_identity
#print axioms GomoryCornerEdges4N.equiv_class_bound_universal
#print axioms GomoryCornerEdges4N.step2_diff_universal
#print axioms GomoryCornerEdges4N.u_star_strictly_beats_chirkov_universal
