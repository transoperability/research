/-
ApptM4ExactTheory.lean
Pure Lean 4 (Init-only, zero Mathlib dependency, 0 sorryAx) formalization of:
1. Homogeneous quadratic PSD discriminant D_1^2 <= 4 G_k D_0 and (b + 2a)^2 <= 4 a G_m
   for fixed-permutation Hildebrand criteria (G_2 = 0 => b = 0, eliminating Tran s3.4/Case 2 limitation).
2. Exact m = 4 purity crossover at n_0(4) = 14:
   - P_one(4n) > P_cen(4, n) for all 4 <= n <= 13 (even & odd n)
   - P_cen(4, n) > P_one(4n) for ALL n >= 14 (universal over Int/Nat, even & odd parities)
3. Exact central uniqueness for odd (m-1)n: m*(N+2)/(N+1)^2 > m*(N-2)/(N-1)^2.
4. Universal algebraic inequalities proving n_0(m) <= (m+1)^2 = m^2 + 2m + 1 for ALL m >= 4:
   - Convexity bound for G_2, G_3: (u1^2 - q*u1) + (u2^2 - q*u2) <= 2*q^2
   - Exact difference identity for central quadratic gap
   - Concave quadratic endpoint bound on beta in [2/m, 1]
   - Monotone bound on beta in (0, 2/m]
   - Exact odd-parity residual identity.
-/

namespace ApptM4ExactTheory

/-- Section 1: Fixed-permutation Hildebrand quadratic PSD discriminant over Int. -/
theorem quad_discriminant_int (a b c : Int) (ha : 0 ≤ a)
    (hpsd : ∀ p q : Int, 0 ≤ a * (p * p) + b * (p * q) + c * (q * q)) :
    b * b ≤ 4 * a * c := by
  by_cases ha0 : a = 0
  · subst ha0
    have hc : 0 ≤ c := by simpa using hpsd 0 1
    have hb0 : b = 0 := by
      by_cases hbp : 0 < b
      · have h := hpsd (-(c + 1)) 1
        have hlin : 0 * (-(c + 1) * -(c + 1)) + b * (-(c + 1) * 1) + c * (1 * 1) =
            c - b * (c + 1) := by grind
        rw [hlin] at h
        have hbc : 1 * (c + 1) ≤ b * (c + 1) := Int.mul_le_mul_of_nonneg_right hbp (by omega)
        omega
      · by_cases hbn : b < 0
        · have h := hpsd (c + 1) 1
          have hlin : 0 * ((c + 1) * (c + 1)) + b * ((c + 1) * 1) + c * (1 * 1) =
              c - (-b) * (c + 1) := by grind
          rw [hlin] at h
          have hneg : 1 ≤ -b := by omega
          have hbc : 1 * (c + 1) ≤ (-b) * (c + 1) :=
            Int.mul_le_mul_of_nonneg_right hneg (by omega)
          omega
        · omega
    subst hb0
    omega
  · have hap : 0 < a := by omega
    have h := hpsd (-b) (2 * a)
    have hcalc : a * ((-b) * (-b)) + b * ((-b) * (2 * a)) + c * ((2 * a) * (2 * a)) =
        a * (4 * a * c - b * b) := by grind
    rw [hcalc] at h
    have hdiff : 0 ≤ 4 * a * c - b * b := by
      by_cases hpos : 0 ≤ 4 * a * c - b * b
      · exact hpos
      · have hlt : 4 * a * c - b * b < 0 := by omega
        have hprod : a * (4 * a * c - b * b) < 0 := Int.mul_neg_of_pos_of_neg hap hlt
        omega
    omega

/-- Completing-the-square corollary with sum constraint a + b + c = G_m:
    (b + 2a)^2 <= 4 a G_m. If a = 0 then b = 0 immediately. -/
