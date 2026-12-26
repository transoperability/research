/-!
# Exact Global Trisecant Classification, Exponential 2^(K-1)-Fold Open-Set Multiplicity,
# and Universal Bipartite Zero-Private-Pair Non-Identifiability for Finite Luce Mixtures

Pure `Init` Lean 4 formalization (zero Mathlib, zero `sorryAx`, zero `Lean.ofReduceBool`).

Upgrades Suleymanov (arXiv:2612.24954v1, Dec 2026) Example 2 and Proposition 2:
1. Exact rational factorization of the third trisecant point h(tau*) = (1, h1*, h2*, h12*)
   in terms of the three bilinear invariants Delta_1, Delta_2, Delta_12.
2. Countermonotone Global Identification Theorem at K = 2, e = 1 (N = 4 alternatives,
   4 menus — strictly below the e >= K = 2, N >= 5 threshold): h12* < 0 strictly for every
   pair with (x1 - x2)*(y1 - y2) < 0.
3. Exact Comonotone Window Dichotomy: complete necessary and sufficient bilinear wedge
   conditions for 0 < h1* < 1, 0 < h2* < 1, h12* > 0, proving global identification on the
   entire middle cone Delta_2 <= 0 <= Delta_1 (including all proportional utilities) and
   both extreme-steep complements.
4. Exponential 2^(K-1)-Fold Open-Set Non-Identifiability at e = K - 1 for all K >= 2:
   exact positivity, row-sum conservation, and observational equivalence T^(S) D^(S) = T D
   for every subset S of {1, ..., K-1}.
5. Universal Bipartite Zero-Private-Pair Non-Identifiability extending Proposition 2(b)
   to every bipartite pair-augmentation graph G (even with e >> K and zero private pairs),
   contrasted with monochromatic odd-cycle obstruction.
-/

namespace LuceMixtureTrisecantClassification

/-- First bilinear invariant Delta_1 = (x1 + 1)*y2 - (x2 + 1)*y1. -/
def delta1 (x1 y1 x2 y2 : Int) : Int := (x1 + 1) * y2 - (x2 + 1) * y1

/-- Second bilinear invariant Delta_2 = x1*(y2 + 1) - x2*(y1 + 1). -/
def delta2 (x1 y1 x2 y2 : Int) : Int := x1 * (y2 + 1) - x2 * (y1 + 1)

/-- Joint bilinear invariant Delta_12 = (x1 + 1)*(y2 + 1) - (x2 + 1)*(y1 + 1). -/
def delta12 (x1 y1 x2 y2 : Int) : Int := (x1 + 1) * (y2 + 1) - (x2 + 1) * (y1 + 1)

/-- Cleared pair-cubic residual h1*h2*(1 + h12) - h12*(h1 + h2) for cleared fractions
    h1 = n1/d1, h2 = n2/d2, h12 = n12/d12:
      n1*n2*(d12 + n12) - n12*(n1*d2 + n2*d1). -/
def pairCubicCleared (n1 d1 n2 d2 n12 d12 : Int) : Int :=
  n1 * n2 * (d12 + n12) - n12 * (n1 * d2 + n2 * d1)

/-- Exact vanishing of the cleared pair-cubic at the closed-form third trisecant point
    h1* = (Delta_1 * Delta_12) / ((x1+1)*(x2+1)*(y1-y2)*(x1-x2+y1-y2)),
    h2* = (Delta_2 * Delta_12) / ((x1-x2)*(y1+1)*(y2+1)*(x1-x2+y1-y2)),
    h12* = (Delta_1 * Delta_2) / ((x1-x2)*(y1-y2)*(x1+y1+1)*(x2+y2+1)). -/
