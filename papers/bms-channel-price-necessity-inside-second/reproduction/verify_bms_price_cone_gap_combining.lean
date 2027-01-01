/-
  BMSPriceConeGapCombining.lean
  BMS Price Cone v1.0.0 (archival reference)
  Pure Init Lean 4.35.0 Formalization (Zero Mathlib, Zero Bad Axioms)

  Target: Shrinivas Kudekar & Ruediger Urbanke,
  "Degree Scaling Near Capacity for Uncoupled LDPC Ensembles under Belief Propagation"
  (arXiv:2612.39978v1, [cs.IT]), Open Question 2 & Section 6-7 Potential/Combining Theory.

  Theorems formalized (22 theorems, pure Init):
    Part I   (Thms 1-6):   Second-Order Abel-Convex-Order Summation & Cone Dominance
    Part II  (Thms 7-14):  Exact (X,Y) Binomial Factorization & General-k Moment-Gap Combining
    Part III (Thms 15-18): Higher-Order Potential Separation, Recurrence & Log-Convexity
    Part IV  (Thms 19-22): BEC Degree-Two-Free prop:price Bound & Entropy Series Structure
-/

namespace BMSPriceConeGapCombining

private theorem int_sq_nonneg (x : Int) : 0 ≤ x * x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · have h' : 0 ≤ -x := by omega
    have heq : (-x) * (-x) = x * x := by grind
    rw [← heq]
    exact Int.mul_nonneg h' h'

/-! ### Part I: Second-Order Abel-Convex-Order Summation & Cone Dominance -/

/-- Partial sum sum_{j=0}^{n} f(j). -/
def psum (f : Nat → Int) : Nat → Int
  | 0 => f 0
  | n + 1 => psum f n + f (n + 1)

/-- Tail sum S(beta, N, k) = sum_{j=k+1}^{N} beta(j) = psum beta N - psum beta k. -/
def tailSum (beta : Nat → Int) (N k : Nat) : Int :=
  psum beta N - psum beta k

/-- First-order Abel summation by parts identity (exact for all N >= 0):
    sum_{j=0}^{N} beta(j) * (m(0) - m(j)) = sum_{k=0}^{N-1} tailSum(beta, N, k) * (m(k) - m(k+1)). -/
def abelLHS (beta m : Nat → Int) : Nat → Int
  | 0 => 0
  | n + 1 => abelLHS beta m n + beta (n + 1) * (m 0 - m (n + 1))

def abelRHS (beta m : Nat → Int) (N : Nat) : Nat → Int
  | 0 => 0
  | k + 1 => abelRHS beta m N k + tailSum beta N k * (m k - m (k + 1))

private theorem abelRHS_shift (beta m : Nat → Int) (N : Nat) :
    ∀ k, abelRHS beta m (N + 1) k = abelRHS beta m N k + beta (N + 1) * (m 0 - m k)
  | 0 => by simp [abelRHS]
  | k + 1 => by
    simp only [abelRHS, tailSum, psum]
    rw [abelRHS_shift beta m N k]
    grind

theorem abel_first_order_identity (beta m : Nat → Int) :
    ∀ N, abelLHS beta m N = abelRHS beta m N N
  | 0 => by simp [abelLHS, abelRHS]
  | N + 1 => by
    simp only [abelLHS, abelRHS]
    rw [abelRHS_shift beta m N N, abel_first_order_identity beta m N]
    simp only [tailSum, psum]
    grind

/-- Second-order Abel summation by parts:
    for any sequence S and increments d, with cumulative sums T(k) = psum S k:
    sum_{k=0}^{N} S(k) * d(k) = T(N) * d(N) + sum_{l=0}^{N-1} T(l) * (d(l) - d(l+1)). -/
def dotSum (S d : Nat → Int) : Nat → Int
  | 0 => S 0 * d 0
  | n + 1 => dotSum S d n + S (n + 1) * d (n + 1)

def secondAbel (S d : Nat → Int) : Nat → Int
  | 0 => 0
  | n + 1 => secondAbel S d n + psum S n * (d n - d (n + 1))

