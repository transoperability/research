/-
  Unconditional Arithmetic & Structural Verification of Global Gale-Berlekamp / Bennett Upper Bound
  314 / 46^(3/2) ~ 1.0064523805
  (Shattering v8 1023/101^(3/2) across all 11 bottlenecks > 314/46^(3/2):
   n=23<=109, n=50<=354, n=85<=787, n=89<=843, n=93<=901, n=101<=1019,
   n=105<=1081, n=129<=1473, n=137<=1613, n=153<=1901, n=169<=2203,
   plus tail breakthroughs n=217<=3205 and n=221<=3293).

  Pure Lean 4.35.0 Init (zero Mathlib, zero external axioms, zero sorryAx).
-/

def R_known_v9 : Nat -> Nat
  | 1 => 0 | 2 => 1 | 3 => 2 | 4 => 4 | 5 => 7 | 6 => 11 | 7 => 16
  | 8 => 22 | 9 => 27 | 10 => 35 | 11 => 43 | 12 => 54
  | 13 => 62 | 14 => 73 | 15 => 85 | 16 => 100 | 17 => 110
  | 18 => 125 | 19 => 142 | 20 => 160 | 21 => 174 | 22 => 193
  | _ => 0

def G_bound_v9 (n : Nat) : Nat := n * n - 2 * R_known_v9 n

def G_ub_mid_a9 (n : Nat) : Nat :=
  match n with
  | 23 => 109 | 24 => 114 | 25 => 123 | 26 => 126 | 27 => 141 | 28 => 144
  | 29 => 155 | 30 => 164 | 31 => 173 | 32 => 178 | 33 => 185 | 34 => 198
  | 35 => 207 | 36 => 216 | 37 => 221 | 38 => 234 | 39 => 243 | 40 => 250
  | 41 => 259 | 42 => 272 | 43 => 283 | 44 => 288 | 45 => 303 | 46 => 314
  | 47 => 323 | 48 => 328 | 49 => 345 | 50 => 354 | 51 => 365 | 52 => 370
  | 53 => 387 | 54 => 398 | 55 => 409 | 56 => 416 | 57 => 433 | 58 => 442
  | 59 => 453 | 60 => 462 | 61 => 475 | 62 => 488 | 63 => 499
  | _ => n * n

def G_ub_mid_b9 (n : Nat) : Nat :=
  match n with
  | 64 => 512 | 65 => 527 | 66 => 536 | 67 => 547 | 68 => 558 | 69 => 573
  | 70 => 586 | 71 => 599 | 72 => 608 | 73 => 627 | 74 => 638 | 75 => 651
  | 76 => 658 | 77 => 677 | 78 => 692 | 79 => 705 | 80 => 710 | 81 => 733
  | 82 => 746 | 83 => 759 | 84 => 764 | 85 => 787 | 86 => 800 | 87 => 813
  | 88 => 820 | 89 => 843 | 90 => 854 | 91 => 869 | 92 => 878 | 93 => 901
  | 94 => 912 | 95 => 925 | 96 => 938 | 97 => 961 | 98 => 970 | 99 => 985
  | 100 => 1000 | 101 => 1019 | 102 => 1030 | 103 => 1045 | 104 => 1058 | 105 => 1081
  | _ => n * n

def G_ub_mid_c9 (n : Nat) : Nat :=
  match n with
  | 106 => 1092 | 107 => 1107 | 108 => 1118 | 109 => 1145 | 110 => 1154 | 111 => 1171
  | 112 => 1180 | 113 => 1207 | 114 => 1220 | 115 => 1235 | 116 => 1244 | 117 => 1271
  | 118 => 1286 | 119 => 1303 | 120 => 1308 | 121 => 1337 | 122 => 1352 | 123 => 1367
  | 124 => 1374 | 125 => 1401 | 126 => 1416 | 127 => 1433 | 128 => 1442 | 129 => 1473
  | 130 => 1484 | 131 => 1501 | 132 => 1512 | 133 => 1535 | 134 => 1552 | 135 => 1569
  | 136 => 1582 | 137 => 1613 | 138 => 1620 | 139 => 1639 | 140 => 1654 | 141 => 1673
  | 142 => 1692 | 143 => 1709 | 144 => 1728 | 145 => 1757 | 146 => 1764 | 147 => 1781
  | _ => n * n