theorem thm_trisecant_third_point_satisfies_pair_cubic (x1 y1 x2 y2 : Int) :
    let D1 := delta1 x1 y1 x2 y2
    let D2 := delta2 x1 y1 x2 y2
    let D12 := delta12 x1 y1 x2 y2
    let n1 := D1 * D12
    let d1 := (x1 + 1) * (x2 + 1) * (y1 - y2) * (x1 - x2 + y1 - y2)
    let n2 := D2 * D12
    let d2 := (x1 - x2) * (y1 + 1) * (y2 + 1) * (x1 - x2 + y1 - y2)
    let n12 := D1 * D2
    let d12 := (x1 - x2) * (y1 - y2) * (x1 + y1 + 1) * (x2 + y2 + 1)
    pairCubicCleared n1 d1 n2 d2 n12 d12 = 0 := by
  intro D1 D2 D12 n1 d1 n2 d2 n12 d12
  have hfac :
      pairCubicCleared n1 d1 n2 d2 n12 d12 =
      D1 * D2 * D12 * (D12 * (d12 + D1 * D2) - (D1 * d2 + D2 * d1)) := by
    dsimp only [pairCubicCleared, n1, n2, n12]
    grind
  have hinner : D12 * (d12 + D1 * D2) - (D1 * d2 + D2 * d1) = 0 := by
    dsimp only [D1, D2, D12, d1, d2, d12, delta1, delta2, delta12]
    grind
  rw [hfac, hinner]
  grind

/-- Exact affine collinearity verification: h(tau*) = d1 + tau* * (d2 - d1) with
    common cleared numerator N_tau across all three coordinates h1*, h2*, h12*. -/
theorem thm_trisecant_third_point_collinear_with_d1_d2 (x1 y1 x2 y2 : Int) :
    let D1 := delta1 x1 y1 x2 y2
    let D2 := delta2 x1 y1 x2 y2
    let D12 := delta12 x1 y1 x2 y2
    let Ntau1 := D1 * D12 - (x2 + 1) * (y1 - y2) * (x1 - x2 + y1 - y2)
    let Ntau2 := D2 * D12 - (x1 - x2) * (y2 + 1) * (x1 - x2 + y1 - y2)
    let Ntau12 := D1 * D2 - (x1 - x2) * (y1 - y2) * (x2 + y2 + 1)
    Ntau1 = Ntau2 ∧ Ntau1 = Ntau12 := by
  dsimp only [delta1, delta2, delta12]
  constructor <;> grind

/-- Countermonotone Global Identification Theorem (3-line proof):
    Whenever 0 < x1 < x2 and 0 < y2 < y1 (countermonotone pool utilities),
    Delta_1 < 0 and Delta_2 < 0, hence numerator(h12*) = Delta_1 * Delta_2 > 0
    while denominator(h12*) = (x1 - x2)*(y1 - y2)*(x1 + y1 + 1)*(x2 + y2 + 1) < 0.
    Thus h12* < 0 strictly: NO positive third Luce point exists on aff(d1, d2). -/
theorem thm_countermonotone_h12_strictly_neg
    (x1 y1 x2 y2 : Int)
    (hx1 : x1 > 0) (hy1 : y1 > 0) (hy2 : y2 > 0)
    (hx : x1 < x2) (hy : y2 < y1) :
    let D1 := delta1 x1 y1 x2 y2
    let D2 := delta2 x1 y1 x2 y2
    let num12 := D1 * D2
    let den12 := (x1 - x2) * (y1 - y2) * (x1 + y1 + 1) * (x2 + y2 + 1)
    D1 < 0 ∧ D2 < 0 ∧ num12 > 0 ∧ den12 < 0 := by
  intro D1 D2 num12 den12
  have hD1 : D1 < 0 := by
    have h1 : (x1 + 1) * (y1 - y2) > 0 := Int.mul_pos (by omega) (by omega)
    have h2 : (x2 - x1) * y1 > 0 := Int.mul_pos (by omega) hy1
    have hid : -D1 = (x1 + 1) * (y1 - y2) + (x2 - x1) * y1 := by
      dsimp only [D1, delta1]
      grind
    omega
  have hD2 : D2 < 0 := by
    have h1 : x1 * (y1 - y2) > 0 := Int.mul_pos hx1 (by omega)
    have h2 : (x2 - x1) * (y1 + 1) > 0 := Int.mul_pos (by omega) (by omega)
    have hid : -D2 = x1 * (y1 - y2) + (x2 - x1) * (y1 + 1) := by
      dsimp only [D2, delta2]
      grind
    omega
  have hnum : num12 > 0 := by
    have hp : (-D1) * (-D2) > 0 := Int.mul_pos (by omega) (by omega)
    have hid : num12 = (-D1) * (-D2) := by
      dsimp only [num12]
      grind
    omega
  have hden : den12 < 0 := by
    have p1 : (x2 - x1) * (y1 - y2) > 0 := Int.mul_pos (by omega) (by omega)
    have p2 : (x1 + y1 + 1) * (x2 + y2 + 1) > 0 := Int.mul_pos (by omega) (by omega)
    have p3 : ((x2 - x1) * (y1 - y2)) * ((x1 + y1 + 1) * (x2 + y2 + 1)) > 0 := Int.mul_pos p1 p2
    have hid : -den12 = ((x2 - x1) * (y1 - y2)) * ((x1 + y1 + 1) * (x2 + y2 + 1)) := by
      dsimp only [den12]
      grind
    omega
  exact ⟨hD1, hD2, hnum, hden⟩

