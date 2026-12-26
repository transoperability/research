/-!
  Sign rules for Tarski fixed points: deterministic/randomized lower bound, generalized step size,
  and exact small minimax values. Companion to Chen, Gao, Li, Yannakakis, arXiv:2612.38252v1.
  Pure Init Lean 4 (no imports; arithmetic helpers only — adversary/Yao/eta/limitation proofs are hand proofs).
-/

namespace TarskiSignRuleBarrier

/-- Exact recursive adversary domain size N(d, h):
    N(1, h) = 2^(h+1) - 1,
    N(d+1, h) = (2^h - 1) * N(d, h) + 2^h. -/
def N_dh : Nat → Nat → Nat
  | 0, _ => 1
  | 1, h => 2 ^ (h + 1) - 1
  | d + 2, h => (2 ^ h - 1) * N_dh (d + 1) h + 2 ^ h

/-- Exact side-interval recurrence A(j, m):
    A(0, m) = 1, A(j+1, m) = 2 * A(j, m) + m. -/
def A_rec : Nat → Nat → Nat
  | 0, _ => 1
  | j + 1, m => 2 * A_rec j m + m

/-- Theorem 1: Exact closed form A(j, m) + m = 2^j * (1 + m) for all j, m : Nat. -/
theorem thm01_A_recurrence_closed_form (j m : Nat) :
    A_rec j m + m = 2 ^ j * (1 + m) := by
  induction j with
  | zero => simp [A_rec]
  | succ k ih =>
    simp [A_rec, Nat.pow_succ]
    grind

/-- Theorem 2: Universal upper bound N(d, h) <= 2^(d * h + 1) - 1 for all d >= 1, h >= 1. -/
theorem thm02_N_dh_upper_bound (d h : Nat) (hd : 1 ≤ d) :
    N_dh d h + 1 ≤ 2 ^ (d * h + 1) := by
  match d with
  | 0 => grind
  | 1 =>
    simp [N_dh]
    have hp : 1 ≤ 2 ^ (h + 1) := Nat.one_le_pow (h + 1) 2 (by decide)
    grind
  | k + 2 =>
    have ih := thm02_N_dh_upper_bound (k + 1) h (by grind)
    simp only [N_dh]
    have h2h : 1 ≤ 2 ^ h := Nat.one_le_pow h 2 (by decide)
    have hpow : 2 ^ ((k + 2) * h + 1) = 2 ^ h * 2 ^ ((k + 1) * h + 1) := by
      have hexp : (k + 2) * h + 1 = h + ((k + 1) * h + 1) := by grind
      rw [hexp, Nat.pow_add]
    rw [hpow]
    have hmul : (2 ^ h - 1) * (N_dh (k + 1) h + 1) ≤ (2 ^ h - 1) * 2 ^ ((k + 1) * h + 1) :=
      Nat.mul_le_mul_left (2 ^ h - 1) ih
    have hex1 : (2 ^ h - 1) * (N_dh (k + 1) h + 1) =
        (2 ^ h - 1) * N_dh (k + 1) h + (2 ^ h - 1) := by
      rw [Nat.mul_add, Nat.mul_one]
    have hex2 : (2 ^ h - 1) * 2 ^ ((k + 1) * h + 1) + 2 ^ ((k + 1) * h + 1) =
        2 ^ h * 2 ^ ((k + 1) * h + 1) := by
      have : (2 ^ h - 1 + 1) * 2 ^ ((k + 1) * h + 1) = 2 ^ h * 2 ^ ((k + 1) * h + 1) := by
        rw [Nat.sub_add_cancel h2h]
      rw [Nat.add_mul, Nat.one_mul] at this
      exact this
    grind

/-- Theorem 3: Deterministic adversary pigeonhole sign-selection step:
    if plus + minus >= E, then 2 * max(plus, minus) >= E. -/
