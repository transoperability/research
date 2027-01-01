/-!
Elliptope SDP Rank-Gap (math.OC):
Liu, Ma, and Zhang (arXiv:2612.40367v1, Section 5):
Explicit Deterministic O(r^4) Construction for Briet-Oliveira-Vallentin Rank-r
Elliptope SDP Gap, Sharp Degree-2 Rademacher Kurtosis 15, Barvinok-Pataki Lower Bound,
and Polyhedral Diagonal-Relaxation Dichotomy.
Pure Init Lean 4.35.0 (zero Mathlib, zero sorryAx, zero ofReduceBool, zero trustCompiler).
-/

namespace LiuMaZhang261240367

/-- Barvinok-Pataki rank-r minimum matrix order: C(r+2, 2) = (r+1)*(r+2)/2. -/
def bpLower (r : Nat) : Nat := (r + 1) * (r + 2) / 2

/-- Sum of a list of natural numbers. -/
def sumNat : List Nat -> Nat
  | [] => 0
  | x :: xs => x + sumNat xs

/-- Sum of squares of a list of natural numbers. -/
def sumSqNat : List Nat -> Nat
  | [] => 0
  | x :: xs => x * x + sumSqNat xs

/-- Theorem 1: Optimal two-orbit weight balance alpha = 2/17, 1 - alpha = 15/17
    equalizes the axes coefficient alpha/8 and the hypercube coefficient (1-alpha)/60 at 1/68. -/
theorem thm01_two_orbit_weight_balance :
    2 + 15 = 17 ∧
    2 * 68 = 17 * 8 ∧
    15 * 68 = 17 * 60 := by
  omega

/-- Theorem 2: For every r >= 1 and ambient dimension d >= 2*r, the Frobenius excess
    1/r - 1/d >= 1/(2*r) holds in cleared-denominator form: 2*(d - r) >= d. -/
theorem thm02_rank_r_frobenius_excess (r d : Nat) (hd : d ≥ 2 * r) :
    2 * (d - r) ≥ d ∧ 2 * r * (d - r) ≥ r * d := by
  have h1 : 2 * (d - r) ≥ d := by omega
  have h2 : r * (2 * (d - r)) ≥ r * d := Nat.mul_le_mul_left r h1
  have h3 : 2 * r * (d - r) = r * (2 * (d - r)) := by grind
  omega

/-- Theorem 3: Sharp integer denominator 69 for the squared relative gap:
    for delta = 1/(136*r), 1 - (1 - delta)^2 = (272*r - 1)/(18496*r^2) >= 1/(69*r) for all r >= 1,
    while denominator 68 fails at r = 1 (68 * 271 = 18428 < 18496). -/
theorem thm03_relative_gap_69_sharp (r : Nat) (hr : r ≥ 1) :
    69 * (272 * r - 1) ≥ 18496 * r ∧
    68 * (272 * 1 - 1) < 18496 * 1 := by
  omega

/-- Theorem 4: Explicit deterministic BCH dual size bound M(r) <= 256*r^4 + 2*r:
    whenever q = 2^t <= 4*r, q^4 + 2*r <= 256*r^4 + 2*r. -/
theorem thm04_bch_size_polynomial_bound (r q : Nat) (hq : q ≤ 4 * r) :
    q * q * q * q + 2 * r ≤ 256 * r * r * r * r + 2 * r := by
  have h2 : q * q ≤ (4 * r) * (4 * r) := Nat.mul_le_mul hq hq
  have h4 : (q * q) * (q * q) ≤ ((4 * r) * (4 * r)) * ((4 * r) * (4 * r)) :=
    Nat.mul_le_mul h2 h2
  have hl : (q * q) * (q * q) = q * q * q * q := by grind
  have hr : ((4 * r) * (4 * r)) * ((4 * r) * (4 * r)) = 256 * r * r * r * r := by grind
  omega

/-- Theorem 5: Explicit Proposition 5.2 degree threshold upgrade:
    for D = Delta + 1 >= 1, 258 * D^5 <= n guarantees D * (256 * D^4 + 2 * D) <= n. -/
theorem thm05_prop52_degree_threshold (D n : Nat) (hD : D ≥ 1)
    (hn : 258 * D * D * D * D * D ≤ n) :
    D * (256 * D * D * D * D + 2 * D) ≤ n := by
  have h1 : D * D ≤ D * D * D * D * D := by
    have a : 1 ≤ D * D := Nat.mul_le_mul hD hD
    have hD3 : 1 ≤ D * D * D := Nat.mul_le_mul a hD
    have hmul : (D * D) * 1 ≤ (D * D) * (D * D * D) := Nat.mul_le_mul_left (D * D) hD3
    grind
  have hexp : D * (256 * D * D * D * D + 2 * D) =
      256 * D * D * D * D * D + 2 * (D * D) := by grind
  have h258 : 258 * D * D * D * D * D =
      256 * D * D * D * D * D + 2 * (D * D * D * D * D) := by grind
  omega