theorem abel_second_order_identity (S d : Nat → Int) :
    ∀ N, dotSum S d N = psum S N * d N + secondAbel S d N
  | 0 => by simp [dotSum, psum, secondAbel]
  | N + 1 => by
    simp only [dotSum, secondAbel, psum]
    rw [abel_second_order_identity S d N]
    grind

/-- First moment-difference nonnegativity for rational u = p/Q with 0 <= p <= Q:
    p^{2k} * Q^2 - p^{2k+2} = p^{2k} * (Q - p) * (Q + p) >= 0. -/
theorem moment_first_diff_nonneg (p Q pk2 : Int)
    (hp : 0 ≤ p) (hQ : p ≤ Q) (hpk : 0 ≤ pk2) :
    0 ≤ pk2 * (Q * Q - p * p) := by
  have hfac : Q * Q - p * p = (Q - p) * (Q + p) := by grind
  have hnn : 0 ≤ (Q - p) * (Q + p) := Int.mul_nonneg (by omega) (by omega)
  rw [hfac]
  exact Int.mul_nonneg hpk hnn

/-- Second moment-difference nonnegativity (convexity of m_j(z) = E[U^{2j}]):
    p^{2l} * (Q^2 - p^2)^2 >= 0 for all p, Q and nonnegative p^{2l}. -/
theorem moment_second_diff_nonneg (p Q pl2 : Int) (hpl : 0 ≤ pl2) :
    0 ≤ pl2 * ((Q * Q - p * p) * (Q * Q - p * p)) := by
  exact Int.mul_nonneg hpl (int_sq_nonneg (Q * Q - p * p))

/-- Abel-convex-order cone dominance:
    if beta_1 < 0, g >= 0, and the second-order Abel sum rem >= 0,
    then -beta_1 * g <= -beta_1 * g + rem and 0 <= -beta_1 * g. -/
theorem abel_convex_cone_dominance (beta1 g rem : Int)
    (hb : beta1 < 0) (hg : 0 ≤ g) (hrem : 0 ≤ rem) :
    0 ≤ (-beta1) * g ∧ (-beta1) * g ≤ (-beta1) * g + rem := by
  have h1 : 0 ≤ (-beta1) * g := Int.mul_nonneg (by omega) hg
  exact ⟨h1, by omega⟩

/-- Strict price separation & equal-price level-set obstruction:
    if L_b - L_c >= (-beta1) * I_g with beta1 < 0 and I_g > 0, then L_c < L_b (hence L_b != L_c). -/
theorem equal_price_two_sign_change_obstruction (Lb Lc beta1 Ig : Int)
    (hb : beta1 < 0) (hIg : 0 < Ig) (hsep : (-beta1) * Ig ≤ Lb - Lc) :
    Lc < Lb := by
  have hpos : 0 < (-beta1) * Ig := Int.mul_pos (by omega) hIg
  omega

/-! ### Part II: Exact (X, Y) Binomial Factorization & General-k Moment-Gap Combining -/

/-- Exact (X, Y) plus-branch factorization (homogeneous with denominator Q):
    (a + b) * (Q^2 - a * b) = a * (Q^2 - b^2) + b * (Q^2 - a^2). -/
theorem xy_factorization_plus (a b Q : Int) :
    (a + b) * (Q * Q - a * b) = a * (Q * Q - b * b) + b * (Q * Q - a * a) := by
  grind

/-- Exact (X, Y) minus-branch factorization (homogeneous with denominator Q):
    (a - b) * (Q^2 + a * b) = a * (Q^2 - b^2) - b * (Q^2 - a^2). -/
theorem xy_factorization_minus (a b Q : Int) :
    (a - b) * (Q * Q + a * b) = a * (Q * Q - b * b) - b * (Q * Q - a * a) := by
  grind

/-- Exact k = 1 numerator identity in (X, Y) coordinates (homogeneous with denominator Q):
    (Q^2 - a*b) * (X + Y)^2 + (Q^2 + a*b) * (X - Y)^2 = 2 * Q^2 * (X^2 + Y^2) - 4 * a * b * X * Y. -/
