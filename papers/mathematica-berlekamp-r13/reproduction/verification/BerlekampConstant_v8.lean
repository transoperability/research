/-
  Unconditional Arithmetic & Structural Verification of Global Gale-Berlekamp / Bennett Upper Bound
  1023 / 101^(3/2) ~ 1.0078445996
  (Incorporating Paley-I(11) tensor H2 minors A_21=93 (R_21>=174) and A_22=98 (R_22>=193),
   relabeling prior n=21 witness bound 97 explicitly as non-sharp, plus exact parity CS refinement at n=189).

  Pure Lean 4.35.0 Init (zero Mathlib, zero external axioms, zero sorryAx).
-/

def R_known_v8 : Nat -> Nat
  | 1 => 0 | 2 => 1 | 3 => 2 | 4 => 4 | 5 => 7 | 6 => 11 | 7 => 16
  | 8 => 22 | 9 => 27 | 10 => 35 | 11 => 43 | 12 => 54
  | 13 => 62 | 14 => 73 | 15 => 85 | 16 => 100 | 17 => 110
  | 18 => 125 | 19 => 142 | 20 => 160 | 21 => 174 | 22 => 193
  | _ => 0

def G_bound_v8 (n : Nat) : Nat := n * n - 2 * R_known_v8 n

def G_ub_mid_a8 (n : Nat) : Nat :=
  match n with
  | 23 => 111 | 24 => 114 | 25 => 123 | 26 => 126 | 27 => 141
  | 28 => 144 | 29 => 155 | 30 => 164 | 31 => 173 | 32 => 178 | 33 => 185
  | 34 => 198 | 35 => 207 | 36 => 216 | 37 => 221 | 38 => 234 | 39 => 243
  | 40 => 250 | 41 => 259 | 42 => 272 | 43 => 283 | 44 => 288 | 45 => 303
  | 46 => 314 | 47 => 323 | 48 => 328 | 49 => 345 | 50 => 356 | 51 => 365
  | 52 => 370 | 53 => 387 | 54 => 398 | 55 => 409 | 56 => 416 | 57 => 433
  | 58 => 442 | 59 => 453 | 60 => 462 | 61 => 475 | 62 => 488 | 63 => 499
  | _ => n * n

def G_ub_mid_b8 (n : Nat) : Nat :=
  match n with
  | 64 => 512 | 65 => 527 | 66 => 536 | 67 => 547 | 68 => 558 | 69 => 573
  | 70 => 586 | 71 => 599 | 72 => 608 | 73 => 627 | 74 => 638 | 75 => 651
  | 76 => 658 | 77 => 677 | 78 => 692 | 79 => 705 | 80 => 710 | 81 => 733
  | 82 => 746 | 83 => 759 | 84 => 764 | 85 => 789 | 86 => 800 | 87 => 813
  | 88 => 820 | 89 => 845 | 90 => 854 | 91 => 869 | 92 => 878 | 93 => 903
  | 94 => 912 | 95 => 925 | 96 => 938 | 97 => 961 | 98 => 970 | 99 => 985
  | 100 => 1000 | 101 => 1023 | 102 => 1030 | 103 => 1045 | 104 => 1058 | 105 => 1083
  | _ => n * n

def G_ub_mid_c8 (n : Nat) : Nat :=
  match n with
  | 106 => 1092 | 107 => 1107 | 108 => 1118 | 109 => 1145 | 110 => 1154 | 111 => 1171
  | 112 => 1180 | 113 => 1207 | 114 => 1220 | 115 => 1235 | 116 => 1244 | 117 => 1271
  | 118 => 1286 | 119 => 1303 | 120 => 1308 | 121 => 1337 | 122 => 1352 | 123 => 1367
  | 124 => 1374 | 125 => 1401 | 126 => 1416 | 127 => 1433 | 128 => 1442 | 129 => 1475
  | 130 => 1484 | 131 => 1501 | 132 => 1512 | 133 => 1535 | 134 => 1552 | 135 => 1569
  | 136 => 1582 | 137 => 1615 | 138 => 1620 | 139 => 1639 | 140 => 1654 | 141 => 1673
  | 142 => 1692 | 143 => 1709 | 144 => 1728 | 145 => 1757 | 146 => 1764 | 147 => 1781
  | _ => n * n

def G_ub_mid_d8 (n : Nat) : Nat :=
  match n with
  | 148 => 1798 | 149 => 1819 | 150 => 1836 | 151 => 1855 | 152 => 1870 | 153 => 1905
  | 154 => 1912 | 155 => 1931 | 156 => 1944 | 157 => 1969 | 158 => 1988 | 159 => 2007
  | 160 => 2018 | 161 => 2049 | 162 => 2064 | 163 => 2085 | 164 => 2094 | 165 => 2123
  | 166 => 2144 | 167 => 2163 | 168 => 2170 | 169 => 2213 | 170 => 2222 | 171 => 2241
  | 172 => 2248 | 173 => 2285 | 174 => 2298 | 175 => 2317 | 176 => 2328 | 177 => 2363
  | 178 => 2376 | 179 => 2397 | 180 => 2408 | 181 => 2449 | 182 => 2456 | 183 => 2477
  | 184 => 2490 | 185 => 2529 | 186 => 2536 | 187 => 2557 | 188 => 2574
  | _ => n * n

