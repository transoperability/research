/-
  KurzV01N77AllK.lean
  Pure Lean 4 (Init-only, 0 sorryAx, -DwarningAsError=true) formalization of:
  Impossibility of ANY projective 9-divisible
  ternary [77, k]_3 linear code across ALL dimensions k : Nat.
-/

namespace KurzV01N77AllK

structure Pless77 where
  k : Nat
  A9 : Nat
  A18 : Nat
  A27 : Nat
  A36 : Nat
  A45 : Nat
  A54 : Nat
  A63 : Nat
  A72 : Nat
  B3 : Nat
  B4 : Nat
  hEvenA9 : 2 ∣ A9
  hp0 : 81 * (1 + A9 + A18 + A27 + A36 + A45 + A54 + A63 + A72) = 81 * 3 ^ k
  hp1 : 81 * (77 + 68 * A9 + 59 * A18 + 50 * A27 + 41 * A36 + 32 * A45 + 23 * A54 + 14 * A63 + 5 * A72) =
        27 * 3 ^ k * 77
  hp2 : 81 * (2926 + 2278 * A9 + 1711 * A18 + 1225 * A27 + 820 * A36 + 496 * A45 + 253 * A54 + 91 * A63 + 10 * A72) =
        9 * 3 ^ k * 2926
  hp3 : 81 * (73150 + 50116 * A9 + 32509 * A18 + 19600 * A27 + 10660 * A36 + 4960 * A45 + 1771 * A54 + 364 * A63 + 10 * A72) =
        3 * 3 ^ k * (73150 + B3)
  hp4 : 81 * (1353275 + 814385 * A9 + 455126 * A18 + 230300 * A27 + 101270 * A36 + 35960 * A45 + 8855 * A54 + 1001 * A63 + 5 * A72) =
        3 ^ k * (1353275 + 74 * B3 + B4)

theorem pow3_mono {a b : Nat} (h : a ≤ b) : 3 ^ a ≤ 3 ^ b :=
  Nat.pow_le_pow_right (by decide) h

private theorem u1_eq (P : Pless77) :
    81 * (1215 + 810 * P.A9 + 486 * P.A18 + 243 * P.A27 + 81 * P.A36 + 81 * P.A63 + 243 * P.A72) =
    9 * 3 ^ P.k := by
  have h0 := P.hp0
  have h1 := P.hp1
  have h2 := P.hp2
  omega

theorem n77_k_ge_5 (P : Pless77) : 5 ≤ P.k := by
  have hu1 := u1_eq P
  have hpow : 3 ^ P.k ≥ 10935 := by omega
  by_cases hlt : P.k ≤ 4
  · have hle81 : 3 ^ P.k ≤ 3 ^ 4 := pow3_mono hlt
    have h81 : 3 ^ 4 = 81 := by decide
    omega
  · omega

private theorem expand_hp3 (X B3 : Nat) :
    3 * X * (73150 + B3) = 219450 * X + 3 * (X * B3) := by
  rw [Nat.mul_add, Nat.mul_assoc 3 X B3, Nat.mul_comm (3 * X) 73150, ← Nat.mul_assoc 73150 3 X]

private theorem expand_hp4 (X B3 B4 : Nat) :
    X * (1353275 + 74 * B3 + B4) = 1353275 * X + 74 * (X * B3) + X * B4 := by
  rw [Nat.mul_add, Nat.mul_add, Nat.mul_comm X (74 * B3), Nat.mul_assoc 74 B3 X, Nat.mul_comm B3 X,
      Nat.mul_comm X 1353275]

private theorem u2_h34 (P : Pless77) :
    81 * (8119650 + 7592574 * P.A9 + 6241728 * P.A18 + 4557000 * P.A27 + 2910180 * P.A36 +
          1554960 * P.A45 + 626934 * P.A54 + 143598 * P.A63 + 4350 * P.A72) +
      18 * (3 ^ P.k * P.B4) = 73076850 * 3 ^ P.k := by
  have h3 := P.hp3
  have h4 := P.hp4
  rw [expand_hp3 (3 ^ P.k) P.B3] at h3
  rw [expand_hp4 (3 ^ P.k) P.B3 P.B4] at h4
  omega

set_option maxHeartbeats 1000000 in
private theorem u2_eq (P : Pless77) :
    81 * (507384 * P.A18 + 448335 * P.A27 + 194643 * P.A36 + 212139 * P.A63 + 535815 * P.A72) +
      3267 * 3 ^ P.k + 18 * (3 ^ P.k * P.B4) = 81 * 1563705 := by
  have h0 := P.hp0
  have h1 := P.hp1
  have h2 := P.hp2
  have h34 := u2_h34 P
  omega

theorem n77_k_le_9 (P : Pless77) : P.k ≤ 9 := by
  have hu2 := u2_eq P
  have hle : 3267 * 3 ^ P.k ≤ 81 * 1563705 := by
    generalize 81 * (507384 * P.A18 + 448335 * P.A27 + 194643 * P.A36 + 212139 * P.A63 + 535815 * P.A72) = S at hu2
    generalize 18 * (3 ^ P.k * P.B4) = T at hu2
    omega
  clear hu2
  have hpow_lt : 3 ^ P.k < 3 ^ 10 := by
    have h10 : 3 ^ 10 = 59049 := by decide
    omega
  by_cases hge10 : 10 ≤ P.k
  · have hpow_ge : 3 ^ 10 ≤ 3 ^ P.k := pow3_mono hge10
    omega
  · omega

set_option maxHeartbeats 1000000 in
theorem v01_a_n77_impossible_all_k (P : Pless77) : False := by
  have hk9 : P.k ≤ 9 := n77_k_le_9 P
  have hu1 := u1_eq P
  by_cases hk8 : P.k ≤ 8
  · have hle8 : 3 ^ P.k ≤ 3 ^ 8 := pow3_mono hk8
    have h8 : 3 ^ 8 = 6561 := by decide
    omega
  · have hk9_eq : P.k = 9 := by omega
    have h3_9 : 3 ^ P.k = 19683 := by rw [hk9_eq]
    rw [h3_9] at hu1
    have hA9_le1 : P.A9 ≤ 1 := by omega
    obtain ⟨m, hm⟩ := P.hEvenA9
    have hA9_0 : P.A9 = 0 := by omega
    have h0 := P.hp0
    have h1 := P.hp1
    have h2 := P.hp2
    have h34 := u2_h34 P
    rw [h3_9, hA9_0] at h0 h1 h2 h34
    omega

#print axioms n77_k_ge_5
#print axioms n77_k_le_9
#print axioms v01_a_n77_impossible_all_k

end KurzV01N77AllK