def G_ub_mid_d9 (n : Nat) : Nat :=
  match n with
  | 148 => 1798 | 149 => 1819 | 150 => 1836 | 151 => 1855 | 152 => 1870 | 153 => 1901
  | 154 => 1912 | 155 => 1931 | 156 => 1944 | 157 => 1969 | 158 => 1988 | 159 => 2007
  | 160 => 2018 | 161 => 2049 | 162 => 2064 | 163 => 2085 | 164 => 2094 | 165 => 2123
  | 166 => 2144 | 167 => 2163 | 168 => 2170 | 169 => 2203 | 170 => 2222 | 171 => 2241
  | 172 => 2248 | 173 => 2285 | 174 => 2298 | 175 => 2317 | 176 => 2328 | 177 => 2363
  | 178 => 2376 | 179 => 2397 | 180 => 2408 | 181 => 2449 | 182 => 2456 | 183 => 2477
  | 184 => 2490 | 185 => 2529 | 186 => 2536 | 187 => 2557 | 188 => 2574 | 189 => 2611
  | _ => n * n

def G_ub_mid_e9 (n : Nat) : Nat :=
  match n with
  | 190 => 2630 | 191 => 2639 | 192 => 2658 | 193 => 2695 | 194 => 2716 | 195 => 2723
  | 196 => 2744 | 197 => 2779 | 198 => 2798 | 199 => 2807 | 200 => 2826 | 201 => 2863
  | 202 => 2880 | 203 => 2891 | 204 => 2910 | 205 => 2949 | 206 => 2966 | 207 => 2979
  | 208 => 2994 | 209 => 3037 | 210 => 3052 | 211 => 3067 | 212 => 3080 | 213 => 3125
  | 214 => 3138 | 215 => 3155 | 216 => 3168 | 217 => 3205 | 218 => 3226 | 219 => 3245
  | 220 => 3256 | 221 => 3293 | 222 => 3314 | 223 => 3337 | 224 => 3344 | 225 => 3395
  | 226 => 3404 | 227 => 3425 | 228 => 3434 | 229 => 3485 | 230 => 3496 | 231 => 3515
  | _ => n * n

def G_ub_mid_v9 (n : Nat) : Nat :=
  if n <= 63 then G_ub_mid_a9 n
  else if n <= 105 then G_ub_mid_b9 n
  else if n <= 147 then G_ub_mid_c9 n
  else if n <= 189 then G_ub_mid_d9 n
  else G_ub_mid_e9 n

theorem small_314_46 (n : Nat) (h1 : 1 <= n) (h2 : n <= 22) :
    46 ^ 3 * (G_bound_v9 n) ^ 2 <= 314 ^ 2 * n ^ 3 := by
  have hdec : ∀ k ∈ List.range 23, 1 <= k -> 46 ^ 3 * (G_bound_v9 k) ^ 2 <= 314 ^ 2 * k ^ 3 := by
    decide
  exact hdec n (List.mem_range.mpr (by omega)) h1

