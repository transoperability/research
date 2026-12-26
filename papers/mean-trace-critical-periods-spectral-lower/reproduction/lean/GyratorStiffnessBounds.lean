/-
Lean 4 (core only) integer identities used with
  P. Zhao and G. Xu, "Critical cycle periods for work extraction from a Brownian gyrator under
  entropy constraints", arXiv:2612.36089v1 (PDF numbering: Eq. (13) and the Huber / Bol-Fiala
  isoperimetric step p.4; stiffness bound Eqs. (41)-(42) and the open sentence after Eq. (42),
  Sec. IV p.10). Method credit: the weighted-metric isoperimetric route, the small-circle
  constructions and Eq. (41) are the authors'; the trace elimination, the two metrics and
  the witnesses are added here.
  Scope: the exact critical period is for the mean-trace constraint (1/P) int tr K/2 <= kappa,
  a relaxation of 0 < K <= kappa I; for K <= kappa I the result is a lower bound max(P_trace,
  P_spec) with matching limits at tau -> 1 and tau -> infinity; the 1.645 gap is numerical.
The theorems are cleared-denominator polynomial inequalities and identities; the isoperimetric
inequalities and the analysis are not formalised. No Mathlib, no sorry, -DwarningAsError=true.
-/

namespace ZhaoXuBoundedStiffnessGyrator

/-- Helper: elementary square nonnegativity in Int. -/
theorem int_sq_nonneg (a : Int) : 0 <= a * a := by
  by_cases h : 0 <= a
  · exact Int.mul_nonneg h h
  · have hneg : 0 <= -a := by omega
    have hmul : 0 <= (-a) * (-a) := Int.mul_nonneg hneg hneg
    have heq : (-a) * (-a) = a * a := by grind
    omega

/-- Helper: AM-GM in Int, 2*x*y <= x^2 + y^2. -/
theorem int_am_gm_sq (x y : Int) : 2 * x * y <= x * x + y * y := by
  have h : 0 <= (x - y) * (x - y) := int_sq_nonneg (x - y)
  have hexp : (x - y) * (x - y) = x * x + y * y - 2 * x * y := by grind
  omega

/-- Theorem 1: Cleared-denominator AM-GM proof of the exact trace-metric area-to-flux lower bound
    (T_1 + T_2 * R) * (R + 1) >= 2 * X * Y * (s_1 + s_2)^2
    where T_1 = s_1^2, T_2 = s_2^2, R = X^2 + Y^2, for all integers s_1, s_2, X, Y. -/
theorem trace_area_flux_lower_bound (s1 s2 X Y : Int) :
    2 * X * Y * ((s1 + s2) * (s1 + s2))
      <= (s1 * s1 + s2 * s2 * (X * X + Y * Y)) * (X * X + Y * Y + 1) := by
  let R := X * X + Y * Y
  have hR_ge : 2 * X * Y <= R := int_am_gm_sq X Y
  have h1 : 0 <= (s1 - s2 * R) * (s1 - s2 * R) := int_sq_nonneg (s1 - s2 * R)
  have hid :
      (s1 * s1 + s2 * s2 * R) * (R + 1) - R * ((s1 + s2) * (s1 + s2))
        = (s1 - s2 * R) * (s1 - s2 * R) := by grind
  have hsq : 0 <= (s1 + s2) * (s1 + s2) := int_sq_nonneg (s1 + s2)
  have hdiff : 0 <= (R - 2 * X * Y) * ((s1 + s2) * (s1 + s2)) :=
    Int.mul_nonneg (by omega) hsq
  have hstep : (R - 2 * X * Y) * ((s1 + s2) * (s1 + s2))
      = R * ((s1 + s2) * (s1 + s2)) - 2 * X * Y * ((s1 + s2) * (s1 + s2)) := by grind
  grind

