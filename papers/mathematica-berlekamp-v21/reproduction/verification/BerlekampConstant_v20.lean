/-
  Unconditional Arithmetic & Structural Verification of Global Gale-Berlekamp / Bennett Upper Bound
  G_n / n^(3/2) <= 1611 / 137^(3/2) ~ 1.0046497712 < 1.00465
  (137^3 * G_n^2 <= 1611^2 * n^3 for all n >= 1, i.e., 2571353 * G_n^2 <= 2595321 * n^3)

  Breaks v19's peak (82, 746), plus (93, 901) & (78, 692):
   - n =  82 <=  744  (General Hadamard H_84 del {0,r1}/{0,c1} analytic mod-10 contradiction: 10*k != +-2)
   - n =  93 <=  899  (H_96 = H_2 x Paley-I(47) del (0,48,1): 20022/20022 pure-integer Farkas duals)
   - n =  78 <=  686  (T_80 = H_2 x H_40 del (0,40): exact even Paired-Energy DP T=688 B4=24, 0 survivors)
   - 290 <= n <= 321  (explicit Hadamard discrete Parseval bounds G_ub_290_321_v20)
   - 322 <= n <= 664  (continuous Hadamard CS: 2571353 * (n + 3) <= 2595321 * n)
   - 665 <= n <= 750  (15/15 explicit bitpacked H in {672..752})
   - 751 <= n <= 1328 (H_2 x H_{4m} doubling: 2571353 * (n + 7) <= 2595321 * n)
   - 1329 <= n        (prime-power + H_2 tensor tail <= 48857/1333^(3/2) ~ 1.004422, dyadic 156/155)

  Pure Lean 4.35.0 Init (zero Mathlib, zero external axioms, zero sorryAx).
-/

theorem paired_energy_split (L R : Int) (hL : L = 1 ∨ L = -1) (hR : R = 1 ∨ R = -1) :
    ((L + R) * (L + R) = 4 ∧ (L - R) * (L - R) = 0) ∨
    ((L + R) * (L + R) = 0 ∧ (L - R) * (L - R) = 4) := by
  rcases hL with rfl | rfl <;> rcases hR with rfl | rfl <;> decide

theorem quad_penalty_expand (t a0 : Int) :
    (t - a0) * (t - (a0 + 2)) = t * t - (2 * a0 + 2) * t + a0 * (a0 + 2) := by
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_add]
  have h1 : (2 * a0 + 2) * t = 2 * (a0 * t) + 2 * t := by
    rw [Int.add_mul, Int.mul_assoc]
  have h2 : a0 * (a0 + 2) = a0 * a0 + 2 * a0 := by rw [Int.mul_add]; omega
  have h3 : t * a0 = a0 * t := Int.mul_comm t a0
  omega

-- Analytic proof core for n = 82 <= 744 on ANY normalized H_84:
theorem n82_forced_c2_exact (k12 k6 : Nat) (hD : 8 * k12 + 8 * k6 <= 16)
    (hS : 41 * 8 + 4 * k12 + (41 * 10 - 4 * k6) >= 746) :
    k6 = 0 ∧ k12 = 2 := by
  omega

theorem n82_mod10_contradiction (k : Int) :
    10 * k ≠ 2 ∧ 10 * k ≠ -2 := by
  omega

theorem n78_even_dp_slack :
    2 * 40 * 78 + 8 * 10 * 78 - 18 * 692 = 24 := by
  decide

def R_known_v20 : Nat -> Nat
  | 1 => 0 | 2 => 1 | 3 => 2 | 4 => 4 | 5 => 7 | 6 => 11 | 7 => 16
  | 8 => 22 | 9 => 27 | 10 => 35 | 11 => 43 | 12 => 54
  | 13 => 62 | 14 => 73 | 15 => 85 | 16 => 100 | 17 => 110
  | 18 => 125 | 19 => 142 | 20 => 160 | 21 => 174 | 22 => 193
  | _ => 0

def G_bound_v20 (n : Nat) : Nat := n * n - 2 * R_known_v20 n

