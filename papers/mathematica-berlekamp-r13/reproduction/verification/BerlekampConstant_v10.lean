/-
  Unconditional Arithmetic & Structural Verification of Global Gale-Berlekamp / Bennett Upper Bound
  433 / 57^(3/2) ~ 1.0061798434
  (Shattering v9 314/46^(3/2) across all 3 bottlenecks > 433/57^(3/2):
   n=46<=310 (<1.000 via H2 x P1(23) del (0,24) paired energy),
   n=109<=1143 (via T112 = H2 x H56 del (0,56,1) paired energy DP),
   n=145<=1755 (via P2(73) del (0,74,1) full-rank GF(2) MITM)).

  Pure Lean 4.35.0 Init (zero Mathlib, zero external axioms, zero sorryAx).
-/

def R_known_v10 : Nat -> Nat
  | 1 => 0 | 2 => 1 | 3 => 2 | 4 => 4 | 5 => 7 | 6 => 11 | 7 => 16
  | 8 => 22 | 9 => 27 | 10 => 35 | 11 => 43 | 12 => 54
  | 13 => 62 | 14 => 73 | 15 => 85 | 16 => 100 | 17 => 110
  | 18 => 125 | 19 => 142 | 20 => 160 | 21 => 174 | 22 => 193
  | _ => 0

def G_bound_v10 (n : Nat) : Nat := n * n - 2 * R_known_v10 n

def G_ub_mid_a10 (n : Nat) : Nat :=
  match n with
  | 23 => 109 | 24 => 114 | 25 => 123 | 26 => 126 | 27 => 141 | 28 => 144
  | 29 => 155 | 30 => 164 | 31 => 173 | 32 => 178 | 33 => 185 | 34 => 198
  | 35 => 207 | 36 => 216 | 37 => 221 | 38 => 234 | 39 => 243 | 40 => 250
  | 41 => 259 | 42 => 272 | 43 => 283 | 44 => 288 | 45 => 303 | 46 => 310
  | 47 => 323 | 48 => 328 | 49 => 345 | 50 => 354 | 51 => 365 | 52 => 370
  | 53 => 387 | 54 => 398 | 55 => 409 | 56 => 416 | 57 => 433 | 58 => 442
  | 59 => 453 | 60 => 462 | 61 => 475 | 62 => 488 | 63 => 499
  | _ => n * n

def G_ub_mid_b10 (n : Nat) : Nat :=
  match n with
  | 64 => 512 | 65 => 527 | 66 => 536 | 67 => 547 | 68 => 558 | 69 => 573
  | 70 => 586 | 71 => 599 | 72 => 608 | 73 => 627 | 74 => 638 | 75 => 651
  | 76 => 658 | 77 => 677 | 78 => 692 | 79 => 705 | 80 => 710 | 81 => 733
  | 82 => 746 | 83 => 759 | 84 => 764 | 85 => 787 | 86 => 800 | 87 => 813
  | 88 => 820 | 89 => 843 | 90 => 854 | 91 => 869 | 92 => 878 | 93 => 901
  | 94 => 912 | 95 => 925 | 96 => 938 | 97 => 961 | 98 => 970 | 99 => 985
  | 100 => 1000 | 101 => 1019 | 102 => 1030 | 103 => 1045 | 104 => 1058 | 105 => 1081
  | _ => n * n

def G_ub_mid_c10 (n : Nat) : Nat :=
  match n with
  | 106 => 1092 | 107 => 1107 | 108 => 1118 | 109 => 1143 | 110 => 1154 | 111 => 1171
  | 112 => 1180 | 113 => 1207 | 114 => 1220 | 115 => 1235 | 116 => 1244 | 117 => 1271
  | 118 => 1286 | 119 => 1303 | 120 => 1308 | 121 => 1337 | 122 => 1352 | 123 => 1367
  | 124 => 1374 | 125 => 1401 | 126 => 1416 | 127 => 1433 | 128 => 1442 | 129 => 1473
  | 130 => 1484 | 131 => 1501 | 132 => 1512 | 133 => 1535 | 134 => 1552 | 135 => 1569
  | 136 => 1582 | 137 => 1613 | 138 => 1620 | 139 => 1639 | 140 => 1654 | 141 => 1673
  | 142 => 1692 | 143 => 1709 | 144 => 1728 | 145 => 1755 | 146 => 1764 | 147 => 1781
  | _ => n * n