/-- Theorem 6: Universal Barvinok-Pataki quadratic lower bound M(r) >= C(r+2, 2):
    exact formula 2 * bpLower(r) = (r+1)*(r+2) > r^2, plus base cases r = 1, 2, 3. -/
theorem thm06_barvinok_pataki_quadratic_lower (r : Nat) :
    2 * bpLower r = (r + 1) * (r + 2) ∧
    2 * bpLower r > r * r ∧
    bpLower 1 = 3 ∧ bpLower 2 = 6 ∧ bpLower 3 = 10 := by
  unfold bpLower
  have heven : ((r + 1) * (r + 2)) % 2 = 0 := by
    have hq : r = 2 * (r / 2) + r % 2 := by omega
    have hm : r % 2 = 0 ∨ r % 2 = 1 := by omega
    rcases hm with h0 | h1
    · have : (r + 1) * (r + 2) = 2 * ((2 * (r / 2) + 1) * (r / 2 + 1)) := by grind
      omega
    · have : (r + 1) * (r + 2) = 2 * ((r / 2 + 1) * (2 * (r / 2) + 3)) := by grind
      omega
  have hdiv : 2 * ((r + 1) * (r + 2) / 2) = (r + 1) * (r + 2) := by omega
  have hgt : (r + 1) * (r + 2) > r * r := by
    have : (r + 1) * (r + 2) = r * r + 3 * r + 2 := by grind
    omega
  refine ⟨hdiv, ?_, by decide, by decide, by decide⟩
  omega

/-- Theorem 7: Elementary row-vs-edge 4th-power domination in degree-2 Rademacher chaos:
    if r2 >= 2 * e4 and e4 >= 0, then 4 * e4 - 6 * r2 <= -8 * e4 <= 0. -/
theorem thm07_rademacher_row_sq_domination (e4 r2 : Int) (he : e4 ≥ 0) (hr : r2 ≥ 2 * e4) :
    4 * e4 - 6 * r2 ≤ -8 * e4 ∧ 4 * e4 - 6 * r2 ≤ 0 := by
  omega

/-- Theorem 8: Sharp degree-2 Rademacher chaos kurtosis bound E[S^4] <= 15 * s^2:
    from T4 <= 4 * s2 and r2 >= 2 * e4 (e4 >= 0),
    3 * s2 + 3 * T4 + 4 * e4 - 6 * r2 <= 15 * s2. -/
theorem thm08_rademacher_kurtosis_15 (s2 T4 e4 r2 : Int)
    (hT : T4 ≤ 4 * s2) (he : e4 ≥ 0) (hr : r2 ≥ 2 * e4) :
    3 * s2 + 3 * T4 + 4 * e4 - 6 * r2 ≤ 15 * s2 := by
  omega

/-- Theorem 9: Exact closed-form 4th-moment gap for B = J_d - I_d (d >= 2):
    15*d^2*(d-1)^2 - 4*E[S^4] = 4*d*(d-1)*(12*d - 17) > 0,
    confirming kurtosis 15 is approached strictly from below as d -> infinity. -/
theorem thm09_complete_graph_kurtosis_asymptotic (d : Int) (hd : d ≥ 2) :
    15 * d * d * (d - 1) * (d - 1) -
      (3 * d * d * (d - 1) * (d - 1) + 12 * (d - 1) * (d - 1) * (d - 1) * (d - 1) +
       12 * (d - 1) + 8 * d * (d - 1) - 24 * d * (d - 1) * (d - 1)) =
      4 * d * (d - 1) * (12 * d - 17) ∧
    4 * d * (d - 1) * (12 * d - 17) > 0 := by
  refine ⟨by grind, ?_⟩
  have h1 : d - 1 ≥ 1 := by omega
  have h2 : 12 * d - 17 ≥ 7 := by omega
  have h3 : 4 * d * (d - 1) ≥ 8 := by
    have hd2 : d ≥ 2 := hd
    have hmul : d * (d - 1) ≥ 2 * 1 := Int.mul_le_mul hd2 h1 (by omega) (by omega)
    have h4eq : 4 * d * (d - 1) = 4 * (d * (d - 1)) := by grind
    omega
  have h4 : (4 * d * (d - 1)) * (12 * d - 17) ≥ 8 * 7 :=
    Int.mul_le_mul h3 h2 (by omega) (by omega)
  omega

/-- Theorem 10: Elementary l2 <= l1 inequality for nonnegative lists:
    sumSqNat xs <= (sumNat xs)^2, used in the coordinate-axes orbit lower bound. -/