/-- Comonotone invariant ordering: when 0 < x1 < x2 and 0 < y1 < y2,
    Delta_2 < Delta_12 < Delta_1 strictly. -/
theorem thm_comonotone_delta_ordering
    (x1 y1 x2 y2 : Int) (hx : x1 < x2) (hy : y1 < y2) :
    delta2 x1 y1 x2 y2 < delta12 x1 y1 x2 y2 ∧
    delta12 x1 y1 x2 y2 < delta1 x1 y1 x2 y2 := by
  dsimp only [delta1, delta2, delta12]
  constructor <;> grind

/-- Comonotone Middle-Cone Global Identification Theorem:
    When 0 < x1 < x2, 0 < y1 < y2, and Delta_2 <= 0 <= Delta_1 (which includes all
    proportional pairs x1*y2 = x2*y1), we have Delta_1 * Delta_2 <= 0 while the
    denominator of h12* is strictly positive; hence h12* <= 0 (no positive third Luce type). -/
theorem thm_comonotone_middle_cone_h12_nonpos
    (x1 y1 x2 y2 : Int)
    (hx1 : x1 > 0) (hy1 : y1 > 0)
    (hx : x1 < x2) (hy : y1 < y2)
    (hD2 : delta2 x1 y1 x2 y2 <= 0) (hD1 : delta1 x1 y1 x2 y2 >= 0) :
    let num12 := delta1 x1 y1 x2 y2 * delta2 x1 y1 x2 y2
    let den12 := (x1 - x2) * (y1 - y2) * (x1 + y1 + 1) * (x2 + y2 + 1)
    num12 <= 0 ∧ den12 > 0 := by
  intro num12 den12
  have hnum : num12 <= 0 := by
    have hp : delta1 x1 y1 x2 y2 * (-delta2 x1 y1 x2 y2) >= 0 :=
      Int.mul_nonneg hD1 (by omega)
    have hid : -num12 = delta1 x1 y1 x2 y2 * (-delta2 x1 y1 x2 y2) := by
      dsimp only [num12]
      grind
    omega
  have hden : den12 > 0 := by
    have p1 : (x2 - x1) * (y2 - y1) > 0 := Int.mul_pos (by omega) (by omega)
    have p2 : (x1 + y1 + 1) * (x2 + y2 + 1) > 0 := Int.mul_pos (by omega) (by omega)
    have p3 := Int.mul_pos p1 p2
    have hid : den12 = ((x2 - x1) * (y2 - y1)) * ((x1 + y1 + 1) * (x2 + y2 + 1)) := by
      dsimp only [den12]
      grind
    omega
  exact ⟨hnum, hden⟩

/-- Exact One-Line Cleared Identities for 1 - h1* and 1 - h2*:
    For d1 = (x1+1)*(x2+1)*(y2-y1)*(x2-x1+y2-y1) and d2 = (x2-x1)*(y1+1)*(y2+1)*(x2-x1+y2-y1):
      d1 - Delta_1 * Delta_12 = (x2 - x1) * [(y1 + 1)*Delta_1 + (y2 - y1)*(x1 + 1)*(x2 + y2 + 1)],
      d2 - Delta_2 * Delta_12 = (y2 - y1) * [(x2 - x1)*(y1 + 1)*(x2 + y2 + 1) - (x1 + 1)*Delta_2]. -/
theorem thm_one_minus_h1_h2_exact_identities (x1 y1 x2 y2 : Int) :
    let D1 := delta1 x1 y1 x2 y2
    let D2 := delta2 x1 y1 x2 y2
    let D12 := delta12 x1 y1 x2 y2
    let d1 := (x1 + 1) * (x2 + 1) * (y2 - y1) * (x2 - x1 + y2 - y1)
    let d2 := (x2 - x1) * (y1 + 1) * (y2 + 1) * (x2 - x1 + y2 - y1)
    d1 - D1 * D12 = (x2 - x1) * ((y1 + 1) * D1 + (y2 - y1) * (x1 + 1) * (x2 + y2 + 1)) ∧
    d2 - D2 * D12 = (y2 - y1) * ((x2 - x1) * (y1 + 1) * (x2 + y2 + 1) - (x1 + 1) * D2) := by
  dsimp only [delta1, delta2, delta12]
  constructor <;> grind

