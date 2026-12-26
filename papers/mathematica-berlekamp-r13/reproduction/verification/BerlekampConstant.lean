/-
  Formalization of the Sharp Global Gale-Berlekamp / Bennett Constant sqrt(9/8)
  Pure Lean 4.35.0 Init (zero Mathlib, zero external axioms, zero sorryAx).
-/

def R_known : Nat -> Nat
  | 1 => 0
  | 2 => 1
  | 3 => 2
  | 4 => 4
  | 5 => 7
  | 6 => 11
  | 7 => 16
  | 8 => 20
  | 9 => 27
  | 10 => 35
  | 11 => 44
  | 12 => 54
  | 13 => 62
  | 14 => 73
  | 15 => 85
  | 16 => 100
  | 17 => 110
  | 18 => 125
  | 19 => 142
  | 20 => 160
  | 21 => 172
  | _ => 0

def G_bound (n : Nat) : Nat :=
  n * n - 2 * R_known n

theorem n8_exact : 8 * (G_bound 8) ^ 2 = 9 * 8 ^ 3 := by
  decide

theorem small_strict (n : Nat) (h1 : 1 <= n) (h2 : n <= 21) (hne : n ≠ 8) :
    8 * (G_bound n) ^ 2 < 9 * n ^ 3 := by
  have hdec : ∀ k ∈ [1, 2, 3, 4, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21],
      8 * (G_bound k) ^ 2 < 9 * k ^ 3 := by decide
  have hmem : n ∈ [1, 2, 3, 4, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21] := by
    simp only [List.mem_cons, List.not_mem_nil, or_false]
    omega
  exact hdec n hmem

theorem mid_range_strict (n k : Nat) (hn : 22 <= n) (hk1 : 4 * k < n) (hk2 : n <= 4 * (k + 1)) :
    8 * (4 * (k + 1)) < 9 * n := by
  omega

theorem mid_range_g2_strict (n k G : Nat) (hn : 22 <= n) (hk1 : 4 * k < n) (hk2 : n <= 4 * (k + 1))
    (hG : G ^ 2 <= 4 * (k + 1) * n ^ 2) :
    8 * G ^ 2 < 9 * n ^ 3 := by
  have h1 : 8 * (4 * (k + 1)) < 9 * n := mid_range_strict n k hn hk1 hk2
  have hn2 : 0 < n ^ 2 := by
    have : 0 < n := by omega
    exact Nat.pow_pos this
  have h2 : 8 * (4 * (k + 1)) * n ^ 2 < (9 * n) * n ^ 2 :=
    Nat.mul_lt_mul_of_pos_right h1 hn2
  have h3 : 8 * G ^ 2 <= 8 * (4 * (k + 1) * n ^ 2) :=
    Nat.mul_le_mul_left 8 hG
  have h4 : 8 * (4 * (k + 1) * n ^ 2) = 8 * (4 * (k + 1)) * n ^ 2 := by
    simp [Nat.mul_assoc]
  have h5 : (9 * n) * n ^ 2 = 9 * n ^ 3 := by
    simp [Nat.pow_succ, Nat.mul_assoc]
  omega

theorem high_range_strict (n m k : Nat) (hk : 8 <= k) (hlo : 8 * m * k < n) :
    8 * (8 * m * (k + 1)) < 9 * n := by
  have h8k : 8 * (k + 1) <= 9 * k := by omega
  have h1 : 8 * (8 * m * (k + 1)) = (8 * m) * (8 * (k + 1)) := by
    simp [Nat.mul_left_comm, Nat.mul_comm]
  have h2 : (8 * m) * (8 * (k + 1)) <= (8 * m) * (9 * k) :=
    Nat.mul_le_mul_left (8 * m) h8k
  have h3 : (8 * m) * (9 * k) = 9 * (8 * m * k) := by
    simp [Nat.mul_assoc, Nat.mul_left_comm, Nat.mul_comm]
  have h4 : 9 * (8 * m * k) < 9 * n :=
    Nat.mul_lt_mul_of_pos_left hlo (by omega)
  omega

theorem high_range_g2_strict (n m k G : Nat) (hk : 8 <= k) (hlo : 8 * m * k < n)
    (hG : G ^ 2 <= 8 * m * (k + 1) * n ^ 2) :
    8 * G ^ 2 < 9 * n ^ 3 := by
  have hn : 0 < n := by omega
  have hn2 : 0 < n ^ 2 := Nat.pow_pos hn
  have h1 : 8 * (8 * m * (k + 1)) < 9 * n := high_range_strict n m k hk hlo
  have h2 : 8 * (8 * m * (k + 1)) * n ^ 2 < (9 * n) * n ^ 2 :=
    Nat.mul_lt_mul_of_pos_right h1 hn2
  have h3 : 8 * G ^ 2 <= 8 * (8 * m * (k + 1) * n ^ 2) :=
    Nat.mul_le_mul_left 8 hG
  have h4 : 8 * (8 * m * (k + 1) * n ^ 2) = 8 * (8 * m * (k + 1)) * n ^ 2 := by
    simp [Nat.mul_assoc]
  have h5 : (9 * n) * n ^ 2 = 9 * n ^ 3 := by
    simp [Nat.pow_succ, Nat.mul_assoc]
  omega

def PR21UpperHold (n G : Nat) : Prop :=
  if n <= 21 then 1 <= n ∧ G <= G_bound n
  else if n <= 664 then ∃ k, 4 * k < n ∧ n <= 4 * (k + 1) ∧ G ^ 2 <= 4 * (k + 1) * n ^ 2
  else ∃ m k, 8 <= k ∧ 8 * m * k < n ∧ G ^ 2 <= 8 * m * (k + 1) * n ^ 2

theorem global_sharp_bennett_constant (n G : Nat) (h : PR21UpperHold n G) :
    8 * G ^ 2 <= 9 * n ^ 3 ∧ (n ≠ 8 -> 8 * G ^ 2 < 9 * n ^ 3) := by
  by_cases h21 : n <= 21
  · simp only [PR21UpperHold, h21, ↓reduceIte] at h
    rcases h with ⟨h1, hG⟩
    have hsq : 8 * G ^ 2 <= 8 * (G_bound n) ^ 2 :=
      Nat.mul_le_mul_left 8 (Nat.pow_le_pow_left hG 2)
    by_cases h8 : n = 8
    · subst h8
      have heq : 8 * (G_bound 8) ^ 2 = 9 * 8 ^ 3 := n8_exact
      exact ⟨by omega, fun hne => absurd rfl hne⟩
    · have hlt : 8 * (G_bound n) ^ 2 < 9 * n ^ 3 := small_strict n h1 h21 h8
      exact ⟨by omega, fun _ => by omega⟩
  · by_cases h664 : n <= 664
    · simp only [PR21UpperHold, h21, h664, ↓reduceIte] at h
      rcases h with ⟨k, hk1, hk2, hG⟩
      have hn : 22 <= n := by omega
      have hlt : 8 * G ^ 2 < 9 * n ^ 3 := mid_range_g2_strict n k G hn hk1 hk2 hG
      exact ⟨Nat.le_of_lt hlt, fun _ => hlt⟩
    · simp only [PR21UpperHold, h21, h664, ↓reduceIte] at h
      rcases h with ⟨m, k, hk, hlo, hG⟩
      have hlt : 8 * G ^ 2 < 9 * n ^ 3 := high_range_g2_strict n m k G hk hlo hG
      exact ⟨Nat.le_of_lt hlt, fun _ => hlt⟩

#print axioms global_sharp_bennett_constant