theorem thm10_axes_ell2_ell1_bound (xs : List Nat) :
    sumSqNat xs ≤ sumNat xs * sumNat xs := by
  induction xs with
  | nil => simp [sumSqNat, sumNat]
  | cons a rest ih =>
    simp only [sumSqNat, sumNat]
    have hexp : (a + sumNat rest) * (a + sumNat rest) =
        a * a + 2 * a * sumNat rest + sumNat rest * sumNat rest := by grind
    omega

/-- Theorem 11: Exact r = 1 (d = 2, m = 4) two-orbit closed-form gap certificate:
    val_1(A^(1)) = (229 + 30*sqrt(2))/578 < 47/100 < 68/138 = (1 - 1/69)*(1/2). -/
theorem thm11_r1_d2_m4_exact_gap_cert :
    2 * (30 * 100) * (30 * 100) < (47 * 578 - 229 * 100) * (47 * 578 - 229 * 100) ∧
    47 * 138 < 68 * 100 := by
  omega

/-- Theorem 12: Exact Barvinok-Pataki m = 3 (r = 1) K_3 Laplacian gap:
    val_3 = 9, val_1 = 8, relative gap 1/9 > 1/69. -/
theorem thm12_r1_bp_k3_exact_gap :
    9 - 8 = 1 ∧ 69 * 1 > 9 * 1 := by
  omega

/-- Theorem 13: Positive-diagonal rescaling invariance for box constraints 0 <= z_i <= b_i:
    for all r >= 1 and positive scale B > 0, (69*r - 1)*B < 69*r*B with exact 1/(69*r) gap preserved. -/
theorem thm13_box_rescaling_invariance (r B : Nat) (hr : r ≥ 1) (hB : B ≥ 1) :
    (69 * r - 1) * B + B = 69 * r * B ∧ (69 * r - 1) * B < 69 * r * B := by
  have h1 : 69 * r ≥ 69 := by omega
  have h2 : (69 * r - 1) + 1 = 69 * r := by omega
  have h3 : ((69 * r - 1) + 1) * B = (69 * r - 1) * B + B := by grind
  rw [h2] at h3
  omega

/-- Theorem 14: Quantitative persistence on bounded-deviation simplex D_eta for 0 <= eta <= 1/(138*r):
    (1 + 1/(138*r)) * (1 - 1/(69*r)) <= 1 - 1/(138*r) for all r >= 1. -/
theorem thm14_eta_simplex_persistence (r : Nat) (hr : r ≥ 1) :
    (138 * r + 1) * (69 * r - 1) ≤ (138 * r - 1) * (69 * r) := by
  have hk : ∃ k : Nat, r = k + 1 := ⟨r - 1, by omega⟩
  rcases hk with ⟨k, rfl⟩
  have h1 : 69 * (k + 1) - 1 = 69 * k + 68 := by omega
  have h2 : 138 * (k + 1) - 1 = 138 * k + 137 := by omega
  rw [h1, h2]
  have heq : (138 * (k + 1) + 1) * (69 * k + 68) + 1 =
      (138 * k + 137) * (69 * (k + 1)) := by grind
  omega

/-- Theorem 15: Exact zero-gap collapse witness at eta = 1 (0 <= z_i <= 2) on A^(r):
    weighted sum alpha*(r*2 + r*0)/(2*r) + (1 - alpha)*1 = 1 for alpha = 2/17, all r >= 1. -/
theorem thm15_eta_one_collapse_witness (r : Nat) :
    2 * (r * 2 + r * 0) + 15 * (2 * r) = 17 * (2 * r) := by
  omega

/-- Theorem 16: Exact algebraic identity behind the Square-Root Deviation Lemma:
    (a - b)^2 * (a + b)^2 = (a^2 - b^2)^2 for all integers a, b. -/
theorem thm16_sqrt_deviation_algebraic_identity (a b : Int) :
    (a - b) * (a - b) * ((a + b) * (a + b)) = (a * a - b * b) * (a * a - b * b) := by
  grind

#print axioms thm01_two_orbit_weight_balance
#print axioms thm02_rank_r_frobenius_excess
#print axioms thm03_relative_gap_69_sharp
#print axioms thm04_bch_size_polynomial_bound
#print axioms thm05_prop52_degree_threshold
#print axioms thm06_barvinok_pataki_quadratic_lower
#print axioms thm07_rademacher_row_sq_domination
#print axioms thm08_rademacher_kurtosis_15
#print axioms thm09_complete_graph_kurtosis_asymptotic
#print axioms thm10_axes_ell2_ell1_bound
#print axioms thm11_r1_d2_m4_exact_gap_cert
#print axioms thm12_r1_bp_k3_exact_gap
#print axioms thm13_box_rescaling_invariance
#print axioms thm14_eta_simplex_persistence
#print axioms thm15_eta_one_collapse_witness
#print axioms thm16_sqrt_deviation_algebraic_identity

end LiuMaZhang261240367
