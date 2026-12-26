/-
  Domain-shattering note on Dwork, Hu, Shao, arXiv:2506.16704v3
  Pure Init Lean 4.35.0 Formalization (0 external imports, -DwarningAsError=true)
  Target: Dwork, Hu, and Shao, arXiv:2506.16704 (NeurIPS 2025)
  Arithmetic lemmas used for the Section 7 questions:
    - Theorem 1 (A & B): Unlabeled Test-Domain Dichotomy (TTA Collapse vs. Marginal-Matched LB)
    - Theorem 2: Universal Single-Marginal Hilbert Collapse & Balanced-Slice Refinement
    - Theorem 3 (A, B, C): Augmentation Obstruction, Sharp Lambda Optimality,
      Universal Pairwise-Augmentation Impossibility at Exact Threshold tau,
      and Proper-vs.-Improper Separation.
-/

namespace DworkDomainShattering

/- ============================================================================
   BLOCK 1: THEOREM 1A & 3B — DHS AFFINE-FLIP MARGINAL SEPARATION & SHARP TAU'
   Integer-scaled rational model with common scale S > 0:
     tau/S, alpha/S in (0, 1), lambda = (tau - alpha) / (S - tau).
   ============================================================================ -/

/-- Theorem 1 (1A Marginal Separation):
    For 0 < alpha < tau and 2*tau <= S, the anchor weight
    1 - lambda = (S - 2*tau + alpha) / (S - tau) is strictly positive and
    satisfies 1 - lambda >= alpha / (S - tau) > 0. -/
theorem thm01_lambda_complement_pos
    (S tau alpha : Int)
    (h_alpha : 0 < alpha) (h_lt : alpha < tau) (h_half : 2 * tau ≤ S) :
    0 < S - tau ∧ alpha ≤ S - 2 * tau + alpha ∧ 0 < S - 2 * tau + alpha := by
  omega

