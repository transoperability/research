/-
  Pure Lean 4 (Init-only, zero Mathlib, zero sorry) kernel verification for
  general-t (q >= t + 1) and (q = 4, t = 4, n >= 8) closed-form identities and
  inductive bounds of NQ_ZHU:
  - ch_pascal + hockey_stick: M2_bin m s = ch (m - 2) (s - 1) + ch (m - 1) (s - 1),
    M3_bin n t = ch (n - 1) (t - 1) + ch (n - 3) (t - 2) (representing M3_q(n, t) for q >= t + 1, t >= 2)
  - General all-t Case B (t >= 2), Case C inductive step (t >= 3, and t = 2 step),
    and Case C base n = t + 2 (t >= 3; t = 2 base is 3 + 1 = 4)
  - Exact q = 4, t = 4, all n >= 8 closed form M3_q4_t4 n = M3_bin n 4 - 1
    closing Case C and Case B (including forced 0123 cubic dominance for n >= 8).
-/

def ch : Nat -> Nat -> Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => ch n (k + 1) + ch n k

private theorem ch_zero_right (n : Nat) : ch n 0 = 1 := by
  cases n <;> rfl

private theorem ch_pascal (n k : Nat) : ch (n + 1) (k + 1) = ch n (k + 1) + ch n k := rfl

private theorem ch_succ_one (m : Nat) : ch m 1 = m := by
  induction m with
  | zero => decide
  | succ m ih =>
    rw [ch_pascal, ch_zero_right, ih]

private theorem ch2_succ (m : Nat) : ch (m + 1) 2 = ch m 2 + m := by
  rw [ch_pascal, ch_succ_one]

private theorem ch3_pos (m : Nat) (hm : m >= 3) : ch m 3 >= 1 := by
  induction m with
  | zero => omega
  | succ m ih =>
    by_cases hm3 : m = 2
    · subst hm3; decide
    · change ch m 3 + ch m 2 >= 1
      have := ih (by omega); omega

def sumPrefixCh (a : Nat) : Nat -> Nat
  | 0 => ch a 0
  | k + 1 => sumPrefixCh a k + ch (a + k + 1) (k + 1)

theorem hockey_stick (a k : Nat) : sumPrefixCh a k = ch (a + k + 1) k := by
  induction k with
  | zero => simp [sumPrefixCh, ch_zero_right]
  | succ k ih =>
    unfold sumPrefixCh
    rw [ih]
    have h1 : a + (k + 1) + 1 = (a + k + 1) + 1 := by omega
    rw [h1]
    conv => rhs; rw [ch_pascal]
    omega

def M2_bin (m s : Nat) : Nat := ch (m - 2) (s - 1) + ch (m - 1) (s - 1)
def M3_bin (n t : Nat) : Nat := ch (n - 1) (t - 1) + ch (n - 3) (t - 2)

theorem M2_bin_eq_M2_sum (m s : Nat) (hs : s >= 2) (hm : m >= s + 1) :
    2 * ch (m - 2) (s - 1) + sumPrefixCh (m - s - 1) (s - 2) = M2_bin m s := by
  rw [hockey_stick]
  have hadd : (m - s - 1) + (s - 2) + 1 = m - 2 := by omega
  have hm1 : m - 1 = (m - 2) + 1 := by omega
  have hs1 : s - 1 = (s - 2) + 1 := by omega
  unfold M2_bin
  rw [hadd, hm1, hs1, ch_pascal]
  omega

theorem M3_bin_eq_M3_sum (n t : Nat) (ht : t >= 3) (hn : n >= t + 2) :
    ch (n - 2) (t - 1) + 2 * ch (n - 3) (t - 2) + sumPrefixCh (n - t - 1) (t - 3) =
      M3_bin n t := by
  rw [hockey_stick]
  have hadd : (n - t - 1) + (t - 3) + 1 = n - 3 := by omega
  have hn1 : n - 1 = (n - 2) + 1 := by omega
  have hn2 : n - 2 = (n - 3) + 1 := by omega
  have ht1 : t - 1 = (t - 2) + 1 := by omega
  have ht2 : t - 2 = (t - 3) + 1 := by omega
  have hsub : ch (n - 2) (t - 2) = ch (n - 3) (t - 2) + ch (n - 3) (t - 3) := by
    rw [hn2, ht2, ch_pascal]
  unfold M3_bin
  rw [hadd]
  conv => rhs; rw [hn1, ht1, ch_pascal, ← ht1, hsub]
  omega

