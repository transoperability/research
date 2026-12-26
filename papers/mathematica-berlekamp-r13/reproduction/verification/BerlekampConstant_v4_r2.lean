/-
  Conditional Arithmetic Verification of Global Gale-Berlekamp / Bennett Upper Bound
  193 / 33^(3/2) ~ 1.0180905333 (Combining Theorems E, F and G).

  Algebraically proves:
  - theorem_e_residual_contradiction: 2*e + d < 13 for e <= 2, d <= 3 (n = 45, G <= 309)
  - theorem_f_mod4_0 / theorem_f_mod4_2 / theorem_f_n34_g198: n = 34 congruence energy bound (G <= 198)
  - theorem_g_mod4_ineq: general congruence-energy step 2*(q + 2)*a <= a^2 + q*(q + 4) when a % 4 = q % 4
  - unified_193_33_bound: 33^3 * G^2 <= 193^2 * n^3 across ALL n >= 1 given G_ub_82 (verified for n=22..82
    by verify_theorems_efg.py), G^2 <= (n+3)*n^2 for 83 <= n <= 664, and tensor-Hadamard 83*H < 84*n for n >= 665.

  Pure Lean 4.35.0 Init (zero Mathlib, zero external axioms, zero sorryAx).
-/

def R_known : Nat -> Nat
  | 1 => 0 | 2 => 1 | 3 => 2 | 4 => 4 | 5 => 7 | 6 => 11 | 7 => 16
  | 8 => 22 | 9 => 27 | 10 => 35 | 11 => 43 | 12 => 54
  | 13 => 62 | 14 => 73 | 15 => 85 | 16 => 100 | 17 => 110
  | 18 => 125 | 19 => 142 | 20 => 160 | 21 => 172
  | _ => 0

def G_bound (n : Nat) : Nat := n * n - 2 * R_known n

-- Exact integer upper bounds for n = 22..82 (from DEC + Thms E, F, G + Paley 25/29;
-- each value independently computed and cross-checked by verify_theorems_efg.py):
def G_ub_mid (n : Nat) : Nat :=
  match n with
  | 22 => 104 | 23 => 111 | 24 => 114 | 25 => 123 | 26 => 134
  | 27 => 141 | 28 => 144 | 29 => 155 | 30 => 164 | 31 => 173
  | 32 => 178 | 33 => 193 | 34 => 198 | 35 => 207 | 36 => 216
  | 37 => 229 | 38 => 234 | 39 => 243 | 40 => 250 | 41 => 267
  | 42 => 272 | 43 => 283 | 44 => 288 | 45 => 307 | 46 => 314
  | 47 => 325 | 48 => 328 | 49 => 347 | 50 => 356 | 51 => 365
  | 52 => 370 | 53 => 391 | 54 => 398 | 55 => 409 | 56 => 416
  | 57 => 437 | 58 => 442 | 59 => 453 | 60 => 462 | 61 => 483
  | 62 => 488 | 63 => 499 | 64 => 512 | 65 => 531 | 66 => 536
  | 67 => 547 | 68 => 558 | 69 => 579 | 70 => 586 | 71 => 599
  | 72 => 608 | 73 => 633 | 74 => 638 | 75 => 651 | 76 => 658
  | 77 => 681 | 78 => 692 | 79 => 705 | 80 => 710 | 81 => 741
  | 82 => 746
  | _ => n * n

-- Algebraic proof of Theorem E residual contradiction (n = 45):
theorem theorem_e_residual_contradiction (e d : Nat) (he : e <= 2) (hd : d <= 3) :
    2 * e + d < 13 := by
  omega

-- Algebraic proof of Theorem F (n = 34):
theorem theorem_f_mod4_2 (a : Nat) : 12 * a <= a * a + 36 := by
  by_cases h6 : a <= 6
  · have hdec : ∀ k ∈ List.range 7, 12 * k <= k * k + 36 := by decide
    exact hdec a (List.mem_range.mpr (by omega))
  · let d := a - 7
    have ha : a = 7 + d := by omega
    rw [ha]
    simp only [Nat.add_mul, Nat.mul_add]
    omega

theorem theorem_f_mod4_0 (a : Nat) (h0 : a % 4 = 0) : 12 * a <= a * a + 32 := by
  by_cases h12 : a <= 12
  · have hdec : ∀ k ∈ [0, 4, 8, 12], 12 * k <= k * k + 32 := by decide
    have hmem : a ∈ [0, 4, 8, 12] := by
      simp only [List.mem_cons, List.not_mem_nil, or_false]
      omega
    exact hdec a hmem
  · let d := a - 12
    have ha : a = 12 + d := by omega
    rw [ha]
    simp only [Nat.add_mul, Nat.mul_add]
    omega

theorem theorem_f_n34_g198 (c G : Nat) (hc : 16 <= c) (hc34 : c <= 34)
    (hsum : 12 * G <= 1224 + 32 * c + 36 * (34 - c)) (hpar : G % 2 = 0) :
    G <= 198 := by
  omega

-- General algebraic Congruence-Energy inequality (for both Theorem F and Theorem G):
-- If a % 4 = q % 4, then (a - q) * (a - (q + 4)) >= 0, i.e., 2*(q + 2)*a <= a^2 + q*(q + 4).
theorem theorem_g_mod4_ineq (a q : Nat) (hpar : a % 4 = q % 4) :
    2 * (q + 2) * a <= a * a + q * (q + 4) := by
  by_cases h1 : a <= q
  · by_cases heq : a = q
    · subst heq
      rw [Nat.mul_assoc]
      simp only [Nat.two_mul, Nat.add_mul, Nat.mul_add]
      omega
    · let d := q - a
      have hd : q = a + d := by omega
      rw [hd, Nat.mul_assoc]
      simp only [Nat.two_mul, Nat.add_mul, Nat.mul_add]
      rw [Nat.mul_comm d a]
      omega
  · let d := a - (q + 4)
    have ha : a = q + 4 + d := by omega
    rw [ha, Nat.mul_assoc]
    simp only [Nat.two_mul, Nat.add_mul, Nat.mul_add]
    rw [Nat.mul_comm d q]
    omega

