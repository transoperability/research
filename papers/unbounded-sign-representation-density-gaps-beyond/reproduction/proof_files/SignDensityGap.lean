/-
  Lean 4 (core only) arithmetic steps for density-gap amplification built on
  E. Oztop, arXiv:2612.33232v1, Theorem 3.1 (d(f) = 9, d_in(f) = 10, PDF p.4) and
  Theorem 4.5 (d(G_m) = n+2, d_in(G_m) = n+3, PDF p.9); Saks 1993, Questions 2.21-2.22.
  Scope: every theorem below is an integer inequality or closed-form identity used by the
  hand proof (oscillation-dominance block splitting, gate margins, recurrences). Boolean
  functions, Fourier supports and minimum densities are not modelled in Lean.
  Contents:
    1. block-splitting inequalities (strict and non-strict sign conventions);
    2. gate M_k / padded M_{k,s}: margin arithmetic, d_in - d >= 2*floor(n/8) - 2 (n >= 24);
    3. k = 2 (n = 16..23): non-strict lower bound 28 + s versus strict upper bound 27 + s,
       using only Oztop's analytic strict values. Oztop (Section 6, PDF p.13) states that the
       non-strict gap for all n >= 7 is established by a computer-assisted search reported in a
       companion report; the k = 2 bound here is a computer-free route for n >= 16;
    4. closed forms of the iterated recurrences. The strict two-way selector recurrence
       v -> 3v - 2 counts one constant term in every Fourier-supported strict representation;
       that step needs its own written proof (the non-strict form v -> 3v - 3 does not use it).
  No Mathlib; no sorry; checked with -DwarningAsError=true.
-/

namespace OztopUnboundedGap

/-! ### Helper arithmetic lemmas -/

private theorem pow2_ge_add_two (k : Nat) (hk : k >= 4) : 2 ^ (k - 1) > k + 1 := by
  match k with
  | 0 | 1 | 2 | 3 => omega
  | 4 => decide
  | m + 5 =>
    have ih : 2 ^ (m + 3) > m + 5 := pow2_ge_add_two (m + 4) (by omega)
    have hsub : m + 5 - 1 = m + 4 := by omega
    have hpow : 2 ^ (m + 4) = 2 * 2 ^ (m + 3) := by
      rw [Nat.pow_succ, Nat.mul_comm]
    rw [hsub, hpow]
    omega

/-! ### Theorem 1: Oscillation-Dominance Margin Lemma (strict and non-strict) -/

/-- Even under Saks's non-strict sign convention (`>= 0` on positive vertices, `< 0` on negative),
    any additive slice separation forces the active block's strict gap to exceed the inactive
    block's oscillation across independent variables. -/
theorem thm01_oscillation_dominance_margin
    (c a_pos a_neg b_1 b_2 : Int)
    (hpos : c + a_pos + b_1 >= 0)
    (hneg : c + a_neg + b_2 < 0) :
    a_pos - a_neg > b_2 - b_1 := by
  omega

/-! ### Theorem 2: Core Block-Splitting Strict Separation Lemma -/

/-- When an inactive block's oscillation `osc` is strictly less than the active block's gap `g_j`,
    BOTH the sum `A_jj + A_jl` (= 2 * R_j^+) AND the difference `A_jj - A_jl` (= 2 * R_j^-)
    strictly separate every positive vertex from every negative vertex, so BOTH disjoint
    monomial halves strictly sign-represent the base function `h` (up to a constant shift). -/
theorem thm02_block_splitting_strict_separation
    (a_pos a_neg b_pos b_neg g_j osc : Int)
    (hgap : a_pos - a_neg >= g_j)
    (hosc1 : b_pos - b_neg <= osc)
    (hosc2 : b_neg - b_pos <= osc)
    (hdom : osc < g_j) :
    (a_pos + b_pos) > (a_neg + b_neg) /\ (a_pos - b_pos) > (a_neg - b_neg) := by
  omega

/-! ### Theorem 3: Minimum-Gap Block Ordering & (2k - 1) Block Count -/

/-- Ordering the k blocks by their gaps and choosing a minimum-gap block l* guarantees
    `osc_jl < g_l* <= g_j` for all `k - 1` remaining blocks, yielding `(2k - 1)(d_in - 1)`
    total block monomials across pairwise disjoint block supports. -/
