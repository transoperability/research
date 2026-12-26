/-
  Pure `Init` Lean 4 seal (no Mathlib, no sorry, no native_decide).
  Reference: Warwick P. Bowen, Nishta Arora, Nathaniel Bawden, Benjamin J. Carey, Chao Meng,
    "Absolute thermodynamic limit to force sensing",
    arXiv:2612.34069v1 [physics.app-ph] (21 Dec 2026), Supplement Eqs. (S73)-(S88), (S127)-(S128).
  Scope:
    (1) Exact coefficient identities for the supplement beam equations; no claim of
        improving the absolute thermodynamic limit (which the original states is
        dynamics-independent).
    (2) beta_1, beta_2 enclosures are rational inputs here; this file does NOT prove
        that they enclose roots of cos b cosh b + 1 = 0 (that is done by the Python
        Taylor-interval check).
-/

namespace BeamClosures

/-! ### Theorem 1: Universal Eccentric-Tension Rectangular Factor & Cantilever Scaling -/

/--
  For ALL integers `b, h, L, E : Int`:
  (1) Rectangular beam (`A = b*h`, `12*I = b*h^3`, top-surface eccentricity `2*e = h`):
      cleared of `4*I`, `e^2 * A / I = 3` identically (`12 * h^2 * (b * h) = 3 * 4 * (b * h^3)`);
  (2) Total compliance factor `1 + e^2*A/I = 4`, so `k''_min = E''*A / (4*L)` (`4 = 1 + 3`);
  (3) Uniform cantilever compliance antiderivative `F(x) = -(L - x)^3`: `F(L) - F(0) = L^3`
      (giving `\int_0^L (L - x)^2 dx = L^3 / 3`, `k''_min = 3 * D'' / L^3`);
  (4) Supplement Eq. (S128) cubic expansion coefficient `5/3 + 2^3/6 = 3` (cleared of `6`).
-/
theorem thm1_universal_eccentric_cantilever_and_s128 (b h L E : Int) :
    12 * (h * h * (b * h)) = 3 * (4 * (b * h * h * h)) ∧
    (1 + 3) * (E * b * h) = 4 * (E * b * h) ∧
    (0 - (L - L) ^ 3) - (0 - (L - 0) ^ 3) = L ^ 3 ∧
    2 * (5 : Int) + 2 ^ 3 = 6 * 3 := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> grind

/-! ### Theorem 2: Universal Quartic Monotonicity for Positive Rational Interval Propagation -/

/--
  For ALL integers `0 <= a < b`, exact quartic monotonicity `a^4 < b^4` guarantees
  that rational interval enclosures for `beta_1, beta_2` propagate rigorously to
  `beta^4 / 4` and `beta^4 / 12`.
-/
theorem thm2_universal_quartic_monotonicity (a b : Int) (ha : 0 ≤ a) (hab : a < b) :
    a * a * a * a < b * b * b * b := by
  have hb : 0 < b := by grind
  have hdiff : 0 < b - a := by grind
  have hsum : 0 < b + a := by grind
  have hsq : 0 < (b - a) * (b + a) := Int.mul_pos hdiff hsum
  have ha2 : 0 ≤ a * a := Int.mul_nonneg ha ha
  have hb2 : 0 < b * b := Int.mul_pos hb hb
  have hsum2 : 0 < b * b + a * a := by grind
  have h4 : 0 < ((b - a) * (b + a)) * (b * b + a * a) := Int.mul_pos hsq hsum2
  have hid : b * b * b * b - a * a * a * a = ((b - a) * (b + a)) * (b * b + a * a) := by grind
  grind

/-! ### Theorem 3: Zero-Axiom Exact Quartic Brackets for Fundamental (`beta_1`) & 2nd Mode (`beta_2`) -/

/--
  Axiom-free certification (`does not depend on any axioms`) propagating the certified
  enclosures `beta_1 in (1.8751040, 1.8751041)` and `beta_2 in (4.6940911, 4.6940912)`:
  (1) Eq. (S78) fundamental stiffness coefficient: `beta_1^4 / 4 in (3.090590, 3.090591)`;
  (2) Eq. (S80) fundamental / absolute-limit ratio: `beta_1^4 / 12 in (1.030196, 1.030197)`;
  (3) Extended 2nd bending mode / absolute-limit ratio: `beta_2^4 / 12 in (40.4599, 40.4600)`,
      strictly exceeding `40x` degradation relative to the absolute thermodynamic limit.
-/
theorem thm3_zero_axiom_quartic_brackets_beta1_and_beta2 :
    let b1Lo7 : Int := 18751040
    let b1Hi7 : Int := 18751041
    let b1Lo8 : Int := 187510406
    let b1Hi8 : Int := 187510407
    let b2Lo : Int := 46940911
    let b2Hi : Int := 46940912
    let p22 : Int := 10 ^ 22
    let p24 : Int := 10 ^ 24
    let p26 : Int := 10 ^ 26
    let p28 : Int := 10 ^ 28
    -- 7-digit enclosure (1.8751040, 1.8751041) propagates rigorously to (3.090590, 3.090592) & (1.030196, 1.030198)
    4 * 3090590 * p22 < b1Lo7 * b1Lo7 * b1Lo7 * b1Lo7 ∧
    b1Hi7 * b1Hi7 * b1Hi7 * b1Hi7 < 4 * 3090592 * p22 ∧
    12 * 1030196 * p22 < b1Lo7 * b1Lo7 * b1Lo7 * b1Lo7 ∧
    b1Hi7 * b1Hi7 * b1Hi7 * b1Hi7 < 12 * 1030198 * p22 ∧
    -- Tighter 8-digit enclosure (1.87510406, 1.87510407) strictly seals (3.090590, 3.090591) & (1.030196, 1.030197)
    4 * 3090590 * p26 < b1Lo8 * b1Lo8 * b1Lo8 * b1Lo8 ∧
    b1Hi8 * b1Hi8 * b1Hi8 * b1Hi8 < 4 * 3090591 * p26 ∧
    12 * 1030196 * p26 < b1Lo8 * b1Lo8 * b1Lo8 * b1Lo8 ∧
    b1Hi8 * b1Hi8 * b1Hi8 * b1Hi8 < 12 * 1030197 * p26 ∧
    -- 2nd bending mode: beta_2^4 / 12 in (40.4599, 40.4600) and > 40
    12 * 404599 * p24 < b2Lo * b2Lo * b2Lo * b2Lo ∧
    b2Hi * b2Hi * b2Hi * b2Hi < 12 * 404600 * p24 ∧
    12 * 40 * p28 < b2Lo * b2Lo * b2Lo * b2Lo := by
  decide

#print axioms thm1_universal_eccentric_cantilever_and_s128
#print axioms thm2_universal_quartic_monotonicity
#print axioms thm3_zero_axiom_quartic_brackets_beta1_and_beta2

end BeamClosures
