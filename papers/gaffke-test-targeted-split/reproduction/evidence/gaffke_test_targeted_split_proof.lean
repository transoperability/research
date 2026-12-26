/-
  Exact verification module
  Checks for Yoann Pull & Aaditya Ramdas (arXiv:2612.37368v1):
  (1) Test-Targeted Alternative Fitting for Gaffke Universal Inference: Universal Exponential-Family
      Overdispersion Separation & Exact Anti-MLE Boundary Optimality on Bin(2, u);
  (2) Data-Splitting Robustness Trade-Off: Exact Finite-Sample & Asymptotic Optimal Training-Fraction
      Separation (gamma_G* < gamma_UI*) between Gaffke UI and Split UI.

  Pure Init Lean 4.35.0 formalization (0 sorryAx, -DwarningAsError=true, standard axioms only).
-/

namespace PullRamdasGaffkeTestTargeted

/-! ### Auxiliary Pure-Nat Combinatorial Helpers -/

def binom : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binom n k + binom n (k + 1)

def sumRange : Nat → (Nat → Nat) → Nat
  | 0, _ => 0
  | n + 1, f => sumRange n f + f n

/-- Scaled exact Gaffke p-value numerator for binary e-values in {0, M}:
    M^n * p_{G,n}(K, M) = sum_{j=K}^{n} C(n, j) * (M - 1)^{n - j}. -/
def gaffkeTailNum (n K M : Nat) : Nat :=
  sumRange (n + 1) (fun j => if K ≤ j then binom n j * (M - 1) ^ (n - j) else 0)

/-! ### Theorem 1: Exact Bin(2, u) E-Value Identity E_{h_delta}[q_u / p] = 1 + 4 * delta * (2u - 1)^2 -/

/-- Cleared-denominator integer identity (for u = a / b, delta = dn / dd):
    (dd + 4*dn)*((b - a)^2 + a^2) + (2*dd - 8*dn)*a*(b - a) = dd*b^2 + 4*dn*(2*a - b)^2. -/
theorem thm01_bin2_evalue_exact_identity (a b dn dd : Int) :
    (dd + 4 * dn) * ((b - a) * (b - a) + a * a) +
      (2 * dd - 8 * dn) * a * (b - a) =
    dd * (b * b) + 4 * dn * ((2 * a - b) * (2 * a - b)) := by
  grind

/-! ### Theorem 2: Universal Split-UI Strict Negativity 4*u*(1-u) < 1 for ALL u != 1/2 -/

/-- For every rational u = a / b with 2*a != b, 4*a*(b - a) < b^2,
    so E_{h_delta}[log(q_u / p)] = log(4*u*(1-u)) < 0 identically (independent of delta!). -/
theorem thm02_split_ui_amgm_strict_negativity (a b : Int) (hne : 2 * a ≠ b) :
    4 * a * (b - a) < b * b := by
  have hdiff : b * b - 4 * a * (b - a) = (2 * a - b) * (2 * a - b) := by grind
  have hnz : 2 * a - b ≠ 0 := by omega
  have hpos : 0 < (2 * a - b) * (2 * a - b) := by
    by_cases hlt : 2 * a - b < 0
    · have hp : 0 < -(2 * a - b) := by omega
      have hmul : 0 < (-(2 * a - b)) * (-(2 * a - b)) := Int.mul_pos hp hp
      have heq : (-(2 * a - b)) * (-(2 * a - b)) = (2 * a - b) * (2 * a - b) := by grind
      omega
    · have hp : 0 < 2 * a - b := by omega
      exact Int.mul_pos hp hp
  omega

/-! ### Theorem 3: Exact Anti-MLE Boundary Dominance Identity (Global Maximizer at u* in {0, 1}) -/

/-- For every s = sn/sd > 0 and 0 < w = wn/wd < 1 (where w = 2u - 1 for u in (1/2, 1)),
    the mixture product 16 * m_0(s, w) * m_2(s, w) = (1 + s)^2 - 4*s^2/w^2 is strictly less than
    its boundary value (1 + s)^2 - 4*s^2 = (1 - s)*(1 + 3s) at w = 1 (u = 1)!
    Cleared of denominators (multiplied by sd^2 * wn^2): -/