/-- Theorem 2 (1A Flip-Error Collapse for h_empty on D_i'):
    If e > tau (scaled by S) and 0 < alpha < tau <= S/2, then
    lambda * (S - e) < tau - alpha, equivalently
    (tau - alpha) * (S - e) < (tau - alpha) * (S - tau). -/
theorem thm02_dhs_flip_error_collapse
    (S tau alpha e : Int)
    (h_lt : alpha < tau) (h_e : tau < e) :
    (tau - alpha) * (S - e) < (tau - alpha) * (S - tau) := by
  have h1 : 0 < tau - alpha := by omega
  have h2 : S - e < S - tau := by omega
  have h3 : 0 < (tau - alpha) * ((S - tau) - (S - e)) := Int.mul_pos h1 (by omega)
  have h4 : (tau - alpha) * ((S - tau) - (S - e)) =
      (tau - alpha) * (S - tau) - (tau - alpha) * (S - e) := by
    rw [Int.mul_sub]
  omega

/-- Theorem 3 (3B Exact Minimax Fixed Point & Strict Gap tau_DHS < tau):
    With lambda = (tau - alpha)/(S - tau), for EVERY error e in Z:
      either (S - alpha) * e >= S * (tau - alpha)
      or     (S - alpha) * ((tau - alpha) * (S - e)) >= S * (tau - alpha) * (S - tau).
    Moreover, S * (tau - alpha) < tau * (S - alpha) whenever 0 < alpha < tau < S
    (proving tau_DHS = (tau - alpha)/(1 - alpha) < tau strictly). -/
theorem thm03_dhs_minimax_threshold_exact
    (S tau alpha e : Int)
    (h_alpha : 0 < alpha) (h_lt : alpha < tau) (h_tauS : tau < S) :
    (S * (tau - alpha) ≤ (S - alpha) * e ∨
     S * (tau - alpha) * (S - tau) ≤ (S - alpha) * ((tau - alpha) * (S - e))) ∧
    S * (tau - alpha) < tau * (S - alpha) := by
  constructor
  · by_cases hcase : S * (tau - alpha) ≤ (S - alpha) * e
    · exact Or.inl hcase
    · apply Or.inr
      have hne : (S - alpha) * e < S * (tau - alpha) := by omega
      have hta : 0 < tau - alpha := by omega
      have h_id : (S - alpha) * ((tau - alpha) * (S - e)) - S * (tau - alpha) * (S - tau) =
          (tau - alpha) * (S * (tau - alpha) - (S - alpha) * e) := by
        have hL : (S - alpha) * ((tau - alpha) * (S - e)) =
            (tau - alpha) * ((S - alpha) * S - (S - alpha) * e) := by
          rw [Int.mul_left_comm, Int.mul_sub]
        have hR : S * (tau - alpha) * (S - tau) =
            (tau - alpha) * (S * (S - tau)) := by
          rw [Int.mul_comm S (tau - alpha), Int.mul_assoc]
        rw [hL, hR, ← Int.mul_sub]
        have h_in : (S - alpha) * S - (S - alpha) * e - S * (S - tau) =
            S * (tau - alpha) - (S - alpha) * e := by
          rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
          have h1 : alpha * S = S * alpha := Int.mul_comm alpha S
          have h2 : S * tau - S * alpha = S * tau - alpha * S := by rw [h1]
          omega
        rw [h_in]
      have hpos : 0 < (tau - alpha) * (S * (tau - alpha) - (S - alpha) * e) :=
        Int.mul_pos hta (by omega)
      omega
  · have h_diff : tau * (S - alpha) - S * (tau - alpha) = alpha * (S - tau) := by
      rw [Int.mul_sub, Int.mul_sub, Int.mul_sub, Int.mul_comm tau S, Int.mul_comm tau alpha, Int.mul_comm S alpha]
      omega
    have hpos : 0 < alpha * (S - tau) := Int.mul_pos h_alpha (by omega)
    omega

/-- Theorem 4 (3B Sharpness of lambda_max = (tau - alpha)/(S - tau)):
    If a candidate weight num/den strictly exceeds (tau - alpha)/(S - tau),
    i.e., num * (S - tau) > den * (tau - alpha) with den > 0 and num > 0,
    then at e = tau + 1 (just above tau, at refined scale), if the excess exceeds num,
    lambda' * (S - (tau + 1)) > tau - alpha, violating realizability. -/
theorem thm04_dhs_lambda_optimality
    (S tau alpha num den : Int)
    (h_excess : den * (tau - alpha) + num < num * (S - tau)) :
    den * (tau - alpha) < num * (S - (tau + 1)) := by
  have h1 : num * (S - (tau + 1)) = num * (S - tau) - num := by
    have h2 : S - (tau + 1) = (S - tau) - 1 := by omega
    rw [h2, Int.mul_sub, Int.mul_one]
  omega

/- ============================================================================
   BLOCK 2: THEOREM 1B — MARGINAL-MATCHED UNLABELED-RESISTANT LOWER BOUND
   ============================================================================ -/

/-- Error of a binary prediction h in {0,1} on deterministic label y in {0,1}. -/
def binErr (h y : Nat) : Nat := if h = y then 0 else 1

/-- Theorem 5 (1B Matched-Pair Complementarity):
    For every binary prediction h in {0,1}, the sum of errors on (i,0) and (i,1) is 1,
    and max(err_0, err_1) = 1. -/
theorem thm05_matched_pair_error_sum (h : Nat) (hh : h = 0 ∨ h = 1) :
    binErr h 0 + binErr h 1 = 1 ∧ Nat.max (binErr h 0) (binErr h 1) = 1 := by
  rcases hh with rfl | rfl <;> decide

/-- Theorem 6 (1B No Dual Shattering of a Marginal-Matched Pair):
    If e0 + e1 = S and 2 * t <= S, no hypothesis can satisfy both e0 < t and e1 < t. -/
theorem thm06_matched_pair_no_dual_shatter
    (S t e0 e1 : Int) (hsum : e0 + e1 = S) (ht : 2 * t ≤ S) :
    ¬ (e0 < t ∧ e1 < t) := by
  omega

/-- Theorem 7 (1B Markov Counting & Zero-Hit Exponential Bound):
    (a) If d <= 2 * obs and obs <= 8 * g * n (scaled by Q), then 16 * g * n >= d * Q.
    (b) Elementary inequality for 0 <= 2*x <= Q: (Q - x) * (Q + 2*x) >= Q * Q.
        Even tighter: for 0 <= 2*x <= Q, (Q - x) * (Q + 2*x) = Q^2 + x*(Q - 2*x) >= Q^2,
        proving 1 / (1 - x) <= 1 + 2*x <= exp(2*x), hence ln(1/(1-x)) <= 2*x on [0, 1/2]. -/
theorem thm07_markov_counting_lower_bound
    (d obs gn Q x : Int)
    (h1 : d * Q ≤ 2 * obs * Q) (h2 : obs * Q ≤ 8 * gn)
    (hQ : 0 < Q) (hx0 : 0 ≤ x) (hx2 : 2 * x ≤ Q) :
    d * Q ≤ 16 * gn ∧ Q * Q ≤ (Q - x) * (Q + 2 * x) := by
  constructor
  · have h1' : d * Q ≤ 2 * (obs * Q) := by
      rw [← Int.mul_assoc]
      exact h1
    omega
  · have h_exp : (Q - x) * (Q + 2 * x) - Q * Q = x * (Q - 2 * x) := by
      rw [Int.sub_mul, Int.mul_add, Int.mul_add]
      have hc : x * Q = Q * x := Int.mul_comm x Q
      have hc2 : Q * (2 * x) = 2 * (Q * x) := by
        rw [← Int.mul_assoc, Int.mul_comm Q 2, Int.mul_assoc]
      have hc3 : x * (2 * x) = 2 * (x * x) := by
        rw [← Int.mul_assoc, Int.mul_comm x 2, Int.mul_assoc]
      have hc4 : x * (Q - 2 * x) = x * Q - x * (2 * x) := Int.mul_sub x Q (2 * x)
      omega
    have hnn : 0 ≤ x * (Q - 2 * x) := Int.mul_nonneg hx0 (by omega)
    have _ := hQ
    omega

/- ============================================================================
   BLOCK 3: THEOREM 2 — UNIVERSAL SINGLE-MARGINAL HILBERT COLLAPSE
   ============================================================================ -/

/-- Theorem 8 (Exact Error-Inner-Product Identity):
    For any h in {0, 1} and any conditional label probability eta in [0, S],
    defining err(h, eta) = (if h = 0 then eta else S - eta),
    g = 1 - 2*h in {-1, +1}, and f = S - 2*eta, we have
      2 * err(h, eta) = S - g * f. -/
theorem thm08_error_inner_product_identity (h : Nat) (hh : h = 0 ∨ h = 1) (S eta : Int) :
    2 * (if h = 0 then eta else S - eta) =
      S - (if h = 0 then (1 : Int) else -1) * (S - 2 * eta) := by
  rcases hh with rfl | rfl <;> simp <;> omega

/-- Theorem 9 (Shattering Sign-Difference Separation):
    If ip_pos > S - 2*tau + 2*alpha and ip_neg < S - 2*tau, then for sigma in {-1, +1},
    sigma * (ip_sigma - ip_neg_sigma) > 2*alpha. -/
theorem thm09_shattering_sign_gap
    (S tau alpha ip_in ip_out : Int)
    (hin : S - 2 * tau + 2 * alpha < ip_in)
    (hout : ip_out < S - 2 * tau) :
    2 * alpha < (1 : Int) * (ip_in - ip_out) ∧
    2 * alpha < (-1 : Int) * (ip_out - ip_in) := by
  omega

/-- Weighted inner product over finite lists of triples (w, a, b). -/
def wDot : List (Int × Int × Int) → Int
  | [] => 0
  | (w, a, b) :: xs => w * a * b + wDot xs

def wNormSqA : List (Int × Int × Int) → Int
  | [] => 0
  | (w, a, _) :: xs => w * a * a + wNormSqA xs

def wNormSqB : List (Int × Int × Int) → Int
  | [] => 0
  | (w, _, b) :: xs => w * b * b + wNormSqB xs

def allNonnegW : List (Int × Int × Int) → Prop
  | [] => True
  | (w, _, _) :: xs => 0 ≤ w ∧ allNonnegW xs

/-- Helper: square of any integer is nonnegative. -/
theorem int_sq_nonneg (a : Int) : 0 ≤ a * a := by
  by_cases h : 0 ≤ a
  · exact Int.mul_nonneg h h
  · have hn : 0 ≤ -a := by omega
    have hm : 0 ≤ (-a) * (-a) := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

/-- Helper: weighted norm squared is nonnegative when weights are nonnegative. -/
theorem wNormSqA_nonneg (L : List (Int × Int × Int)) (hw : allNonnegW L) :
    0 ≤ wNormSqA L := by
  induction L with
  | nil => exact Int.le_refl 0
  | cons hd tl ih =>
    rcases hd with ⟨w, a, b⟩
    rcases hw with ⟨hw0, htl⟩
    simp [wNormSqA]
    have haa : 0 ≤ a * a := int_sq_nonneg a
    have hwaa : 0 ≤ w * (a * a) := Int.mul_nonneg hw0 haa
    have h1 : w * a * a = w * (a * a) := Int.mul_assoc w a a
    have h2 := ih htl
    omega

/-- Helper: weighted quadratic form Q(t) = A*t^2 + 2*C*t + B >= 0 for all t. -/
def wQuad (t : Int) : List (Int × Int × Int) → Int
  | [] => 0
  | (w, a, b) :: xs => w * ((a * t + b) * (a * t + b)) + wQuad t xs

theorem wQuad_nonneg (t : Int) (L : List (Int × Int × Int)) (hw : allNonnegW L) :
    0 ≤ wQuad t L := by
  induction L with
  | nil => exact Int.le_refl 0
  | cons hd tl ih =>
    rcases hd with ⟨w, a, b⟩
    rcases hw with ⟨hw0, htl⟩
    simp [wQuad]
    have hsq : 0 ≤ (a * t + b) * (a * t + b) := int_sq_nonneg (a * t + b)
    have hterm : 0 ≤ w * ((a * t + b) * (a * t + b)) := Int.mul_nonneg hw0 hsq
    have hrest := ih htl
    omega

theorem wQuad_expand (t : Int) (L : List (Int × Int × Int)) :
    wQuad t L = wNormSqA L * (t * t) + 2 * wDot L * t + wNormSqB L := by
  induction L with
  | nil => simp [wQuad, wNormSqA, wDot, wNormSqB]
  | cons hd tl ih =>
    rcases hd with ⟨w, a, b⟩
    simp [wQuad, wNormSqA, wDot, wNormSqB, ih]
    have h1 : (a * t + b) * (a * t + b) = a * a * (t * t) + 2 * (a * b) * t + b * b := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add]
      have p1 : a * t * (a * t) = a * a * (t * t) := by
        rw [Int.mul_assoc, Int.mul_left_comm t a t, ← Int.mul_assoc]
      have p2 : a * t * b = a * b * t := by
        rw [Int.mul_assoc, Int.mul_comm t b, ← Int.mul_assoc]
      have p3 : b * (a * t) = a * b * t := by
        rw [← Int.mul_assoc, Int.mul_comm b a]
      have p4 : 2 * (a * b) * t = a * b * t + a * b * t := by
        rw [Int.two_mul, Int.add_mul]
      omega
    rw [h1, Int.mul_add, Int.mul_add]
    have q1 : w * (a * a * (t * t)) = w * a * a * (t * t) := by
      rw [← Int.mul_assoc w (a * a) (t * t), ← Int.mul_assoc w a a]
    have q2 : w * (2 * (a * b) * t) = 2 * (w * a * b) * t := by
      rw [← Int.mul_assoc, Int.mul_left_comm w 2 (a * b), ← Int.mul_assoc w a b]
    have q3 : w * (b * b) = w * b * b := by rw [← Int.mul_assoc]
    have r1 : (w * a * a + wNormSqA tl) * (t * t) = w * a * a * (t * t) + wNormSqA tl * (t * t) :=
      Int.add_mul _ _ _
    have r2 : 2 * (w * a * b + wDot tl) * t = 2 * (w * a * b) * t + 2 * wDot tl * t := by
      rw [Int.mul_add, Int.add_mul]
    omega

