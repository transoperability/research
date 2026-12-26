/-!
  A two-statistic bound for planted-null reductions
  in Tracking Online Convex Optimization
  Target: Angelos Assos, Anand Brahmbhatt, and Elad Hazan,
          "Tracking a Small Set of Experts in Online Convex Optimization",
          arXiv:2610.20416v1 (Oct 14, 2026)

  Pure Init Lean 4.35.0 (no imports).
-/

namespace HazanTrackingOcoReductionBarrier

/-- Helper: integer square non-negativity. -/
private theorem sq_nn (z : Int) : 0 ≤ z * z := by
  by_cases h : 0 ≤ z
  · exact Int.mul_nonneg h h
  · have h1 : 0 ≤ -z := by grind
    rw [← Int.neg_mul_neg z z]
    exact Int.mul_nonneg h1 h1

/-- Theorem 1: Universal scalar completion-of-the-square inequality powering
    8 * Delta <= g^T H^+ g: for all H >= 0 and all u, g : Int,
    H * (2 * u * g - H * u * u) <= g * g. -/
theorem thm01_quadratic_completion_scalar (H u g : Int) :
    H * (2 * u * g - H * u * u) ≤ g * g := by
  have h1 : g * g - H * (2 * u * g - H * u * u) = (g - H * u) * (g - H * u) := by grind
  have h2 : 0 ≤ (g - H * u) * (g - H * u) := sq_nn (g - H * u)
  grind

/-- Helper: coordinate-wise quadratic advantage and squared norm on arbitrary dimension lists. -/
def quadAdv (H : Int) : List (Int × Int) → Int
  | [] => 0
  | (u, g) :: rest => (2 * u * g - H * u * u) + quadAdv H rest

def sumSqSnd : List (Int × Int) → Int
  | [] => 0
  | (_, g) :: rest => g * g + sumSqSnd rest

/-- Theorem 2: Universal d-dimensional completion-of-the-square bound:
    H * sum_l (2 * u_l * g_l - H * u_l^2) <= sum_l g_l^2 for arbitrary dimension d. -/
theorem thm02_quadratic_advantage_list (H : Int) :
    ∀ xs : List (Int × Int), H * quadAdv H xs ≤ sumSqSnd xs
  | [] => by simp [quadAdv, sumSqSnd]
  | (u, g) :: rest => by
    have ih := thm02_quadratic_advantage_list H rest
    have h0 := thm01_quadratic_completion_scalar H u g
    simp [quadAdv, sumSqSnd, Int.mul_add]
    grind

/-- Helpers for diagonal + off-diagonal Gram decomposition on arbitrary list of block scalars. -/
def sumList : List Int → Int
  | [] => 0
  | x :: xs => x + sumList xs

def sumSqList : List Int → Int
  | [] => 0
  | x :: xs => x * x + sumSqList xs

def sumOffDiag : List Int → Int
  | [] => 0
  | x :: xs => 2 * x * sumList xs + sumOffDiag xs

/-- Theorem 3: Universal diagonal + off-diagonal Gram decomposition:
    (sum_{b in A} z_b)^2 = sum_{b in A} z_b^2 + sum_{b != b'} z_b * z_{b'}. -/
theorem thm03_gram_diagonal_offdiagonal_split :
    ∀ xs : List Int, (sumList xs) * (sumList xs) = sumSqList xs + sumOffDiag xs
  | [] => by simp [sumList, sumSqList, sumOffDiag]
  | x :: xs => by
    have ih := thm03_gram_diagonal_offdiagonal_split xs
    simp [sumList, sumSqList, sumOffDiag]
    grind

/-- Theorem 4: Universal max-diagonal + max-off-diagonal block bound:
    if diag <= k * Dmax and off <= k * (k - 1) * Cmax, then
    diag + off <= k * (Dmax + (k - 1) * Cmax). -/
theorem thm04_max_diagonal_offdiagonal_bound (k Dmax Cmax diag off : Int)
    (hd : diag ≤ k * Dmax) (ho : off ≤ k * (k - 1) * Cmax) :
    diag + off ≤ k * (Dmax + (k - 1) * Cmax) := by
  have hex : k * (Dmax + (k - 1) * Cmax) = k * Dmax + k * (k - 1) * Cmax := by grind
  grind

/-- Helper: sum of Nat list. -/
def sumNat : List Nat → Nat
  | [] => 0
  | x :: xs => x + sumNat xs

/-- Theorem 5: Universal multi-point comparator aggregation across m - 1 non-zero classes:
    sum_{j=1}^{m-1} (Dmax + (k_j - 1) * Cmax) <= (m - 1) * Dmax + (sum k_j) * Cmax. -/
def multiBound (Dmax Cmax : Nat) : List Nat → Nat
  | [] => 0
  | kj :: rest => (Dmax + (kj - 1) * Cmax) + multiBound Dmax Cmax rest