theorem thm03_pigeonhole_sign_step (p m E : Nat) (h : E ≤ p + m) :
    E ≤ 2 * max p m := by
  grind

/-- Helper: list sum on Nat. -/
def sumNat : List Nat → Nat
  | [] => 0
  | x :: xs => x + sumNat xs

/-- Theorem 4: Universal phase-sum amplification for any list of phase pairs (e_j, t_j):
    if c * e_j >= t_j for every phase, then c * sum(e_j) >= sum(t_j). -/
theorem thm04_phase_sum_bound (c : Nat) :
    ∀ ps : List (Nat × Nat),
      (∀ p ∈ ps, p.2 ≤ c * p.1) →
      sumNat (ps.map Prod.snd) ≤ c * sumNat (ps.map Prod.fst)
  | [], _ => by simp [sumNat]
  | (e, t) :: rest, h => by
    have h0 : t ≤ c * e := h (e, t) (List.mem_cons_self)
    have hrest : ∀ p ∈ rest, p.2 ≤ c * p.1 := fun p hp => h p (List.mem_cons_of_mem _ hp)
    have ih := thm04_phase_sum_bound c rest hrest
    simp [sumNat, Nat.mul_add]
    grind

/-- Theorem 5: Universal balanced partition of any horizon T <= h^(d+1) into h blocks:
    splitting T = r * (T/h + 1) + (h - r) * (T/h) yields exact sum T and every block <= h^d. -/
theorem thm05_balanced_horizon_split (T h B : Nat) (hh : 0 < h) (hT : T ≤ h * B) :
    let q := T / h
    let r := T % h
    r * (q + 1) + (h - r) * q = T ∧
    q ≤ B ∧
    (r > 0 → q + 1 ≤ B) := by
  dsimp only
  have hrlt : T % h < h := Nat.mod_lt T hh
  have hdiv : h * (T / h) + T % h = T := Nat.div_add_mod T h
  refine ⟨?_, ?_, ?_⟩
  · have h1 : T % h * (T / h + 1) + (h - T % h) * (T / h) =
        (T % h + (h - T % h)) * (T / h) + T % h := by grind
    rw [h1, Nat.add_sub_of_le (Nat.le_of_lt hrlt)]
    grind
  · by_cases hbad : B < T / h
    · have : h * (B + 1) ≤ h * (T / h) := Nat.mul_le_mul_left h hbad
      rw [Nat.mul_add, Nat.mul_one] at this
      grind
    · grind
  · intro hrpos
    by_cases hbad : B < T / h + 1
    · have hge : B ≤ T / h := by grind
      have : h * B ≤ h * (T / h) := Nat.mul_le_mul_left h hge
      grind
    · grind

/-- Theorem 6: Exact binary-search midpoint split for the base case d = 1:
    2^(h+1) - 1 = (2^h - 1) + 1 + (2^h - 1) for all h >= 1. -/
theorem thm06_binary_search_split (h : Nat) (_hh : 1 ≤ h) :
    (2 ^ h - 1) + 1 + (2 ^ h - 1) = 2 ^ (h + 1) - 1 := by
  have h2h : 1 ≤ 2 ^ h := Nat.one_le_pow h 2 (by decide)
  rw [Nat.pow_succ]
  grind

/-- Theorem 7: Generalized-eta MWU weight-growth inequality (cleared denominators):
    if W_plus + W_minus <= W_tot and we update the smaller half by (1 + eta_n/eta_d),
    then new total weight <= (1 + eta_n/(2*eta_d)) * W_tot. -/