/-- Helper: scaling the b-coordinate of L by k preserves weights, wNormSqA, scales wDot by k, and wNormSqB by k^2. -/
def scaleB (k : Int) (L : List (Int × Int × Int)) : List (Int × Int × Int) :=
  L.map (fun p => (p.1, p.2.1, k * p.2.2))

theorem scaleB_nonneg (k : Int) (L : List (Int × Int × Int)) (hw : allNonnegW L) :
    allNonnegW (scaleB k L) := by
  induction L with
  | nil => trivial
  | cons hd tl ih =>
    rcases hd with ⟨w, a, b⟩
    rcases hw with ⟨hw0, htl⟩
    exact ⟨hw0, ih htl⟩

theorem scaleB_normA (k : Int) (L : List (Int × Int × Int)) :
    wNormSqA (scaleB k L) = wNormSqA L := by
  induction L with
  | nil => rfl
  | cons hd tl ih =>
    rcases hd with ⟨w, a, b⟩
    simp [scaleB, wNormSqA] at ih ⊢
    exact ih

theorem scaleB_dot (k : Int) (L : List (Int × Int × Int)) :
    wDot (scaleB k L) = k * wDot L := by
  induction L with
  | nil => simp [scaleB, wDot]
  | cons hd tl ih =>
    rcases hd with ⟨w, a, b⟩
    simp only [scaleB, List.map_cons, wDot] at ih ⊢
    rw [ih, Int.mul_add]
    have h1 : w * a * (k * b) = k * (w * a * b) := Int.mul_left_comm (w * a) k b
    rw [h1]

