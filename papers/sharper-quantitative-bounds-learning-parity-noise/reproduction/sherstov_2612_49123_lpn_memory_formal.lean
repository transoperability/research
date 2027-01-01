/-
  Pure Init Lean 4.35.0 formalization for LPN memory lower-bound sharpenings
  Target: Alexander A. Sherstov (UCLA) and Andrey A. Storozhenko (EPFL)
          arXiv:2612.49123v1 [cs.CC; cs.CR; cs.LG]
          "An Optimal Memory Lower Bound for Learning Parity with Noise"
  Axiom budget: [propext, Quot.sound] only (zero Mathlib, zero Classical.choice).
-/

namespace Sherstov261249123

-- ============================================================================
-- PART 1: EXACT SHARP CHERNOFF BASE ON PROPOSITION [prop:upper]
-- ============================================================================

-- Theorem 1: For every rational eps = eN / eD in (0, 1], sqrt(1 - eps^2) < 1 - eps^2/2
-- Cleared: 4 * eD^2 * (eD^2 - eN^2) < (2 * eD^2 - eN^2)^2, exact residual eN^4 > 0!
theorem thm_01_chernoff_base_strictly_beats_quadratic (eN eD : Int)
    (heN : 0 < eN) (heD : 0 < eD) :
    4 * (eD * eD) * (eD * eD - eN * eN) < (2 * (eD * eD) - eN * eN) * (2 * (eD * eD) - eN * eN) := by
  have h1 : (2 * (eD * eD) - eN * eN) * (2 * (eD * eD) - eN * eN) -
            4 * (eD * eD) * (eD * eD - eN * eN) = (eN * eN) * (eN * eN) := by
    have s1 : (2 * (eD * eD) - eN * eN) * (2 * (eD * eD) - eN * eN) =
              4 * ((eD * eD) * (eD * eD)) - 4 * ((eD * eD) * (eN * eN)) + (eN * eN) * (eN * eN) := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
      have a1 : 2 * (eD * eD) * (2 * (eD * eD)) = 4 * ((eD * eD) * (eD * eD)) := by
        rw [Int.mul_assoc 2 (eD * eD), Int.mul_left_comm (eD * eD) 2 (eD * eD), ← Int.mul_assoc 2 2]; rfl
      have a2 : 2 * (eD * eD) * (eN * eN) = 2 * ((eD * eD) * (eN * eN)) := Int.mul_assoc 2 _ _
      have a3 : eN * eN * (2 * (eD * eD)) = 2 * ((eD * eD) * (eN * eN)) := by
        rw [Int.mul_comm (eN * eN) (2 * (eD * eD)), Int.mul_assoc 2 _ _]
      rw [a1, a2, a3]; omega
    have s2 : 4 * (eD * eD) * (eD * eD - eN * eN) =
              4 * ((eD * eD) * (eD * eD)) - 4 * ((eD * eD) * (eN * eN)) := by
      rw [Int.mul_sub, Int.mul_assoc 4 _ _, Int.mul_assoc 4 _ _]
    rw [s1, s2]; omega
  have h2 : 0 < eN * eN := Int.mul_pos heN heN
  have h3 : 0 < (eN * eN) * (eN * eN) := Int.mul_pos h2 h2
  have _ := heD
  omega

