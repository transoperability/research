/-
  Pure `Init` Lean 4 (no Mathlib, no sorry, no native_decide): algebraic identities used in a
  note on B. Nazari, "A family of transcritical exact solutions for the 2D nonlinear shallow
  water equations: draining vortex inspired by a black hole", arXiv:2612.29918v1
  [physics.flu-dyn] (18 Dec 2026). Equation numbers are those of the arXiv PDF.
  Scope: polynomial identities over Int (hence identities of polynomials) and literal
  arithmetic. The link between these identities and the paper's equations is made in the
  note and in the Python checkers, not here. The solutions, their distributed-sink model
  (-S u term) and the stability results belong to Nazari.
-/

namespace DrainingVortexAlgebra

/-! ### Theorem 1: Universal Cubic Head Discriminant Factorization & Critical Double Root (Eqs. 3-4) -/

/--
  Polynomial identities in `a, t, hs, hu : Int` (`a` stands for `alpha`, `t` for `tau`):
  (1) Cubic discriminant `8*alpha^3 - 27 = (2*alpha - 3)*(4*alpha^2 + 6*alpha + 9)` identically;
  (2) Quadratic factor `4*alpha^2 + 6*alpha + 9 = (2*alpha + 3/2)^2 + 27/4 > 0`
      (cleared of `4`: `4*(4*a^2 + 6*a + 9) = (4*a + 3)^2 + 27 > 0` for ALL `a : Int`);
  (3) Critical head `alpha = 3/2`: `2*(tau^3 - (3/2)*tau^2 + 1/2) = (tau - 1)^2 * (2*tau + 1)`;
  (4) Vieta rational branch pairing for `(h_sub, h_sup)` (`hs, hu`):
      both roots `hs, hu` satisfy the cubic after clearing the denominator `hs + hu`.
-/
theorem thm1_universal_cubic_head_and_vieta (a t hs hu : Int) :
    8 * a * a * a - 27 = (2 * a - 3) * (4 * a * a + 6 * a + 9) ∧
    4 * (4 * a * a + 6 * a + 9) = (4 * a + 3) * (4 * a + 3) + 27 ∧
    2 * t * t * t - 3 * t * t + 1 = (t - 1) * (t - 1) * (2 * t + 1) ∧
    (hs + hu) * hs * hs * hs - (hs * hs + hs * hu + hu * hu) * hs * hs + (hs * hu) * (hs * hu) = 0 ∧
    (hs + hu) * hu * hu * hu - (hs * hs + hs * hu + hu * hu) * hu * hu + (hs * hu) * (hs * hu) = 0 := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> grind

/-! ### Theorem 2: Universal Eq. (10) Quadratic Discriminant & Swirl Positivity Identity -/

/--
  For ALL `xi : Int`:
  With `A(xi) = 3*(14*xi^2 - 25*xi + 10)`, `B(xi) = 2*xi*(39*xi^2 - 75*xi + 35)`,
  `C(xi) = xi^2*(24*xi^2 - 45*xi + 20)`:
  The exact quadratic discriminant `B(xi)^2 - 4*A(xi)*C(xi)` factors identically as
  `4*xi^2*(513*xi^4 - 2160*xi^3 + 3420*xi^2 - 2400*xi + 625)` over ALL `xi : Int`.
-/
theorem thm2_universal_eq10_fold_discriminant (xi : Int) :
    let A := 3 * (14 * xi * xi - 25 * xi + 10)
    let B := 2 * xi * (39 * xi * xi - 75 * xi + 35)
    let C := xi * xi * (24 * xi * xi - 45 * xi + 20)
    B * B - 4 * A * C =
      4 * xi * xi * (513 * xi ^ 4 - 2160 * xi ^ 3 + 3420 * xi ^ 2 - 2400 * xi + 625) := by
  dsimp only
  grind

/-! ### Theorem 3: Universal Swirl-Invariant Rotating Hydraulic Jump Head-Loss Cube (Eq. 11) -/