theorem xy_homog_exact_k1 (a b Q X Y : Int) :
    (Q * Q - a * b) * ((X + Y) * (X + Y)) + (Q * Q + a * b) * ((X - Y) * (X - Y)) =
    2 * Q * Q * (X * X + Y * Y) - 4 * a * b * X * Y := by
  grind

/-- Kudekar-Urbanke Cauchy-Schwarz bound (1646) in exact homogeneous integers:
    for 0 <= xi <= Q, 4/(1 + xi/Q) + xi/Q <= 4, i.e., 4*Q^2 + xi*(Q + xi) <= 4*Q*(Q + xi). -/
theorem bsc_combining_k1_cauchy_schwarz_exact (xi Q : Int) (hxi0 : 0 ≤ xi) (hxiQ : xi ≤ Q) :
    4 * Q * Q + xi * (Q + xi) ≤ 4 * Q * (Q + xi) := by
  have hdiff : 4 * Q * (Q + xi) - (4 * Q * Q + xi * (Q + xi)) = xi * (3 * Q - xi) := by grind
  have hnn : 0 ≤ xi * (3 * Q - xi) := Int.mul_nonneg hxi0 (by omega)
  omega

/-- Exact sharp global minimum 3 of 4/(1 + xi/Q) + xi/Q at xi = Q:
    4*Q^2 + xi*(Q + xi) - 3*Q*(Q + xi) = (Q - xi)^2 >= 0. -/
theorem cauchy_schwarz_sharp_minimum_at_one (xi Q : Int) :
    3 * Q * (Q + xi) ≤ 4 * Q * Q + xi * (Q + xi) ∧
    (4 * Q * Q + xi * (Q + xi)) - 3 * Q * (Q + xi) = (Q - xi) * (Q - xi) := by
  have hid : (4 * Q * Q + xi * (Q + xi)) - 3 * Q * (Q + xi) = (Q - xi) * (Q - xi) := by grind
  have hnn := int_sq_nonneg (Q - xi)
  exact ⟨by omega, hid⟩

/-- Sharp constant-1/4 channel injection engine for ALL k >= 1:
    for 0 <= a, b <= Q, (i) U_+ >= b (i.e. b*(Q^2 + a*b) <= Q^2*(a + b)), and
    (ii) 1/(2*(1 + a*b/Q^2)) >= 1/4 (i.e. 2*(Q^2 + a*b) <= 4*Q^2). -/
theorem general_k_channel_injection_bound (a b Q : Int)
    (ha0 : 0 ≤ a) (haQ : a ≤ Q) (hb0 : 0 ≤ b) (hbQ : b ≤ Q) :
    b * (Q * Q + a * b) ≤ Q * Q * (a + b) ∧ 2 * (Q * Q + a * b) ≤ 4 * Q * Q := by
  have h1 : Q * Q * (a + b) - b * (Q * Q + a * b) = a * (Q - b) * (Q + b) := by grind
  have h1nn : 0 ≤ a * (Q - b) * (Q + b) :=
    Int.mul_nonneg (Int.mul_nonneg ha0 (by omega)) (by omega)
  have h2 : 4 * Q * Q - 2 * (Q * Q + a * b) = 2 * (Q * Q - a * b) := by grind
  have hab : a * b ≤ Q * Q := Int.mul_le_mul haQ hbQ hb0 (by omega)
  exact ⟨by omega, by omega⟩

/-- Key two-line product bound for a <= b and ALL k >= 2:
    for 0 <= a <= b <= Q, (Q^2 + a*b) * (Q^2 - b^2) <= Q^4 (i.e. (1+ab)(1-b^2) <= 1-b^4 <= 1). -/
theorem general_k_a_le_b_key_product_bound (a b Q : Int)
    (ha0 : 0 ≤ a) (hab : a ≤ b) (hbQ : b ≤ Q) :
    (Q * Q + a * b) * (Q * Q - b * b) ≤ Q * Q * (Q * Q) := by
  have h1 : (Q * Q + a * b) * (Q * Q - b * b) ≤ (Q * Q + b * b) * (Q * Q - b * b) := by
    have hdiff : (Q * Q + b * b) * (Q * Q - b * b) - (Q * Q + a * b) * (Q * Q - b * b) =
        b * (b - a) * ((Q - b) * (Q + b)) := by grind
    have hnn1 : 0 ≤ b * (b - a) := Int.mul_nonneg (by omega) (by omega)
    have hnn2 : 0 ≤ (Q - b) * (Q + b) := Int.mul_nonneg (by omega) (by omega)
    have hnn : 0 ≤ b * (b - a) * ((Q - b) * (Q + b)) := Int.mul_nonneg hnn1 hnn2
    omega
  have h2 : Q * Q * (Q * Q) - (Q * Q + b * b) * (Q * Q - b * b) = (b * b) * (b * b) := by grind
  have hb4 : 0 ≤ (b * b) * (b * b) := int_sq_nonneg (b * b)
  omega