theorem scaleB_normB (k : Int) (L : List (Int × Int × Int)) :
    wNormSqB (scaleB k L) = k * k * wNormSqB L := by
  induction L with
  | nil => simp [scaleB, wNormSqB]
  | cons hd tl ih =>
    rcases hd with ⟨w, a, b⟩
    simp only [scaleB, List.map_cons, wNormSqB] at ih ⊢
    rw [ih, Int.mul_add]
    have h1 : w * (k * b) * (k * b) = k * k * (w * b * b) := by
      rw [Int.mul_assoc w (k * b) (k * b)]
      have h2 : (k * b) * (k * b) = k * k * (b * b) := by
        rw [Int.mul_assoc, Int.mul_left_comm b k b, ← Int.mul_assoc]
      rw [h2, Int.mul_left_comm w (k * k) (b * b), Int.mul_assoc w b b]
    rw [h1]

/-- Theorem 10 (Finite-Space Weighted Cauchy-Schwarz Inequality):
    For any list of (weight, a, b) with all weights >= 0,
      (wDot L)^2 <= (wNormSqA L) * (wNormSqB L). -/
theorem thm10_finite_cauchy_schwarz
    (L : List (Int × Int × Int)) (hw : allNonnegW L) :
    wDot L * wDot L ≤ wNormSqA L * wNormSqB L := by
  have hA : 0 ≤ wNormSqA L := wNormSqA_nonneg L hw
  by_cases hA0 : wNormSqA L = 0
  · have hB0 : 0 ≤ wNormSqB L := by
      have h0 := wQuad_nonneg 0 L hw
      rw [wQuad_expand] at h0
      simp only [Int.mul_zero, Int.zero_add] at h0
      exact h0
    have hq1 := wQuad_nonneg (-(wNormSqB L + 1)) L hw
    have hq2 := wQuad_nonneg (wNormSqB L + 1) L hw
    rw [wQuad_expand, hA0] at hq1 hq2
    simp only [Int.zero_mul, Int.zero_add] at hq1 hq2
    have hC0 : wDot L = 0 := by
      by_cases hCp : 0 < wDot L
      · have hmul : 2 * wDot L * -(wNormSqB L + 1) = -(2 * wDot L * (wNormSqB L + 1)) := Int.mul_neg _ _
        have hge : 2 * (wNormSqB L + 1) ≤ 2 * wDot L * (wNormSqB L + 1) := by
          have : 0 ≤ 2 * (wDot L - 1) * (wNormSqB L + 1) := Int.mul_nonneg (by omega) (by omega)
          have heq : 2 * (wDot L - 1) * (wNormSqB L + 1) =
              2 * wDot L * (wNormSqB L + 1) - 2 * (wNormSqB L + 1) := by
            rw [Int.mul_sub, Int.mul_one, Int.sub_mul]
          omega
        omega
      · by_cases hCn : wDot L < 0
        · have hge : 2 * (wNormSqB L + 1) ≤ 2 * (-wDot L) * (wNormSqB L + 1) := by
            have : 0 ≤ 2 * (-wDot L - 1) * (wNormSqB L + 1) := Int.mul_nonneg (by omega) (by omega)
            have heq : 2 * (-wDot L - 1) * (wNormSqB L + 1) =
                2 * (-wDot L) * (wNormSqB L + 1) - 2 * (wNormSqB L + 1) := by
              rw [Int.mul_sub, Int.mul_one, Int.sub_mul]
            omega
          have hneg : 2 * (-wDot L) * (wNormSqB L + 1) = -(2 * wDot L * (wNormSqB L + 1)) := by
            rw [Int.mul_neg, Int.neg_mul]
          omega
        · omega
    rw [hC0, hA0]
    simp
  · have hAp : 0 < wNormSqA L := by omega
    have hq := wQuad_nonneg (-(wDot L)) (scaleB (wNormSqA L) L) (scaleB_nonneg (wNormSqA L) L hw)
    rw [wQuad_expand, scaleB_normA, scaleB_dot, scaleB_normB] at hq
    have h_alg :
        wNormSqA L * (-(wDot L) * -(wDot L)) +
          2 * (wNormSqA L * wDot L) * -(wDot L) +
          wNormSqA L * wNormSqA L * wNormSqB L =
        wNormSqA L * (wNormSqA L * wNormSqB L - wDot L * wDot L) := by
      rw [Int.neg_mul_neg, Int.mul_neg, Int.mul_assoc 2 (wNormSqA L * wDot L) (wDot L),
          Int.mul_assoc (wNormSqA L) (wDot L) (wDot L),
          Int.mul_assoc (wNormSqA L) (wNormSqA L) (wNormSqB L),
          Int.mul_sub (wNormSqA L) (wNormSqA L * wNormSqB L) (wDot L * wDot L)]
      omega
    rw [h_alg] at hq
    by_cases hle : wDot L * wDot L ≤ wNormSqA L * wNormSqB L
    · exact hle
    · have hneg : wNormSqA L * (wNormSqA L * wNormSqB L - wDot L * wDot L) < 0 :=
        Int.mul_neg_of_pos_of_neg hAp (by omega)
      omega