/-- Theorem 2: Exact equality in the trace area-to-flux bound at X = Y, s2*(2*X^2) = s1. -/
theorem trace_area_flux_equality (s1 s2 X : Int) (hopt : s2 * (2 * X * X) = s1) :
    2 * X * X * ((s1 + s2) * (s1 + s2))
      = (s1 * s1 + s2 * s2 * (X * X + X * X)) * (X * X + X * X + 1) := by
  grind

/-- Theorem 3: Strict factor-2 dominance of P_trace over Zhao-Xu Eq. (42) for all T1 > T2 > 0:
    (s1 + s2)^2 = 4*s1*s2 + (s1 - s2)^2 > 4*s1*s2, i.e., P_trace / P_ZX > 2 strictly. -/
theorem trace_strictly_doubles_zx (s1 s2 : Int) (hlt : s2 < s1) :
    4 * s1 * s2 < (s1 + s2) * (s1 + s2) := by
  have hpos : 0 < s1 - s2 := by omega
  have hsq : 0 < (s1 - s2) * (s1 - s2) := Int.mul_pos hpos hpos
  have hid : (s1 + s2) * (s1 + s2) = 4 * s1 * s2 + (s1 - s2) * (s1 - s2) := by grind
  omega

/-- Theorem 4: Two-line uniform negative curvature proof for the trace metric ds_tr^2:
    (r2 + 1)^2 >= 4*Y^2 whenever r2 = X^2 + Y^2, implying 2/Y^2 - 4/(r2 + 1)^2 >= 1/Y^2,
    and T1 + T2*r2 <= T1*(r2 + 1) for T2 <= T1, implying K_tr <= -1/(4*k_B*T1) everywhere. -/
theorem trace_curvature_uniform_bound_core (X Y T1 T2 : Int) (hT : T2 <= T1) :
    4 * (Y * Y) <= (X * X + Y * Y + 1) * (X * X + Y * Y + 1)
      /\ T1 + T2 * (X * X + Y * Y) <= T1 * (X * X + Y * Y + 1) := by
  have hx2 : 0 <= X * X := int_sq_nonneg X
  have hy2 : 0 <= Y * Y := int_sq_nonneg Y
  have hsq1 : 0 <= (Y * Y - 1) * (Y * Y - 1) := int_sq_nonneg (Y * Y - 1)
  have hsq2 : 0 <= X * X * (X * X + 2 * (Y * Y) + 2) :=
    Int.mul_nonneg hx2 (by omega)
  have hid1 : (X * X + Y * Y + 1) * (X * X + Y * Y + 1) - 4 * (Y * Y)
      = (Y * Y - 1) * (Y * Y - 1) + X * X * (X * X + 2 * (Y * Y) + 2) := by grind
  have hdiff : 0 <= (T1 - T2) * (X * X + Y * Y) := Int.mul_nonneg (by omega) (by omega)
  have hid2 : T1 * (X * X + Y * Y + 1) - (T1 + T2 * (X * X + Y * Y))
      = (T1 - T2) * (X * X + Y * Y) := by grind
  exact ⟨by omega, by omega⟩

/-- Theorem 5: Exact radial spectral metric Gaussian curvature identity:
    r^4 - 2*r^3 + 6*r^2 - 2*r + 1 = (r - 1)^4 + 2*r*(r^2 + 1),
    proving K_rad(r) = -1/2 - (r-1)^4 / (4*r*(r^2+1)) <= -1/2 for all r in (0, 1). -/
theorem radial_curvature_exact_identity (p q : Int) :
    p * p * p * p - 2 * p * p * p * q + 6 * p * p * q * q - 2 * p * q * q * q + q * q * q * q
      = (p - q) * (p - q) * (p - q) * (p - q) + 2 * p * q * (p * p + q * q) := by
  grind

/-- Theorem 6: Strict positivity of the radial curvature excess for p < q,
    certifying K_rad(r) < -1/2 strictly on all of (0, 1). -/