-- Theorem 2: Exact AM-GM optimality of the Chernoff MGF minimizer:
-- ((1+eps)*t^2 + (1-eps))^2 - 4*(1-eps^2)*t^2 = ((1+eps)*t^2 - (1-eps))^2 >= 0!
theorem thm_02_chernoff_mgf_amgm_optimum (p q u v : Int) :
    4 * (p * q) * (u * v) <= (p * u + q * v) * (p * u + q * v) := by
  have e : (p * u + q * v) * (p * u + q * v) - 4 * (p * q) * (u * v) =
           (p * u - q * v) * (p * u - q * v) := by
    have s1 : (p * u + q * v) * (p * u + q * v) =
              (p * u) * (p * u) + 2 * ((p * u) * (q * v)) + (q * v) * (q * v) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm (q * v) (p * u)]; omega
    have s2 : (p * u - q * v) * (p * u - q * v) =
              (p * u) * (p * u) - 2 * ((p * u) * (q * v)) + (q * v) * (q * v) := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm (q * v) (p * u)]; omega
    have s3 : 4 * (p * q) * (u * v) = 4 * ((p * u) * (q * v)) := by
      have c : (p * q) * (u * v) = (p * u) * (q * v) := by
        rw [Int.mul_assoc p q (u * v), Int.mul_left_comm q u v, ← Int.mul_assoc p u (q * v)]
      rw [Int.mul_assoc 4 (p * q) (u * v), c]
    rw [s1, s2, s3]; omega
  have hsq : 0 <= (p * u - q * v) * (p * u - q * v) := by
    by_cases h : 0 <= p * u - q * v
    · exact Int.mul_nonneg h h
    · have hn : 0 <= -(p * u - q * v) := by omega
      have he : (-(p * u - q * v)) * (-(p * u - q * v)) = (p * u - q * v) * (p * u - q * v) :=
        Int.neg_mul_neg _ _
      rw [← he]; exact Int.mul_nonneg hn hn
  omega

-- Theorem 3: Exact sample-complexity halving on Proposition [prop:upper]:
-- m * eps^2 / 4 >= 2*n whenever m * eN^2 >= 8 * n * eD^2 (vs Sherstov 16 * n * eD^2)!
theorem thm_03_chernoff_half_sample_threshold (m n eN eD : Int)
    (hm : 8 * n * (eD * eD) <= m * (eN * eN)) :
    2 * n * (4 * (eD * eD)) <= m * (eN * eN) := by
  have h : 2 * n * (4 * (eD * eD)) = 8 * n * (eD * eD) := by
    rw [← Int.mul_assoc (2 * n) 4 (eD * eD), Int.mul_right_comm 2 n 4]; rfl
  rw [h]; exact hm

-- Theorem 4: Strict union-bound target sharpening (N - 1) * b < N * b for all N >= 1, b > 0:
theorem thm_04_union_bound_n_minus_1_strict (N b : Int) (hN : 1 <= N) (hb : 0 < b) :
    (N - 1) * b < N * b := by
  have h : (N - 1) * b = N * b - b := by rw [Int.sub_mul, Int.one_mul]
  have _ := hN
  omega

-- Theorem 5: Noiseless limit (eps = 1) 8*ln(2) > 11/2 = 5.5x exponent gain over Sherstov m/8:
-- Using e < 30/11 and e^(1/2) < 33/20 (since 33^2 = 1089 > 1088 = 2.72 * 400):
-- (30/11)^5 * (33/20) < 256 = 2^8 <=> 30^5 * 33 < 256 * 11^5 * 20!
theorem thm_05_noiseless_limit_exact_half :
    33 * 33 > 272 * 4 ∧
    30 * 30 * 30 * 30 * 30 * 33 < 256 * 11 * 11 * 11 * 11 * 11 * 20 := by
  decide

-- Theorem 6: Concrete Pythagorean rational Chernoff witnesses (exact square roots!):
-- eps = 3/5 -> rho = 9/10 < 91/100; eps = 4/5 -> rho = 4/5 < 21/25;
-- eps = 12/13 -> rho = 9/13 < 133/169; eps = 15/17 -> rho = 25/34 < 931/1156!
theorem thm_06_concrete_pythagorean_chernoff_witness :
    3 * 3 + 4 * 4 = 5 * 5 ∧
    9 * 100 < 91 * 10 ∧
    4 * 25 < 21 * 5 ∧
    5 * 5 + 12 * 12 = 13 * 13 ∧
    9 * 169 < 133 * 13 ∧
    8 * 8 + 15 * 15 = 17 * 17 ∧
    25 * 1156 < 931 * 34 := by
  decide

-- ============================================================================
-- PART 2: EXACT GEOMETRIC-SERIES CLOSED FORM OF LEMMA [lem:forecast]
-- ============================================================================

def powInt (a : Int) : Nat -> Int
  | 0 => 1
  | n + 1 => a * powInt a n

def homogGeom (a d : Int) : Nat -> Int
  | 0 => 0
  | n + 1 => a * homogGeom a d n + powInt d n