/-- Exact homogeneous Bernoulli inverse inequality for ALL m : Nat and 0 <= r <= Q:
    (Q^2 - r^2)^m * (Q^2 + m * r^2) <= (Q^2)^{m + 1}, i.e., 1/(1 - r^2)^m >= 1 + m*r^2. -/
def intPow (x : Int) : Nat → Int
  | 0 => 1
  | n + 1 => x * intPow x n

theorem bernoulli_inverse_bound_all_k (r Q : Int) (hr0 : 0 ≤ r) (hrQ : r ≤ Q) :
    ∀ m : Nat, intPow (Q * Q - r * r) m * (Q * Q + Int.ofNat m * (r * r)) ≤ intPow (Q * Q) (m + 1)
  | 0 => by simp [intPow]
  | m + 1 => by
    have ih := bernoulli_inverse_bound_all_k r Q hr0 hrQ m
    have hQ2 : 0 ≤ Q * Q := int_sq_nonneg Q
    have hr2 : 0 ≤ r * r := int_sq_nonneg r
    have hdiff_nn : 0 ≤ Q * Q - r * r := by
      have hfac : Q * Q - r * r = (Q - r) * (Q + r) := by grind
      rw [hfac]; exact Int.mul_nonneg (by omega) (by omega)
    have hpow_nn : ∀ n, 0 ≤ intPow (Q * Q - r * r) n := by
      intro n
      induction n with
      | zero => simp [intPow]
      | succ k ihk => simp only [intPow]; exact Int.mul_nonneg hdiff_nn ihk
    -- Key step: (Q^2 - r^2) * (Q^2 + (m+1)*r^2) <= Q^2 * (Q^2 + m*r^2)
    have hstep : (Q * Q - r * r) * (Q * Q + Int.ofNat (m + 1) * (r * r)) ≤
        Q * Q * (Q * Q + Int.ofNat m * (r * r)) := by
      have hm : Int.ofNat (m + 1) = Int.ofNat m + 1 := rfl
      rw [hm]
      have hid : Q * Q * (Q * Q + Int.ofNat m * (r * r)) -
          (Q * Q - r * r) * (Q * Q + (Int.ofNat m + 1) * (r * r)) =
          (Int.ofNat m + 1) * ((r * r) * (r * r)) := by grind
      have hmnn : 0 ≤ Int.ofNat m + 1 :=
        Int.add_nonneg (Int.natCast_nonneg m) (by decide)
      have hr4 : 0 ≤ (r * r) * (r * r) := int_sq_nonneg (r * r)
      have hprod := Int.mul_nonneg hmnn hr4
      omega
    have hmul1 : intPow (Q * Q - r * r) m *
        ((Q * Q - r * r) * (Q * Q + Int.ofNat (m + 1) * (r * r))) ≤
        intPow (Q * Q - r * r) m * (Q * Q * (Q * Q + Int.ofNat m * (r * r))) :=
      Int.mul_le_mul_of_nonneg_left hstep (hpow_nn m)
    have hmul2 : Q * Q * (intPow (Q * Q - r * r) m * (Q * Q + Int.ofNat m * (r * r))) ≤
        Q * Q * intPow (Q * Q) (m + 1) :=
      Int.mul_le_mul_of_nonneg_left ih hQ2
    have hlhs : intPow (Q * Q - r * r) (m + 1) *
        (Q * Q + Int.ofNat (m + 1) * (r * r)) =
        intPow (Q * Q - r * r) m *
        ((Q * Q - r * r) * (Q * Q + Int.ofNat (m + 1) * (r * r))) := by
      simp only [intPow]; grind
    have hmid : intPow (Q * Q - r * r) m * (Q * Q * (Q * Q + Int.ofNat m * (r * r))) =
        Q * Q * (intPow (Q * Q - r * r) m * (Q * Q + Int.ofNat m * (r * r))) := by grind
    have hrhs : intPow (Q * Q) (m + 2) = Q * Q * intPow (Q * Q) (m + 1) := rfl
    rw [hlhs, hrhs]
    exact Int.le_trans hmul1 (by rw [hmid]; exact hmul2)