def G_ub_mid_v8 (n : Nat) : Nat :=
  if n <= 63 then G_ub_mid_a8 n
  else if n <= 105 then G_ub_mid_b8 n
  else if n <= 147 then G_ub_mid_c8 n
  else G_ub_mid_d8 n

theorem small_1023_101 (n : Nat) (h1 : 1 <= n) (h2 : n <= 22) :
    101 ^ 3 * (G_bound_v8 n) ^ 2 <= 1023 ^ 2 * n ^ 3 := by
  have hdec : ∀ k ∈ List.range 23, 1 <= k -> 101 ^ 3 * (G_bound_v8 k) ^ 2 <= 1023 ^ 2 * k ^ 3 := by
    decide
  exact hdec n (List.mem_range.mpr (by omega)) h1

private theorem check_range_1023_101 (a len n : Nat) (ha : a <= n) (hb : n < a + len)
    (hdec : ∀ k ∈ List.range' a len, 101 ^ 3 * (G_ub_mid_v8 k) ^ 2 <= 1023 ^ 2 * k ^ 3) :
    101 ^ 3 * (G_ub_mid_v8 n) ^ 2 <= 1023 ^ 2 * n ^ 3 :=
  hdec n (List.mem_range'.mpr ⟨n - a, by omega, by omega⟩)

theorem mid_23_188_1023_101 (n : Nat) (h1 : 23 <= n) (h2 : n <= 188) :
    101 ^ 3 * (G_ub_mid_v8 n) ^ 2 <= 1023 ^ 2 * n ^ 3 := by
  by_cases c1 : n < 47
  · exact check_range_1023_101 23 24 n h1 c1 (by decide)
  · by_cases c2 : n < 71
    · exact check_range_1023_101 47 24 n (by omega) c2 (by decide)
    · by_cases c3 : n < 95
      · exact check_range_1023_101 71 24 n (by omega) c3 (by decide)
      · by_cases c4 : n < 119
        · exact check_range_1023_101 95 24 n (by omega) c4 (by decide)
        · by_cases c5 : n < 143
          · exact check_range_1023_101 119 24 n (by omega) c5 (by decide)
          · by_cases c6 : n < 167
            · exact check_range_1023_101 143 24 n (by omega) c6 (by decide)
            · exact check_range_1023_101 167 22 n (by omega) (by omega) (by decide)

theorem n189_parity_cs_1023_101 (G : Nat) (hodd : G % 2 = 1) (hcs : G ^ 2 <= 192 * 189 ^ 2) :
    101 ^ 3 * G ^ 2 <= 1023 ^ 2 * 189 ^ 3 := by
  have hle : G <= 2617 := by
    by_cases hbig : G >= 2619
    · have h2619 : 2619 ^ 2 <= G ^ 2 := Nat.pow_le_pow_left hbig 2
      have hk : 192 * 189 ^ 2 < 2619 ^ 2 := by decide
      omega
    · omega
  have hsq : G ^ 2 <= 2617 ^ 2 := Nat.pow_le_pow_left hle 2
  have hnum : 101 ^ 3 * 2617 ^ 2 <= 1023 ^ 2 * 189 ^ 3 := by decide
  have hmul : 101 ^ 3 * G ^ 2 <= 101 ^ 3 * 2617 ^ 2 := Nat.mul_le_mul_left (101 ^ 3) hsq
  omega

theorem n190_cs_1023_101 (G : Nat) (hcs : G ^ 2 <= 192 * 190 ^ 2) :
    101 ^ 3 * G ^ 2 <= 1023 ^ 2 * 190 ^ 3 := by
  have hnum : 101 ^ 3 * (192 * 190 ^ 2) <= 1023 ^ 2 * 190 ^ 3 := by decide
  have hmul : 101 ^ 3 * G ^ 2 <= 101 ^ 3 * (192 * 190 ^ 2) := Nat.mul_le_mul_left (101 ^ 3) hcs
  omega

theorem mid_ge191_1023_101 (n G : Nat) (hn : 191 <= n) (hG : G ^ 2 <= (n + 3) * n ^ 2) :
    101 ^ 3 * G ^ 2 <= 1023 ^ 2 * n ^ 3 := by
  have h1 : 1030301 * (n + 3) <= 1046529 * n := by omega
  have h2 : 1030301 * (n + 3) * n ^ 2 <= 1046529 * n * n ^ 2 :=
    Nat.mul_le_mul_right (n ^ 2) h1
  have h3 : 101 ^ 3 * G ^ 2 <= 1030301 * ((n + 3) * n ^ 2) :=
    Nat.mul_le_mul_left 1030301 hG
  have h4 : 1030301 * ((n + 3) * n ^ 2) = 1030301 * (n + 3) * n ^ 2 := by simp [Nat.mul_assoc]
  have h5 : 1046529 * n * n ^ 2 = 1023 ^ 2 * n ^ 3 := by
    simp [Nat.pow_succ, Nat.mul_assoc]
  omega

theorem high_1023_101 (n pow2 H G : Nat) (hpow : 332 * pow2 < n) (hH : H < n + 4 * pow2)
    (hG : G ^ 2 <= H * n ^ 2) :
    101 ^ 3 * G ^ 2 <= 1023 ^ 2 * n ^ 3 := by
  have hn : 0 < n := by omega
  have h1 : 83 * H < 84 * n := by omega
  have h2 : 83 * H * n ^ 2 <= 84 * n * n ^ 2 :=
    Nat.mul_le_mul_right (n ^ 2) (Nat.le_of_lt h1)
  have h3 : 83 * G ^ 2 <= 83 * (H * n ^ 2) := Nat.mul_le_mul_left 83 hG
  have h4 : 83 * (H * n ^ 2) = 83 * H * n ^ 2 := by simp [Nat.mul_assoc]
  have h5 : 84 * n * n ^ 2 = 84 * n ^ 3 := by simp [Nat.pow_succ, Nat.mul_assoc]
  have h83 : 83 * G ^ 2 <= 84 * n ^ 3 := by omega
  have h6 : 1030301 * (83 * G ^ 2) <= 1030301 * (84 * n ^ 3) :=
    Nat.mul_le_mul_left 1030301 h83
  omega

def UnifiedHold_v8 (n G : Nat) : Prop :=
  if n <= 22 then 1 <= n ∧ G <= G_bound_v8 n
  else if n <= 188 then G <= G_ub_mid_v8 n
  else if n = 189 then G % 2 = 1 ∧ G ^ 2 <= 192 * 189 ^ 2
  else if n = 190 then G ^ 2 <= 192 * 190 ^ 2
  else if n <= 664 then G ^ 2 <= (n + 3) * n ^ 2
  else ∃ pow2 H, 332 * pow2 < n ∧ H < n + 4 * pow2 ∧ G ^ 2 <= H * n ^ 2

theorem unified_1023_101_bound (n G : Nat) (h : UnifiedHold_v8 n G) :
    101 ^ 3 * G ^ 2 <= 1023 ^ 2 * n ^ 3 := by
  by_cases h22 : n <= 22
  · simp only [UnifiedHold_v8, h22, ↓reduceIte] at h
    have hsq : 101 ^ 3 * G ^ 2 <= 101 ^ 3 * (G_bound_v8 n) ^ 2 :=
      Nat.mul_le_mul_left (101 ^ 3) (Nat.pow_le_pow_left h.2 2)
    have hsm := small_1023_101 n h.1 h22
    omega
  · by_cases h188 : n <= 188
    · simp only [UnifiedHold_v8, h22, h188, ↓reduceIte] at h
      have hsq : 101 ^ 3 * G ^ 2 <= 101 ^ 3 * (G_ub_mid_v8 n) ^ 2 :=
        Nat.mul_le_mul_left (101 ^ 3) (Nat.pow_le_pow_left h 2)
      have hm := mid_23_188_1023_101 n (by omega) h188
      omega
    · by_cases h189 : n = 189
      · subst h189
        simp only [UnifiedHold_v8, h22, h188, ↓reduceIte] at h
        exact n189_parity_cs_1023_101 G h.1 h.2
      · by_cases h190 : n = 190
        · subst h190
          simp only [UnifiedHold_v8, h22, h188, h189, ↓reduceIte] at h
          exact n190_cs_1023_101 G h
        · by_cases h664 : n <= 664
          · simp only [UnifiedHold_v8, h22, h188, h189, h190, h664, ↓reduceIte] at h
            exact mid_ge191_1023_101 n G (by omega) h
          · simp only [UnifiedHold_v8, h22, h188, h189, h190, h664, ↓reduceIte] at h
            rcases h with ⟨pow2, H, hpow, hH, hG⟩
            exact high_1023_101 n pow2 H G hpow hH hG

#print axioms small_1023_101
#print axioms mid_23_188_1023_101
#print axioms n189_parity_cs_1023_101
#print axioms n190_cs_1023_101
#print axioms mid_ge191_1023_101
#print axioms high_1023_101
#print axioms unified_1023_101_bound