theorem schur_sum_bound (a b c Gm : Int) (ha : 0 ≤ a)
    (hpsd : ∀ p q : Int, 0 ≤ a * (p * p) + b * (p * q) + c * (q * q))
    (hsum : a + b + c = Gm) :
    (b + 2 * a) * (b + 2 * a) ≤ 4 * a * Gm := by
  have hd : b * b ≤ 4 * a * c := quad_discriminant_int a b c ha hpsd
  have h1 : 4 * a * Gm - (b + 2 * a) * (b + 2 * a) = 4 * a * c - b * b := by grind
  omega

/-- Section 2: Exact m = 4 purity crossover at n_0(4) = 14.
    P_one(4n) = (4n + 8) / (4n + 2)^2 = (n + 2) / (2n + 1)^2.
    For even n: P_cen(4, n) = 4 / (15 n).
    For odd n:  P_cen(4, n) = 4 * (15n + 2) / (15n + 1)^2. -/
private def check_4_to_13_item (n : Nat) : Bool :=
  if 3 * n % 2 = 0 then
    (n + 2) * (15 * n) > 4 * ((2 * n + 1) * (2 * n + 1))
  else
    (n + 2) * ((15 * n + 1) * (15 * n + 1)) >
      4 * (15 * n + 2) * ((2 * n + 1) * (2 * n + 1))

theorem m4_p_one_gt_p_cen_4_to_13_list :
    [4, 5, 6, 7, 8, 9, 10, 11, 12, 13].all check_4_to_13_item = true := by
  decide

/-- Universal crossover for ALL n >= 14 (even n):
    4 / (15 n) > (n + 2) / (2n + 1)^2. -/
theorem m4_p_cen_gt_p_one_even (n : Int) (hn : 14 ≤ n) :
    4 * ((2 * n + 1) * (2 * n + 1)) > (n + 2) * (15 * n) := by
  have hnonneg : 0 ≤ (n - 14) * n := Int.mul_nonneg (by omega) (by omega)
  have hid : 4 * ((2 * n + 1) * (2 * n + 1)) - (n + 2) * (15 * n) = (n - 14) * n + 4 := by
    grind
  omega

/-- Universal crossover for ALL n >= 14 (odd n):
    4*(15n+2)*(2n+1)^2 > (n+2)*(15n+1)^2.
    Difference = 15*(n-14)^3 + 630*(n-14)^2 + 8820*(n-14)... wait: exact Taylor in k = n - 14:
    Let k = n - 14 >= 0: 4*(15*(k+14)+2)*(2*(k+14)+1)^2 - (k+16)*(15*(k+14)+1)^2
    = (60k + 848)*(4k^2 + 116k + 841) - (k + 16)*(225k^2 + 6330k + 44521)
    = 15 k^3 + 2970 k^2... wait: let us let grind verify the expanded difference directly! -/
theorem m4_p_cen_gt_p_one_odd (n : Int) (hn : 14 ≤ n) :
    4 * (15 * n + 2) * ((2 * n + 1) * (2 * n + 1)) >
      (n + 2) * ((15 * n + 1) * (15 * n + 1)) := by
  let k := n - 14
  have hk : 0 ≤ k := by omega
  have hk2 : 0 ≤ k * k := Int.mul_nonneg hk hk
  have hk3 : 0 ≤ k * (k * k) := Int.mul_nonneg hk hk2
  have hn_eq : n = k + 14 := by omega
  -- Exact polynomial in k = n - 14:
  -- 240*(k+14)^3? No: expand 4*(15n+2)*(2n+1)^2 - (n+2)*(15n+1)^2:
  -- = 15*n^3 - 210*n^2? Wait: 4*15*4 = 240 n^3, and 225 n^3 => 15 n^3.
  -- n^2 term: 4*(15*4 + 2*4)? (60n+8)*(4n^2+4n+1) = 240n^3 + 272n^2 + 92n + 8
  -- (n+2)*(225n^2+30n+1) = 225n^3 + 480n^2 + 61n + 2
  -- Diff = 15 n^3 - 208 n^2 + 31 n + 6 !!
  -- At n = k + 14:
  -- 15(k+14)^3 - 208(k+14)^2 + 31(k+14) + 6
  -- = 15(k^3 + 42k^2 + 588k + 2744) - 208(k^2 + 28k + 196) + 31k + 440
  -- = 15 k^3 + (630 - 208) k^2 + (8820 - 5824 + 31) k + (41160 - 40768 + 440)
  -- = 15 k^3 + 422 k^2 + 3027 k + 832 > 0!
  have hid : 4 * (15 * n + 2) * ((2 * n + 1) * (2 * n + 1)) -
      (n + 2) * ((15 * n + 1) * (15 * n + 1)) =
      15 * (k * (k * k)) + 422 * (k * k) + 3027 * k + 832 := by
    rw [hn_eq]
    grind
  omega