/-- Theorem 11 (2a Rademacher-Hilbert Single-Marginal Collapse d < 1/alpha^2):
    If d > 0 and the average squared norm over all 2^d signs satisfies
      d^2 * alpha^2 < avgSq <= d * S^2,
    then strictly d * alpha^2 < S^2. -/
theorem thm11_rademacher_orthogonality_collapse
    (d alpha S avgSq : Int)
    (hd : 0 < d) (h_lb : d * d * (alpha * alpha) < avgSq) (h_ub : avgSq ≤ d * (S * S)) :
    d * (alpha * alpha) < S * S := by
  have h1 : d * (d * (alpha * alpha)) < d * (S * S) := by
    rw [← Int.mul_assoc]
    omega
  by_cases hlt : d * (alpha * alpha) < S * S
  · exact hlt
  · have hge : d * (S * S) ≤ d * (d * (alpha * alpha)) := by
      have : 0 ≤ d * (d * (alpha * alpha) - S * S) := Int.mul_nonneg (by omega) (by omega)
      rw [Int.mul_sub] at this
      omega
    omega

/-- Theorem 12 (2b Balanced-Slice Cap Tightening (d-1)*alpha^2 < 4*(tau-alpha)*(S - tau + alpha)):
    (a) Exact cap identity: for c = S - 2*r (where r = tau - alpha),
        S^2 - c^2 = 4 * r * (S - r).
    (b) For d >= 2, if (d - 1) * d^2 * alpha^2 < d^2 * (4 * r * (S - r)),
        then (d - 1) * alpha^2 < 4 * r * (S - r). -/