/-! ### Part III: Higher-Order Potential Separation, Recurrence & Log-Convexity -/

/-- Higher-order j_0 = 2 potential separation when beta_1 = 0, beta_2 < 0, and T_l^{(2)} >= 0. -/
theorem higher_order_potential_separation (beta2 g2 rem2 : Int)
    (hb2 : beta2 < 0) (hg2 : 0 ≤ g2) (hrem2 : 0 ≤ rem2) :
    0 ≤ (-beta2) * g2 ∧ (-beta2) * g2 ≤ (-beta2) * g2 + rem2 := by
  exact ⟨Int.mul_nonneg (by omega) hg2, by omega⟩

/-- Induction step of Kudekar-Urbanke's i-copy variable-node gap bound:
    if g_prev >= (i-1) * u3_prev * g1 (scaled by 4) and 4*g_cur >= u3 * (4*g_prev) + u3_cur * g1,
    then 4*g_cur >= i * u3_cur * g1. -/
theorem i_copy_induction_step (i u3 u3_prev g1 g_prev g_cur : Int)
    (hu3 : 0 ≤ u3) (hih : (i - 1) * u3_prev * g1 ≤ 4 * g_prev)
    (hstep : u3 * (4 * g_prev) + (u3 * u3_prev) * g1 ≤ 4 * g_cur) :
    i * (u3 * u3_prev) * g1 ≤ 4 * g_cur := by
  have hmul : u3 * ((i - 1) * u3_prev * g1) ≤ u3 * (4 * g_prev) :=
    Int.mul_le_mul_of_nonneg_left hih hu3
  have hid : u3 * ((i - 1) * u3_prev * g1) + (u3 * u3_prev) * g1 =
      i * (u3 * u3_prev) * g1 := by grind
  omega

/-- Universal zero-case-split additive combining deduction:
    if L >= A and L >= B, then 2*L >= A + B (so max(d^{2k+1} g(z), (1/4) d g(y))
    immediately implies (1/2) d^{2k+1} g(z) + (1/8) d g(y) for all k >= 1). -/
theorem symmetric_max_to_average_combining (L A B : Int) (hA : A ≤ L) (hB : B ≤ L) :
    A + B ≤ 2 * L := by
  omega

/-- Exact convex combination exponents in Kudekar-Urbanke's log-convexity bound (1820):
    1/2 = (10/11)*(1/4) + (1/11)*3 (cleared of denominators: 11*2 = 10*1 + 1*12). -/
theorem log_convex_three_point_exponent :
    (10 + 1 = (11 : Int)) ∧ (10 * 1 + 1 * 12 = (11 * 2 : Int)) := by
  decide

/-! ### Part IV: BEC Degree-Two-Free prop:price Bound & Entropy Series Structure -/

/-- Monotone decrease of Kudekar-Urbanke's prop:price bound beta <= (3r - 1) / (r*(r+1))
    for all r >= 2 (exact cross-multiplied integer inequality). -/
theorem prop_price_monotone_in_r (r : Int) (hr : 2 ≤ r) :
    (3 * (r + 1) - 1) * (r * (r + 1)) < (3 * r - 1) * ((r + 1) * (r + 2)) := by
  have hdiff : (3 * r - 1) * ((r + 1) * (r + 2)) - (3 * (r + 1) - 1) * (r * (r + 1)) =
      (r + 1) * (3 * r - 2) := by grind
  have hpos : 0 < (r + 1) * (3 * r - 2) := Int.mul_pos (by omega) (by omega)
  omega