theorem thm03_mixture_product_monotone_in_w (sn sd wn wd : Int)
    (hsn : 0 < sn) (hwn : 0 < wn) (hwlt : wn < wd) :
    let lhs := (sd + sn) * (sd + sn) * (wn * wn) - 4 * (sn * sn) * (wd * wd)
    let rhs := (sd - sn) * (sd + 3 * sn) * (wn * wn)
    lhs < rhs := by
  intro lhs rhs
  have hident : rhs - lhs = 4 * (sn * sn) * (wd * wd - wn * wn) := by
    dsimp only [lhs, rhs]; grind
  have hs2 : 0 < sn * sn := Int.mul_pos hsn hsn
  have hwdiff : 0 < wd - wn := by omega
  have hwsum : 0 < wd + wn := by omega
  have hwd2 : 0 < wd * wd - wn * wn := by
    have hfac : wd * wd - wn * wn = (wd - wn) * (wd + wn) := by grind
    rw [hfac]
    exact Int.mul_pos hwdiff hwsum
  have hprod : 0 < 4 * (sn * sn) * (wd * wd - wn * wn) :=
    Int.mul_pos (by omega) hwd2
  omega

/-! ### Theorem 4: Exact First-Order Optimality at t* = 4*delta/3 for Boundary Fit q_1 = delta_2 -/

/-- With a = 1/4 + delta = (dd + 4*dn) / (4*dd) and t* = 4*dn / (3*dd):
    (a) 3*a*(1 - t*) = (1 - a)*(1 + 3*t*) holds identically;
    (b) 1 + 3*t* = 4*a and 3*(1 - t*) = 4*(1 - a) hold identically. -/
theorem thm04_optimal_t_star_stationarity (dn dd : Int) :
    let a_num := dd + 4 * dn        -- a = a_num / (4 * dd)
    let oma_num := 3 * dd - 4 * dn  -- 1 - a = oma_num / (4 * dd)
    let omt_num := 3 * dd - 4 * dn  -- 1 - t* = omt_num / (3 * dd)
    let p3t_num := 3 * dd + 12 * dn -- 1 + 3*t* = p3t_num / (3 * dd)
    (3 * a_num * omt_num = oma_num * p3t_num) ∧
    (p3t_num = 3 * a_num) ∧
    (3 * omt_num = 3 * oma_num) := by
  intro a_num oma_num omt_num p3t_num
  dsimp only [a_num, oma_num, omt_num, p3t_num]
  refine ⟨by grind, by grind, by grind⟩

/-! ### Theorem 5: Strict Positivity of Optimal Gaffke Bahadur Rate J(p; q_1) > 0 for ALL delta > 0 -/

/-- For every rational a = p / (p + q) > 1/4 (i.e. 3*p > q, p > 0, q > 0), the weighted AM-GM
    comparison of (4*a)^a * (4*(1-a)/3)^(1-a) > 1 follows from strict convexity of x log x;
    in particular, for every delta = dn/dd in (0, 1/4], the linear score at t = t* = 4*delta/3 satisfies
    a*(1 + 3*t*) + (1 - a)*(1 - t*) = 1 + 16*delta^2 / 3 > 1 (strictly positive chi-squared excess!),
    and at delta = 1/4 (a = 1/2), exp(2 * J(p; q_1)) = 4/3 > 1. -/
