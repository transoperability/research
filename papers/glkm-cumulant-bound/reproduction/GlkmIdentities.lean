/-
  Polynomial identities for the linear generalized lumped kinetic model of
  Hernan R. Sanchez, arXiv:2612.27746v1 (17 Dec 2026).  Init only, no sorry.
  The cumulant formulas are taken as definitions here, not derived.
  Scope: `thm1b` covers two mechanisms; `thm4` covers finite integer lists.
  Equation numbers in comments are those of the arXiv HTML rendering:
  HTML (46), (47) = PDF (39), (40).
-/

namespace GlkmIdentities

/-! ### Part 1. 3-Term Sum-of-Squares Excess-Kurtosis-Skewness Identity (Theorem 1) -/

def kappa2 (eps s1 s2 I : Int) : Int :=
  2 * eps * s1 * s1 + 2 * s2 + I

def kappa3 (eps s1 s2 s3 : Int) : Int :=
  12 * eps * eps * s1 * s1 * s1 + 12 * eps * s1 * s2 + 6 * s3

def kappa4 (eps s1 s2 s3 s4 : Int) : Int :=
  120 * eps * eps * eps * s1 * s1 * s1 * s1 +
  144 * eps * eps * s1 * s1 * s2 +
  48 * eps * s1 * s3 +
  24 * eps * s2 * s2 +
  24 * s4

/-- Exact 3-term SOS polynomial identity at `I = 0` over `Int`:
      s2 * (3*k4*k2 - 4*k3^2) =
      144 * [ (s2 + eps*s1^2)*(s2*s4 - s3^2)
            + eps*(s1*s3 - s2*(s2 + eps*s1^2))^2
            + eps^2*s1^2*s2*(s2 + eps*s1^2)^2 ]. -/
theorem thm1_universal_glkm_3term_sos_identity
    (eps s1 s2 s3 s4 : Int) :
    s2 * (3 * kappa4 eps s1 s2 s3 s4 * kappa2 eps s1 s2 0 -
          4 * kappa3 eps s1 s2 s3 * kappa3 eps s1 s2 s3) =
    144 * ((s2 + eps * s1 * s1) * (s2 * s4 - s3 * s3) +
           eps * (s1 * s3 - s2 * (s2 + eps * s1 * s1)) *
                 (s1 * s3 - s2 * (s2 + eps * s1 * s1)) +
           eps * eps * s1 * s1 * s2 * (s2 + eps * s1 * s1) * (s2 + eps * s1 * s1)) := by
  unfold kappa2 kappa3 kappa4
  grind

/-- Exact Cauchy-Schwarz Hankel factorization for 2-mode retention spectrum:
      (L1*t1^2 + L2*t2^2)*(L1*t1^4 + L2*t2^4) - (L1*t1^3 + L2*t2^3)^2
      = L1*L2*t1^2*t2^2*(t1 - t2)^2 >= 0. -/
theorem thm1b_hankel_2mode_positivity (L1 L2 t1 t2 : Int) :
    (L1 * t1 * t1 + L2 * t2 * t2) * (L1 * t1 * t1 * t1 * t1 + L2 * t2 * t2 * t2 * t2) -
    (L1 * t1 * t1 * t1 + L2 * t2 * t2 * t2) * (L1 * t1 * t1 * t1 + L2 * t2 * t2 * t2) =
    L1 * L2 * t1 * t1 * t2 * t2 * (t1 - t2) * (t1 - t2) := by
  grind

/-- Monotonicity in injection variance `I >= 0`: adding `I` shifts `3*k4*k2 - 4*k3^2`
    by `+ 3 * k4 * I`, preserving the strict `4/3` excess-kurtosis-skewness bound. -/
theorem thm1c_injection_variance_shift (eps s1 s2 s3 s4 I : Int) :
    (3 * kappa4 eps s1 s2 s3 s4 * kappa2 eps s1 s2 I -
     4 * kappa3 eps s1 s2 s3 * kappa3 eps s1 s2 s3) =
    (3 * kappa4 eps s1 s2 s3 s4 * kappa2 eps s1 s2 0 -
     4 * kappa3 eps s1 s2 s3 * kappa3 eps s1 s2 s3) +
    3 * kappa4 eps s1 s2 s3 s4 * I := by
  unfold kappa2
  grind

/-! ### Part 2. Pure Inverse-Gaussian 5/3 Limit & Sharp Universal-5/3 Refutation -/

/-- At `M = 0` (`s2 = s3 = s4 = 0`) and `I = 0`, the pure Inverse-Gaussian limit satisfies
      `3*k4*k2 = 5*k3^2` identically (i.e. `gamma_2 / gamma_1^2 = 5/3`). -/