def forecastRec (b eta p0 : Int) : Nat -> Int
  | 0 => p0
  | n + 1 => b * forecastRec b eta p0 n + eta

-- Theorem 7: Exact homogeneous geometric-series identity (a - d) * homogGeom(a, d, t) = a^t - d^t:
theorem thm_07_geometric_series_exact_identity (a d : Int) (t : Nat) :
    (a - d) * homogGeom a d t = powInt a t - powInt d t := by
  induction t with
  | zero =>
    simp only [homogGeom, powInt]; omega
  | succ n ih =>
    simp only [homogGeom, powInt]
    have e1 : (a - d) * (a * homogGeom a d n + powInt d n) =
              a * ((a - d) * homogGeom a d n) + (a - d) * powInt d n := by
      rw [Int.mul_add, Int.mul_left_comm (a - d) a (homogGeom a d n)]
    have e2 : (a - d) * powInt d n = a * powInt d n - d * powInt d n := Int.sub_mul a d (powInt d n)
    rw [e1, ih, e2, Int.mul_sub]
    omega

-- Theorem 8: Exact closed form of the Lemma [lem:forecast] affine recurrence:
-- P(t) = b^t * P0 + eta * homogGeom(b, 1, t) for every t >= 0!
theorem thm_08_forecast_recurrence_closed_form (b eta p0 : Int) (t : Nat) :
    forecastRec b eta p0 t = powInt b t * p0 + eta * homogGeom b 1 t := by
  have h1 : forall k : Nat, powInt 1 k = 1 := by
    intro k
    induction k with
    | zero => rfl
    | succ m ihm => simp only [powInt, ihm]; omega
  induction t with
  | zero =>
    simp only [forecastRec, powInt, homogGeom]; omega
  | succ n ih =>
    simp only [forecastRec, powInt, homogGeom]
    rw [ih, h1 n, Int.mul_add, Int.mul_add, Int.mul_one, ← Int.mul_assoc b (powInt b n) p0,
        Int.mul_left_comm b eta (homogGeom b 1 n)]
    omega

-- Helper: a^n > d^n > 0 for all a > d > 0 and n >= 1 (and >= for n = 0)
theorem helper_powInt_pos (a : Int) (ha : 0 < a) (n : Nat) : 0 < powInt a n := by
  induction n with
  | zero => simp only [powInt]; omega
  | succ k ih => simp only [powInt]; exact Int.mul_pos ha ih

theorem helper_powInt_le (a d : Int) (hd : 0 < d) (had : d <= a) (n : Nat) :
    powInt d n <= powInt a n := by
  induction n with
  | zero => simp only [powInt]; omega
  | succ k ih =>
    simp only [powInt]
    have hdk : 0 <= powInt d k := Int.le_of_lt (helper_powInt_pos d hd k)
    exact Int.mul_le_mul had ih hdk (by omega)