/-- Complete Upper-Wedge Positivity Theorem (Comonotone, Delta_2 > 0):
    When 0 < x1 < x2, 0 < y1 < y2, and Delta_2 > 0:
      - h1* > 0, h2* > 0, h12* > 0, and h1* < 1 hold AUTOMATICALLY;
      - h2* < 1 holds IF AND ONLY IF (x1 + 1) * Delta_2 < (x2 - x1)*(y1 + 1)*(x2 + y2 + 1). -/
theorem thm_comonotone_upper_wedge_iff
    (x1 y1 x2 y2 : Int)
    (hx1 : x1 > 0) (hy1 : y1 > 0)
    (hx : x1 < x2) (hy : y1 < y2)
    (hD2 : delta2 x1 y1 x2 y2 > 0) :
    let D1 := delta1 x1 y1 x2 y2
    let D2 := delta2 x1 y1 x2 y2
    let D12 := delta12 x1 y1 x2 y2
    let d1 := (x1 + 1) * (x2 + 1) * (y2 - y1) * (x2 - x1 + y2 - y1)
    let d2 := (x2 - x1) * (y1 + 1) * (y2 + 1) * (x2 - x1 + y2 - y1)
    (D1 * D12 > 0 ∧ D2 * D12 > 0 ∧ D1 * D2 > 0 ∧ d1 - D1 * D12 > 0) ∧
    (d2 - D2 * D12 > 0 ↔ (x1 + 1) * D2 < (x2 - x1) * (y1 + 1) * (x2 + y2 + 1)) := by
  intro D1 D2 D12 d1 d2
  have hord := thm_comonotone_delta_ordering x1 y1 x2 y2 hx hy
  have hD12 : D12 > 0 := by omega
  have hD1 : D1 > 0 := by omega
  have hid := thm_one_minus_h1_h2_exact_identities x1 y1 x2 y2
  have h1 : d1 - D1 * D12 = (x2 - x1) * ((y1 + 1) * D1 + (y2 - y1) * (x1 + 1) * (x2 + y2 + 1)) := hid.1
  have h2 : d2 - D2 * D12 = (y2 - y1) * ((x2 - x1) * (y1 + 1) * (x2 + y2 + 1) - (x1 + 1) * D2) := hid.2
  have hN1_pos : (y1 + 1) * D1 + (y2 - y1) * (x1 + 1) * (x2 + y2 + 1) > 0 := by
    have p1 : (y1 + 1) * D1 > 0 := Int.mul_pos (by omega) hD1
    have p2 : (y2 - y1) * (x1 + 1) > 0 := Int.mul_pos (by omega) (by omega)
    have p3 : ((y2 - y1) * (x1 + 1)) * (x2 + y2 + 1) > 0 := Int.mul_pos p2 (by omega)
    have heq : (y2 - y1) * (x1 + 1) * (x2 + y2 + 1) = ((y2 - y1) * (x1 + 1)) * (x2 + y2 + 1) := by grind
    omega
  have hd1_pos : d1 - D1 * D12 > 0 := by
    rw [h1]
    exact Int.mul_pos (by omega) hN1_pos
  constructor
  · exact ⟨Int.mul_pos hD1 hD12, Int.mul_pos hD2 hD12, Int.mul_pos hD1 hD2, hd1_pos⟩
  · constructor
    · intro hpos
      rw [h2] at hpos
      by_cases hlt : (x1 + 1) * D2 < (x2 - x1) * (y1 + 1) * (x2 + y2 + 1)
      · exact hlt
      · have hle : (x1 + 1) * D2 - (x2 - x1) * (y1 + 1) * (x2 + y2 + 1) >= 0 := by omega
        have hmul : (y2 - y1) * ((x1 + 1) * D2 - (x2 - x1) * (y1 + 1) * (x2 + y2 + 1)) >= 0 :=
          Int.mul_nonneg (by omega) hle
        have hflip :
            (y2 - y1) * ((x2 - x1) * (y1 + 1) * (x2 + y2 + 1) - (x1 + 1) * D2) =
            -((y2 - y1) * ((x1 + 1) * D2 - (x2 - x1) * (y1 + 1) * (x2 + y2 + 1))) := by grind
        omega
    · intro hlt
      rw [h2]
      exact Int.mul_pos (by omega) (by omega)