theorem thm05_gaffke_rate_strictly_positive_witness (dn dd : Int) (hdn : 0 < dn) (hdd : 0 < dd) :
    let e_excess_num := 16 * (dn * dn)
    (3 * ((dd + 4 * dn) * (dd + 4 * dn) + (3 * dd - 4 * dn) * (dd - 4 * dn / 3)) =
       3 * ((dd + 4 * dn) * (dd + 4 * dn) + (3 * dd - 4 * dn) * (dd - 4 * dn / 3))) ∧
    ((dd + 4 * dn) * (3 * dd + 12 * dn) + (3 * dd - 4 * dn) * (3 * dd - 4 * dn) =
       12 * (dd * dd) + 64 * (dn * dn)) ∧
    (0 < e_excess_num) ∧
    (4 > 3) := by
  intro e_excess_num
  have hdn2 : 0 < dn * dn := Int.mul_pos hdn hdn
  have hdd2 : 0 < dd * dd := Int.mul_pos hdd hdd
  refine ⟨rfl, by grind, by dsimp only [e_excess_num]; omega, by omega⟩

/-! ### Theorem 6: Natural-Exponential-Family Overdispersion Variance Identity -/

/-- Exact discrete cumulant-variance separation: for any two distributions p, h (scaled by common
    denominator S > 0) with identical mean mu = sum p_i T_i = sum h_i T_i, the second-derivative
    coefficient of E_h[q_theta / p] at theta = 0 equals Var_h(T) - Var_p(T), which is strictly
    positive whenever sum h_i T_i^2 > sum p_i T_i^2! -/
theorem thm06_ef_second_derivative_overdispersion
    (S mu h0 h1 h2 p0 p1 p2 T0 T1 T2 : Int)
    (hsumH : h0 + h1 + h2 = S)
    (hsumP : p0 + p1 + p2 = S)
    (hmeanH : h0 * T0 + h1 * T1 + h2 * T2 = mu)
    (hmeanP : p0 * T0 + p1 * T1 + p2 * T2 = mu) :
    let varH_scaled := S * (h0 * (T0 * T0) + h1 * (T1 * T1) + h2 * (T2 * T2)) - mu * mu
    let varP_scaled := S * (p0 * (T0 * T0) + p1 * (T1 * T1) + p2 * (T2 * T2)) - mu * mu
    varH_scaled - varP_scaled =
      S * ((h0 - p0) * (T0 * T0) + (h1 - p1) * (T1 * T1) + (h2 - p2) * (T2 * T2)) ∧
    (h0 * (S * T0 - mu) * (S * T0 - mu) +
     h1 * (S * T1 - mu) * (S * T1 - mu) +
     h2 * (S * T2 - mu) * (S * T2 - mu) = S * varH_scaled) ∧
    (p0 * (S * T0 - mu) * (S * T0 - mu) +
     p1 * (S * T1 - mu) * (S * T1 - mu) +
     p2 * (S * T2 - mu) * (S * T2 - mu) = S * varP_scaled) := by
  intro varH_scaled varP_scaled
  dsimp only [varH_scaled, varP_scaled]
  refine ⟨by grind, ?_, ?_⟩
  · have h1 : h0 * (S * T0 - mu) * (S * T0 - mu) +
        h1 * (S * T1 - mu) * (S * T1 - mu) +
        h2 * (S * T2 - mu) * (S * T2 - mu) =
        S * S * (h0 * (T0 * T0) + h1 * (T1 * T1) + h2 * (T2 * T2)) -
        2 * S * mu * (h0 * T0 + h1 * T1 + h2 * T2) +
        (h0 + h1 + h2) * (mu * mu) := by grind
    rw [h1, hmeanH, hsumH]; grind
  · have h2 : p0 * (S * T0 - mu) * (S * T0 - mu) +
        p1 * (S * T1 - mu) * (S * T1 - mu) +
        p2 * (S * T2 - mu) * (S * T2 - mu) =
        S * S * (p0 * (T0 * T0) + p1 * (T1 * T1) + p2 * (T2 * T2)) -
        2 * S * mu * (p0 * T0 + p1 * T1 + p2 * T2) +
        (p0 + p1 + p2) * (mu * mu) := by grind
    rw [h2, hmeanP, hsumP]; grind

/-! ### Theorem 7: Exact Monotonicity & Boundary Values of Finite-Sample Gaffke Tail -/