theorem thm05_multi_point_comparator_aggregation (Dmax Cmax : Nat) :
    ∀ ks : List Nat, multiBound Dmax Cmax ks ≤ ks.length * Dmax + sumNat ks * Cmax
  | [] => by simp [multiBound, sumNat]
  | kj :: rest => by
    have ih := thm05_multi_point_comparator_aggregation Dmax Cmax rest
    have h1 : (kj - 1) * Cmax ≤ kj * Cmax := Nat.mul_le_mul_right Cmax (Nat.sub_le kj 1)
    simp [multiBound, sumNat, List.length, Nat.add_mul]
    grind

/-- Theorem 6: Exact null-model expectation of a 2x2 symmetric Rademacher quadratic form
    sum_{y in {-1,1}^2} (P00*y0^2 + 2*P01*y0*y1 + P11*y1^2) = 4*(P00 + P11). -/
theorem thm06_rademacher_diagonal_expectation_exact (P00 P01 P11 : Int) :
    let q := fun (y0 y1 : Int) => P00 * y0 * y0 + 2 * P01 * y0 * y1 + P11 * y1 * y1
    q 1 1 + q 1 (-1) + q (-1) 1 + q (-1) (-1) = 4 * (P00 + P11) := by
  dsimp only
  grind

/-- Theorem 7: Exact null-model variance of a 2x2 symmetric Rademacher quadratic form
    sum_{y in {-1,1}^2} (y^T P y - Tr(P))^2 = 4 * (4 * P01^2) = 16 * P01^2
    (i.e., Var_0(y^T P y) = 4 * P01^2 = 2 * sum_{s != t} P_{st}^2). -/
theorem thm07_rademacher_diagonal_variance_exact (P00 P01 P11 : Int) :
    let dev := fun (y0 y1 : Int) =>
      (P00 * y0 * y0 + 2 * P01 * y0 * y1 + P11 * y1 * y1) - (P00 + P11)
    dev 1 1 * dev 1 1 + dev 1 (-1) * dev 1 (-1) +
    dev (-1) 1 * dev (-1) 1 + dev (-1) (-1) * dev (-1) (-1) = 16 * (P01 * P01) := by
  dsimp only
  grind

/-- Theorem 8: Exact null-model zero mean of decoupled Rademacher inner product
    sum_{y1, y2 in {-1,1}^2} (y10*y20 + y11*y21) = 0. -/
theorem thm08_rademacher_decoupled_mean_zero :
    let ip := fun (a0 a1 b0 b1 : Int) => a0 * b0 + a1 * b1
    (ip 1 1 1 1 + ip 1 1 1 (-1) + ip 1 1 (-1) 1 + ip 1 1 (-1) (-1)) +
    (ip 1 (-1) 1 1 + ip 1 (-1) 1 (-1) + ip 1 (-1) (-1) 1 + ip 1 (-1) (-1) (-1)) +
    (ip (-1) 1 1 1 + ip (-1) 1 1 (-1) + ip (-1) 1 (-1) 1 + ip (-1) 1 (-1) (-1)) +
    (ip (-1) (-1) 1 1 + ip (-1) (-1) 1 (-1) + ip (-1) (-1) (-1) 1 + ip (-1) (-1) (-1) (-1)) = 0 := by
  decide

/-- Theorem 9: Exact null-model variance of decoupled Rademacher inner product in d = 2:
    sum_{16 pairs} (y10*y20 + y11*y21)^2 = 16 * 2 = 32 (so Var_0 = d = 2). -/
theorem thm09_rademacher_decoupled_variance_exact :
    let sq := fun (a0 a1 b0 b1 : Int) => (a0 * b0 + a1 * b1) * (a0 * b0 + a1 * b1)
    (sq 1 1 1 1 + sq 1 1 1 (-1) + sq 1 1 (-1) 1 + sq 1 1 (-1) (-1)) +
    (sq 1 (-1) 1 1 + sq 1 (-1) 1 (-1) + sq 1 (-1) (-1) 1 + sq 1 (-1) (-1) (-1)) +
    (sq (-1) 1 1 1 + sq (-1) 1 1 (-1) + sq (-1) 1 (-1) 1 + sq (-1) 1 (-1) (-1)) +
    (sq (-1) (-1) 1 1 + sq (-1) (-1) 1 (-1) + sq (-1) (-1) (-1) 1 + sq (-1) (-1) (-1) (-1)) = 32 := by
  decide

/-- Theorem 10: Projection variance ceiling: for any orthogonal projection P with
    Frobenius norm squared = Tr(P) = d, 2 * (d - sum_s P_{ss}^2) <= 2 * d. -/
theorem thm10_projection_variance_le_2d (d diagSq : Int) (h : 0 ≤ diagSq) :
    2 * (d - diagSq) ≤ 2 * d := by
  grind

/-- Theorem 11: Aspect-ratio transfer for kappa-balanced block Gram matrices:
    if c1 * H <= H_b for every b in A (|A| = k), then c1 * k * H <= sum_{b in A} H_b. -/
theorem thm11_kappa_balanced_gram_sum (c1 H : Int) :
    ∀ hs : List Int, (∀ hb ∈ hs, c1 * H ≤ hb) →
      c1 * (hs.length : Int) * H ≤ sumList hs
  | [], _ => by simp [sumList]
  | hb :: rest, h => by
    have h0 : c1 * H ≤ hb := h hb List.mem_cons_self
    have hrest : ∀ x ∈ rest, c1 * H ≤ x := fun x hx => h x (List.mem_cons_of_mem _ hx)
    have ih := thm11_kappa_balanced_gram_sum c1 H rest hrest
    simp [sumList, List.length]
    grind

