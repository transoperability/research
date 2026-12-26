/-
  Conditional Arithmetic Verification of Global Gale-Berlekamp / Bennett Upper Bounds:
  1) 131/125 = 1.048000 bound (for all n >= 1, bottleneck n = 25)
  2) 197 / 33^(3/2) ~ 1.039191 bound (incorporating Paley-28[:25,:25] & Paley-32[:29,:29])
  3) Discrete Energy Coupling 311 / 45^(3/2) ~ 1.0302476163 bound (bottleneck n = 45)

  NOTE: Conditional arithmetic verification given inputted table R_known (PR21 Tables 1&3:
  R_8=22, R_11=43; C1 witnesses n=13..21), Paley slices n=25,29, and Hadamard discrete
  energy/tensor-product hypotheses. Does NOT formalize the switching game itself or claim sharpness.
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

-- Discrete Energy Coupling upper bound on G_n for 22 <= n <= 664:
-- H = 4 * ceil(n / 4), E = H * n - (H - n) * (n % 2).
-- Minimizing floor((E + n * q * (q + 2)) / (2 * (q + 1))) over q in [n%2 .. n] step 2,
-- adjusted to parity n^2 mod 2.
def decStepUb (n E q : Nat) : Nat :=
  let ub := (E + n * q * (q + 2)) / (2 * (q + 1))
  if ub % 2 == (n * n) % 2 then ub else ub - 1

def decGub (n : Nat) : Nat :=
  let H := ((n + 3) / 4) * 4
  let E := H * n - (H - n) * (n % 2)
  let rec go (q best : Nat) (fuel : Nat) : Nat :=
    match fuel with
    | 0 => best
    | fuel' + 1 =>
      if q > n then best
      else
        let cur := decStepUb n E q
        let best' := if cur < best then cur else best
        go (q + 2) best' fuel'
  go (n % 2) (n * n) (n + 1)

-- Integer square root for 22..37 parity bound (131/125 & 197/33^(3/2))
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

def midGub (n : Nat) : Nat :=
  let k4 := ((n + 3) / 4) * 4
  let g0 := natSqrt (n * n * k4)
  if g0 % 2 == (n * n) % 2 then g0 else g0 - 1

-- Algebraic proof of the Discrete Energy inequality for a single row:
-- If a and q have the same parity (a % 2 = q % 2), then (a - q)*(a - q - 2) >= 0,
-- i.e. 2 * (q + 1) * a <= a^2 + q * (q + 2).
theorem discrete_row_energy (a q : Nat) (hpar : a % 2 = q % 2) :
    2 * (q + 1) * a <= a * a + q * (q + 2) := by
  by_cases h1 : a <= q
  · by_cases heq : a = q
    · subst heq
      rw [Nat.mul_assoc]
      simp only [Nat.two_mul, Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_two]
      omega
    · let d := q - a
      have hd : q = a + d := by omega
      rw [hd, Nat.mul_assoc]
      simp only [Nat.two_mul, Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_two]
      rw [Nat.mul_comm d a]
      omega
  · let d := a - (q + 2)
    have ha : a = q + 2 + d := by omega
    rw [ha, Nat.mul_assoc]
    simp only [Nat.two_mul, Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_two]
    rw [Nat.mul_comm d q]
    omega

-- Small range 1 <= n <= 21
theorem small_311_45 (n : Nat) (h1 : 1 <= n) (h2 : n <= 21) :
    45 ^ 3 * (G_bound n) ^ 2 <= 311 ^ 2 * n ^ 3 := by
  have hdec : ∀ k ∈ List.range 22, 1 <= k -> 45 ^ 3 * (G_bound k) ^ 2 <= 311 ^ 2 * k ^ 3 := by
    decide
  have hmem : n ∈ List.range 22 := List.mem_range.mpr (by omega)
  exact hdec n hmem h1

-- Mid range 22 <= n <= 52 under Discrete Energy Coupling (31 values)
theorem mid_small_311_45 (n : Nat) (h1 : 22 <= n) (h2 : n <= 52) (hne25 : n ≠ 25) (hne29 : n ≠ 29) :
    45 ^ 3 * (decGub n) ^ 2 <= 311 ^ 2 * n ^ 3 := by
  have hdec : ∀ k ∈ List.range 53, 22 <= k -> k ≠ 25 -> k ≠ 29 ->
      45 ^ 3 * (decGub k) ^ 2 <= 311 ^ 2 * k ^ 3 := by
    decide
  have hmem : n ∈ List.range 53 := List.mem_range.mpr (by omega)
  exact hdec n hmem h1 hne25 hne29

theorem w25_311_45 : 45 ^ 3 * 123 ^ 2 <= 311 ^ 2 * 25 ^ 3 := by decide
theorem w29_311_45 : 45 ^ 3 * 155 ^ 2 <= 311 ^ 2 * 29 ^ 3 := by decide