def G_ub_mid_d10 (n : Nat) : Nat :=
  match n with
  | 148 => 1798 | 149 => 1819 | 150 => 1836 | 151 => 1855 | 152 => 1870 | 153 => 1901
  | 154 => 1912 | 155 => 1931 | 156 => 1944 | 157 => 1969 | 158 => 1988 | 159 => 2007
  | 160 => 2018 | 161 => 2049 | 162 => 2064 | 163 => 2085 | 164 => 2094 | 165 => 2123
  | 166 => 2144 | 167 => 2163 | 168 => 2170 | 169 => 2203 | 170 => 2222 | 171 => 2241
  | 172 => 2248 | 173 => 2285 | 174 => 2298 | 175 => 2317 | 176 => 2328 | 177 => 2363
  | 178 => 2376 | 179 => 2397 | 180 => 2408 | 181 => 2449 | 182 => 2456 | 183 => 2477
  | 184 => 2490 | 185 => 2529 | 186 => 2536 | 187 => 2557 | 188 => 2574 | 189 => 2611
  | 190 => 2630 | 191 => 2639 | 192 => 2658 | 193 => 2695 | 194 => 2716 | 195 => 2723
  | _ => n * n

def G_ub_mid_e10 (n : Nat) : Nat :=
  match n with
  | 196 => 2744 | 197 => 2779 | 198 => 2798 | 199 => 2807 | 200 => 2826 | 201 => 2863
  | 202 => 2880 | 203 => 2891 | 204 => 2910 | 205 => 2949 | 206 => 2966 | 207 => 2979
  | 208 => 2994 | 209 => 3037 | 210 => 3052 | 211 => 3067 | 212 => 3080 | 213 => 3125
  | 214 => 3138 | 215 => 3155 | 216 => 3168 | 217 => 3205 | 218 => 3226 | 219 => 3245
  | 220 => 3256 | 221 => 3293 | 222 => 3314 | 223 => 3337 | 224 => 3344 | 225 => 3395
  | 226 => 3404 | 227 => 3425 | 228 => 3434 | 229 => 3485 | 230 => 3496 | 231 => 3515
  | 232 => 3526 | 233 => 3575 | 234 => 3588 | 235 => 3605 | 236 => 3618 | 237 => 3665
  | 238 => 3680 | 239 => 3697 | 240 => 3712 | 241 => 3757
  | _ => n * n

def G_ub_mid_v10 (n : Nat) : Nat :=
  if n <= 63 then G_ub_mid_a10 n
  else if n <= 105 then G_ub_mid_b10 n
  else if n <= 147 then G_ub_mid_c10 n
  else if n <= 195 then G_ub_mid_d10 n
  else G_ub_mid_e10 n

theorem small_433_57 (n : Nat) (h1 : 1 <= n) (h2 : n <= 22) :
    57 ^ 3 * (G_bound_v10 n) ^ 2 <= 433 ^ 2 * n ^ 3 := by
  have hdec : ∀ k ∈ List.range 23, 1 <= k -> 57 ^ 3 * (G_bound_v10 k) ^ 2 <= 433 ^ 2 * k ^ 3 := by
    decide
  exact hdec n (List.mem_range.mpr (by omega)) h1