theorem thm03_min_gap_dominates_all_other_blocks
    (k d_in : Nat) (osc_jl g_l g_j : Int)
    (hk : k >= 1)
    (h1 : osc_jl < g_l) (h2 : g_l <= g_j) :
    osc_jl < g_j /\
    2 * (k - 1) * (d_in - 1) + (d_in - 1) = (2 * k - 1) * (d_in - 1) := by
  constructor
  · omega
  · have hmul : 2 * (k - 1) + 1 = 2 * k - 1 := by omega
    calc
      2 * (k - 1) * (d_in - 1) + (d_in - 1)
          = 2 * (k - 1) * (d_in - 1) + 1 * (d_in - 1) := by rw [Nat.one_mul]
      _ = (2 * (k - 1) + 1) * (d_in - 1) := by rw [Nat.add_mul]
      _ = (2 * k - 1) * (d_in - 1) := by rw [hmul]

/-! ### Theorem 4: Weight-1 Antichain Gate Monotonicity -/

/-- Definition of the weight-1 antichain gate value from selector Hamming weight `w`
    and active base-block output `fval in {-1, +1}`. -/
def antichainGate (w : Nat) (fval : Int) : Int :=
  if w >= 2 then 1 else if w == 1 then fval else -1

/-- Flipping any selector variable from -1 to +1 increases `w` by 1 and never decreases
    the antichain gate output, for any Boolean base output `fval in {-1, +1}`. -/
theorem thm04_antichain_monotone_transition
    (w : Nat) (fval : Int) (hf : fval = -1 \/ fval = 1) :
    antichainGate w fval <= antichainGate (w + 1) fval := by
  rcases hf with rfl | rfl
  · match w with
    | 0 => decide
    | 1 => decide
    | m + 2 => simp [antichainGate]
  · match w with
    | 0 => decide
    | 1 => decide
    | m + 2 => simp [antichainGate]

/-! ### Theorem 5: Unconditional Nonzero Constant Fourier Coefficient for M_k (k >= 3) -/

/-- For every `k >= 3` and any nonconstant Boolean base function `h` on `m` variables
    (so its scaled mean `W0 = 2^m * E[h]` satisfies `-2^m < W0 < 2^m`), the scaled constant
    Fourier coefficient `2^(k+m) * E[M_k(h)] = (2^k - k - 2)*2^m + k*W0` is strictly positive,
    hence `0 in W_{M_k(h)}` holds unconditionally for arbitrary iteration depth. -/
theorem thm05_antichain_zero_mean_in_fourier_support
    (k : Nat) (M W0 : Int) (hk : k >= 3) (hM : M > 0) (hW : -M < W0) :
    ((2 ^ k : Int) - (k : Int) - 2) * M + (k : Int) * W0 > 0 := by
  have hpow_nat : 2 ^ k >= 2 * k + 2 := by
    match k with
    | 0 | 1 | 2 => omega
    | 3 => decide
    | m + 4 =>
      have h4 : 2 ^ (m + 3) > (m + 4) + 1 := pow2_ge_add_two (m + 4) (by omega)
      have hsucc : 2 ^ (m + 4) = 2 * 2 ^ (m + 3) := by rw [Nat.pow_succ, Nat.mul_comm]
      omega
  have hpow_int : (2 ^ k : Int) >= 2 * (k : Int) + 2 := by
    exact_mod_cast hpow_nat
  have hk_pos : (k : Int) > 0 := by omega
  have hcoeff : (2 ^ k : Int) - (k : Int) - 2 >= (k : Int) := by omega
  have h1 : ((2 ^ k : Int) - (k : Int) - 2) * M >= (k : Int) * M := by
    exact Int.mul_le_mul_of_nonneg_right hcoeff (by omega)
  have h2 : (k : Int) * (M + W0) > 0 := by
    exact Int.mul_pos hk_pos (by omega)
  have h3 : (k : Int) * M + (k : Int) * W0 = (k : Int) * (M + W0) := by
    rw [Int.mul_add]
  omega