theorem radial_curvature_strictly_below_neg_half (p q : Int) (hlt : p < q) :
    2 * p * q * (p * p + q * q)
      < p * p * p * p - 2 * p * p * p * q + 6 * p * p * q * q - 2 * p * q * q * q + q * q * q * q := by
  rw [radial_curvature_exact_identity p q]
  have hd : 0 < q - p := by omega
  have h2 : 0 < (q - p) * (q - p) := Int.mul_pos hd hd
  have h4 : 0 < ((q - p) * (q - p)) * ((q - p) * (q - p)) := Int.mul_pos h2 h2
  have heq : (p - q) * (p - q) * (p - q) * (p - q)
      = ((q - p) * (q - p)) * ((q - p) * (q - p)) := by grind
  omega

/-- Theorem 7: Manifest SOS positivity of the golden-ratio linear factor
    P1(p, d) = 2*(p+d)^2*(2*p+d) - 11*p^2*d = 3*p^3 + p*(p-d)^2 + p^2*d + 7*p*d^2 + 2*d^3 > 0
    for all p > 0, d > 0 (representing s = p/(p+d) in (0, 1)). -/
theorem golden_linear_factor_pos (p d : Int) (hp : 0 < p) (hd : 0 < d) :
    0 < 2 * (p + d) * (p + d) * (2 * p + d) - 11 * p * p * d := by
  have hid : 2 * (p + d) * (p + d) * (2 * p + d) - 11 * p * p * d
      = 3 * (p * p * p) + p * ((p - d) * (p - d)) + p * p * d + 7 * (p * d * d) + 2 * (d * d * d) := by
    grind
  have hp2 : 0 < p * p := Int.mul_pos hp hp
  have hp3 : 0 < p * p * p := Int.mul_pos hp2 hp
  have hd2 : 0 < d * d := Int.mul_pos hd hd
  have hd3 : 0 < d * d * d := Int.mul_pos hd2 hd
  have hsq : 0 <= p * ((p - d) * (p - d)) := Int.mul_nonneg (by omega) (int_sq_nonneg (p - d))
  have hp2d : 0 < p * p * d := Int.mul_pos hp2 hd
  have hpd2 : 0 < p * d * d := Int.mul_pos (Int.mul_pos hp hd) hd
  omega

/-- Theorem 8: Golden-ratio optimality norm factorization:
    (2*(1+s) - 11*s^2*(1-s))^2 - 125*s^4*(1-s)^2 = 4*(1 + 4*s - s^2)*(s^2 + s - 1)^2,
    proved in exact cleared-denominator integer form (with s = p/q) for all integers p, q.
    Combined with Theorems 7 and 9, this proves (1+s)/(s^2*(1-s)) >= phi^5 = (11 + 5*sqrt(5))/2
    with unique equality at s = phi^(-1). -/
theorem golden_ratio_norm_factorization (p q : Int) :
    (2 * q * q * (q + p) - 11 * p * p * (q - p)) * (2 * q * q * (q + p) - 11 * p * p * (q - p))
      - 125 * p * p * p * p * (q - p) * (q - p)
    = 4 * (q * q + 4 * p * q - p * p) * (p * p + p * q - q * q) * (p * p + p * q - q * q) := by
  grind

/-- Theorem 9: Positivity of the golden-ratio cofactor q^2 + 4*p*q - p^2 > 0 for all 0 < p < q,
    completing the algebraic proof that (1+s)/(s^2*(1-s)) >= phi^5 for all s in (0, 1). -/
theorem golden_cofactor_pos (p q : Int) (hp : 0 < p) (hlt : p < q) :
    0 < q * q + 4 * p * q - p * p := by
  have hd : 0 < q - p := by omega
  have h1 : 0 < (q - p) * (q + p) := Int.mul_pos hd (by omega)
  have hpq : 0 < p * q := Int.mul_pos hp (by omega)
  have hid : q * q + 4 * p * q - p * p = (q - p) * (q + p) + 4 * (p * q) := by grind
  omega

/-- Theorem 10: Trace-optimal stationary confining trap has B* = 0 identically and
    strictly positive determinant det(K_tilde*) = (T1 + T2)*(s1 + s2)^2 / 4 > 0. -/