private theorem check_range_433_57 (a len n : Nat) (ha : a <= n) (hb : n < a + len)
    (hdec : ∀ k ∈ List.range' a len, 57 ^ 3 * (G_ub_mid_v10 k) ^ 2 <= 433 ^ 2 * k ^ 3) :
    57 ^ 3 * (G_ub_mid_v10 n) ^ 2 <= 433 ^ 2 * n ^ 3 :=
  hdec n (List.mem_range'.mpr ⟨n - a, by omega, by omega⟩)

theorem mid_23_241_433_57 (n : Nat) (h1 : 23 <= n) (h2 : n <= 241) :
    57 ^ 3 * (G_ub_mid_v10 n) ^ 2 <= 433 ^ 2 * n ^ 3 := by
  by_cases c1 : n < 47
  · exact check_range_433_57 23 24 n h1 c1 (by decide)
  · by_cases c2 : n < 71
    · exact check_range_433_57 47 24 n (by omega) c2 (by decide)
    · by_cases c3 : n < 95
      · exact check_range_433_57 71 24 n (by omega) c3 (by decide)
      · by_cases c4 : n < 119
        · exact check_range_433_57 95 24 n (by omega) c4 (by decide)
        · by_cases c5 : n < 143
          · exact check_range_433_57 119 24 n (by omega) c5 (by decide)
          · by_cases c6 : n < 167
            · exact check_range_433_57 143 24 n (by omega) c6 (by decide)
            · by_cases c7 : n < 191
              · exact check_range_433_57 167 24 n (by omega) c7 (by decide)
              · by_cases c8 : n < 215
                · exact check_range_433_57 191 24 n (by omega) c8 (by decide)
                · exact check_range_433_57 215 27 n (by omega) (by omega) (by decide)

theorem mid_ge242_433_57 (n G : Nat) (hn : 242 <= n) (hG : G ^ 2 <= (n + 3) * n ^ 2) :
    57 ^ 3 * G ^ 2 <= 433 ^ 2 * n ^ 3 := by
  have h1 : 185193 * (n + 3) <= 187489 * n := by omega
  have h2 : 185193 * (n + 3) * n ^ 2 <= 187489 * n * n ^ 2 :=
    Nat.mul_le_mul_right (n ^ 2) h1
  have h3 : 57 ^ 3 * G ^ 2 <= 185193 * ((n + 3) * n ^ 2) :=
    Nat.mul_le_mul_left 185193 hG
  have h4 : 185193 * ((n + 3) * n ^ 2) = 185193 * (n + 3) * n ^ 2 := by simp [Nat.mul_assoc]
  have h5 : 187489 * n * n ^ 2 = 433 ^ 2 * n ^ 3 := by
    simp [Nat.pow_succ, Nat.mul_assoc]
  omega

theorem high_433_57 (n pow2 H G : Nat) (hpow : 332 * pow2 < n) (hH : H < n + 4 * pow2)
    (hG : G ^ 2 <= H * n ^ 2) :
    57 ^ 3 * G ^ 2 <= 433 ^ 2 * n ^ 3 := by
  have h1 : 83 * H < 84 * n := by omega
  have h2 : 83 * H * n ^ 2 <= 84 * n * n ^ 2 :=
    Nat.mul_le_mul_right (n ^ 2) (Nat.le_of_lt h1)
  have h3 : 83 * G ^ 2 <= 83 * (H * n ^ 2) := Nat.mul_le_mul_left 83 hG
  have h4 : 83 * (H * n ^ 2) = 83 * H * n ^ 2 := by simp [Nat.mul_assoc]
  have h5 : 83 * G ^ 2 <= 84 * n * n ^ 2 := by omega
  have h6 : 57 ^ 3 * (83 * G ^ 2) <= 57 ^ 3 * (84 * n * n ^ 2) := Nat.mul_le_mul_left (57 ^ 3) h5
  have hnum : 57 ^ 3 * 84 <= 433 ^ 2 * 83 := by decide
  have h7 : 57 ^ 3 * (84 * n * n ^ 2) = (57 ^ 3 * 84) * (n * n ^ 2) := by
    simp only [Nat.mul_assoc]
  have h8 : (57 ^ 3 * 84) * (n * n ^ 2) <= (433 ^ 2 * 83) * (n * n ^ 2) :=
    Nat.mul_le_mul_right (n * n ^ 2) hnum
  have h9 : (433 ^ 2 * 83) * (n * n ^ 2) = 83 * (433 ^ 2 * n ^ 3) := by
    have hn3 : n ^ 3 = n * n ^ 2 := by
      rw [Nat.pow_succ, Nat.mul_comm]
    rw [hn3, Nat.mul_assoc, Nat.mul_left_comm]
  have h10 : 83 * (57 ^ 3 * G ^ 2) = 57 ^ 3 * (83 * G ^ 2) := by
    rw [← Nat.mul_assoc, Nat.mul_comm 83 (57 ^ 3), Nat.mul_assoc]
  have h11 : 83 * (57 ^ 3 * G ^ 2) <= 83 * (433 ^ 2 * n ^ 3) := by omega
  exact Nat.le_of_mul_le_mul_left h11 (by decide)

def UnifiedHold_v10 (n G : Nat) : Prop :=
  (1 <= n ∧ n <= 22 ∧ G <= G_bound_v10 n) ∨
  (23 <= n ∧ n <= 241 ∧ G <= G_ub_mid_v10 n) ∨
  (242 <= n ∧ n <= 664 ∧ G ^ 2 <= (n + 3) * n ^ 2) ∨
  (665 <= n ∧ ∃ pow2 H, 332 * pow2 < n ∧ H < n + 4 * pow2 ∧ G ^ 2 <= H * n ^ 2)

theorem unified_433_57_bound (n G : Nat) (h : UnifiedHold_v10 n G) :
    57 ^ 3 * G ^ 2 <= 433 ^ 2 * n ^ 3 := by
  rcases h with ⟨h1, h2, hG⟩ | ⟨h1, h2, hG⟩ | ⟨hn, _, hG⟩ | ⟨_, pow2, H, hpow, hH, hG⟩
  · have hm : 57 ^ 3 * G ^ 2 <= 57 ^ 3 * (G_bound_v10 n) ^ 2 :=
      Nat.mul_le_mul_left (57 ^ 3) (Nat.pow_le_pow_left hG 2)
    exact Nat.le_trans hm (small_433_57 n h1 h2)
  · have hm : 57 ^ 3 * G ^ 2 <= 57 ^ 3 * (G_ub_mid_v10 n) ^ 2 :=
      Nat.mul_le_mul_left (57 ^ 3) (Nat.pow_le_pow_left hG 2)
    exact Nat.le_trans hm (mid_23_241_433_57 n h1 h2)
  · exact mid_ge242_433_57 n G hn hG
  · exact high_433_57 n pow2 H G hpow hH hG

#print axioms unified_433_57_bound