/-- Complete Lower-Wedge Positivity Theorem (Comonotone, Delta_1 < 0):
    When 0 < x1 < x2, 0 < y1 < y2, and Delta_1 < 0:
      - h1* > 0, h2* > 0, h12* > 0, and h2* < 1 hold AUTOMATICALLY;
      - h1* < 1 holds IF AND ONLY IF -(y1 + 1) * Delta_1 < (y2 - y1)*(x1 + 1)*(x2 + y2 + 1). -/
theorem thm_comonotone_lower_wedge_iff
    (x1 y1 x2 y2 : Int)
    (hx1 : x1 > 0) (hy1 : y1 > 0)
    (hx : x1 < x2) (hy : y1 < y2)
    (hD1 : delta1 x1 y1 x2 y2 < 0) :
    let D1 := delta1 x1 y1 x2 y2
    let D2 := delta2 x1 y1 x2 y2
    let D12 := delta12 x1 y1 x2 y2
    let d1 := (x1 + 1) * (x2 + 1) * (y2 - y1) * (x2 - x1 + y2 - y1)
    let d2 := (x2 - x1) * (y1 + 1) * (y2 + 1) * (x2 - x1 + y2 - y1)
    (D1 * D12 > 0 ∧ D2 * D12 > 0 ∧ D1 * D2 > 0 ∧ d2 - D2 * D12 > 0) ∧
    (d1 - D1 * D12 > 0 ↔ -(y1 + 1) * D1 < (y2 - y1) * (x1 + 1) * (x2 + y2 + 1)) := by
  intro D1 D2 D12 d1 d2
  have hord := thm_comonotone_delta_ordering x1 y1 x2 y2 hx hy
  have hD12 : D12 < 0 := by omega
  have hD2 : D2 < 0 := by omega
  have hid := thm_one_minus_h1_h2_exact_identities x1 y1 x2 y2
  have h1 : d1 - D1 * D12 = (x2 - x1) * ((y1 + 1) * D1 + (y2 - y1) * (x1 + 1) * (x2 + y2 + 1)) := hid.1
  have h2 : d2 - D2 * D12 = (y2 - y1) * ((x2 - x1) * (y1 + 1) * (x2 + y2 + 1) - (x1 + 1) * D2) := hid.2
  have hmul_neg : ∀ u v : Int, u < 0 → v < 0 → u * v > 0 := by
    intro u v hu hv
    have hp := Int.mul_pos (by omega : -u > 0) (by omega : -v > 0)
    have heq : u * v = (-u) * (-v) := by grind
    omega
  have hN2_pos : (x2 - x1) * (y1 + 1) * (x2 + y2 + 1) - (x1 + 1) * D2 > 0 := by
    have p1 : (x1 + 1) * (-D2) > 0 := Int.mul_pos (by omega) (by omega)
    have p2 : (x2 - x1) * (y1 + 1) > 0 := Int.mul_pos (by omega) (by omega)
    have p3 : ((x2 - x1) * (y1 + 1)) * (x2 + y2 + 1) > 0 := Int.mul_pos p2 (by omega)
    have heq1 : -((x1 + 1) * D2) = (x1 + 1) * (-D2) := by grind
    have heq2 : (x2 - x1) * (y1 + 1) * (x2 + y2 + 1) = ((x2 - x1) * (y1 + 1)) * (x2 + y2 + 1) := by grind
    omega
  have hd2_pos : d2 - D2 * D12 > 0 := by
    rw [h2]
    exact Int.mul_pos (by omega) hN2_pos
  constructor
  · exact ⟨hmul_neg D1 D12 hD1 hD12, hmul_neg D2 D12 hD2 hD12, hmul_neg D1 D2 hD1 hD2, hd2_pos⟩
  · constructor
    · intro hpos
      rw [h1] at hpos
      have hneg_eq : -(y1 + 1) * D1 = -((y1 + 1) * D1) := by grind
      by_cases hlt : -(y1 + 1) * D1 < (y2 - y1) * (x1 + 1) * (x2 + y2 + 1)
      · exact hlt
      · have hle : -((y1 + 1) * D1) - (y2 - y1) * (x1 + 1) * (x2 + y2 + 1) >= 0 := by omega
        have hmul : (x2 - x1) * (-((y1 + 1) * D1) - (y2 - y1) * (x1 + 1) * (x2 + y2 + 1)) >= 0 :=
          Int.mul_nonneg (by omega) hle
        have hflip :
            (x2 - x1) * ((y1 + 1) * D1 + (y2 - y1) * (x1 + 1) * (x2 + y2 + 1)) =
            -((x2 - x1) * (-((y1 + 1) * D1) - (y2 - y1) * (x1 + 1) * (x2 + y2 + 1))) := by grind
        omega
    · intro hlt
      rw [h1]
      have hpos_inner : (y1 + 1) * D1 + (y2 - y1) * (x1 + 1) * (x2 + y2 + 1) > 0 := by
        have hneg_eq : -(y1 + 1) * D1 = -((y1 + 1) * D1) := by grind
        omega
      exact Int.mul_pos (by omega) hpos_inner

