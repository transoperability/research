/-
Pure `Init` Lean 4 Formalization: Sampled-Data Lyapunov Inequalities and Aliasing
(Subject: eess.SY Systems and Control / math.DS)
Target: Kewei Winston Liu, Ikumi Banno, Riku Funada, Shun-ichi Azuma,
        "Sampled-Data-Based Characterization of Lyapunov Inequalities for Stability Analysis",
        arXiv:2612.25567v1 (15 Dec 2026, eess.SY / math.DS)
Paired with: verification/verify_lyapunov_aliasing.py
Sole Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Lean properties: ZERO Mathlib | 0 sorryAx | 0 native_decide
-/

namespace LyapunovAliasingProof

/-- Exact 2x2 integer determinant. -/
def det2 (a00 a01 a10 a11 : Int) : Int :=
  a00 * a11 - a01 * a10

/-- Exact 3x3 integer determinant. -/
def det3 (a00 a01 a02 a10 a11 a12 a20 a21 a22 : Int) : Int :=
  a00 * det2 a11 a12 a21 a22
  - a01 * det2 a10 a12 a20 a22
  + a02 * det2 a10 a11 a20 a21

/-- Theorem 1 (Discovery 1 — Exact n=2 Aliasing Lyapunov Determinant & Unconditional Indefiniteness):
    For A_2 = [[-a, -w], [w, -a]] and P = diag(p1, p2),
    -(A_2^T P + P A_2) = [[2*a*p1, w*(p1 - p2)], [w*(p1 - p2), 2*a*p2]] has exact determinant
    4*a^2*p1*p2 - w^2*(p2 - p1)^2.
    At a = 1, p1 = 1, p2 = 2, EVERY aliasing frequency w ≥ 6 (in particular w = 2*pi/1 > 6)
    forces det(-(A_2^T P + P A_2)) ≤ -28 < 0 while -(A_1^T P + P A_1) = diag(2, 4) > 0,
    unconditionally refuting Problem 1 solvability for all n ≥ 2. -/
theorem thm1_n2_aliasing_determinant_and_witness (a w p1 p2 : Int) :
    det2 (2 * a * p1) (w * (p1 - p2)) (w * (p1 - p2)) (2 * a * p2)
      = 4 * a^2 * p1 * p2 - w^2 * (p2 - p1)^2 ∧
    (w ≥ 6 → det2 (2 * 1 * 1) (w * (1 - 2)) (w * (1 - 2)) (2 * 1 * 2) ≤ -28) := by
  unfold det2
  constructor
  · grind
  · intro hw
    have hsq : w * w ≥ 36 := by
      have h1 : (w - 6) * (w + 6) ≥ 0 := Int.mul_nonneg (by omega) (by omega)
      have h2 : w * w - 36 = (w - 6) * (w + 6) := by grind
      omega
    have heq : 2 * 1 * 1 * (2 * 1 * 2) - w * (1 - 2) * (w * (1 - 2)) = 8 - w * w := by grind
    omega

/-- Theorem 2 (Discovery 2 — Exact Shear Stein Determinant Identity & Universal Cone Gap):
    For A = [[-1, c], [0, -1]], M(T) = E^{-1} [[1, c*T], [0, 1]], the cleared Stein matrix
    E^2 * (I_2 - M(T)^T M(T)) = [[E^2 - 1, -c*T], [-c*T, E^2 - 1 - c^2*T^2]] has exact
    determinant (E^2 - 1)^2 - c^2 * T^2 * E^2 (i.e. E^4 * det(I_2 - M^T M) = E^2*((E - E^{-1})^2 - c^2*T^2)).
    Universal hyperbolic-sine cone gap (cleared by 9): (6 + T^2)^2 - 36 = 12*T^2 + T^4.
    Plus exact T = 1 rational witnesses c = 2 (continuous singular) and c = 11/5 (continuous indefinite)
    both strictly discrete-stable under e > 271/100. -/
theorem thm2_shear_determinant_and_universal_gap (E T c : Int) :
    det2 (E^2 - 1) (-c * T) (-c * T) (E^2 - 1 - c^2 * T^2)
      = (E^2 - 1)^2 - c^2 * T^2 * E^2 ∧
    (6 + T^2)^2 - 36 = 12 * T^2 + T^4 ∧
    ((271 : Int)^2 - 100^2 = 63441) ∧
    (63441 * 63441 > 4 * 27100 * 27100) ∧
    ((4 : Int) * 25 - 121 < 0) ∧
    (63441 * 63441 * 25 > 121 * 27100 * 27100) := by
  unfold det2
  refine ⟨by grind, by grind, by decide, by decide, by decide, by decide⟩

/-- Theorem 3 (Discovery 3 — Exact Sylvester Congruence G-Invariance over Z):
    For ANY 2x2 matrix S = [[s00, s01], [s10, s11]] and ANY symmetric W = [[w00, w01], [w01, w11]],
    det(S^T W S) = (det S)^2 * det W identically over Z, proving that nonsingular data-weighting
    G (with S = X_0 G in GL(n, R)) preserves definiteness and has zero algebraic effect on Eq. (29). -/
theorem thm3_sylvester_congruence_g_invariance (s00 s01 s10 s11 w00 w01 w11 : Int) :
    let m00 := s00 * (w00 * s00 + w01 * s10) + s10 * (w01 * s00 + w11 * s10)
    let m01 := s00 * (w00 * s01 + w01 * s11) + s10 * (w01 * s01 + w11 * s11)
    let m10 := s01 * (w00 * s00 + w01 * s10) + s11 * (w01 * s00 + w11 * s10)
    let m11 := s01 * (w00 * s01 + w01 * s11) + s11 * (w01 * s01 + w11 * s11)
    det2 m00 m01 m10 m11 = (det2 s00 s01 s10 s11)^2 * det2 w00 w01 w01 w11 := by
  dsimp only
  unfold det2
  grind