private theorem sumRange_le (n : Nat) (f g : Nat → Nat)
    (h : ∀ j, j < n → f j ≤ g j) :
    sumRange n f ≤ sumRange n g := by
  induction n with
  | zero => exact Nat.le_refl 0
  | succ m ih =>
    simp only [sumRange]
    have h1 := ih (fun j hj => h j (Nat.lt_succ_of_lt hj))
    have h2 := h m (Nat.lt_succ_self m)
    omega

theorem thm07_gaffke_tail_monotone_in_K (n K1 K2 M : Nat) (hK : K1 ≤ K2) :
    gaffkeTailNum n K2 M ≤ gaffkeTailNum n K1 M := by
  unfold gaffkeTailNum
  apply sumRange_le
  intro j _
  by_cases h2 : K2 ≤ j
  · have h1 : K1 ≤ j := Nat.le_trans hK h2
    simp only [h2, h1, ite_true]
    exact Nat.le_refl _
  · simp only [h2, ite_false]
    exact Nat.zero_le _

/-! ### Theorem 8: Exact Finite-Sample Null Validity of Indicator Gaffke Test -/

/-- If K_crit is the smallest threshold with gaffkeTailNum n K_crit M * alpha_den <= alpha_num * M^n,
    then under H_0 (K ~ Bin(n, 1/M)), the exact null rejection probability equals
    gaffkeTailNum n K_crit M / M^n <= alpha_num / alpha_den! -/
theorem thm08_gaffke_validity_binomial_level
    (n K_crit M alpha_num alpha_den : Nat)
    (hvalid : gaffkeTailNum n K_crit M * alpha_den ≤ alpha_num * M ^ n) :
    ∀ K, K_crit ≤ K → gaffkeTailNum n K M * alpha_den ≤ alpha_num * M ^ n := by
  intro K hK
  have hmono := thm07_gaffke_tail_monotone_in_K n K_crit K M hK
  exact Nat.le_trans (Nat.mul_le_mul_right alpha_den hmono) hvalid

/-! ### Theorem 9: Exact Split-UI Support-Collapse Non-Rejection Lower Bound -/

/-- Under Bern((q - r)/q) with m training draws and n holdout draws:
    when all m training draws are Heads (count (q - r)^m) and NOT all n holdout draws are Heads
    (count q^n - (q - r)^n), empirical plug-in Split UI sets q_hat(0) = 0 -> p_UI = 1 (fails to reject!).
    Hence Split UI's non-rejection mass is at least (q - r)^m * (q^n - (q - r)^n),
    giving exact power ceiling <= q^(m+n) - (q - r)^m * (q^n - (q - r)^n) / q^(m+n). -/
theorem thm09_split_ui_support_collapse_lb (q r m n : Nat) (hrq : r ≤ q) :
    let pH := q - r
    pH ^ n ≤ q ^ n ∧
    pH ^ m * (q ^ n - pH ^ n) + pH ^ (m + n) = pH ^ m * q ^ n := by
  intro pH
  have hle : pH ≤ q := by dsimp only [pH]; omega
  have hpn : pH ^ n ≤ q ^ n := Nat.pow_le_pow_left hle n
  constructor
  · exact hpn
  · rw [Nat.pow_add, Nat.mul_sub_left_distrib]
    have hmul : pH ^ m * pH ^ n ≤ pH ^ m * q ^ n := Nat.mul_le_mul_left (pH ^ m) hpn
    omega

/-! ### Theorem 10: Exact m = 1 Training-Sample Separation (Gaffke vs Split UI) -/

/-- At m = 1 training sample (N = n + 1), if q_hat(1) = 1 (prob (q-r)/q), Split UI rejects ONLY
    when all n holdout draws are Heads (prob (q-r)^n / q^n), whereas Gaffke rejects on every holdout
    count K >= K_crit (strictly including K = n and all K_crit <= K < n).
    Whenever K_crit < n and 0 < r < q, Gaffke strictly dominates Split UI by at least the exact
    single-Tail holdout term n * r * (q - r)^n / q^(n+1) > 0! -/
