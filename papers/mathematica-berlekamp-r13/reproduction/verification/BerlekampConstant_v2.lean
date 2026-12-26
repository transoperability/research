/-
  Conditional Arithmetic Verification of Global Gale-Berlekamp / Bennett Upper Bounds:
  1) 131/125 = 1.048000 bound (for all n >= 1, bottleneck n = 25)
  2) Improved 197 / 33^(3/2) ~ 1.039191 bound (incorporating Paley-28[:25,:25] & Paley-32[:29,:29], bottleneck n = 33)

  NOTE: This file verifies the arithmetic consequences of the inputted table R_known
  (PR21 Table 1 & 3 for n=1..12 with R_8=22, R_11=43; C1 witnesses for n=13..21)
  and the Hadamard + parity / tensor-product hypotheses. It does NOT formalize the
  Gale-Berlekamp switching game itself or prove sharpness/optimality.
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
  | 8 => 22
  | 9 => 27
  | 10 => 35
  | 11 => 43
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

-- Integer square root via binary/linear search for small n <= 664
def natSqrt (m : Nat) : Nat :=
  let rec go (lo hi : Nat) (fuel : Nat) : Nat :=
    match fuel with
    | 0 => lo
    | fuel' + 1 =>
      if lo + 1 >= hi then lo
      else
        let mid := (lo + hi) / 2
        if mid * mid <= m then go mid hi fuel'
        else go lo mid fuel'
  go 0 (m + 1) 32

-- Hadamard + parity upper bound on G_n for 22 <= n <= 664:
-- k4 = 4 * ceil(n / 4), g0 = floor(n * sqrt(k4)), parity-adjusted to match n^2 mod 2.
def midGub (n : Nat) : Nat :=
  let k4 := ((n + 3) / 4) * 4
  let g0 := natSqrt (n * n * k4)
  if g0 % 2 == (n * n) % 2 then g0 else g0 - 1

theorem small_131_125 (n : Nat) (h1 : 1 <= n) (h2 : n <= 21) :
    125 ^ 2 * (G_bound n) ^ 2 <= 131 ^ 2 * n ^ 3 := by
  have hdec : ∀ k ∈ List.range 22, 1 <= k -> 125 ^ 2 * (G_bound k) ^ 2 <= 131 ^ 2 * k ^ 3 := by
    decide
  have hmem : n ∈ List.range 22 := List.mem_range.mpr (by omega)
  exact hdec n hmem h1

theorem small_197_33 (n : Nat) (h1 : 1 <= n) (h2 : n <= 21) :
    33 ^ 3 * (G_bound n) ^ 2 <= 197 ^ 2 * n ^ 3 := by
  have hdec : ∀ k ∈ List.range 22, 1 <= k -> 33 ^ 3 * (G_bound k) ^ 2 <= 197 ^ 2 * k ^ 3 := by
    decide
  have hmem : n ∈ List.range 22 := List.mem_range.mpr (by omega)
  exact hdec n hmem h1

-- For n >= 38, Hadamard bound G^2 <= (n + 3) * n^2 already implies BOTH 131/125 and 197/33^(3/2) algebraically!
-- Only n in [22..37] (16 values) need parity-adjusted check.
theorem mid_small_131_125 (n : Nat) (h1 : 22 <= n) (h2 : n <= 37) :
    125 ^ 2 * (midGub n) ^ 2 <= 131 ^ 2 * n ^ 3 := by
  have hdec : ∀ k ∈ List.range 38, 22 <= k -> 125 ^ 2 * (midGub k) ^ 2 <= 131 ^ 2 * k ^ 3 := by
    decide
  have hmem : n ∈ List.range 38 := List.mem_range.mpr (by omega)
  exact hdec n hmem h1

theorem mid_small_197_33 (n : Nat) (h1 : 22 <= n) (h2 : n <= 37) (hne25 : n ≠ 25) (hne29 : n ≠ 29) :
    33 ^ 3 * (midGub n) ^ 2 <= 197 ^ 2 * n ^ 3 := by
  have hdec : ∀ k ∈ List.range 38, 22 <= k -> k ≠ 25 -> k ≠ 29 ->
      33 ^ 3 * (midGub k) ^ 2 <= 197 ^ 2 * k ^ 3 := by
    decide
  have hmem : n ∈ List.range 38 := List.mem_range.mpr (by omega)
  exact hdec n hmem h1 hne25 hne29