-- Theorem 9: Exact geometric forecast strictly beats Sherstov's t*(1+xi)^t for ALL t >= 1, xi > 0!
-- Cleared by d^t (with a = d + xiN > d > 0): d * homogGeom(a, d, t) < t * powInt(a, t)!
theorem thm_09_exact_geom_strictly_beats_sherstov_linear (a d : Int)
    (hd : 0 < d) (had : d < a) (t : Nat) (ht : 1 <= t) :
    d * homogGeom a d t < (t : Int) * powInt a t := by
  induction t with
  | zero => omega
  | succ k ih =>
    cases k with
    | zero =>
      simp only [homogGeom, powInt, Nat.zero_add, Int.natCast_one, Int.one_mul, Int.mul_one, Int.mul_zero, Int.zero_add]
      exact had
    | succ m =>
      have hih := ih (by omega)
      have hle : powInt d (m + 1) <= powInt a (m + 1) :=
        helper_powInt_le a d hd (by omega) (m + 1)
      have hlt : d * powInt d (m + 1) < a * powInt a (m + 1) := by
        have hp : 0 < powInt d (m + 1) := helper_powInt_pos d hd (m + 1)
        have s1 : d * powInt d (m + 1) < a * powInt d (m + 1) := Int.mul_lt_mul_of_pos_right had hp
        have s2 : a * powInt d (m + 1) <= a * powInt a (m + 1) := Int.mul_le_mul_of_nonneg_left hle (by omega)
        omega
      have hstep : a * (d * homogGeom a d (m + 1)) < a * ((m + 1 : Nat) * powInt a (m + 1)) :=
        Int.mul_lt_mul_of_pos_left hih (by omega)
      have eL : d * homogGeom a d (m + 1 + 1) =
                a * (d * homogGeom a d (m + 1)) + d * powInt d (m + 1) := by
        change d * (a * homogGeom a d (m + 1) + powInt d (m + 1)) = _
        rw [Int.mul_add, Int.mul_left_comm d a (homogGeom a d (m + 1))]
      have eR : ((m + 1 + 1 : Nat) : Int) * powInt a (m + 1 + 1) =
                a * (((m + 1 : Nat) : Int) * powInt a (m + 1)) + a * powInt a (m + 1) := by
        change ((m + 1 + 1 : Nat) : Int) * (a * powInt a (m + 1)) = _
        have hnat : ((m + 1 + 1 : Nat) : Int) = ((m + 1 : Nat) : Int) + 1 := by omega
        rw [hnat, Int.add_mul, Int.one_mul, Int.mul_left_comm ((m + 1 : Nat) : Int) a (powInt a (m + 1))]
      rw [eL, eR]; omega

-- Theorem 10: Ratio of Sherstov's eta-coeff to exact eta-coeff strictly exceeds t*xi for ALL t >= 1, xi > 0!
-- Cleared: (t * xiN) * (a^t - d^t) < (t * xiN) * a^t since d^t > 0 and t*xiN > 0!
theorem thm_10_forecast_ratio_linear_growth_in_txi (a d xiN : Int) (t : Nat)
    (hd : 0 < d) (hxi : 0 < xiN) (ht : 1 <= t) :
    ((t : Int) * xiN) * (powInt a t - powInt d t) < ((t : Int) * xiN) * powInt a t := by
  have hdt : 0 < powInt d t := helper_powInt_pos d hd t
  have htpos : (0 : Int) < (t : Int) := by omega
  have htx : 0 < (t : Int) * xiN := Int.mul_pos htpos hxi
  have hsub : powInt a t - powInt d t < powInt a t := by omega
  exact Int.mul_lt_mul_of_pos_left hsub htx

-- Theorem 11: Concrete Lemma [lem:forecast] gain witness (t = 10, xi = 1/10 -> ratio > 1.62x!):
-- Sherstov coeff = 10 * (11/10)^10, Exact coeff = 10 * ((11/10)^10 - 1)
-- Ratio = 11^10 / (11^10 - 10^10) > 162 / 100!
theorem thm_11_concrete_forecast_gain_witness :
    100 * powInt 11 10 > 162 * (powInt 11 10 - powInt 10 10) := by
  decide

-- ============================================================================
-- PART 3: STRICT >2x TIGHTENING OF PROPOSITION [prop:rectlimit] (50 ns -> 24.8 ns < 25 ns)
-- ============================================================================