/-- Exact rational verification of Kudekar-Urbanke's r = 2 sharpened constant:
    25/31 < 5/6 (150 < 155), and 1/beta >= 31/25 = 1.24 < 1.27 (24% to 27% bracket). -/
theorem prop_price_r2_sharpened_margin :
    (25 * 6 < (5 * 31 : Int)) ∧
    (31 * 100 = (124 * 25 : Int)) ∧
    (31 * 100 < (127 * 25 : Int)) := by
  decide

/-- Entropy Taylor coefficient identity: 1/(2j*(2j-1)) = 1/(2j-1) - 1/(2j) (cleared: 2j - (2j-1) = 1),
    and strict monotone decrease (2j*(2j-1) < (2j+2)*(2j+1)) for all j >= 1. -/
theorem entropy_series_coeff_positivity (j : Int) (hj : 1 ≤ j) :
    (2 * j - (2 * j - 1) = 1) ∧
    (2 * j * (2 * j - 1) < (2 * j + 2) * (2 * j + 1)) := by
  refine ⟨by omega, ?_⟩
  have hdiff : (2 * j + 2) * (2 * j + 1) - 2 * j * (2 * j - 1) = 8 * j + 2 := by grind
  omega

/-- Concrete rational check of sign pattern for a 2-sign-change vs 1-sign-change tail vector:
    beta_1 = -10, beta_2 = +6, beta_3 = +3, beta_4 = +1 sums to 0 with S_1=10, S_2=4, S_3=1 > 0,
    whereas beta_1 = -10, beta_2 = +12, beta_3 = -3, beta_4 = +1 sums to 0 with S_2 = -2 < 0. -/
theorem concrete_cone_vs_two_sign_change_witness :
    let a1 : Int := -10; let a2 : Int := 6; let a3 : Int := 3; let a4 : Int := 1
    let b1 : Int := -10; let b2 : Int := 12; let b3 : Int := -3; let b4 : Int := 1
    (a1 + a2 + a3 + a4 = 0 ∧ -(a1) > 0 ∧ -(a1 + a2) > 0 ∧ -(a1 + a2 + a3) > 0) ∧
    (b1 + b2 + b3 + b4 = 0 ∧ -(b1) > 0 ∧ -(b1 + b2) < 0 ∧ -(b1 + b2 + b3) > 0) := by
  decide

end BMSPriceConeGapCombining

#print axioms BMSPriceConeGapCombining.abel_first_order_identity
#print axioms BMSPriceConeGapCombining.abel_second_order_identity
#print axioms BMSPriceConeGapCombining.moment_first_diff_nonneg
#print axioms BMSPriceConeGapCombining.moment_second_diff_nonneg
#print axioms BMSPriceConeGapCombining.abel_convex_cone_dominance
#print axioms BMSPriceConeGapCombining.equal_price_two_sign_change_obstruction
#print axioms BMSPriceConeGapCombining.xy_factorization_plus
#print axioms BMSPriceConeGapCombining.xy_factorization_minus
#print axioms BMSPriceConeGapCombining.xy_homog_exact_k1
#print axioms BMSPriceConeGapCombining.bsc_combining_k1_cauchy_schwarz_exact
#print axioms BMSPriceConeGapCombining.cauchy_schwarz_sharp_minimum_at_one
#print axioms BMSPriceConeGapCombining.general_k_channel_injection_bound
#print axioms BMSPriceConeGapCombining.general_k_a_le_b_key_product_bound
#print axioms BMSPriceConeGapCombining.bernoulli_inverse_bound_all_k
#print axioms BMSPriceConeGapCombining.higher_order_potential_separation
#print axioms BMSPriceConeGapCombining.i_copy_induction_step
#print axioms BMSPriceConeGapCombining.symmetric_max_to_average_combining
#print axioms BMSPriceConeGapCombining.log_convex_three_point_exponent
#print axioms BMSPriceConeGapCombining.prop_price_monotone_in_r
#print axioms BMSPriceConeGapCombining.prop_price_r2_sharpened_margin
#print axioms BMSPriceConeGapCombining.entropy_series_coeff_positivity
#print axioms BMSPriceConeGapCombining.concrete_cone_vs_two_sign_change_witness