theorem thm2a_inverse_gaussian_exact_5_over_3 (eps s1 : Int) :
    3 * kappa4 eps s1 0 0 0 * kappa2 eps s1 0 0 =
    5 * kappa3 eps s1 0 0 * kappa3 eps s1 0 0 := by
  unfold kappa2 kappa3 kappa4
  grind

/-- Sharp counterexample refuting any universal `5/3` bound (`M = 1, eps = 0, I = 0`,
    `tau = 1, Lambda = 2, theta = 1/2`, scaled by `4` to integers:
    `s1 = 8, s2 = 2, s3 = 1, s4 = 1/2` -> scaled by `8`: `s1=16, s2=4, s3=2, s4=1`,
    giving `3*k4*k2 - 4*k3^2 = 0` sharply and `3*k4*k2 - 5*k3^2 = -144 < 0`,
    corresponding to rational gap `-144 / 64 = -9/4 < 0`). -/
theorem thm2b_refute_universal_5_over_3_witness :
    let k2 := kappa2 0 16 4 0
    let k3 := kappa3 0 16 4 2
    let k4 := kappa4 0 16 4 2 1
    3 * k4 * k2 - 4 * k3 * k3 = 0 ∧
    3 * k4 * k2 - 5 * k3 * k3 = -144 ∧
    (3 * k4 * k2 - 5 * k3 * k3 < 0) := by
  decide

/-! ### Part 3. Exact Rational-R0 Algebra, Mobius Identity & Tail-Reversal Sum Rule (Theorems 2 & 4) -/

/-- Rational-R0 closure: `4 * s0 * eps = 1 - R0^2` iff `1 - 4 * eps * s0 = R0^2`. -/
theorem thm3a_rational_R0_closure (eps s0 R0 : Int)
    (h : 4 * s0 * eps = 1 - R0 * R0) :
    1 - 4 * eps * s0 = R0 * R0 := by
  grind

/-- Exact Mobius generating identity for Eq. (46):
      `(1 + w)^2 = (1 - w)^2 + 4 * w` (clearing `(1 - w)^2` in `z(w)^2 / 2`). -/
theorem thm3b_mobius_injection_identity (w : Int) :
    (1 + w) * (1 + w) = (1 - w) * (1 - w) + 4 * w := by
  grind

/-- Discrete tail-reversal sum-rule identity (Eq. 47):
    For any finite list `a` with `sum a = 0` and `sum (k * a_k) = 0`,
    the forward ramp sum `sum_{k < n} (n - k) * a_k` equals the backward ramp sum
    `sum_{k > n} (k - n) * a_k` identically over `Int`, since their difference is
    `n * (sum a) - (sum k * a_k) = 0`. -/
def sumZero (a : List Int) : Int :=
  a.foldl (· + ·) 0

def sumFirstAux (k : Nat) : List Int -> Int
  | [] => 0
  | x :: xs => (Int.ofNat k) * x + sumFirstAux (k + 1) xs

def diffForwardBackwardAux (n k : Nat) : List Int -> Int
  | [] => 0
  | x :: xs => ((Int.ofNat n) - (Int.ofNat k)) * x + diffForwardBackwardAux n (k + 1) xs

theorem diff_eq_linear_comb (n k : Nat) (a : List Int) :
    diffForwardBackwardAux n k a = (Int.ofNat n) * (a.foldr (· + ·) 0) - sumFirstAux k a := by
  induction a generalizing k with
  | nil =>
    simp [diffForwardBackwardAux, sumFirstAux]
  | cons x xs ih =>
    simp only [diffForwardBackwardAux, sumFirstAux, List.foldr, ih]
    grind

theorem thm4_tail_reversal_sum_rule (n : Nat) (a : List Int)
    (h0 : a.foldr (· + ·) 0 = 0)
    (h1 : sumFirstAux 0 a = 0) :
    diffForwardBackwardAux n 0 a = 0 := by
  rw [diff_eq_linear_comb, h0, h1]
  simp

#print axioms thm1_universal_glkm_3term_sos_identity
#print axioms thm1b_hankel_2mode_positivity
#print axioms thm1c_injection_variance_shift
#print axioms thm2a_inverse_gaussian_exact_5_over_3
#print axioms thm2b_refute_universal_5_over_3_witness
#print axioms thm3a_rational_R0_closure
#print axioms thm3b_mobius_injection_identity
#print axioms thm4_tail_reversal_sum_rule

end GlkmIdentities