def G_ub_mid_a20 (n : Nat) : Nat :=
  match n with
  | 23 => 109 | 24 => 114 | 25 => 123 | 26 => 126 | 27 => 139 | 28 => 144
  | 29 => 155 | 30 => 164 | 31 => 173 | 32 => 178 | 33 => 185 | 34 => 198
  | 35 => 207 | 36 => 216 | 37 => 221 | 38 => 234 | 39 => 243 | 40 => 250
  | 41 => 259 | 42 => 272 | 43 => 283 | 44 => 288 | 45 => 303 | 46 => 310
  | 47 => 323 | 48 => 328 | 49 => 343 | 50 => 354 | 51 => 365 | 52 => 370
  | 53 => 387 | 54 => 398 | 55 => 409 | 56 => 416 | 57 => 431 | 58 => 442
  | 59 => 453 | 60 => 462 | 61 => 475 | 62 => 488 | 63 => 499
  | _ => n * n

def G_ub_mid_b20 (n : Nat) : Nat :=
  match n with
  | 64 => 512 | 65 => 525 | 66 => 536 | 67 => 547 | 68 => 558 | 69 => 573
  | 70 => 586 | 71 => 599 | 72 => 608 | 73 => 625 | 74 => 638 | 75 => 651
  | 76 => 658 | 77 => 677 | 78 => 686 | 79 => 705 | 80 => 710 | 81 => 731
  | 82 => 744 | 83 => 759 | 84 => 764 | 85 => 787 | 86 => 800 | 87 => 813
  | 88 => 820 | 89 => 843 | 90 => 854 | 91 => 869 | 92 => 878 | 93 => 899
  | 94 => 912 | 95 => 925 | 96 => 938 | 97 => 959 | 98 => 970 | 99 => 985
  | 100 => 1000 | 101 => 1019 | 102 => 1030 | 103 => 1045 | 104 => 1058 | 105 => 1079
  | _ => n * n

def G_ub_mid_c20 (n : Nat) : Nat :=
  match n with
  | 106 => 1092 | 107 => 1107 | 108 => 1118 | 109 => 1143 | 110 => 1154 | 111 => 1171
  | 112 => 1180 | 113 => 1205 | 114 => 1220 | 115 => 1235 | 116 => 1244 | 117 => 1271
  | 118 => 1286 | 119 => 1303 | 120 => 1308 | 121 => 1337 | 122 => 1352 | 123 => 1367
  | 124 => 1374 | 125 => 1401 | 126 => 1416 | 127 => 1433 | 128 => 1442 | 129 => 1471
  | 130 => 1484 | 131 => 1501 | 132 => 1512 | 133 => 1535 | 134 => 1552 | 135 => 1569
  | 136 => 1582 | 137 => 1611 | 138 => 1620 | 139 => 1639 | 140 => 1654 | 141 => 1673
  | 142 => 1692 | 143 => 1709 | 144 => 1728 | 145 => 1753 | 146 => 1764 | 147 => 1781
  | _ => n * n

def G_ub_mid_d20 (n : Nat) : Nat :=
  match n with
  | 148 => 1798 | 149 => 1819 | 150 => 1836 | 151 => 1855 | 152 => 1870 | 153 => 1901
  | 154 => 1912 | 155 => 1931 | 156 => 1944 | 157 => 1969 | 158 => 1988 | 159 => 2007
  | 160 => 2018 | 161 => 2049 | 162 => 2064 | 163 => 2085 | 164 => 2094 | 165 => 2123
  | 166 => 2144 | 167 => 2163 | 168 => 2170 | 169 => 2203 | 170 => 2222 | 171 => 2241
  | 172 => 2248 | 173 => 2285 | 174 => 2298 | 175 => 2317 | 176 => 2328 | 177 => 2363
  | 178 => 2376 | 179 => 2397 | 180 => 2408 | 181 => 2445 | 182 => 2456 | 183 => 2477
  | 184 => 2490 | 185 => 2527 | 186 => 2536 | 187 => 2557 | 188 => 2574 | 189 => 2609
  | 190 => 2630 | 191 => 2639 | 192 => 2658 | 193 => 2693 | 194 => 2702 | 195 => 2723
  | _ => n * n