theorem M3_general_case_b (n t : Nat) (ht : t >= 2) (hn : n >= t + 2) :
    ch (n - 2) (t - 1) + M2_bin (n - 1) (t - 1) = M3_bin n t := by
  unfold M2_bin M3_bin
  have hn1 : n - 1 - 2 = n - 3 := by omega
  have hn2 : n - 1 - 1 = n - 2 := by omega
  have hn3 : n - 1 = (n - 2) + 1 := by omega
  have ht1 : t - 1 - 1 = t - 2 := by omega
  have ht2 : t - 1 = (t - 2) + 1 := by omega
  rw [hn1, hn2, ht1, hn3, ht2, ch_pascal]
  omega

theorem M3_general_case_c_step (n t : Nat) (ht : t >= 3) (hn : n >= t + 3) :
    M3_bin (n - 1) t + M3_bin (n - 1) (t - 1) = M3_bin n t := by
  unfold M3_bin
  have h1 : n - 1 - 1 = n - 2 := by omega
  have h3 : n - 1 - 3 = n - 4 := by omega
  have ht1 : t - 1 - 1 = t - 2 := by omega
  have ht2 : t - 1 - 2 = t - 3 := by omega
  have hna : n - 1 = (n - 2) + 1 := by omega
  have hnb : n - 3 = (n - 4) + 1 := by omega
  have htc : t - 1 = (t - 2) + 1 := by omega
  have htd : t - 2 = (t - 3) + 1 := by omega
  rw [h1, h3, ht1, ht2, htc, htd]
  rw [hna, hnb, ch_pascal, ch_pascal]
  omega

private theorem ch_lt_zero (x y : Nat) (h : x < y) : ch x y = 0 := by
  induction x generalizing y with
  | zero => cases y with | zero => omega | succ _ => rfl
  | succ x ih =>
    cases y with
    | zero => omega
    | succ y => rw [ch_pascal, ih (y + 1) (by omega), ih y (by omega)]

private theorem ch_self (a : Nat) : ch a a = 1 := by
  induction a with
  | zero => decide
  | succ a ih => rw [ch_pascal, ch_lt_zero a (a + 1) (by omega), ih]

private theorem ch_succ_line (a : Nat) : ch (a + 1) a = a + 1 := by
  induction a with
  | zero => decide
  | succ a ih => rw [ch_pascal, ch_self (a + 1), ih]; omega

private theorem ch_succ_diag (m : Nat) : ch (m + 2) m = ((m + 2) * (m + 1)) / 2 := by
  induction m with
  | zero => decide
  | succ m ih =>
    rw [ch_pascal, ch_succ_line (m + 1), ih]
    have hmul : (m + 3) * (m + 2) = (m + 2) * (m + 1) + 2 * (m + 2) := by
      simp only [Nat.add_mul, Nat.mul_add]; omega
    rw [hmul, Nat.add_mul_div_left _ _ (by decide : 0 < 2)]
    omega

theorem M3_general_case_c_base (t : Nat) (ht : t >= 3) :
    (t + 1) + M3_bin (t + 1) (t - 1) = M3_bin (t + 2) t := by
  unfold M3_bin
  have h1 : t + 1 - 1 = t := by omega
  have h2 : t + 1 - 3 = t - 2 := by omega
  have h3 : t + 2 - 1 = t + 1 := by omega
  have h4 : t + 2 - 3 = t - 1 := by omega
  have ht1 : t - 1 - 1 = t - 2 := by omega
  have ht2 : t - 1 - 2 = t - 3 := by omega
  rw [h1, h2, h3, h4, ht1, ht2]
  obtain ⟨k, rfl⟩ : ∃ k, t = k + 3 := ⟨t - 3, by omega⟩
  have a1 : k + 3 - 2 = k + 1 := by omega
  have a2 : k + 3 - 3 = k := by omega
  have a3 : k + 3 - 1 = k + 2 := by omega
  have a4 : k + 3 + 1 = k + 4 := by omega
  rw [a1, a2, a3, a4, ch_succ_diag (k + 1), ch_succ_diag (k + 2),
      ch_succ_line (k + 1), ch_succ_line k]
  have e1 : k + 1 + 2 = k + 3 := rfl
  have e2 : k + 1 + 1 = k + 2 := rfl
  rw [e1, e2]
  have hmul : (k + 4) * (k + 3) = (k + 3) * (k + 2) + 2 * (k + 3) := by
    simp only [Nat.add_mul, Nat.mul_add]; omega
  rw [hmul, Nat.add_mul_div_left _ _ (by decide : 0 < 2)]
  omega

-- Exact q = 4, t = 4, all n >= 8 identities and Case B forced 0123 inequality:
def M3_q4_t4 (n : Nat) : Nat := M3_bin n 4 - 1
def M3_q4_t3_ch (n : Nat) : Nat := M3_bin n 3