theorem mid_ge38_131_125 (n G : Nat) (hn : 38 <= n) (hG : G ^ 2 <= (n + 3) * n ^ 2) :
    125 ^ 2 * G ^ 2 <= 131 ^ 2 * n ^ 3 := by
  have h1 : 15625 * (n + 3) <= 17161 * n := by omega
  have h2 : 15625 * (n + 3) * n ^ 2 <= 17161 * n * n ^ 2 :=
    Nat.mul_le_mul_right (n ^ 2) h1
  have h3 : 125 ^ 2 * G ^ 2 <= 15625 * ((n + 3) * n ^ 2) :=
    Nat.mul_le_mul_left 15625 hG
  have h4 : 15625 * ((n + 3) * n ^ 2) = 15625 * (n + 3) * n ^ 2 := by simp [Nat.mul_assoc]
  have h5 : 17161 * n * n ^ 2 = 131 ^ 2 * n ^ 3 := by
    simp [Nat.pow_succ, Nat.mul_assoc]
  omega

theorem mid_ge38_197_33 (n G : Nat) (hn : 38 <= n) (hG : G ^ 2 <= (n + 3) * n ^ 2) :
    33 ^ 3 * G ^ 2 <= 197 ^ 2 * n ^ 3 := by
  have h1 : 35937 * (n + 3) <= 38809 * n := by omega
  have h2 : 35937 * (n + 3) * n ^ 2 <= 38809 * n * n ^ 2 :=
    Nat.mul_le_mul_right (n ^ 2) h1
  have h3 : 33 ^ 3 * G ^ 2 <= 35937 * ((n + 3) * n ^ 2) :=
    Nat.mul_le_mul_left 35937 hG
  have h4 : 35937 * ((n + 3) * n ^ 2) = 35937 * (n + 3) * n ^ 2 := by simp [Nat.mul_assoc]
  have h5 : 38809 * n * n ^ 2 = 197 ^ 2 * n ^ 3 := by
    simp [Nat.pow_succ, Nat.mul_assoc]
  omega

theorem w25_197_33 : 33 ^ 3 * 123 ^ 2 <= 197 ^ 2 * 25 ^ 3 := by decide
theorem w29_197_33 : 33 ^ 3 * 155 ^ 2 <= 197 ^ 2 * 29 ^ 3 := by decide

-- High range n >= 665: 332 * 2^t < n and H < n + 4 * 2^t => 83 * H < 84 * n
theorem high_84_83 (n pow2 H : Nat) (hpow : 332 * pow2 < n) (hH : H < n + 4 * pow2) :
    83 * H < 84 * n := by
  omega

theorem high_131_125 (n pow2 H G : Nat) (hpow : 332 * pow2 < n) (hH : H < n + 4 * pow2)
    (hG : G ^ 2 <= H * n ^ 2) :
    125 ^ 2 * G ^ 2 <= 131 ^ 2 * n ^ 3 := by
  have hn : 0 < n := by omega
  have h1 : 83 * H < 84 * n := high_84_83 n pow2 H hpow hH
  have h2 : 83 * H * n ^ 2 <= 84 * n * n ^ 2 :=
    Nat.mul_le_mul_right (n ^ 2) (Nat.le_of_lt h1)
  have h3 : 83 * G ^ 2 <= 83 * (H * n ^ 2) := Nat.mul_le_mul_left 83 hG
  have h4 : 83 * (H * n ^ 2) = 83 * H * n ^ 2 := by simp [Nat.mul_assoc]
  have h5 : 84 * n * n ^ 2 = 84 * n ^ 3 := by simp [Nat.pow_succ, Nat.mul_assoc]
  have h83 : 83 * G ^ 2 <= 84 * n ^ 3 := by omega
  -- Multiply by 125^2 = 15625 and compare 84 * 125^2 = 1312500 <= 83 * 131^2 = 1424243
  have h6 : 15625 * (83 * G ^ 2) <= 15625 * (84 * n ^ 3) :=
    Nat.mul_le_mul_left 15625 h83
  omega

theorem high_197_33 (n pow2 H G : Nat) (hpow : 332 * pow2 < n) (hH : H < n + 4 * pow2)
    (hG : G ^ 2 <= H * n ^ 2) :
    33 ^ 3 * G ^ 2 <= 197 ^ 2 * n ^ 3 := by
  have hn : 0 < n := by omega
  have h1 : 83 * H < 84 * n := high_84_83 n pow2 H hpow hH
  have h2 : 83 * H * n ^ 2 <= 84 * n * n ^ 2 :=
    Nat.mul_le_mul_right (n ^ 2) (Nat.le_of_lt h1)
  have h3 : 83 * G ^ 2 <= 83 * (H * n ^ 2) := Nat.mul_le_mul_left 83 hG
  have h4 : 83 * (H * n ^ 2) = 83 * H * n ^ 2 := by simp [Nat.mul_assoc]
  have h5 : 84 * n * n ^ 2 = 84 * n ^ 3 := by simp [Nat.pow_succ, Nat.mul_assoc]
  have h83 : 83 * G ^ 2 <= 84 * n ^ 3 := by omega
  -- Multiply by 33^3 = 35937 and compare 84 * 33^3 = 3018708 <= 83 * 197^2 = 3221147
  have h6 : 35937 * (83 * G ^ 2) <= 35937 * (84 * n ^ 3) :=
    Nat.mul_le_mul_left 35937 h83
  omega