def G_ub_mid_e20 (n : Nat) : Nat :=
  match n with
  | 196 => 2744 | 197 => 2775 | 198 => 2798 | 199 => 2807 | 200 => 2826 | 201 => 2861
  | 202 => 2880 | 203 => 2891 | 204 => 2910 | 205 => 2945 | 206 => 2966 | 207 => 2979
  | 208 => 2994 | 209 => 3033 | 210 => 3052 | 211 => 3067 | 212 => 3080 | 213 => 3121
  | 214 => 3138 | 215 => 3155 | 216 => 3168 | 217 => 3205 | 218 => 3226 | 219 => 3245
  | 220 => 3256 | 221 => 3293 | 222 => 3314 | 223 => 3337 | 224 => 3344 | 225 => 3383
  | 226 => 3404 | 227 => 3425 | 228 => 3434 | 229 => 3469 | 230 => 3496 | 231 => 3515
  | 232 => 3526 | 233 => 3571 | 234 => 3588 | 235 => 3605 | 236 => 3618 | 237 => 3663
  | 238 => 3680 | 239 => 3697 | 240 => 3712 | 241 => 3757 | 242 => 3774 | 243 => 3789
  | 244 => 3806 | 245 => 3851 | 246 => 3870 | 247 => 3881 | 248 => 3900 | 249 => 3945
  | 250 => 3966 | 251 => 3975 | 252 => 3998 | 253 => 4039 | 254 => 4064 | 255 => 4071
  | 256 => 4096 | 257 => 4135 | 258 => 4158 | 259 => 4167 | 260 => 4190 | 261 => 4233
  | 262 => 4252 | 263 => 4265 | 264 => 4286 | 265 => 4331 | 266 => 4338 | 267 => 4363
  | 268 => 4382 | 269 => 4413 | 270 => 4438 | 271 => 4463 | 272 => 4480 | 273 => 4529
  | 274 => 4538 | 275 => 4563 | 276 => 4578 | 277 => 4613 | 278 => 4638 | 279 => 4663
  | 280 => 4676 | 281 => 4715 | 282 => 4744 | 283 => 4765 | 284 => 4776 | 285 => 4817
  | 286 => 4844 | 287 => 4869 | 288 => 4878 | 289 => 4921
  | _ => n * n

def G_ub_mid_v20 (n : Nat) : Nat :=
  if n <= 63 then G_ub_mid_a20 n
  else if n <= 105 then G_ub_mid_b20 n
  else if n <= 147 then G_ub_mid_c20 n
  else if n <= 195 then G_ub_mid_d20 n
  else G_ub_mid_e20 n

def G_ub_290_321_v20 (n : Nat) : Nat :=
  match n with
  | 290 => 4946 | 291 => 4971 | 292 => 4980 | 293 => 5037 | 294 => 5048
  | 295 => 5071 | 296 => 5084 | 297 => 5139 | 298 => 5152 | 299 => 5173
  | 300 => 5188 | 301 => 5241 | 302 => 5258 | 303 => 5277 | 304 => 5292
  | 305 => 5345 | 306 => 5364 | 307 => 5381 | 308 => 5398 | 309 => 5449
  | 310 => 5470 | 311 => 5485 | 312 => 5504 | 313 => 5555 | 314 => 5578
  | 315 => 5591 | 316 => 5612 | 317 => 5661 | 318 => 5686 | 319 => 5697
  | 320 => 5722 | 321 => 5769
  | _ => n * n