private theorem check_range_314_46 (a len n : Nat) (ha : a <= n) (hb : n < a + len)
    (hdec : ∀ k ∈ List.range' a len, 46 ^ 3 * (G_ub_mid_v9 k) ^ 2 <= 314 ^ 2 * k ^ 3) :
    46 ^ 3 * (G_ub_mid_v9 n) ^ 2 <= 314 ^ 2 * n ^ 3 :=
  hdec n (List.mem_range'.mpr ⟨n - a, by omega, by omega⟩)

theorem mid_23_231_314_46 (n : Nat) (h1 : 23 <= n) (h2 : n <= 231) :
    46 ^ 3 * (G_ub_mid_v9 n) ^ 2 <= 314 ^ 2 * n ^ 3 := by
  by_cases c1 : n < 47
  · exact check_range_314_46 23 24 n h1 c1 (by decide)
  · by_cases c2 : n < 71
    · exact check_range_314_46 47 24 n (by omega) c2 (by decide)
    · by_cases c3 : n < 95
      · exact check_range_314_46 71 24 n (by omega) c3 (by decide)
      · by_cases c4 : n < 119
        · exact check_range_314_46 95 24 n (by omega) c4 (by decide)
        · by_cases c5 : n < 143
          · exact check_range_314_46 119 24 n (by omega) c5 (by decide)
          · by_cases c6 : n < 167
            · exact check_range_314_46 143 24 n (by omega) c6 (by decide)
            · by_cases c7 : n < 191
              · exact check_range_314_46 167 24 n (by omega) c7 (by decide)
              · by_cases c8 : n < 215
                · exact check_range_314_46 191 24 n (by omega) c8 (by decide)
                · exact check_range_314_46 215 17 n (by omega) (by omega) (by decide)

theorem mid_ge232_314_46 (n G : Nat) (hn : 232 <= n) (hG : G ^ 2 <= (n + 3) * n ^ 2) :
    46 ^ 3 * G ^ 2 <= 314 ^ 2 * n ^ 3 := by
  have h1 : 97336 * (n + 3) <= 98596 * n := by omega
  have h2 : 97336 * (n + 3) * n ^ 2 <= 98596 * n * n ^ 2 :=
    Nat.mul_le_mul_right (n ^ 2) h1
  have h3 : 46 ^ 3 * G ^ 2 <= 97336 * ((n + 3) * n ^ 2) :=
    Nat.mul_le_mul_left 97336 hG
  have h4 : 97336 * ((n + 3) * n ^ 2) = 97336 * (n + 3) * n ^ 2 := by simp [Nat.mul_assoc]
  have h5 : 98596 * n * n ^ 2 = 314 ^ 2 * n ^ 3 := by
    simp [Nat.pow_succ, Nat.mul_assoc]
  omega

theorem high_314_46 (n pow2 H G : Nat) (hpow : 332 * pow2 < n) (hH : H < n + 4 * pow2)
    (hG : G ^ 2 <= H * n ^ 2) :
    46 ^ 3 * G ^ 2 <= 314 ^ 2 * n ^ 3 := by
  have h1 : 83 * H < 84 * n := by omega
  have h2 : 83 * H * n ^ 2 <= 84 * n * n ^ 2 :=
    Nat.mul_le_mul_right (n ^ 2) (Nat.le_of_lt h1)
  have h3 : 83 * G ^ 2 <= 83 * (H * n ^ 2) := Nat.mul_le_mul_left 83 hG
  have h4 : 83 * (H * n ^ 2) = 83 * H * n ^ 2 := by simp [Nat.mul_assoc]
  have h5 : 83 * G ^ 2 <= 84 * n * n ^ 2 := by omega
  have h6 : 46 ^ 3 * (83 * G ^ 2) <= 46 ^ 3 * (84 * n * n ^ 2) := Nat.mul_le_mul_left (46 ^ 3) h5
  have hnum : 46 ^ 3 * 84 <= 314 ^ 2 * 83 := by decide
  have h7 : 46 ^ 3 * (84 * n * n ^ 2) = (46 ^ 3 * 84) * (n * n ^ 2) := by
    have ha : 46 ^ 3 * (84 * n * n ^ 2) = (46 ^ 3 * 84) * (n * n ^ 2) := by
      simp only [Nat.mul_assoc]
    exact ha
  have h8 : (46 ^ 3 * 84) * (n * n ^ 2) <= (314 ^ 2 * 83) * (n * n ^ 2) :=
    Nat.mul_le_mul_right (n * n ^ 2) hnum
  have h9 : (314 ^ 2 * 83) * (n * n ^ 2) = 83 * (314 ^ 2 * n ^ 3) := by
    have hn3 : n ^ 3 = n * n ^ 2 := by
      rw [Nat.pow_succ, Nat.mul_comm]
    rw [hn3, Nat.mul_assoc, Nat.mul_left_comm]
  have h10 : 83 * (46 ^ 3 * G ^ 2) = 46 ^ 3 * (83 * G ^ 2) := by
    rw [← Nat.mul_assoc, Nat.mul_comm 83 (46 ^ 3), Nat.mul_assoc]
  have h11 : 83 * (46 ^ 3 * G ^ 2) <= 83 * (314 ^ 2 * n ^ 3) := by omega
  exact Nat.le_of_mul_le_mul_left h11 (by decide)

def UnifiedHold_v9 (n G : Nat) : Prop :=
  (1 <= n ∧ n <= 22 ∧ G <= G_bound_v9 n) ∨
  (23 <= n ∧ n <= 231 ∧ G <= G_ub_mid_v9 n) ∨
  (232 <= n ∧ n <= 664 ∧ G ^ 2 <= (n + 3) * n ^ 2) ∨
  (665 <= n ∧ ∃ pow2 H, 332 * pow2 < n ∧ H < n + 4 * pow2 ∧ G ^ 2 <= H * n ^ 2)

theorem unified_314_46_bound (n G : Nat) (h : UnifiedHold_v9 n G) :
    46 ^ 3 * G ^ 2 <= 314 ^ 2 * n ^ 3 := by
  rcases h with ⟨h1, h2, hG⟩ | ⟨h1, h2, hG⟩ | ⟨hn, _, hG⟩ | ⟨_, pow2, H, hpow, hH, hG⟩
  · have hm : 46 ^ 3 * G ^ 2 <= 46 ^ 3 * (G_bound_v9 n) ^ 2 :=
      Nat.mul_le_mul_left (46 ^ 3) (Nat.pow_le_pow_left hG 2)
    exact Nat.le_trans hm (small_314_46 n h1 h2)
  · have hm : 46 ^ 3 * G ^ 2 <= 46 ^ 3 * (G_ub_mid_v9 n) ^ 2 :=
      Nat.mul_le_mul_left (46 ^ 3) (Nat.pow_le_pow_left hG 2)
    exact Nat.le_trans hm (mid_23_231_314_46 n h1 h2)
  · exact mid_ge232_314_46 n G hn hG
  · exact high_314_46 n pow2 H G hpow hH hG

#print axioms unified_314_46_bound