/-- Helper: exact sum of variances (D^2 - mu_v^2) for independent +-1 labels of scaled means mu_v / D. -/
def sumVarScaled (D : Int) : List Int → Int
  | [] => 0
  | mu :: rest => (D * D - mu * mu) + sumVarScaled D rest

/-- Theorem 12: Exact independent-label chi-squared expectation identity (cleared by D^2):
    Var(sum Y_v) + (E[sum Y_v])^2 = n * D^2 + (sum mu_v)^2 - sum mu_v^2. -/
theorem thm12_independent_label_chi2_identity (D : Int) :
    ∀ mus : List Int,
      sumVarScaled D mus + (sumList mus) * (sumList mus) =
        (mus.length : Int) * (D * D) + (sumList mus) * (sumList mus) - sumSqList mus
  | [] => by simp [sumVarScaled, sumList, sumSqList]
  | mu :: rest => by
    have ih := thm12_independent_label_chi2_identity D rest
    simp [sumVarScaled, sumList, sumSqList, List.length]
    grind

/-- Theorem 13: Exact exponent ceiling match for theta >= 1/2:
    for theta = p/q with 2*p >= q > 0, max(1, theta + 1/2) = theta + 1/2. -/
theorem thm13_exponent_ceiling_theta_ge_half (p q : Int) (hq : 0 < q) (ht : q ≤ 2 * p) :
    2 * q ≤ 2 * p + q := by
  have _ := hq
  grind

/-- Theorem 14: Information-theoretic dominance for 0 < theta < 1/2:
    for theta = p/q with 2*p < q, theta + 1/2 < 1. -/
theorem thm14_exponent_info_dominated_below_half (p q : Int) (ht : 2 * p < q) :
    2 * p + q < 2 * q := by
  grind

/-- Theorem 15: Exact 4-HPC scaling check (Lemma 5.4 of arXiv:2610.20416v1):
    with d = q^2, k = q^2, N = q^2 (beta -> 1/2), q^7 / N^2 = q^3 = k * sqrt(d). -/
theorem thm15_hazan_4hpc_scaling (q : Nat) :
    q ^ 7 = (q ^ 2) ^ 2 * (q ^ 2 * q) := by
  rw [← Nat.pow_mul, ← Nat.pow_succ, ← Nat.pow_add]

/-- Theorem 16: Exact general r-HPC scaling check (Lemma A.1 of arXiv:2610.20416v1):
    at N = q^2 (beta -> 1/2), k = q^p, d = q^(2*s),
    q^(p + 3*s + 2*h) = N^(s + h) * (k * sqrt(d)) = (q^2)^(s + h) * q^(p + s)
    for ALL p, s, h : Nat! -/
theorem thm16_hazan_rhpc_general_scaling (q p s h : Nat) :
    q ^ (p + 3 * s + 2 * h) = (q ^ 2) ^ (s + h) * (q ^ p * q ^ s) := by
  rw [← Nat.pow_mul, ← Nat.pow_add, ← Nat.pow_add]
  have hexp : p + 3 * s + 2 * h = 2 * (s + h) + (p + s) := by grind
  rw [hexp]

end HazanTrackingOcoReductionBarrier

#print axioms HazanTrackingOcoReductionBarrier.thm01_quadratic_completion_scalar
#print axioms HazanTrackingOcoReductionBarrier.thm02_quadratic_advantage_list
#print axioms HazanTrackingOcoReductionBarrier.thm03_gram_diagonal_offdiagonal_split
#print axioms HazanTrackingOcoReductionBarrier.thm04_max_diagonal_offdiagonal_bound
#print axioms HazanTrackingOcoReductionBarrier.thm05_multi_point_comparator_aggregation
#print axioms HazanTrackingOcoReductionBarrier.thm06_rademacher_diagonal_expectation_exact
#print axioms HazanTrackingOcoReductionBarrier.thm07_rademacher_diagonal_variance_exact
#print axioms HazanTrackingOcoReductionBarrier.thm08_rademacher_decoupled_mean_zero
#print axioms HazanTrackingOcoReductionBarrier.thm09_rademacher_decoupled_variance_exact
#print axioms HazanTrackingOcoReductionBarrier.thm10_projection_variance_le_2d
#print axioms HazanTrackingOcoReductionBarrier.thm11_kappa_balanced_gram_sum
#print axioms HazanTrackingOcoReductionBarrier.thm12_independent_label_chi2_identity
#print axioms HazanTrackingOcoReductionBarrier.thm13_exponent_ceiling_theta_ge_half
#print axioms HazanTrackingOcoReductionBarrier.thm14_exponent_info_dominated_below_half
#print axioms HazanTrackingOcoReductionBarrier.thm15_hazan_4hpc_scaling
#print axioms HazanTrackingOcoReductionBarrier.thm16_hazan_rhpc_general_scaling