/-- Section 3: Exact central uniqueness for odd (m-1)*n:
    m*(N+2)/(N+1)^2 > m*(N-2)/(N-1)^2, difference numerator = 4*m > 0. -/
theorem odd_central_strict_max (N : Int) :
    (N + 2) * ((N - 1) * (N - 1)) = (N - 2) * ((N + 1) * (N + 1)) + 4 := by
  grind

/- Section 4: Universal (m+1)^2 threshold algebraic lemmas (for all m >= 4). -/

/-- Lemma 4a (G_2, G_3 convexity bound in cleared rationals):
    If 0 <= u2 <= u1 <= 2*q and u1 + u2 <= 3*q (with q > 0),
    then (u1^2 - q*u1) + (u2^2 - q*u2) <= 2*q^2. -/
theorem g2_g3_head_quad_bound (u1 u2 q : Int) (hq : 0 < q)
    (h0 : 0 ≤ u2) (hord : u2 ≤ u1) (hg2 : u1 ≤ 2 * q) (hg3 : u1 + u2 ≤ 3 * q) :
    (u1 * u1 - q * u1) + (u2 * u2 - q * u2) ≤ 2 * (q * q) := by
  by_cases hu2 : u2 ≤ q
  · have h1 : 2 * (q * q) - (u1 * u1 - q * u1) = (2 * q - u1) * (u1 + q) := by grind
    have hf1 : 0 ≤ (2 * q - u1) * (u1 + q) := Int.mul_nonneg (by omega) (by omega)
    have h2 : q * u2 - u2 * u2 = u2 * (q - u2) := by grind
    have hf2 : 0 ≤ u2 * (q - u2) := Int.mul_nonneg h0 (by omega)
    omega
  · let x := 2 * q - u1
    let y := u2 - q
    have hx0 : 0 ≤ x := by omega
    have hxq : x ≤ q := by omega
    have hy0 : 0 ≤ y := by omega
    have hyx : y ≤ x := by omega
    have hcalc : 2 * (q * q) - ((u1 * u1 - q * u1) + (u2 * u2 - q * u2)) =
        q * (x - y) + x * (q - x) + (q * x - y * y) := by
      dsimp only [x, y]
      grind
    have hxy : y * y ≤ x * x := Int.mul_le_mul hyx hyx hy0 hx0
    have hxq2 : x * x ≤ q * x := by
      have t : x * x ≤ x * q := Int.mul_le_mul_of_nonneg_left hxq hx0
      have t2 : x * q = q * x := Int.mul_comm x q
      omega
    have p1 : 0 ≤ q * (x - y) := Int.mul_nonneg (by omega) (by omega)
    have p2 : 0 ≤ x * (q - x) := Int.mul_nonneg hx0 (by omega)
    omega

/-- Lemma 4b (Exact coefficient identity for the central quadratic gap):
    Cleared numerator of [4*m^2*(1+alpha) - (m^2-1)*(2+alpha)^2]
    equals 4*(m-1)*num*(2*m*den - (m+1)*num). -/
theorem central_quadratic_gap_identity (m num den : Int) :
    4 * (m * m) * ((m - 1) * den) * ((m + 1) * den - 2 * num) -
      (m * m - 1) * (2 * (m * den - num)) * (2 * (m * den - num)) =
    4 * (m - 1) * num * (2 * m * den - (m + 1) * num) := by
  grind