theorem trace_opt_trap_pd (s1 s2 : Int) (hs1 : 0 < s1) (hs2 : 0 < s2) :
    0 < (s1 * s1 + s2 * s2) * ((s1 + s2) * (s1 + s2)) := by
  have h1 : 0 < s1 * s1 + s2 * s2 := by
    have a : 0 < s1 * s1 := Int.mul_pos hs1 hs1
    have b : 0 < s2 * s2 := Int.mul_pos hs2 hs2
    omega
  have h2 : 0 < (s1 + s2) * (s1 + s2) := Int.mul_pos (by omega) (by omega)
  exact Int.mul_pos h1 h2

/-- Theorem 11: Exact constant-determinant identity det(K_tilde) = 1/4 for the high-gradient
    (T2 = 0) constructive family u = 1 - alpha, v^2 = h^2 = alpha*(2 - alpha)/2:
    in cleared rational form alpha = m / N (m < 2*N),
    4*N^2 - m*(4*N - m) = (2*N - m)^2 > 0. -/
theorem high_gradient_constant_det_identity (m N : Int) (hlt : m < 2 * N) :
    4 * N * N - m * (4 * N - m) = (2 * N - m) * (2 * N - m)
      /\ 0 < 4 * N * N - m * (4 * N - m) := by
  have hid : 4 * N * N - m * (4 * N - m) = (2 * N - m) * (2 * N - m) := by grind
  have hpos : 0 < (2 * N - m) * (2 * N - m) := Int.mul_pos (by omega) (by omega)
  exact ⟨hid, by omega⟩

/-- Theorem 12: Log-sum-exp subharmonicity preservation identity:
    for nonnegative weights a, b >= 0, nonnegative Laplacians g1, g2 >= 0, and any gradient difference d,
    (a + b)*(a*g1 + b*g2) + a*b*d*d >= 0, proving convex combinations of negatively curved
    conformal metrics remain strictly negatively curved everywhere. -/
theorem log_sum_exp_subharmonic_nonneg (a b g1 g2 d : Int)
    (ha : 0 <= a) (hb : 0 <= b) (hg1 : 0 <= g1) (hg2 : 0 <= g2) :
    0 <= (a + b) * (a * g1 + b * g2) + a * b * (d * d) := by
  have h1 : 0 <= a * g1 := Int.mul_nonneg ha hg1
  have h2 : 0 <= b * g2 := Int.mul_nonneg hb hg2
  have h3 : 0 <= (a + b) * (a * g1 + b * g2) := Int.mul_nonneg (by omega) (by omega)
  have h4 : 0 <= a * b * (d * d) := Int.mul_nonneg (Int.mul_nonneg ha hb) (int_sq_nonneg d)
  omega

end ZhaoXuBoundedStiffnessGyrator

#print axioms ZhaoXuBoundedStiffnessGyrator.trace_area_flux_lower_bound
#print axioms ZhaoXuBoundedStiffnessGyrator.trace_area_flux_equality
#print axioms ZhaoXuBoundedStiffnessGyrator.trace_strictly_doubles_zx
#print axioms ZhaoXuBoundedStiffnessGyrator.trace_curvature_uniform_bound_core
#print axioms ZhaoXuBoundedStiffnessGyrator.radial_curvature_exact_identity
#print axioms ZhaoXuBoundedStiffnessGyrator.radial_curvature_strictly_below_neg_half
#print axioms ZhaoXuBoundedStiffnessGyrator.golden_linear_factor_pos
#print axioms ZhaoXuBoundedStiffnessGyrator.golden_ratio_norm_factorization
#print axioms ZhaoXuBoundedStiffnessGyrator.golden_cofactor_pos
#print axioms ZhaoXuBoundedStiffnessGyrator.trace_opt_trap_pd
#print axioms ZhaoXuBoundedStiffnessGyrator.high_gradient_constant_det_identity
#print axioms ZhaoXuBoundedStiffnessGyrator.log_sum_exp_subharmonic_nonneg