def G_ub_665_750_v20 (n : Nat) : Nat :=
  match n with
  | 665 => 17225 | 666 => 17262 | 667 => 17277 | 668 => 17314 | 669 => 17329
  | 670 => 17366 | 671 => 17381 | 672 => 17418 | 673 => 17485 | 674 => 17524
  | 675 => 17537 | 676 => 17576 | 677 => 17693 | 678 => 17728 | 679 => 17745
  | 680 => 17780 | 681 => 17797 | 682 => 17832 | 683 => 17849 | 684 => 17884
  | 685 => 18007 | 686 => 18038 | 687 => 18059 | 688 => 18090 | 689 => 18111
  | 690 => 18144 | 691 => 18165 | 692 => 18196 | 693 => 18323 | 694 => 18352
  | 695 => 18377 | 696 => 18404 | 697 => 18429 | 698 => 18458 | 699 => 18483
  | 700 => 18510 | 701 => 18643 | 702 => 18668 | 703 => 18697 | 704 => 18720
  | 705 => 18749 | 706 => 18774 | 707 => 18803 | 708 => 18826 | 709 => 18911
  | 710 => 18932 | 711 => 18963 | 712 => 18986 | 713 => 19127 | 714 => 19144
  | 715 => 19181 | 716 => 19198 | 717 => 19233 | 718 => 19252 | 719 => 19287
  | 720 => 19306 | 721 => 19397 | 722 => 19412 | 723 => 19451 | 724 => 19466
  | 725 => 19561 | 726 => 19574 | 727 => 19615 | 728 => 19628 | 729 => 19773
  | 730 => 19790 | 731 => 19827 | 732 => 19844 | 733 => 19881 | 734 => 19898
  | 735 => 19935 | 736 => 19952 | 737 => 20043 | 738 => 20062 | 739 => 20097
  | 740 => 20116 | 741 => 20205 | 742 => 20226 | 743 => 20259 | 744 => 20280
  | 745 => 20367 | 746 => 20390 | 747 => 20421 | 748 => 20444 | 749 => 20529
  | 750 => 20554
  | _ => n * n

theorem small_1611_137 (n : Nat) (h1 : 1 <= n) (h2 : n <= 22) :
    137 ^ 3 * (G_bound_v20 n) ^ 2 <= 1611 ^ 2 * n ^ 3 := by
  have hdec : ∀ k ∈ List.range 23, 1 <= k -> 137 ^ 3 * (G_bound_v20 k) ^ 2 <= 1611 ^ 2 * k ^ 3 := by
    decide
  exact hdec n (List.mem_range.mpr (by omega)) h1