theorem q4_t4_case_c_step (n : Nat) (hn : n >= 6) :
    M3_q4_t4 (n - 1) + M3_q4_t3_ch (n - 1) = M3_q4_t4 n := by
  by_cases hn6 : n = 6
  · subst hn6; decide
  · unfold M3_q4_t4 M3_q4_t3_ch
    have hge : M3_bin (n - 1) 4 >= 1 := by
      unfold M3_bin
      have := ch3_pos (n - 1 - 1) (by omega)
      change ch (n - 1 - 1) 3 + ch (n - 1 - 3) 2 >= 1
      omega
    have hstep := M3_general_case_c_step n 4 (by omega) (by omega)
    have h41 : 4 - 1 = 3 := rfl
    rw [h41] at hstep
    omega

theorem q4_t4_case_b_diff (n : Nat) (hn : n >= 6) :
    ch (n - 2) 3 + M2_bin (n - 1) 3 = M3_q4_t4 n + 1 := by
  have hb := M3_general_case_b n 4 (by omega) (by omega)
  have h41 : 4 - 1 = 3 := rfl
  rw [h41] at hb
  unfold M3_q4_t4
  have hpos : M3_bin n 4 >= 1 := by
    unfold M3_bin
    rw [h41]
    have := ch3_pos (n - 1) (by omega)
    omega
  omega

private theorem ch2_ge_3mul (m : Nat) (hm : m >= 7) : ch m 2 >= 3 * m := by
  induction m with
  | zero => omega
  | succ m ih =>
    by_cases hm7 : m = 6
    · subst hm7; decide
    · rw [ch2_succ]; have := ih (by omega); omega

private theorem M2_bin_3_succ (m : Nat) (hm : m >= 3) :
    M2_bin (m + 1) 3 = M2_bin m 3 + (2 * m - 3) := by
  unfold M2_bin
  have c1 : 3 - 1 = 2 := rfl
  have a1 : m + 1 - 2 = (m - 2) + 1 := by omega
  have a2 : m + 1 - 1 = (m - 1) + 1 := by omega
  rw [c1, a1, a2, ch2_succ, ch2_succ]
  omega

theorem q4_t4_case_b_forced_0123 (n : Nat) (hn : n >= 8) :
    (M2_bin (n - 3) 3 + (2 * n - 9) + 2) + M2_bin (n - 2) 3 + (2 * n - 7) <= M3_q4_t4 n := by
  induction n with
  | zero => omega
  | succ n ih =>
    by_cases hn8 : n = 7
    · subst hn8; decide
    · have hprev := ih (by omega)
      have hstep := q4_t4_case_c_step (n + 1) (by omega)
      have hsub1 : n + 1 - 1 = n := by omega
      rw [hsub1] at hstep
      have hge3 : ch (n - 1) 2 >= 3 * (n - 1) := ch2_ge_3mul (n - 1) (by omega)
      have hrh : M3_q4_t3_ch n >= 4 * n - 8 := by
        unfold M3_q4_t3_ch M3_bin
        have h31 : 3 - 1 = 2 := rfl
        have h32 : 3 - 2 = 1 := rfl
        rw [h31, h32, ch_succ_one (n - 3)]
        omega
      have s1 : n + 1 - 3 = (n - 3) + 1 := by omega
      have s2 : n + 1 - 2 = (n - 2) + 1 := by omega
      rw [s1, s2, M2_bin_3_succ (n - 3) (by omega), M2_bin_3_succ (n - 2) (by omega)]
      omega

theorem q4_t4_case_b_02 (n : Nat) (hn : n >= 7) :
    ch (n - 3) 2 + (2 * n - 7) + 1 <= M2_bin (n - 1) 3 := by
  induction n with
  | zero => omega
  | succ n ih =>
    by_cases hn7 : n = 6
    · subst hn7; decide
    · have hprev := ih (by omega)
      unfold M2_bin at hprev ⊢
      have a1 : n + 1 - 3 = (n - 3) + 1 := by omega
      have a2 : n + 1 - 1 - 2 = (n - 1 - 2) + 1 := by omega
      have a3 : n + 1 - 1 - 1 = (n - 1 - 1) + 1 := by omega
      have c1 : 3 - 1 = 2 := rfl
      rw [c1] at hprev ⊢
      rw [a1, a2, a3, ch2_succ, ch2_succ, ch2_succ]
      omega

#print axioms hockey_stick
#print axioms M2_bin_eq_M2_sum
#print axioms M3_bin_eq_M3_sum
#print axioms M3_general_case_b
#print axioms M3_general_case_c_step
#print axioms M3_general_case_c_base
#print axioms q4_t4_case_c_step
#print axioms q4_t4_case_b_diff
#print axioms q4_t4_case_b_forced_0123
#print axioms q4_t4_case_b_02