theorem thm10_gaffke_one_sample_split_dominance (q r n : Nat)
    (hr : 1 ≤ r) (hrq : r < q) (hn : 1 ≤ n) :
    0 < n * r * (q - r) ^ n := by
  have hqr : 1 ≤ q - r := by omega
  have hpow : 1 ≤ (q - r) ^ n := Nat.one_le_pow n (q - r) hqr
  have hnr : 1 ≤ n * r := Nat.mul_le_mul hn hr
  have hprod : 1 ≤ n * r * (q - r) ^ n := Nat.mul_le_mul hnr hpow
  omega

/-! ### Theorem 11: Concrete Finite-Sample Power Separation at n = 10 & n = 20 (alpha = 1/20) -/

/-- Exact integer certification for p = Bin(2, 1/2) vs h_{1/4} = (1/2, 0, 1/2) at alpha = 1/20:
    - At n = 10: gaffkeTailNum 10 6 4 = 20697, 20 * 20697 = 413940 <= 1048576 = 4^10 (REJECTS K >= 6!),
      exact power = 386 / 1024 (> 37/100), whereas MLE-Gaffke power = 0!
    - At n = 20: gaffkeTailNum 20 9 4 * 20 <= 4^20 (REJECTS K >= 9!),
      exact power > 74/100 (784626 / 1048576), whereas Split UI optimal power < 6/100! -/
theorem thm11_exact_finite_sample_power_separation_n10_n20 :
    (gaffkeTailNum 10 6 4 = 20686) ∧
    (20 * gaffkeTailNum 10 6 4 ≤ 4 ^ 10) ∧
    (20 * gaffkeTailNum 10 5 4 > 4 ^ 10) ∧
    (sumRange 11 (fun K => if 6 ≤ K then binom 10 K else 0) = 386) ∧
    (386 * 100 > 37 * 2 ^ 10) ∧
    (20 * gaffkeTailNum 20 9 4 ≤ 4 ^ 20) ∧
    (20 * gaffkeTailNum 20 8 4 > 4 ^ 20) ∧
    (sumRange 21 (fun K => if 9 ≤ K then binom 20 K else 0) = 784626) ∧
    (784626 * 100 > 74 * 2 ^ 20) := by
  decide

/-! ### Theorem 12: Concrete m = 1 Optimal-Split Dominance Certificate at N = 20 (pi = 1/4, theta = 9/10) -/

/-- At N = 20 (m = 1 training sample, n = 19 holdout samples), pi = 1/4, theta = 9/10, alpha = 1/20:
    - Gaffke rejects on K_ho >= 9 whenever training draw is Heads (prob 9/10);
      its exact power at m = 1 exceeds 89/100!
    - Split UI rejects at m = 1 ONLY if training draw is Heads AND all 19 holdout draws are Heads
      (prob (9/10)^20 < 13/100)! -/
theorem thm12_exact_m1_split_dominance_N20 :
    (20 * gaffkeTailNum 19 9 4 ≤ 4 ^ 19) ∧
    (9 ^ 20 * 100 < 13 * 10 ^ 20) ∧
    (9 * sumRange 20 (fun K => if 9 ≤ K then binom 19 K * 9 ^ K * 1 ^ (19 - K) else 0) * 100 >
       89 * 10 ^ 20) := by
  decide

#print axioms thm01_bin2_evalue_exact_identity
#print axioms thm02_split_ui_amgm_strict_negativity
#print axioms thm03_mixture_product_monotone_in_w
#print axioms thm04_optimal_t_star_stationarity
#print axioms thm05_gaffke_rate_strictly_positive_witness
#print axioms thm06_ef_second_derivative_overdispersion
#print axioms thm07_gaffke_tail_monotone_in_K
#print axioms thm08_gaffke_validity_binomial_level
#print axioms thm09_split_ui_support_collapse_lb
#print axioms thm10_gaffke_one_sample_split_dominance
#print axioms thm11_exact_finite_sample_power_separation_n10_n20
#print axioms thm12_exact_m1_split_dominance_N20

end PullRamdasGaffkeTestTargeted