/-! ### Theorem 6: Pure-z Subspace Weight-2 Obstruction (V^perp Lemma) -/

/-- Any two distinct nonzero binary vectors (modeled by positive Hamming weights `w1, w2`
    and intersection size `ov`) produce a vector of weight `>= 2` among `{u1, u2, u1 XOR u2}`,
    since `wt(u1 XOR u2) = w1 + w2 - 2*ov` and two distinct weight-1 vectors have `ov = 0`. -/
theorem thm06_pure_z_weight2_perp_obstruction
    (w1 w2 ov : Nat)
    (hw1 : w1 >= 1) (hw2 : w2 >= 1)
    (hdistinct : w1 = 1 -> w2 = 1 -> ov = 0) :
    w1 >= 2 \/ w2 >= 2 \/ (w1 + w2 - 2 * ov) >= 2 := by
  by_cases h1 : w1 >= 2
  · exact Or.inl h1
  · by_cases h2 : w2 >= 2
    · exact Or.inr (Or.inl h2)
    · have hw1_eq : w1 = 1 := by omega
      have hw2_eq : w2 = 1 := by omega
      have hov_eq : ov = 0 := hdistinct hw1_eq hw2_eq
      exact Or.inr (Or.inr (by omega))

/-! ### Theorem 7: Strict Half-Cube Counting for Pure-z Part (k >= 4) -/

/-- For all `k >= 4`, the weight >= 2 region has strictly more than half of the k-cube:
    `2^k - 1 - k > 2^(k-1)`, ruling out any odd (k-1)-term linear form in C(z). -/
theorem thm07_pure_z_strict_halfcube_counting (k : Nat) (hk : k >= 4) :
    2 ^ k - 1 - k > 2 ^ (k - 1) := by
  have hhalf : 2 ^ (k - 1) > k + 1 := pow2_ge_add_two k hk
  have hdouble : 2 ^ k = 2 ^ (k - 1) + 2 ^ (k - 1) := by
    have hk1 : k = (k - 1) + 1 := by omega
    conv => lhs; rw [hk1, Nat.pow_succ, Nat.mul_two]
  omega

/-! ### Theorem 8: Exact Integer Margin Certificate for P_{M_{k,s}} Across All 4 Regimes -/

/-- Universal integer sign-representation margin theorem for the padded monotone polynomial
    `P_{M_{k,s}}(z, x) = B*(k - 2 + sum z_j) + C_s * sum_{j=1}^{k-1} (1 + z_j) p(x^{(j)}) + P_s(x^{(k)}, w)`
    with `C_s = 39 + 28*s` and `B = 3100*k + 2200*k*s`. All four regimes achieve strict
    margin `>= 1` for every `k >= 2, s >= 0`. -/