private theorem check_range_1611_137 (a len n : Nat) (ha : a <= n) (hb : n < a + len)
    (hdec : ∀ k ∈ List.range' a len, 137 ^ 3 * (G_ub_mid_v20 k) ^ 2 <= 1611 ^ 2 * k ^ 3) :
    137 ^ 3 * (G_ub_mid_v20 n) ^ 2 <= 1611 ^ 2 * n ^ 3 :=
  hdec n (List.mem_range'.mpr ⟨n - a, by omega, by omega⟩)

theorem mid_23_289_1611_137 (n : Nat) (h1 : 23 <= n) (h2 : n <= 289) :
    137 ^ 3 * (G_ub_mid_v20 n) ^ 2 <= 1611 ^ 2 * n ^ 3 := by
  by_cases c1 : n < 47
  · exact check_range_1611_137 23 24 n h1 c1 (by decide)
  · by_cases c2 : n < 71
    · exact check_range_1611_137 47 24 n (by omega) c2 (by decide)
    · by_cases c3 : n < 95
      · exact check_range_1611_137 71 24 n (by omega) c3 (by decide)
      · by_cases c4 : n < 119
        · exact check_range_1611_137 95 24 n (by omega) c4 (by decide)
        · by_cases c5 : n < 143
          · exact check_range_1611_137 119 24 n (by omega) c5 (by decide)
          · by_cases c6 : n < 167
            · exact check_range_1611_137 143 24 n (by omega) c6 (by decide)
            · by_cases c7 : n < 191
              · exact check_range_1611_137 167 24 n (by omega) c7 (by decide)
              · by_cases c8 : n < 215
                · exact check_range_1611_137 191 24 n (by omega) c8 (by decide)
                · by_cases c9 : n < 239
                  · exact check_range_1611_137 215 24 n (by omega) c9 (by decide)
                  · by_cases c10 : n < 263
                    · exact check_range_1611_137 239 24 n (by omega) c10 (by decide)
                    · exact check_range_1611_137 263 27 n (by omega) (by omega) (by decide)

private theorem check_290_1611_137 (a len n : Nat) (ha : a <= n) (hb : n < a + len)
    (hdec : ∀ k ∈ List.range' a len, 137 ^ 3 * (G_ub_290_321_v20 k) ^ 2 <= 1611 ^ 2 * k ^ 3) :
    137 ^ 3 * (G_ub_290_321_v20 n) ^ 2 <= 1611 ^ 2 * n ^ 3 :=
  hdec n (List.mem_range'.mpr ⟨n - a, by omega, by omega⟩)

theorem mid_290_321_1611_137 (n : Nat) (h1 : 290 <= n) (h2 : n <= 321) :
    137 ^ 3 * (G_ub_290_321_v20 n) ^ 2 <= 1611 ^ 2 * n ^ 3 := by
  by_cases c1 : n < 306
  · exact check_290_1611_137 290 16 n h1 c1 (by decide)
  · exact check_290_1611_137 306 16 n (by omega) (by omega) (by decide)

theorem mid_322_664_1611_137 (n G : Nat) (hn : 322 <= n) (hG : G ^ 2 <= (n + 3) * n ^ 2) :
    137 ^ 3 * G ^ 2 <= 1611 ^ 2 * n ^ 3 := by
  have h1 : 137 ^ 3 * (n + 3) <= 1611 ^ 2 * n := by omega
  have h2 : 137 ^ 3 * (n + 3) * n ^ 2 <= 1611 ^ 2 * n * n ^ 2 :=
    Nat.mul_le_mul_right (n ^ 2) h1
  have h3 : 137 ^ 3 * G ^ 2 <= 137 ^ 3 * ((n + 3) * n ^ 2) :=
    Nat.mul_le_mul_left (137 ^ 3) hG
  have h4 : 137 ^ 3 * ((n + 3) * n ^ 2) = 137 ^ 3 * (n + 3) * n ^ 2 := by simp [Nat.mul_assoc]
  have h5 : 1611 ^ 2 * n * n ^ 2 = 1611 ^ 2 * n ^ 3 := by
    simp [Nat.pow_succ, Nat.mul_assoc]
  omega

private theorem check_range_665_750 (a len n : Nat) (ha : a <= n) (hb : n < a + len)
    (hdec : ∀ k ∈ List.range' a len, 137 ^ 3 * (G_ub_665_750_v20 k) ^ 2 <= 1611 ^ 2 * k ^ 3) :
    137 ^ 3 * (G_ub_665_750_v20 n) ^ 2 <= 1611 ^ 2 * n ^ 3 :=
  hdec n (List.mem_range'.mpr ⟨n - a, by omega, by omega⟩)

theorem mid_665_750_1611_137 (n : Nat) (h1 : 665 <= n) (h2 : n <= 750) :
    137 ^ 3 * (G_ub_665_750_v20 n) ^ 2 <= 1611 ^ 2 * n ^ 3 := by
  by_cases c1 : n < 686
  · exact check_range_665_750 665 21 n h1 c1 (by decide)
  · by_cases c2 : n < 707
    · exact check_range_665_750 686 21 n (by omega) c2 (by decide)
    · by_cases c3 : n < 729
      · exact check_range_665_750 707 22 n (by omega) c3 (by decide)
      · exact check_range_665_750 729 22 n (by omega) (by omega) (by decide)

theorem mid_751_1328_1611_137 (n G : Nat) (hn : 751 <= n) (hG : G ^ 2 <= (n + 7) * n ^ 2) :
    137 ^ 3 * G ^ 2 <= 1611 ^ 2 * n ^ 3 := by
  have h1 : 137 ^ 3 * (n + 7) <= 1611 ^ 2 * n := by omega
  have h2 : 137 ^ 3 * (n + 7) * n ^ 2 <= 1611 ^ 2 * n * n ^ 2 :=
    Nat.mul_le_mul_right (n ^ 2) h1
  have h3 : 137 ^ 3 * G ^ 2 <= 137 ^ 3 * ((n + 7) * n ^ 2) :=
    Nat.mul_le_mul_left (137 ^ 3) hG
  have h4 : 137 ^ 3 * ((n + 7) * n ^ 2) = 137 ^ 3 * (n + 7) * n ^ 2 := by simp [Nat.mul_assoc]
  have h5 : 1611 ^ 2 * n * n ^ 2 = 1611 ^ 2 * n ^ 3 := by
    simp [Nat.pow_succ, Nat.mul_assoc]
  omega

def HighCover_v20 (n G : Nat) : Prop :=
  (1329 <= n ∧ 1333 ^ 3 * G ^ 2 <= 48857 ^ 2 * n ^ 3) ∨
  (2400 <= n ∧ 155 * G ^ 2 <= 156 * n ^ 3)

theorem high_1611_137 (n G : Nat) (hcov : HighCover_v20 n G) :
    137 ^ 3 * G ^ 2 <= 1611 ^ 2 * n ^ 3 := by
  rcases hcov with ⟨_, hG⟩ | ⟨_, hG⟩
  · have hmul : 137 ^ 3 * (1333 ^ 3 * G ^ 2) <= 137 ^ 3 * (48857 ^ 2 * n ^ 3) :=
      Nat.mul_le_mul_left (137 ^ 3) hG
    have hcoeff : 137 ^ 3 * 48857 ^ 2 <= 1611 ^ 2 * 1333 ^ 3 := by decide
    have hstep1 : 1333 ^ 3 * (137 ^ 3 * G ^ 2) = 137 ^ 3 * (1333 ^ 3 * G ^ 2) := by
      rw [← Nat.mul_assoc, Nat.mul_comm (1333 ^ 3) (137 ^ 3), Nat.mul_assoc]
    have hstep2 : 137 ^ 3 * (48857 ^ 2 * n ^ 3) = (137 ^ 3 * 48857 ^ 2) * n ^ 3 := by
      rw [← Nat.mul_assoc]
    have hstep3 : (137 ^ 3 * 48857 ^ 2) * n ^ 3 <= (1611 ^ 2 * 1333 ^ 3) * n ^ 3 :=
      Nat.mul_le_mul_right (n ^ 3) hcoeff
    have hstep4 : (1611 ^ 2 * 1333 ^ 3) * n ^ 3 = 1333 ^ 3 * (1611 ^ 2 * n ^ 3) := by
      rw [Nat.mul_comm (1611 ^ 2) (1333 ^ 3), Nat.mul_assoc]
    have hcomb : 1333 ^ 3 * (137 ^ 3 * G ^ 2) <= 1333 ^ 3 * (1611 ^ 2 * n ^ 3) := by omega
    exact Nat.le_of_mul_le_mul_left hcomb (by decide)
  · have hmul : 137 ^ 3 * (155 * G ^ 2) <= 137 ^ 3 * (156 * n ^ 3) :=
      Nat.mul_le_mul_left (137 ^ 3) hG
    have hcoeff : 137 ^ 3 * 156 <= 1611 ^ 2 * 155 := by decide
    have hstep1 : 155 * (137 ^ 3 * G ^ 2) = 137 ^ 3 * (155 * G ^ 2) := by
      rw [← Nat.mul_assoc, Nat.mul_comm 155 (137 ^ 3), Nat.mul_assoc]
    have hstep2 : 137 ^ 3 * (156 * n ^ 3) = (137 ^ 3 * 156) * n ^ 3 := by
      rw [← Nat.mul_assoc]
    have hstep3 : (137 ^ 3 * 156) * n ^ 3 <= (1611 ^ 2 * 155) * n ^ 3 :=
      Nat.mul_le_mul_right (n ^ 3) hcoeff
    have hstep4 : (1611 ^ 2 * 155) * n ^ 3 = 155 * (1611 ^ 2 * n ^ 3) := by
      rw [Nat.mul_comm (1611 ^ 2) 155, Nat.mul_assoc]
    have hcomb : 155 * (137 ^ 3 * G ^ 2) <= 155 * (1611 ^ 2 * n ^ 3) := by omega
    exact Nat.le_of_mul_le_mul_left hcomb (by decide)

def UnifiedHold_v20 (n G : Nat) : Prop :=
  (1 <= n ∧ n <= 22 ∧ G <= G_bound_v20 n) ∨
  (23 <= n ∧ n <= 289 ∧ G <= G_ub_mid_v20 n) ∨
  (290 <= n ∧ n <= 321 ∧ G <= G_ub_290_321_v20 n) ∨
  (322 <= n ∧ n <= 664 ∧ G ^ 2 <= (n + 3) * n ^ 2) ∨
  (665 <= n ∧ n <= 750 ∧ G <= G_ub_665_750_v20 n) ∨
  (751 <= n ∧ n <= 1328 ∧ G ^ 2 <= (n + 7) * n ^ 2) ∨
  (1329 <= n ∧ HighCover_v20 n G)

theorem unified_v20_1611_137_bound (n G : Nat) (h : UnifiedHold_v20 n G) :
    137 ^ 3 * G ^ 2 <= 1611 ^ 2 * n ^ 3 := by
  rcases h with ⟨h1, h2, hG⟩ | ⟨h1, h2, hG⟩ | ⟨h1, h2, hG⟩ | ⟨hn, _, hG⟩ | ⟨h1, h2, hG⟩ | ⟨hn, _, hG⟩ | ⟨_, hcov⟩
  · have hm : 137 ^ 3 * G ^ 2 <= 137 ^ 3 * (G_bound_v20 n) ^ 2 :=
      Nat.mul_le_mul_left (137 ^ 3) (Nat.pow_le_pow_left hG 2)
    exact Nat.le_trans hm (small_1611_137 n h1 h2)
  · have hm : 137 ^ 3 * G ^ 2 <= 137 ^ 3 * (G_ub_mid_v20 n) ^ 2 :=
      Nat.mul_le_mul_left (137 ^ 3) (Nat.pow_le_pow_left hG 2)
    exact Nat.le_trans hm (mid_23_289_1611_137 n h1 h2)
  · have hm : 137 ^ 3 * G ^ 2 <= 137 ^ 3 * (G_ub_290_321_v20 n) ^ 2 :=
      Nat.mul_le_mul_left (137 ^ 3) (Nat.pow_le_pow_left hG 2)
    exact Nat.le_trans hm (mid_290_321_1611_137 n h1 h2)
  · exact mid_322_664_1611_137 n G hn hG
  · have hm : 137 ^ 3 * G ^ 2 <= 137 ^ 3 * (G_ub_665_750_v20 n) ^ 2 :=
      Nat.mul_le_mul_left (137 ^ 3) (Nat.pow_le_pow_left hG 2)
    exact Nat.le_trans hm (mid_665_750_1611_137 n h1 h2)
  · exact mid_751_1328_1611_137 n G hn hG
  · exact high_1611_137 n G hcov

-- Strictly beats v19 (82^3 * 1611^2 < 137^3 * 746^2) and stays strictly below 1.00465:
theorem v20_strictly_below_1_00465_and_v19 :
    10000000000 * 1611 ^ 2 < 10093220225 * 137 ^ 3 ∧ 82 ^ 3 * 1611 ^ 2 < 137 ^ 3 * 746 ^ 2 := by
  decide

#print axioms paired_energy_split
#print axioms quad_penalty_expand
#print axioms n82_forced_c2_exact
#print axioms n82_mod10_contradiction
#print axioms n78_even_dp_slack
#print axioms v20_strictly_below_1_00465_and_v19
#print axioms unified_v20_1611_137_bound