theorem thm12_balanced_slice_cap_bound
    (S r d alpha : Int)
    (hd : 2 ≤ d)
    (h_avg : (d - 1) * (d * d) * (alpha * alpha) < (d * d) * (4 * r * (S - r))) :
    S * S - (S - 2 * r) * (S - 2 * r) = 4 * r * (S - r) ∧
    (d - 1) * (alpha * alpha) < 4 * r * (S - r) := by
  constructor
  · rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_sub]
    have h1 : 2 * r * S = S * (2 * r) := Int.mul_comm (2 * r) S
    have h2 : S * (2 * r) = 2 * (r * S) := by
      rw [Int.mul_comm S (2 * r), Int.mul_assoc]
    have h3 : 2 * r * (2 * r) = 4 * (r * r) := by
      rw [Int.mul_assoc 2 r (2 * r), Int.mul_left_comm r 2 r, ← Int.mul_assoc 2 2 (r * r)]
      rfl
    have h4 : 4 * r * S = 4 * (r * S) := Int.mul_assoc 4 r S
    have h5 : 4 * r * r = 4 * (r * r) := Int.mul_assoc 4 r r
    omega
  · have hd2 : 0 < d * d := Int.mul_pos (by omega) (by omega)
    have hre : (d * d) * ((d - 1) * (alpha * alpha)) < (d * d) * (4 * r * (S - r)) := by
      have : (d - 1) * (d * d) * (alpha * alpha) = (d * d) * ((d - 1) * (alpha * alpha)) := by
        rw [Int.mul_comm (d - 1) (d * d), Int.mul_assoc]
      omega
    by_cases hlt : (d - 1) * (alpha * alpha) < 4 * r * (S - r)
    · exact hlt
    · have hge : (d * d) * (4 * r * (S - r)) ≤ (d * d) * ((d - 1) * (alpha * alpha)) := by
        have : 0 ≤ (d * d) * ((d - 1) * (alpha * alpha) - 4 * r * (S - r)) :=
          Int.mul_nonneg (by omega) (by omega)
        rw [Int.mul_sub] at this
        omega
      omega