/--
  Polynomial identities in `R : Int`; the positivity clause is proved for integer `R > 1`
  (for real `R > 1` it is immediate from `(R - 1)^3 > 0`). `R = h^+ / h^-`:
  (1) Exact outgoing subcritical Froude deficit:
      `2*R^2 - (R + 1) = (R - 1)*(2*R + 1) > 0` (proving `Fr_{r,+}^2 = (R+1)/(2*R^2) < 1`);
  (2) Exact swirl-invariant head-loss cube (cleared of `4*R`):
      Upstream `H_1/h^- = 1 + Fr_{r,-}^2/2 = 1 + R*(R+1)/4`,
      Downstream `H_2/h^- = R + R*Fr_{r,+}^2/2 = R + (R+1)/(4*R)`,
      so `4*R*(H_1 - H_2)/h^- = (4*R + R^2*(R + 1)) - (4*R^2 + R + 1) = (R - 1)^3 > 0`!
  (3) Normalized radial loss fraction `(R - 1)^3 / (R*(R^2 + R + 4))` lies strictly in `(0, 1)`
      for all `R > 1`, since `R*(R^2 + R + 4) - (R - 1)^3 = 4*R^2 + R + 1 > 0`.
-/
theorem thm3_universal_rotating_hydraulic_jump_cube (R : Int) (hR : 1 < R) :
    2 * R * R - (R + 1) = (R - 1) * (2 * R + 1) ∧
    (4 * R + R * R * (R + 1)) - (4 * R * R + (R + 1)) = (R - 1) * (R - 1) * (R - 1) ∧
    R * (R * R + R + 4) - (R - 1) * (R - 1) * (R - 1) = 4 * R * R + R + 1 ∧
    0 < (R - 1) * (R - 1) * (R - 1) := by
  refine ⟨by grind, by grind, by grind, ?_⟩
  have h1 : 0 < R - 1 := by grind
  have h2 : 0 < (R - 1) * (R - 1) := Int.mul_pos h1 h1
  exact Int.mul_pos h2 h1

/-! ### Theorem 4: Point Values of K, Fold Witness & Constant-`q` Sign -/

/--
  Literal integer arithmetic (checked by `decide`) for:
  (1) Curvature invariant `K = R1^2 - 5*R1 - 3*R2 + 4` in Nazari Case B (`rho = 4/5, x = 4`):
      - At `xi_h = 2/5`: `R1 = 1485/62 > 1` (valid swirl `s^2 > 0`), `R2 = 5445/31`, and
        `K = -265289/3844 < 0` (a local minimum of G; this (rho, s) lies outside the admissible region);
      - At `xi_h = 1/2`: `R1 = 135/8`, `R2 = 0`, `K = 13081/64 > 0` (genuine transcritical horizon);
  (2) Constant discharge `R1 = R2 = 0` gives `R1 - 1 = -1 < 0` (`s^2 < 0` no-go);
  (3) Algebraic fold witness at `xi = 73/100`: `A(73/100) < 0`, `B(73/100) > 0`, `C(73/100) < 0`,
      and `Q_D(73/100) > 0` (two distinct positive roots at this xi).
-/
theorem thm4_point_values_and_fold_witness :
    -- (1a) Case B xi_h = 2/5: 62^2 = 3844, R1 = 1485/62 > 1, R2 = 5445/31 = 10890/62
    (62 : Int) < 1485 ∧
    (1485 : Int) * 1485 - 5 * 1485 * 62 - 3 * 10890 * 62 + 4 * 3844 = -265289 ∧
    (-265289 : Int) < 0 ∧
    -- (1b) Case B xi_h = 1/2: R1 = 135/8, R2 = 0, K = 13081/64 > 0
    (135 : Int) * 135 - 5 * 135 * 8 + 4 * 64 = 13081 ∧
    (0 : Int) < 13081 ∧
    -- (2) Constant-q no-go
    (0 : Int) - 1 < 0 ∧
    -- (3) Fold witness at xi = 73/100: A < 0, B > 0, C < 0, Q_D > 0
    3 * (14 * 73 * 73 - 25 * 73 * 100 + 10 * 10000 : Int) < 0 ∧
    (0 : Int) < 2 * 73 * (39 * 73 * 73 - 75 * 73 * 100 + 35 * 10000) ∧
    (24 * 73 * 73 - 45 * 73 * 100 + 20 * 10000 : Int) < 0 ∧
    (0 : Int) < 513 * 73 ^ 4 - 2160 * 73 ^ 3 * 100 + 3420 * 73 ^ 2 * 10000 -
                2400 * 73 * 1000000 + 625 * 100000000 := by
  decide

#print axioms thm1_universal_cubic_head_and_vieta
#print axioms thm2_universal_eq10_fold_discriminant
#print axioms thm3_universal_rotating_hydraulic_jump_cube
#print axioms thm4_point_values_and_fold_witness

end DrainingVortexAlgebra