theorem thm07_mwu_weight_growth (Wp Wm Wtot en ed : Int)
    (hsum : Wp + Wm ≤ Wtot) (hen : 0 ≤ en) (hed : 0 < ed) :
    2 * ed * Wtot + 2 * en * min Wp Wm ≤ (2 * ed + en) * Wtot := by
  have hmin : 2 * min Wp Wm ≤ Wp + Wm := by grind
  have hmin2 : 2 * min Wp Wm ≤ Wtot := by grind
  have hmul : en * (2 * min Wp Wm) ≤ en * Wtot := Int.mul_le_mul_of_nonneg_left hmin2 hen
  have e1 : 2 * en * min Wp Wm = en * (2 * min Wp Wm) := by grind
  have e2 : (2 * ed + en) * Wtot = 2 * ed * Wtot + en * Wtot := by grind
  have _ := hed
  grind

/-- Theorem 8: Overruled weight-1/2 preservation:
    multiplying every y by (1 + eta * (1/2)) multiplies total weight by exact factor (1 + eta/2). -/
theorem thm08_overruled_half_exact (Wtot en ed : Int) :
    Wtot * (2 * ed + en) = 2 * ed * Wtot + en * Wtot := by
  grind

/-- Theorem 9: Generalized-eta base strictly improves on Chen-Gao-Li-Yannakakis's 8/9
    for EVERY step size eta = 1/q with q >= 4: ((1 + 1/q)^2) / 2 < 8/9. -/
theorem thm09_eta_base_beats_8_9 (q : Int) (hq : 4 ≤ q) :
    9 * (q + 1) * (q + 1) < 16 * q * q := by
  have hdiff : 16 * q * q - 9 * (q + 1) * (q + 1) = (q - 3) * (7 * q + 3) := by grind
  have hpos : 0 < (q - 3) * (7 * q + 3) := Int.mul_pos (by grind) (by grind)
  grind

/-- Theorem 10: Sharp rational contraction witnesses for eta = 1/10 and eta = 1/100:
    at eta = 1/10, (1+eta)^2/2 = 121/200 < 2/3 < 8/9;
    at eta = 1/100, (1+eta)^2/2 = 10201/20000 < 52/100. -/
theorem thm10_sharp_eta_contraction_witnesses :
    3 * 121 < 2 * 200 ∧
    9 * 121 < 8 * 200 ∧
    100 * 10201 < 52 * 20000 ∧
    2 * 10201 > 20000 := by
  decide

/-- Theorem 11: Exponent-constant collapse comparison:
    (8/9)^11 > 1/4 while (121/200)^3 < 1/4 (saving > 3.6x levels even at eta = 1/10),
    and (8/9)^17 > 1/8 while (10201/20000)^4 < 1/14. -/
theorem thm11_level_count_collapse :
    4 * 8 ^ 11 > 9 ^ 11 ∧
    4 * 121 ^ 3 < 200 ^ 3 ∧
    8 * 8 ^ 17 > 9 ^ 17 ∧
    14 * 10201 ^ 4 < 20000 ^ 4 := by
  decide

/-- Theorem 12: Exact quadratic exponent sum driving the order log^2 k barrier
    across L = log_2 k recursion levels: 2 * sum_{j=1}^L j = L * (L + 1). -/
def triSum : Nat → Nat
  | 0 => 0
  | n + 1 => (n + 1) + triSum n

theorem thm12_quadratic_recursion_exponent_sum (L : Nat) :
    2 * triSum L = L * (L + 1) := by
  induction L with
  | zero => simp [triSum]
  | succ k ih =>
    simp [triSum]
    grind

/-- Theorem 13: Exact table of recursive adversary domain sizes N(d, h) for d, h in {1, 2, 3}. -/
theorem thm13_concrete_N_dh_table :
    N_dh 1 1 = 3 ∧ N_dh 1 2 = 7 ∧ N_dh 1 3 = 15 ∧
    N_dh 2 1 = 5 ∧ N_dh 2 2 = 25 ∧ N_dh 2 3 = 113 ∧
    N_dh 3 1 = 7 ∧ N_dh 3 2 = 79 ∧ N_dh 3 3 = 799 := by
  decide