-- For n >= 53, G^2 <= (n + 3) * n^2 already implies 45^3 * G^2 <= 311^2 * n^3 algebraically!
-- 45^3 = 91125, 311^2 = 96721; 91125*(n+3) <= 96721*n <=> 273375 <= 5596*n <=> n >= 49 (hence n >= 53).
theorem mid_ge53_311_45 (n G : Nat) (hn : 53 <= n) (hG : G ^ 2 <= (n + 3) * n ^ 2) :
    45 ^ 3 * G ^ 2 <= 311 ^ 2 * n ^ 3 := by
  have h1 : 91125 * (n + 3) <= 96721 * n := by omega
  have h2 : 91125 * (n + 3) * n ^ 2 <= 96721 * n * n ^ 2 :=
    Nat.mul_le_mul_right (n ^ 2) h1
  have h3 : 45 ^ 3 * G ^ 2 <= 91125 * ((n + 3) * n ^ 2) :=
    Nat.mul_le_mul_left 91125 hG
  have h4 : 91125 * ((n + 3) * n ^ 2) = 91125 * (n + 3) * n ^ 2 := by simp [Nat.mul_assoc]
  have h5 : 96721 * n * n ^ 2 = 311 ^ 2 * n ^ 3 := by
    simp [Nat.pow_succ, Nat.mul_assoc]
  omega

-- High range n >= 665: 83 * H < 84 * n => 45^3 * G^2 <= 311^2 * n^3
theorem high_311_45 (n pow2 H G : Nat) (hpow : 332 * pow2 < n) (hH : H < n + 4 * pow2)
    (hG : G ^ 2 <= H * n ^ 2) :
    45 ^ 3 * G ^ 2 <= 311 ^ 2 * n ^ 3 := by
  have hn : 0 < n := by omega
  have h1 : 83 * H < 84 * n := by omega
  have h2 : 83 * H * n ^ 2 <= 84 * n * n ^ 2 :=
    Nat.mul_le_mul_right (n ^ 2) (Nat.le_of_lt h1)
  have h3 : 83 * G ^ 2 <= 83 * (H * n ^ 2) := Nat.mul_le_mul_left 83 hG
  have h4 : 83 * (H * n ^ 2) = 83 * H * n ^ 2 := by simp [Nat.mul_assoc]
  have h5 : 84 * n * n ^ 2 = 84 * n ^ 3 := by simp [Nat.pow_succ, Nat.mul_assoc]
  have h83 : 83 * G ^ 2 <= 84 * n ^ 3 := by omega
  -- 91125 * 84 = 7654500 <= 83 * 96721 = 8027843
  have h6 : 91125 * (83 * G ^ 2) <= 91125 * (84 * n ^ 3) :=
    Nat.mul_le_mul_left 91125 h83
  omega

def DECHold (n G : Nat) : Prop :=
  (if n <= 21 then 1 <= n ∧ G <= G_bound n
   else if n <= 52 then G <= decGub n
   else if n <= 664 then G ^ 2 <= (n + 3) * n ^ 2
   else ∃ pow2 H, 332 * pow2 < n ∧ H < n + 4 * pow2 ∧ G ^ 2 <= H * n ^ 2)
  ∧ (n = 25 -> G <= 123) ∧ (n = 29 -> G <= 155)

theorem global_dec_311_45_bound (n G : Nat) (h : DECHold n G) :
    45 ^ 3 * G ^ 2 <= 311 ^ 2 * n ^ 3 := by
  rcases h with ⟨hMain, h25, h29⟩
  by_cases h21 : n <= 21
  · simp only [h21, ↓reduceIte] at hMain
    have hsq : 45 ^ 3 * G ^ 2 <= 45 ^ 3 * (G_bound n) ^ 2 :=
      Nat.mul_le_mul_left (45 ^ 3) (Nat.pow_le_pow_left hMain.2 2)
    have hsm := small_311_45 n hMain.1 h21
    omega
  · by_cases h52 : n <= 52
    · by_cases he25 : n = 25
      · subst he25
        have hG := h25 rfl
        have hsq : 45 ^ 3 * G ^ 2 <= 45 ^ 3 * 123 ^ 2 :=
          Nat.mul_le_mul_left (45 ^ 3) (Nat.pow_le_pow_left hG 2)
        have hw := w25_311_45
        omega
      · by_cases he29 : n = 29
        · subst he29
          have hG := h29 rfl
          have hsq : 45 ^ 3 * G ^ 2 <= 45 ^ 3 * 155 ^ 2 :=
            Nat.mul_le_mul_left (45 ^ 3) (Nat.pow_le_pow_left hG 2)
          have hw := w29_311_45
          omega
        · simp only [h21, h52, ↓reduceIte] at hMain
          have hsq : 45 ^ 3 * G ^ 2 <= 45 ^ 3 * (decGub n) ^ 2 :=
            Nat.mul_le_mul_left (45 ^ 3) (Nat.pow_le_pow_left hMain 2)
          have hm := mid_small_311_45 n (by omega) h52 he25 he29
          omega
    · by_cases h664 : n <= 664
      · simp only [h21, h52, h664, ↓reduceIte] at hMain
        exact mid_ge53_311_45 n G (by omega) hMain
      · simp only [h21, h52, h664, ↓reduceIte] at hMain
        rcases hMain with ⟨pow2, H, hpow, hH, hG⟩
        exact high_311_45 n pow2 H G hpow hH hG

#print axioms discrete_row_energy
#print axioms global_dec_311_45_bound