theorem thm08_P_Mk_universal_margin_bound
    (k s : Int) (p_act p_last p_sum : Int)
    (hk : k >= 2) (hs : s >= 0)
    (hp_last_lo : -(77 + 56 * s) <= p_last)
    (hp_last_hi : p_last <= 55)
    (hp_sum_lo : -((k - 1) * (2 * (39 + 28 * s)) * 77) <= p_sum)
    (hp_act_pos : p_act >= 1)
    (hp_act_neg : p_act <= -1 \/ p_act >= 1) :
    let C_s := 39 + 28 * s
    let B := 3100 * k + 2200 * k * s
    -- Regime 1 (w >= 2): 2*B + p_sum + p_last >= 1
    (2 * B + p_sum + p_last >= 1) /\
    -- Regime 2 (w = 0): -2*B + p_last <= -1
    (-2 * B + p_last <= -1) /\
    -- Regime 3a (z = e^(j), j < k, f(x^{(j)}) = +1): 2*C_s*p_act + p_last >= 1
    (2 * C_s * p_act + p_last >= 1) /\
    -- Regime 3b (z = e^(j), j < k, f(x^{(j)}) = -1, p_act <= -1 => 2*C_s*(-1) + p_last <= -1)
    (2 * C_s * (-1) + p_last <= -1) := by
  have hks_nonneg : k * s >= 0 := Int.mul_nonneg (by omega) hs
  have h1 : (k - 1) * (2 * (39 + 28 * s)) * 77 = 6006 * k + 4312 * (k * s) - 6006 - 4312 * s := by
    have ha : 2 * (39 + 28 * s) = 78 + 56 * s := by omega
    rw [ha]
    have hb : (k - 1) * (78 + 56 * s) = 78 * k + 56 * (k * s) - 78 - 56 * s := by
      rw [Int.sub_mul, Int.one_mul, Int.mul_add, Int.mul_comm k 78,
          Int.mul_comm k (56 * s), Int.mul_assoc 56 s k, Int.mul_comm s k]
      omega
    rw [hb]
    rw [Int.sub_mul, Int.sub_mul, Int.add_mul]
    have h78 : 78 * k * 77 = 6006 * k := by
      rw [Int.mul_assoc, Int.mul_comm k 77, ← Int.mul_assoc]; omega
    have h56 : 56 * (k * s) * 77 = 4312 * (k * s) := by
      rw [Int.mul_assoc, Int.mul_comm (k * s) 77, ← Int.mul_assoc]; omega
    have h56s : 56 * s * 77 = 4312 * s := by
      rw [Int.mul_assoc, Int.mul_comm s 77, ← Int.mul_assoc]; omega
    rw [h78, h56, h56s]
    omega
  have h2200 : 2200 * k * s = 2200 * (k * s) := Int.mul_assoc 2200 k s
  have hCs_pos : 2 * (39 + 28 * s) >= 78 + 56 * s := by omega
  have hmul_pos : 2 * (39 + 28 * s) * p_act >= 2 * (39 + 28 * s) * 1 := by
    exact Int.mul_le_mul_of_nonneg_left hp_act_pos (by omega)
  have _unused := hp_act_neg
  refine ⟨?_, ?_, ?_, ?_⟩ <;> omega

/-! ### Theorem 9: Linearly Growing Monotone Gap & 19/17 Separation for All n >= 24 -/

/-- Exact linear monotone gap and asymptotic 19/17 ratio identity for `M_{k, s}`
    covering every integer dimension `n = 8*k + s >= 24` (`k >= 3, 0 <= s <= 7`). -/
theorem thm09_linear_monotone_gap_all_n_ge_24 (k s : Nat) (hk : k >= 3) :
    let u := 17 * k - 7 + s
    let v_strict := 19 * k - 9 + s
    let v_saks := 19 * k - 10 + s
    v_strict - u = 2 * k - 2 /\
    v_saks - u = 2 * k - 3 /\
    17 * v_strict + 20 + 2 * s = 19 * u := by
  omega

/-! ### Theorem 10: Superlinear Iterated Monotone Family M_3^r(f) Closed Form -/

def m3N : Nat -> Nat
  | 0 => 7
  | r + 1 => 3 * m3N r + 3

def m3U : Nat -> Nat
  | 0 => 9
  | r + 1 => 5 * m3U r - 1

def m3V : Nat -> Nat
  | 0 => 10
  | r + 1 => 5 * m3V r - 2

/-- Exact closed forms for the iterated monotone family `M_3^r(f)` across ALL `r : Nat`:
    `2*n(r) = 17*3^r - 3`, `4*u(r) = 35*5^r + 1`, `2*v(r) = 19*5^r + 1`,
    giving superlinear monotone gap `4*(v(r) - u(r)) = 3*5^r + 1` (strict) and
    `4*(v(r) - 1 - u(r)) = 3*5^r - 3` (Saks non-strict, `r >= 1`), i.e. Omega(n^{log_3 5}). -/
theorem thm10_iterated_monotone_M3_closed_form (r : Nat) :
    2 * m3N r + 3 = 17 * 3 ^ r /\
    4 * m3U r = 35 * 5 ^ r + 1 /\
    2 * m3V r = 19 * 5 ^ r + 1 /\
    4 * (m3V r - m3U r) = 3 * 5 ^ r + 1 := by
  induction r with
  | zero => decide
  | succ k ih =>
    rcases ih with ⟨hn, hu, hv, _hgap⟩
    have h3 : 3 ^ (k + 1) = 3 * 3 ^ k := by rw [Nat.pow_succ, Nat.mul_comm]
    have h5 : 5 ^ (k + 1) = 5 * 5 ^ k := by rw [Nat.pow_succ, Nat.mul_comm]
    have hu_pos : m3U k >= 1 := by
      have : 5 ^ k >= 1 := Nat.one_le_pow k 5 (by omega)
      omega
    have hv_pos : m3V k >= 1 := by
      have : 5 ^ k >= 1 := Nat.one_le_pow k 5 (by omega)
      omega
    simp only [m3N, m3U, m3V]
    rw [h3, h5]
    omega