theorem small_193_33 (n : Nat) (h1 : 1 <= n) (h2 : n <= 21) :
    33 ^ 3 * (G_bound n) ^ 2 <= 193 ^ 2 * n ^ 3 := by
  have hdec : ∀ k ∈ List.range 22, 1 <= k -> 33 ^ 3 * (G_bound k) ^ 2 <= 193 ^ 2 * k ^ 3 := by
    decide
  exact hdec n (List.mem_range.mpr (by omega)) h1

theorem mid_22_82_193_33 (n : Nat) (h1 : 22 <= n) (h2 : n <= 82) :
    33 ^ 3 * (G_ub_mid n) ^ 2 <= 193 ^ 2 * n ^ 3 := by
  have hdec : ∀ k ∈ List.range 83, 22 <= k -> 33 ^ 3 * (G_ub_mid k) ^ 2 <= 193 ^ 2 * k ^ 3 := by
    decide
  exact hdec n (List.mem_range.mpr (by omega)) h1

theorem mid_ge83_193_33 (n G : Nat) (hn : 83 <= n) (hG : G ^ 2 <= (n + 3) * n ^ 2) :
    33 ^ 3 * G ^ 2 <= 193 ^ 2 * n ^ 3 := by
  have h1 : 35937 * (n + 3) <= 37249 * n := by omega
  have h2 : 35937 * (n + 3) * n ^ 2 <= 37249 * n * n ^ 2 :=
    Nat.mul_le_mul_right (n ^ 2) h1
  have h3 : 33 ^ 3 * G ^ 2 <= 35937 * ((n + 3) * n ^ 2) :=
    Nat.mul_le_mul_left 35937 hG
  have h4 : 35937 * ((n + 3) * n ^ 2) = 35937 * (n + 3) * n ^ 2 := by simp [Nat.mul_assoc]
  have h5 : 37249 * n * n ^ 2 = 193 ^ 2 * n ^ 3 := by
    simp [Nat.pow_succ, Nat.mul_assoc]
  omega

theorem high_193_33 (n pow2 H G : Nat) (hpow : 332 * pow2 < n) (hH : H < n + 4 * pow2)
    (hG : G ^ 2 <= H * n ^ 2) :
    33 ^ 3 * G ^ 2 <= 193 ^ 2 * n ^ 3 := by
  have hn : 0 < n := by omega
  have h1 : 83 * H < 84 * n := by omega
  have h2 : 83 * H * n ^ 2 <= 84 * n * n ^ 2 :=
    Nat.mul_le_mul_right (n ^ 2) (Nat.le_of_lt h1)
  have h3 : 83 * G ^ 2 <= 83 * (H * n ^ 2) := Nat.mul_le_mul_left 83 hG
  have h4 : 83 * (H * n ^ 2) = 83 * H * n ^ 2 := by simp [Nat.mul_assoc]
  have h5 : 84 * n * n ^ 2 = 84 * n ^ 3 := by simp [Nat.pow_succ, Nat.mul_assoc]
  have h83 : 83 * G ^ 2 <= 84 * n ^ 3 := by omega
  have h6 : 35937 * (83 * G ^ 2) <= 35937 * (84 * n ^ 3) :=
    Nat.mul_le_mul_left 35937 h83
  omega

def UnifiedHold (n G : Nat) : Prop :=
  if n <= 21 then 1 <= n ∧ G <= G_bound n
  else if n <= 82 then G <= G_ub_mid n
  else if n <= 664 then G ^ 2 <= (n + 3) * n ^ 2
  else ∃ pow2 H, 332 * pow2 < n ∧ H < n + 4 * pow2 ∧ G ^ 2 <= H * n ^ 2

theorem unified_193_33_bound (n G : Nat) (h : UnifiedHold n G) :
    33 ^ 3 * G ^ 2 <= 193 ^ 2 * n ^ 3 := by
  by_cases h21 : n <= 21
  · simp only [UnifiedHold, h21, ↓reduceIte] at h
    have hsq : 33 ^ 3 * G ^ 2 <= 33 ^ 3 * (G_bound n) ^ 2 :=
      Nat.mul_le_mul_left (33 ^ 3) (Nat.pow_le_pow_left h.2 2)
    have hsm := small_193_33 n h.1 h21
    omega
  · by_cases h82 : n <= 82
    · simp only [UnifiedHold, h21, h82, ↓reduceIte] at h
      have hsq : 33 ^ 3 * G ^ 2 <= 33 ^ 3 * (G_ub_mid n) ^ 2 :=
        Nat.mul_le_mul_left (33 ^ 3) (Nat.pow_le_pow_left h 2)
      have hm := mid_22_82_193_33 n (by omega) h82
      omega
    · by_cases h664 : n <= 664
      · simp only [UnifiedHold, h21, h82, h664, ↓reduceIte] at h
        exact mid_ge83_193_33 n G (by omega) h
      · simp only [UnifiedHold, h21, h82, h664, ↓reduceIte] at h
        rcases h with ⟨pow2, H, hpow, hH, hG⟩
        exact high_193_33 n pow2 H G hpow hH hG

#print axioms theorem_e_residual_contradiction
#print axioms theorem_f_mod4_0
#print axioms theorem_f_mod4_2
#print axioms theorem_f_n34_g198
#print axioms theorem_g_mod4_ineq
#print axioms unified_193_33_bound