def UpperHold (n G : Nat) : Prop :=
  if n <= 21 then 1 <= n ∧ G <= G_bound n
  else if n <= 37 then G <= midGub n
  else if n <= 664 then G ^ 2 <= (n + 3) * n ^ 2
  else ∃ pow2 H, 332 * pow2 < n ∧ H < n + 4 * pow2 ∧ G ^ 2 <= H * n ^ 2

theorem global_131_125_bound (n G : Nat) (h : UpperHold n G) :
    125 ^ 2 * G ^ 2 <= 131 ^ 2 * n ^ 3 := by
  by_cases h21 : n <= 21
  · simp only [UpperHold, h21, ↓reduceIte] at h
    have hsq : 125 ^ 2 * G ^ 2 <= 125 ^ 2 * (G_bound n) ^ 2 :=
      Nat.mul_le_mul_left (125 ^ 2) (Nat.pow_le_pow_left h.2 2)
    have hsm := small_131_125 n h.1 h21
    omega
  · by_cases h37 : n <= 37
    · simp only [UpperHold, h21, h37, ↓reduceIte] at h
      have hsq : 125 ^ 2 * G ^ 2 <= 125 ^ 2 * (midGub n) ^ 2 :=
        Nat.mul_le_mul_left (125 ^ 2) (Nat.pow_le_pow_left h 2)
      have hm := mid_small_131_125 n (by omega) h37
      omega
    · by_cases h664 : n <= 664
      · simp only [UpperHold, h21, h37, h664, ↓reduceIte] at h
        exact mid_ge38_131_125 n G (by omega) h
      · simp only [UpperHold, h21, h37, h664, ↓reduceIte] at h
        rcases h with ⟨pow2, H, hpow, hH, hG⟩
        exact high_131_125 n pow2 H G hpow hH hG

def CombinedUpperHold (n G : Nat) : Prop :=
  UpperHold n G ∧ (n = 25 -> G <= 123) ∧ (n = 29 -> G <= 155)

theorem alpha_global_197_33_bound (n G : Nat) (h : CombinedUpperHold n G) :
    33 ^ 3 * G ^ 2 <= 197 ^ 2 * n ^ 3 := by
  rcases h with ⟨hA, h25, h29⟩
  by_cases h21 : n <= 21
  · simp only [UpperHold, h21, ↓reduceIte] at hA
    have hsq : 33 ^ 3 * G ^ 2 <= 33 ^ 3 * (G_bound n) ^ 2 :=
      Nat.mul_le_mul_left (33 ^ 3) (Nat.pow_le_pow_left hA.2 2)
    have hsm := small_197_33 n hA.1 h21
    omega
  · by_cases h37 : n <= 37
    · by_cases he25 : n = 25
      · subst he25
        have hG := h25 rfl
        have hsq : 33 ^ 3 * G ^ 2 <= 33 ^ 3 * 123 ^ 2 :=
          Nat.mul_le_mul_left (33 ^ 3) (Nat.pow_le_pow_left hG 2)
        have hw := w25_197_33
        omega
      · by_cases he29 : n = 29
        · subst he29
          have hG := h29 rfl
          have hsq : 33 ^ 3 * G ^ 2 <= 33 ^ 3 * 155 ^ 2 :=
            Nat.mul_le_mul_left (33 ^ 3) (Nat.pow_le_pow_left hG 2)
          have hw := w29_197_33
          omega
        · simp only [UpperHold, h21, h37, ↓reduceIte] at hA
          have hsq : 33 ^ 3 * G ^ 2 <= 33 ^ 3 * (midGub n) ^ 2 :=
            Nat.mul_le_mul_left (33 ^ 3) (Nat.pow_le_pow_left hA 2)
          have hm := mid_small_197_33 n (by omega) h37 he25 he29
          omega
    · by_cases h664 : n <= 664
      · simp only [UpperHold, h21, h37, h664, ↓reduceIte] at hA
        exact mid_ge38_197_33 n G (by omega) hA
      · simp only [UpperHold, h21, h37, h664, ↓reduceIte] at hA
        rcases hA with ⟨pow2, H, hpow, hH, hG⟩
        exact high_197_33 n pow2 H G hpow hH hG

#print axioms global_131_125_bound
#print axioms alpha_global_197_33_bound