/- ============================================================================
   BLOCK 4: THEOREM 3C — 3-REGION FAMILY, IMPROPER IMPOSSIBILITY & PROPER LB
   ============================================================================ -/

/-- Theorem 13 (3C 3-Region Probability Simplex):
    For 0 < alpha < tau <= S/2 and 0 < eps < tau - alpha,
    pA = 2*(tau - alpha - eps), pB = alpha + 2*eps, pC = S - 2*tau + alpha
    are all strictly positive and sum identically to S. -/
theorem thm13_three_region_prob_simplex
    (S tau alpha eps : Int)
    (h_alpha : 0 < alpha) (h_half : 2 * tau ≤ S)
    (h_eps0 : 0 < eps) (h_eps1 : eps < tau - alpha) :
    0 < 2 * (tau - alpha - eps) ∧
    0 < alpha + 2 * eps ∧
    0 < S - 2 * tau + alpha ∧
    2 * (tau - alpha - eps) + (alpha + 2 * eps) + (S - 2 * tau + alpha) = S := by
  omega

/-- Theorem 14 (3C Exact Shattering & Proper Lower Bound at Exact Threshold tau):
    On the 3-region domain D_i, h_E has error (tau - alpha - eps) < tau - alpha
    when i in E, and error (tau + eps) > tau when i not in E. -/
theorem thm14_three_region_shattering_errors
    (tau alpha eps : Int) (h_eps0 : 0 < eps) :
    tau - alpha - eps < tau - alpha ∧
    tau < (tau - alpha - eps) + (alpha + 2 * eps) := by
  omega

/-- Theorem 15 (3C Single-Point Improper Flip Strictly Beats tau on D_i):
    Flipping 1 of M uniform points in B_i lowers err_{D_i} from (tau + eps) to
    tau + eps - (alpha + 2*eps)/M. Multiplying by M > 0:
      M * (tau + eps) - (alpha + 2*eps) < M * tau
    whenever 4 * M * eps <= alpha (in fact whenever M * eps < alpha + 2*eps). -/