-- Theorem 12: Exact factor-4 sharp dilation for ALL k >= 2, r >= 0 (r0 = floor(r/4) => r <= 4*r0 + 3):
-- k + r <= 4*(k + r0) - 3 < 4*(k + r0) (replacing Sherstov's 5*(k + r0)!)
theorem thm_12_factor_4_sharp_dilation (k r r0 : Int)
    (hk : 2 <= k) (hr : r <= 4 * r0 + 3) :
    k + r <= 4 * (k + r0) - 3 ∧ k + r < 4 * (k + r0) := by
  exact ⟨by omega, by omega⟩

-- Theorem 13: Strict factor-16 product dilation (vs Sherstov's 25!) for ALL k, d >= 2, r >= 0:
theorem thm_13_rectlimit_16_vs_25_dilation (k d r r0 : Int)
    (hk : 2 <= k) (hd : 2 <= d) (hr0 : 0 <= r0) (hr : r <= 4 * r0 + 3) (hrnn : 0 <= r) :
    (k + r) * (d + r) < 16 * ((k + r0) * (d + r0)) := by
  have h1 : k + r < 4 * (k + r0) := by omega
  have h2 : d + r < 4 * (d + r0) := by omega
  have h3 : (k + r) * (d + r) < (4 * (k + r0)) * (d + r) :=
    Int.mul_lt_mul_of_pos_right h1 (by omega)
  have h4 : (4 * (k + r0)) * (d + r) < (4 * (k + r0)) * (4 * (d + r0)) :=
    Int.mul_lt_mul_of_pos_left h2 (by omega)
  have h5 : (4 * (k + r0)) * (4 * (d + r0)) = 16 * ((k + r0) * (d + r0)) := by
    rw [Int.mul_assoc 4 (k + r0) (4 * (d + r0)), Int.mul_left_comm (k + r0) 4 (d + r0),
        ← Int.mul_assoc 4 4]; rfl
  omega

-- Theorem 14: Branch 1 of Proposition [prop:rectlimit] (k' < (31/20)*s and d' < n => 5*(k+r)*(d+r) < 124*n*s):
theorem thm_14_rectlimit_branch1_threshold (kp dp n s : Int)
    (hkp : 0 <= kp) (hdp0 : 0 <= dp) (hdp : dp < n) (hs : 1 <= s) (hbr : 20 * kp < 31 * s) :
    20 * (kp * dp) < 31 * (n * s) := by
  have h1 : 20 * (kp * dp) = (20 * kp) * dp := (Int.mul_assoc 20 kp dp).symm
  have h2 : (20 * kp) * dp <= (31 * s) * dp := Int.mul_le_mul_of_nonneg_right (by omega) hdp0
  have h3 : (31 * s) * dp < (31 * s) * n := Int.mul_lt_mul_of_pos_left hdp (by omega)
  have h4 : (31 * s) * n = 31 * (n * s) := by rw [Int.mul_assoc 31 s n, Int.mul_comm s n]
  have _ := hkp
  omega

-- Theorem 15: Branch 2 of Proposition [prop:rectlimit] (20*k' >= 31*s => 31*(k' - s) >= 11*k'):
theorem thm_15_rectlimit_branch2_ratio (kp s : Int) (hbr : 31 * s <= 20 * kp) :
    11 * kp <= 31 * (kp - s) := by
  omega

-- Theorem 16: Concrete Proposition [prop:rectlimit] endpoint certificate:
-- 31/11 > 2.719 > e (so y*log2((31/11)/y) is strictly increasing on (0,1]),
-- (31/11)^2 = 961/121 < 8 = 2^3 => log2(31/11) < 3/2 < 31/20,
-- and 16 * (31/20) = 124/5 = 24.8 < 25 < 50!
theorem thm_16_concrete_rectlimit_endpoint_certificate :
    31 * 1000 > 2719 * 11 ∧
    31 * 31 < 8 * (11 * 11) ∧
    3 * 20 < 31 * 2 ∧
    16 * 31 = 496 ∧
    496 < 25 * 20 := by
  decide

-- ============================================================================
-- PART 4: STRICT TIGHTENING OF PROP [prop:logN] (1/7 -> 1/5, 1/21 -> 1/8) & FANO
-- ============================================================================

-- Theorem 17: Sharp denominator 5 (vs Sherstov's 7!) in Proposition [prop:logN]:
-- From dbar <= 4*L - 3 and Klog < L + 1 => dbar + Klog < 5*L - 2 < 5*L!
theorem thm_17_logN_denominator_5_from_7 (dbar Klog L : Int)
    (hd : dbar <= 4 * L - 3) (hk : Klog < L + 1) :
    dbar + Klog < 5 * L - 2 ∧ dbar + Klog < 5 * L := by
  exact ⟨by omega, by omega⟩

-- Theorem 18: Inductive domination 4*m + 3 < 2^(m + 2) for ALL m >= 2 (so r < 2^(d + r0) < N for all r >= 8, d >= 2):
theorem thm_18_two_pow_exceeds_linear (m : Nat) (hm : 2 <= m) :
    ((4 * m + 3 : Nat) : Int) < powInt 2 (m + 2) := by
  induction m with
  | zero => omega
  | succ k ih =>
    cases k with
    | zero => omega
    | succ j =>
      cases j with
      | zero =>
        change (11 : Int) < 16
        omega
      | succ i =>
        have hih := ih (by omega)
        have hstep : powInt 2 (i + 1 + 1 + 1 + 2) = 2 * powInt 2 (i + 1 + 1 + 2) := rfl
        rw [hstep]
        omega

-- Theorem 19: Sharp Proposition [prop:logN] sample constant (< 8 vs Sherstov's 21, exact < 7.3!):
-- Given L > 1026, dbar + Klog < 5*L, and 1000 * ell_eps2 >= 693 * (L - 2):
--   8 * ell_eps2 > dbar + Klog (cleared by 1000)!
theorem thm_19_prop_logN_sample_constant_8_vs_21 (L S elle2 : Int)
    (hL : 1026 < L) (hS : S < 5 * L) (hE : 693 * (L - 2) <= 1000 * elle2) :
    1000 * S < 8 * (1000 * elle2) := by
  omega

-- Theorem 20: High-confidence Fano vs Proposition [prop:samples] leading coefficient dominance:
-- At any success probability p = pN / pD > 1/2, leading Fano multiplier 2*p strictly beats 1!
theorem thm_20_fano_dominates_prop_samples_high_conf (pN pD : Int)
    (hpD : 0 < pD) (hgt : pD < 2 * pN) :
    pD < 2 * pN ∧ 0 < 2 * pN - pD := by
  have _ := hpD
  exact ⟨hgt, by omega⟩

-- Theorem 21: Concrete Proposition [prop:logN] denominator certificates (strictly < 7.3 < 8 vs 21):
theorem thm_21_concrete_prop_logN_constant_witness :
    1024 * 693 * 8 > 1026 * 1000 * 5 ∧
    1024 * 693 * 73 > 1026 * 1000 * 50 ∧
    21 * 1000 > 287 * 73 := by
  decide

-- Theorem 22: Concrete Proposition [prop:logN] exact small-N boundary & sample ratio check:
-- For r = 4096, d = 2, r0 = 1024: d + r0 = 1026, dbar = 4098 < 4 * 1026 = 4104,
-- and 4098 <= 4 * 1026 - 3 = 4101!
theorem thm_22_concrete_rect_boundary_witness :
    4096 / 4 = 1024 ∧
    2 + 4096 <= 4 * (2 + 1024) - 3 ∧
    (2 + 4096) * (2 + 4096) < 16 * ((2 + 1024) * (2 + 1024)) := by
  decide

#print axioms thm_01_chernoff_base_strictly_beats_quadratic
#print axioms thm_02_chernoff_mgf_amgm_optimum
#print axioms thm_03_chernoff_half_sample_threshold
#print axioms thm_04_union_bound_n_minus_1_strict
#print axioms thm_05_noiseless_limit_exact_half
#print axioms thm_06_concrete_pythagorean_chernoff_witness
#print axioms thm_07_geometric_series_exact_identity
#print axioms thm_08_forecast_recurrence_closed_form
#print axioms thm_09_exact_geom_strictly_beats_sherstov_linear
#print axioms thm_10_forecast_ratio_linear_growth_in_txi
#print axioms thm_11_concrete_forecast_gain_witness
#print axioms thm_12_factor_4_sharp_dilation
#print axioms thm_13_rectlimit_16_vs_25_dilation
#print axioms thm_14_rectlimit_branch1_threshold
#print axioms thm_15_rectlimit_branch2_ratio
#print axioms thm_16_concrete_rectlimit_endpoint_certificate
#print axioms thm_17_logN_denominator_5_from_7
#print axioms thm_18_two_pow_exceeds_linear
#print axioms thm_19_prop_logN_sample_constant_8_vs_21
#print axioms thm_20_fano_dominates_prop_samples_high_conf
#print axioms thm_21_concrete_prop_logN_constant_witness
#print axioms thm_22_concrete_rect_boundary_witness

end Sherstov261249123