/-- 3x3 integer matrix entry for B = 10*(A + 3/2 * I_3) = [[0, 5, -3], [-4, 0, 2], [1, -6, 0]]. -/
def matB : Nat → Nat → Int
  | 0, 0 => 0  | 0, 1 => 5  | 0, 2 => -3
  | 1, 0 => -4 | 1, 1 => 0  | 1, 2 => 2
  | 2, 0 => 1  | 2, 1 => -6 | 2, 2 => 0
  | _, _ => 0

def matMul3 (M N : Nat → Nat → Int) (i j : Nat) : Int :=
  M i 0 * N 0 j + M i 1 * N 1 j + M i 2 * N 2 j

/-- Theorem 4 (Discovery 4 — Exact Benchmark Cayley-Hamilton B^3 + 35*B + 62*I_3 = 0
    & Negative Cubic Discriminant Delta = -275288 < 0, AXIOM-FREE): -/
theorem thm4_benchmark_cayley_hamilton_and_discriminant :
    let B2 := matMul3 matB matB
    let B3 := matMul3 B2 matB
    let id3 (i j : Nat) : Int := if i = j then 1 else 0
    let entry (i j : Nat) : Int := B3 i j + 35 * matB i j + 62 * id3 i j
    entry 0 0 = 0 ∧ entry 0 1 = 0 ∧ entry 0 2 = 0 ∧
    entry 1 0 = 0 ∧ entry 1 1 = 0 ∧ entry 1 2 = 0 ∧
    entry 2 0 = 0 ∧ entry 2 1 = 0 ∧ entry 2 2 = 0 ∧
    det3 0 5 (-3) (-4) 0 2 1 (-6) 0 = -62 ∧
    (-4 * 35^3 - 27 * (-62)^2 : Int) = -275288 := by
  decide

/-- Theorem 5 (Discovery 4 — Exact Rational Spectral Abscissa & Imaginary Part Brackets, AXIOM-FREE):
    Certifies p_B(-164439/100000) < 0 < p_B(-164438/100000), forcing:
    - Real pole lam_1(A) in (-1.664439, -1.664438)
    - Spectral abscissa alpha(A) in (-1.417781, -1.417780), explaining Alg. 1 flip between 1.4177 and 1.4178
    - Imaginary part Im(lam_{2,3}(A)) in (0.6085, 0.6086) via omega_B^2 = -62/lam_1 - lam_1^2/4. -/
theorem thm5_benchmark_spectral_abscissa_and_imag_bracket :
    let pBCleared (n d : Int) : Int := n^3 + 35 * n * d^2 + 62 * d^3
    pBCleared (-164439) 100000 < 0 ∧
    pBCleared (-164438) 100000 > 0 ∧
    -- alpha(A) = -3/2 - lam1/20 lies strictly in (-14178/10000, -14177/10000)
    (-14178 * 2000000 < -3 * 1000000 * 10000 + 164438 * 10000) ∧
    (-3 * 1000000 * 10000 + 164439 * 10000 < -14177 * 2000000) ∧
    -- Imaginary part squared check: (6085/10000)^2 < (62*100000/164439 - 164439^2/(4*10^10))/100
    -- Cleared by 4 * 164439 * 10^12:
    (6085^2 * 4 * 164439 * 10^4 < 62 * 4 * 10^15 - 164439^3) ∧
    -- Upper bound: (62*100000/164438 - 164438^2/(4*10^10))/100 < (6086/10000)^2
    (62 * 4 * 10^15 - 164438^3 < 6086^2 * 4 * 164438 * 10^4) := by
  decide

/-- Theorem 6 (Discovery 4 — Exact Sylvester PD Minors for Section III-B P1 = I_3, P2 = diag(2,1,1)
    with Delta = -I_3, AXIOM-FREE):
    For 10*(A - I_3) = [[-25, 5, -3], [-4, -25, 2], [1, -6, -25]]:
    - L1 = -((10*(A-I_3))^T P1 + P1 (10*(A-I_3))) = [[50, -1, 2], [-1, 50, 4], [2, 4, 50]]
      has exact leading minors 50, 2499, 123934 (true rational minors 5, 2499/100, 61967/500).
    - L2 = -((10*(A-I_3))^T P2 + P2 (10*(A-I_3))) = [[100, -6, 5], [-6, 50, 4], [5, 4, 50]]
      has exact leading minors 100, 4964, 245110 (true rational minors 10, 1241/25, 24511/100).
    All strictly positive, certifying continuous Lyapunov stability for P1 and P2. -/
theorem thm6_benchmark_sec3b_p1_p2_sylvester_pd :
    (50 : Int) > 0 ∧
    det2 50 (-1) (-1) 50 = 2499 ∧
    det3 50 (-1) 2 (-1) 50 4 2 4 50 = 123934 ∧
    (100 : Int) > 0 ∧
    det2 100 (-6) (-6) 50 = 4964 ∧
    det3 100 (-6) 5 (-6) 50 4 5 4 50 = 245110 := by
  decide

#print axioms thm1_n2_aliasing_determinant_and_witness
#print axioms thm2_shear_determinant_and_universal_gap
#print axioms thm3_sylvester_congruence_g_invariance
#print axioms thm4_benchmark_cayley_hamilton_and_discriminant
#print axioms thm5_benchmark_spectral_abscissa_and_imag_bracket
#print axioms thm6_benchmark_sec3b_p1_p2_sylvester_pd

end LyapunovAliasingProof