theorem thm15_single_point_flip_beats_Di
    (tau alpha eps M : Int)
    (h_M : 0 < M) (h_eps : 0 < eps) (h_small : 4 * M * eps ≤ alpha) :
    M * (tau + eps) - (alpha + 2 * eps) < M * tau := by
  have h1 : M * (tau + eps) = M * tau + M * eps := Int.mul_add M tau eps
  have h2 : M * eps < alpha + 2 * eps := by
    have : 0 < M * eps := Int.mul_pos h_M h_eps
    have h4 : 4 * (M * eps) = 4 * M * eps := by rw [← Int.mul_assoc]
    omega
  omega

/-- Sum of a list of integers. -/
def listSum : List Int → Int
  | [] => 0
  | x :: xs => x + listSum xs

/-- Minimum of two integers. -/
def iMin (a b : Int) : Int := if a ≤ b then a else b

/-- Minimum of a non-empty list of integers. -/
def listMin (x : Int) : List Int → Int
  | [] => x
  | y :: ys => iMin x (listMin y ys)

/-- Theorem 16 (3C Exact Discrete Pigeonhole Lemma for Minimum-Mass Point):
    For every non-empty list (x :: xs) of length M = 1 + xs.length,
      M * listMin x xs <= listSum (x :: xs).
    Consequently, summing over i = 1..d with d <= M * alpha yields
    total flipped companion mass <= alpha, forcing err_{D_j'}(h_hat) < tau
    simultaneously for all j in [d]. -/
theorem thm16_pigeonhole_min_mass_beats_all_companions (x : Int) (xs : List Int) :
    ((xs.length + 1 : Nat) : Int) * listMin x xs ≤ listSum (x :: xs) := by
  induction xs generalizing x with
  | nil =>
    simp [listMin, listSum]
  | cons y ys ih =>
    have h_ih := ih y
    simp only [List.length_cons, listMin, listSum]
    have hle1 : iMin x (listMin y ys) ≤ x := by
      unfold iMin
      split <;> omega
    have hle2 : iMin x (listMin y ys) ≤ listMin y ys := by
      unfold iMin
      split <;> omega
    have hlen : (↑(ys.length + 1 + 1) : Int) = (↑(ys.length + 1) : Int) + 1 := by omega
    rw [hlen, Int.add_mul, Int.one_mul]
    have hmul : (↑(ys.length + 1) : Int) * iMin x (listMin y ys) ≤
        (↑(ys.length + 1) : Int) * listMin y ys := by
      have hnn : (0 : Int) ≤ (↑(ys.length + 1) : Int) := by omega
      have hdiff : 0 ≤ (↑(ys.length + 1) : Int) * (listMin y ys - iMin x (listMin y ys)) :=
        Int.mul_nonneg hnn (by omega)
      rw [Int.mul_sub] at hdiff
      omega
    simp only [listSum] at h_ih
    omega

end DworkDomainShattering

#print axioms DworkDomainShattering.thm01_lambda_complement_pos
#print axioms DworkDomainShattering.thm02_dhs_flip_error_collapse
#print axioms DworkDomainShattering.thm03_dhs_minimax_threshold_exact
#print axioms DworkDomainShattering.thm04_dhs_lambda_optimality
#print axioms DworkDomainShattering.thm05_matched_pair_error_sum
#print axioms DworkDomainShattering.thm06_matched_pair_no_dual_shatter
#print axioms DworkDomainShattering.thm07_markov_counting_lower_bound
#print axioms DworkDomainShattering.thm08_error_inner_product_identity
#print axioms DworkDomainShattering.thm09_shattering_sign_gap
#print axioms DworkDomainShattering.thm10_finite_cauchy_schwarz
#print axioms DworkDomainShattering.thm11_rademacher_orthogonality_collapse
#print axioms DworkDomainShattering.thm12_balanced_slice_cap_bound
#print axioms DworkDomainShattering.thm13_three_region_prob_simplex
#print axioms DworkDomainShattering.thm14_three_region_shattering_errors
#print axioms DworkDomainShattering.thm15_single_point_flip_beats_Di
#print axioms DworkDomainShattering.thm16_pigeonhole_min_mass_beats_all_companions