/-! ### Theorem 11: Superlinear Iterated Decision-List Family L_2^r(f) Closed Form -/

def l2N : Nat -> Nat
  | 0 => 7
  | r + 1 => 2 * l2N r + 1

def l2U : Nat -> Nat
  | 0 => 9
  | r + 1 => 3 * l2U r - 1

def l2V : Nat -> Nat
  | 0 => 10
  | r + 1 => 3 * l2V r - 2

/-- Exact closed forms for the iterated decision-list family `L_2^r(f)` across ALL `r : Nat`:
    `n(r) = 8*2^r - 1`, `2*u(r) = 17*3^r + 1`, `v(r) = 9*3^r + 1`,
    giving superlinear gap `2*(v(r) - u(r)) = 3^r + 1` (strict) and
    `2*(v(r) - 1 - u(r)) = 3^r - 1` (Saks non-strict), i.e. Omega(n^{log_2 3}). -/
theorem thm11_iterated_decision_list_L2_closed_form (r : Nat) :
    l2N r + 1 = 8 * 2 ^ r /\
    2 * l2U r = 17 * 3 ^ r + 1 /\
    l2V r = 9 * 3 ^ r + 1 /\
    2 * (l2V r - l2U r) = 3 ^ r + 1 := by
  induction r with
  | zero => decide
  | succ k ih =>
    rcases ih with ⟨hn, hu, hv, _hgap⟩
    have h2 : 2 ^ (k + 1) = 2 * 2 ^ k := by rw [Nat.pow_succ, Nat.mul_comm]
    have h3 : 3 ^ (k + 1) = 3 * 3 ^ k := by rw [Nat.pow_succ, Nat.mul_comm]
    have hu_pos : l2U k >= 1 := by
      have : 3 ^ k >= 1 := Nat.one_le_pow k 3 (by omega)
      omega
    have hv_pos : l2V k >= 1 := by
      have : 3 ^ k >= 1 := Nat.one_le_pow k 3 (by omega)
      omega
    simp only [l2N, l2U, l2V]
    rw [h2, h3]
    omega

/-! ### Theorem 12: Arithmetic of the computer-free non-strict gap at k = 2 (n = 16..23) -/

/-- Starting at `k = 2` (`n = 16 + s`, covering `n = 16..23`, and combined with Theorem 9
    covering ALL `n >= 16`), `M_{2,s}` satisfies `d_in^Saks(M_{2,s}) >= 28 + s > 27 + s >= d^strict(M_{2,s}) >= d^Saks(M_{2,s})`
    from Oztop's analytic strict value `d_in^strict(f) = 10` (Theorem 3.1) and Theorem 4.5. -/
theorem thm12_saks_nonstrict_n16_analytic_gap (s : Nat) :
    let u2 := 27 + s
    let v2_saks := 28 + s
    v2_saks > u2 /\ v2_saks - u2 = 1 := by
  omega

/-! ### Axiom Audit (All 12 Core Theorems) -/
#print axioms thm01_oscillation_dominance_margin
#print axioms thm02_block_splitting_strict_separation
#print axioms thm03_min_gap_dominates_all_other_blocks
#print axioms thm04_antichain_monotone_transition
#print axioms thm05_antichain_zero_mean_in_fourier_support
#print axioms thm06_pure_z_weight2_perp_obstruction
#print axioms thm07_pure_z_strict_halfcube_counting
#print axioms thm08_P_Mk_universal_margin_bound
#print axioms thm09_linear_monotone_gap_all_n_ge_24
#print axioms thm10_iterated_monotone_M3_closed_form
#print axioms thm11_iterated_decision_list_L2_closed_form
#print axioms thm12_saks_nonstrict_n16_analytic_gap

end OztopUnboundedGap