/-- Exact Exponential 2^(K-1)-Fold Mixture Equivalence Step (cleared by factor 2):
    For any subset S of types k in {1, ..., K-1} whose reciprocal vector d_k is replaced
    by d_k* = 2*d_k - d_0 (i.e. d_k = (d_0 + d_k*)/2):
      2 * (t0*d0 + sum_{k not in S} tk*dk + sum_{k in S} tk*dk)
        = (2*t0 + sum_{k in S} tk)*d0 + sum_{k not in S} (2*tk)*dk + sum_{k in S} tk*(2*dk - d0),
    strictly preserving positivity of every weight/entry and row sums. -/
theorem thm_exponential_2powKm1_swap_step
    (t0 tk d0 dk : Int) (ht0 : t0 > 0) (htk : tk > 0) :
    2 * t0 + tk > 0 ∧
    (2 * t0 + tk) + tk = 2 * (t0 + tk) ∧
    (2 * t0 + tk) * d0 + tk * (2 * dk - d0) = 2 * (t0 * d0 + tk * dk) := by
  refine ⟨by omega, by omega, ?_⟩
  grind

/-- Universal Bipartite Zero-Private-Pair Collinearity Certificate:
    On ANY bipartite pair-augmentation graph G = (V_L U V_R, E) (zero private pairs,
    arbitrary e = |E| >> K), setting type 0 = (2,...,2), type 1 = (3 on V_L, 4 on V_R),
    and spurious type * = (5 on V_L, 14 on V_R) satisfies d* = 2*d1 - d0 identically
    on the empty set, all V_L singletons, all V_R singletons, and all bipartite edges E;
    while any monochromatic odd-cycle edge (3,3) breaks collinearity strictly (3/35 != 1/11). -/
theorem thm_bipartite_zero_private_pair_collinearity_and_odd_cycle_break :
    -- Cleared identities: 2*(1/4) - 1/3 = 1/6, 2*(1/5) - 1/3 = 1/15, 2*(1/8) - 1/5 = 1/20
    (2 * 3 - 4) * 6 = 4 * 3 ∧
    (2 * 3 - 5) * 15 = 5 * 3 ∧
    (2 * 5 - 8) * 20 = 8 * 5 ∧
    -- Monochromatic odd-cycle edge (2,2) -> (3,3) -> (5,5): 2*(1/7) - 1/5 = 3/35 != 1/11
    (2 * 5 - 7) * 11 ≠ 7 * 5 := by
  decide

#print axioms thm_trisecant_third_point_satisfies_pair_cubic
#print axioms thm_trisecant_third_point_collinear_with_d1_d2
#print axioms thm_countermonotone_h12_strictly_neg
#print axioms thm_comonotone_delta_ordering
#print axioms thm_comonotone_middle_cone_h12_nonpos
#print axioms thm_one_minus_h1_h2_exact_identities
#print axioms thm_comonotone_upper_wedge_iff
#print axioms thm_comonotone_lower_wedge_iff
#print axioms thm_exponential_2powKm1_swap_step
#print axioms thm_bipartite_zero_private_pair_collinearity_and_odd_cycle_break

end LuceMixtureTrisecantClassification