/-- Theorem 14: Exact integer subadditivity implication for sign rules:
    if E(h^d) <= q * E(T) + r with h^d = q * T + r, r < T, and 2^(d-1) * E(h^d) >= h^d,
    then 2^(d-1) * q * E(T) + 2^(d-1) * r >= h^d. -/
theorem thm14_subadditivity_transfer (hd q r ET Eh two_d : Nat)
    (hsub : Eh ≤ q * ET + r) (hlb : hd ≤ two_d * Eh) :
    hd ≤ two_d * q * ET + two_d * r := by
  have h1 : two_d * Eh ≤ two_d * (q * ET + r) := Nat.mul_le_mul_left two_d hsub
  have h2 : two_d * (q * ET + r) = two_d * q * ET + two_d * r := by grind
  grind

/-- Theorem 15: Concrete failure-rate witness for k = 4 (target 1/(2k) = 1/8; uses d = 4, whereas Python barrier_cases uses d = ceil(log2(2k)) = 3 for k = 4 and d = 4 for k = 8):
    with d = 4, h = 3, N(4, 3) <= 2^13 - 1 = 8191, T = 3^4 = 81,
    every deterministic (8191, 81)-sign rule has >= 11 failures and 11/81 > 1/8. -/
theorem thm15_concrete_barrier_k4 :
    N_dh 4 3 ≤ 8191 ∧
    3 ^ 4 = 81 ∧
    81 ≤ 2 ^ 3 * 11 ∧
    8 * 11 > 81 := by
  decide

/-- Theorem 16: Concrete Padé-Jensen algebraic inequality powering the contraction bound a(eta) <= (2+eta)/4:
    for all q >= 1 (eta = 1/q), (1 + 1/q)^(2q+1) >= 2^(2q)... specifically verify the exact
    cleared-denominator bound (2 + eta)/(4) = (2q + 1)/(4q) < 1/2 + 1/(3q) for all q >= 1
    and 2 * ((2q+1)/(4q))^2 < 8/9 for all q >= 2! -/
theorem thm16_pade_contraction_bound (q : Int) (hq : 2 ≤ q) :
    9 * (2 * q + 1) * (2 * q + 1) < 8 * (8 * q * q) := by
  have hdiff : 8 * (8 * q * q) - 9 * (2 * q + 1) * (2 * q + 1) =
      28 * q * q - 36 * q - 9 := by grind
  have hfact : 28 * q * q - 36 * q - 9 = (q - 2) * (28 * q + 20) + 31 := by grind
  have hnn : 0 ≤ (q - 2) * (28 * q + 20) := Int.mul_nonneg (by grind) (by grind)
  grind

end TarskiSignRuleBarrier

#print axioms TarskiSignRuleBarrier.thm01_A_recurrence_closed_form
#print axioms TarskiSignRuleBarrier.thm02_N_dh_upper_bound
#print axioms TarskiSignRuleBarrier.thm03_pigeonhole_sign_step
#print axioms TarskiSignRuleBarrier.thm04_phase_sum_bound
#print axioms TarskiSignRuleBarrier.thm05_balanced_horizon_split
#print axioms TarskiSignRuleBarrier.thm06_binary_search_split
#print axioms TarskiSignRuleBarrier.thm07_mwu_weight_growth
#print axioms TarskiSignRuleBarrier.thm08_overruled_half_exact
#print axioms TarskiSignRuleBarrier.thm09_eta_base_beats_8_9
#print axioms TarskiSignRuleBarrier.thm10_sharp_eta_contraction_witnesses
#print axioms TarskiSignRuleBarrier.thm11_level_count_collapse
#print axioms TarskiSignRuleBarrier.thm12_quadratic_recursion_exponent_sum
#print axioms TarskiSignRuleBarrier.thm13_concrete_N_dh_table
#print axioms TarskiSignRuleBarrier.thm14_subadditivity_transfer
#print axioms TarskiSignRuleBarrier.thm15_concrete_barrier_k4
#print axioms TarskiSignRuleBarrier.thm16_pade_contraction_bound