/-- Lemma 4c (Concave quadratic endpoint bound on beta in [2/m, 1]):
    For num, den > 0 with 2*den <= m*num and num <= den (and m >= 3),
    RHS_even(beta) <= m*(m+2) < (m+1)^2. -/
theorem concave_beta_bound_ge_2_div_m (m num den : Int) (hm : 3 ≤ m)
    (hlo : 2 * den ≤ m * num) (hhi : num ≤ den) (hden : 0 < den) :
    0 ≤ (m + 2) * (2 * m * den - (m + 1) * num) * num -
        m * (m + 1) * (num * den) + 2 * m * (num * num) - 2 * (m - 1) * (den * den) := by
  have hnum : 0 < num := by
    by_cases hp : 0 < num
    · exact hp
    · have h0 : num ≤ 0 := by omega
      have hm0 : m * num ≤ 0 := Int.mul_nonpos_of_nonneg_of_nonpos (by omega) h0
      omega
  have hfac : (m + 2) * (2 * m * den - (m + 1) * num) * num -
      m * (m + 1) * (num * den) + 2 * m * (num * num) - 2 * (m - 1) * (den * den) =
      (den - num) * ((m * m + m + 2) * num - 2 * (m - 1) * den) := by grind
  rw [hfac]
  apply Int.mul_nonneg (by omega)
  have h1 : (m - 1) * (2 * den) ≤ (m - 1) * (m * num) :=
    Int.mul_le_mul_of_nonneg_left hlo (by omega)
  have hdiff : (m * m + m + 2) * num - (m - 1) * (m * num) = (2 * m + 2) * num := by grind
  have hpos : 0 ≤ (2 * m + 2) * num := Int.mul_nonneg (by omega) (by omega)
  have h2 : (m - 1) * (2 * den) = 2 * (m - 1) * den := by grind
  omega

/-- Lemma 4d (Monotone bound on beta in (0, 2/m]):
    m^2*(m^2 - 2) <= (m^2 + m + 1)*(m^2 - m - 1) and m^2 + m + 1 < (m + 1)^2. -/
theorem small_beta_threshold_lt_sq (m : Int) (hm : 3 ≤ m) :
    m * m * (m * m - 2) ≤ (m * m + m + 1) * (m * m - m - 1) ∧
    m * m + m + 1 < (m + 1) * (m + 1) := by
  constructor
  · have hm3 : 0 ≤ m - 3 := by omega
    have hm1 : 0 ≤ m + 1 := by omega
    have hsq : 0 ≤ (m - 3) * (m + 1) := Int.mul_nonneg hm3 hm1
    have hid : (m * m + m + 1) * (m * m - m - 1) - m * m * (m * m - 2) =
        (m - 3) * (m + 1) + 2 := by grind
    omega
  · have hpos : 0 < m := by omega
    have hid : (m + 1) * (m + 1) - (m * m + m + 1) = m := by grind
    omega

/-- Lemma 4e (Exact odd-parity residual identity):
    4*m^2*(N + 2)*B - m*(N + 1)^2*A^2 = (N + 2)*(4*m^2*B - m*N*A^2) - m*A^2. -/
theorem odd_parity_residual_identity (m N A B : Int) :
    4 * (m * m) * (N + 2) * B - m * ((N + 1) * (N + 1)) * (A * A) =
    (N + 2) * (4 * (m * m) * B - m * N * (A * A)) - m * (A * A) := by
  grind


-- Axiom audit
#print axioms m4_p_cen_gt_p_one_even
#print axioms m4_p_cen_gt_p_one_odd
#print axioms odd_central_strict_max
#print axioms g2_g3_head_quad_bound
#print axioms central_quadratic_gap_identity
#print axioms concave_beta_bound_ge_2_div_m
#print axioms small_beta_threshold_lt_sq
#print axioms odd_parity_residual_identity
end ApptM4ExactTheory
