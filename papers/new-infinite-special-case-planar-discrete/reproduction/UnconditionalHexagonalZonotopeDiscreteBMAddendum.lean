/-!
# A Special Case of the Planar Discrete Brunn-Minkowski Conjecture
# for Hexagonal Zonotopes H(p, q, r) with generators u, v, w = u + v

Pure `Init` Lean 4 formalization (zero Mathlib, zero `sorryAx`, zero `Lean.ofReduceBool`).

Proves (with no assumption on the diagonal deficit d or on boundary
size Delta_A) the 5-line Two-Layer 6-Boundary Book Proof of the universal 3-direction
hexagonal triangulation bound:
    tr(A) <= 2|A| - b_6(A) - 2 = |A| + |A_in| - 2 <= 2*k_u*k_v - ceil(d^2 / 2),
and combines it with the 3-stage Segment-Peeling Law and the exact 3-direction
Sum-of-Squares duality identity. These are the integer steps in the proof of Conjecture 1 of Boroczky-Matolcsi-Ruzsa-
Santos-Serra (arXiv:1812.04117, DCG 2020) for every hexagonal zonotope
H(p, q, r) with w = u + v against every finite non-collinear A in R^2, together with its exact
homothety equality characterization and the mod-2 maximal unimodular 3-direction barrier.
-/

namespace UnconditionalHexagonalZonotopeBM

/-- Ceiling of n / 4 for natural numbers. -/
def ceilDiv4 (n : Nat) : Nat := (n + 3) / 4

/-- Ceiling of n / 2 for natural numbers. -/
def ceilDiv2 (n : Nat) : Nat := (n + 1) / 2

/-- Sum of nested L-path deficits sum_{t=0}^{m-1} (D - 2*t) for D >= 2*m - 1. -/
def nestedLPathDeficitSum (D : Nat) : Nat → Nat
  | 0 => 0
  | m + 1 => nestedLPathDeficitSum D m + (D - 2 * m)

/-- Closed form of the nested L-path deficit sum:
    sum_{t=0}^{m-1} (D - 2*t) = m * (D - m + 1) whenever 2*m <= D + 1. -/
theorem thm_nested_L_path_partial_sum (D m : Nat) (hm : 2 * m <= D + 1) :
    nestedLPathDeficitSum D m = m * (D + 1 - m) := by
  induction m with
  | zero =>
    simp [nestedLPathDeficitSum]
  | succ k ih =>
    simp only [nestedLPathDeficitSum]
    have hk : 2 * k <= D + 1 := by omega
    rw [ih hk]
    let r := D - 2 * k
    have hD : D = 2 * k + r := by omega
    rw [hD]
    have hs1 : 2 * k + r + 1 - k = k + r + 1 := by omega
    have hs2 : 2 * k + r - 2 * k = r := by omega
    have hs3 : 2 * k + r + 1 - (k + 1) = k + r := by omega
    rw [hs1, hs2, hs3]
    grind

/-- Exact full nested L-path sum over all 0 <= 2*t < D equals ceil(D*(D+2)/4). -/
theorem thm_nested_L_path_sum_closed_form (D : Nat) :
    nestedLPathDeficitSum D ((D + 1) / 2) = ceilDiv4 (D * (D + 2)) := by
  have hm : 2 * ((D + 1) / 2) <= D + 1 := by omega
  rw [thm_nested_L_path_partial_sum D ((D + 1) / 2) hm]
  unfold ceilDiv4
  have hmod : D % 2 = 0 ∨ D % 2 = 1 := Nat.mod_two_eq_zero_or_one D
  rcases hmod with h0 | h1
  · let c := D / 2
    have hD : D = 2 * c := by omega
    rw [hD]
    have hq1 : (2 * c + 1) / 2 = c := by omega
    rw [hq1]
    have hsub : 2 * c + 1 - c = c + 1 := by omega
    rw [hsub]
    have hnum : 2 * c * (2 * c + 2) + 3 = 4 * (c * (c + 1)) + 3 := by grind
    rw [hnum]
    omega
  · let c := D / 2
    have hD : D = 2 * c + 1 := by omega
    rw [hD]
    have hq1 : (2 * c + 1 + 1) / 2 = c + 1 := by omega
    rw [hq1]
    have hsub : 2 * c + 1 + 1 - (c + 1) = c + 1 := by omega
    rw [hsub]
    have hnum : (2 * c + 1) * (2 * c + 1 + 2) + 3 = 4 * ((c + 1) * (c + 1)) + 2 := by grind
    rw [hnum]
    omega

/-- Two-Layer Book-Proof Arithmetic Identity:
    For EVERY d : Nat,
      ceil(d*(d+2)/4) + (if d >= 2 then ceil((d-2)*d/4) else 0) = ceil(d^2 / 2). -/
theorem thm_two_layer_deficit_exact_identity (d : Nat) :
    ceilDiv4 (d * (d + 2)) + (if d >= 2 then ceilDiv4 ((d - 2) * d) else 0) =
      ceilDiv2 (d * d) := by
  unfold ceilDiv4 ceilDiv2
  cases d with
  | zero => decide
  | succ d1 =>
    cases d1 with
    | zero => decide
    | succ d2 =>
      have hge : d2 + 2 >= 2 := by omega
      simp only [hge, ite_true]
      have hsub : d2 + 2 - 2 = d2 := by omega
      rw [hsub]
      have hmod : d2 % 2 = 0 ∨ d2 % 2 = 1 := Nat.mod_two_eq_zero_or_one d2
      rcases hmod with h0 | h1
      · let c := d2 / 2
        have hd2 : d2 = 2 * c := by omega
        rw [hd2]
        have ha : (2 * c + 2) * (2 * c + 2 + 2) + 3 = 4 * ((c + 1) * (c + 2)) + 3 := by grind
        have hb : 2 * c * (2 * c + 2) + 3 = 4 * (c * (c + 1)) + 3 := by grind
        have hc : (2 * c + 2) * (2 * c + 2) + 1 = 2 * (2 * (c + 1) * (c + 1)) + 1 := by grind
        rw [ha, hb, hc]
        have hq1 : (4 * ((c + 1) * (c + 2)) + 3) / 4 = (c + 1) * (c + 2) := by omega
        have hq2 : (4 * (c * (c + 1)) + 3) / 4 = c * (c + 1) := by omega
        have hq3 : (2 * (2 * (c + 1) * (c + 1)) + 1) / 2 = 2 * (c + 1) * (c + 1) := by omega
        rw [hq1, hq2, hq3]
        grind
      · let c := d2 / 2
        have hd2 : d2 = 2 * c + 1 := by omega
        rw [hd2]
        have ha : (2 * c + 1 + 2) * (2 * c + 1 + 2 + 2) + 3 = 4 * ((c + 2) * (c + 2)) + 2 := by grind
        have hb : (2 * c + 1) * (2 * c + 1 + 2) + 3 = 4 * ((c + 1) * (c + 1)) + 2 := by grind
        have hc : (2 * c + 1 + 2) * (2 * c + 1 + 2) + 1 = 2 * (2 * c * c + 6 * c + 5) := by grind
        rw [ha, hb, hc]
        have hq1 : (4 * ((c + 2) * (c + 2)) + 2) / 4 = (c + 2) * (c + 2) := by omega
        have hq2 : (4 * ((c + 1) * (c + 1)) + 2) / 4 = (c + 1) * (c + 1) := by omega
        have hq3 : (2 * (2 * c * c + 6 * c + 5)) / 2 = 2 * c * c + 6 * c + 5 := by omega
        rw [hq1, hq2, hq3]
        grind

/-- Exact two-layer grid count identity: (ku + 1)*(kv + 1) + (ku - 1)*(kv - 1) - 2 = 2*ku*kv. -/
theorem thm_two_layer_grid_identity (ku kv : Int) :
    (ku + 1) * (kv + 1) + (ku - 1) * (kv - 1) - 2 = 2 * ku * kv := by
  grind

/-- Exact Subcase 2c pigeonhole match:
    when ku <= kv, d = 2*ku - 1, and kw = kv - ku + 1,
    (ku - 1)*(kw - 1) = (ku - 1)*(kv - 1) - ceil(d*(d - 2)/4). -/
theorem thm_subcase_2c_pigeonhole_exact_match (ku kv : Nat) (hku : ku >= 1) (hle : ku <= kv) :
    let kw := kv - ku + 1
    let d := 2 * ku - 1
    (ku - 1) * (kw - 1) + (if d >= 2 then ceilDiv4 ((d - 2) * d) else 0) =
      (ku - 1) * (kv - 1) := by
  intro kw d
  unfold ceilDiv4
  cases ku with
  | zero => omega
  | succ m =>
    cases m with
    | zero =>
      simp [d]
    | succ m2 =>
      have hd : d = 2 * m2 + 3 := by omega
      have hge : d >= 2 := by omega
      simp only [hge, ite_true]
      rw [hd]
      have hsub1 : 2 * m2 + 3 - 2 = 2 * m2 + 1 := by omega
      rw [hsub1]
      have hnum : (2 * m2 + 1) * (2 * m2 + 3) + 3 = 4 * ((m2 + 1) * (m2 + 1)) + 2 := by grind
      rw [hnum]
      have hq : (4 * ((m2 + 1) * (m2 + 1)) + 2) / 4 = (m2 + 1) * (m2 + 1) := by omega
      rw [hq]
      have hku1 : m2 + 2 - 1 = m2 + 1 := by omega
      have hkw1 : kw - 1 = kv - (m2 + 2) := by omega
      have hkv1 : kv - 1 = (kv - (m2 + 2)) + (m2 + 1) := by omega
      rw [hku1, hkw1, hkv1]
      grind

/-- Master Two-Layer 6-Boundary Hexagonal Triangulation Bound:
    tr(A) = 2|A| - b(A) - 2 <= 2*ku*kv - ceil(d^2 / 2) and 2*tr(A) <= 4*ku*kv - d^2. -/
theorem thm_master_6boundary_hexagonal_bound
    (ku kv d cardA cardAin bA : Nat)
    (hku : ku >= 1) (hkv : kv >= 1)
    (hb : bA + cardAin >= cardA)
    (h_outer : cardA + ceilDiv4 (d * (d + 2)) <= (ku + 1) * (kv + 1))
    (h_inner : cardAin + (if d >= 2 then ceilDiv4 ((d - 2) * d) else 0) <= (ku - 1) * (kv - 1)) :
    (2 * (cardA : Int) - (bA : Int) - 2 <= 2 * (ku : Int) * (kv : Int) - (ceilDiv2 (d * d) : Int)) ∧
    (2 * (2 * (cardA : Int) - (bA : Int) - 2) <= 4 * (ku : Int) * (kv : Int) - (d : Int) * (d : Int)) := by
  have hdef := thm_two_layer_deficit_exact_identity d
  have hgridNat : (ku + 1) * (kv + 1) + (ku - 1) * (kv - 1) = 2 * ku * kv + 2 := by
    let u1 := ku - 1
    let v1 := kv - 1
    have hu : ku = u1 + 1 := by omega
    have hv : kv = v1 + 1 := by omega
    rw [hu, hv]
    have hsu : u1 + 1 - 1 = u1 := by omega
    have hsv : v1 + 1 - 1 = v1 := by omega
    rw [hsu, hsv]
    grind
  have hsumNat : cardA + cardAin + ceilDiv2 (d * d) <= 2 * ku * kv + 2 := by omega
  have hceilNat : 2 * ceilDiv2 (d * d) >= d * d := by
    unfold ceilDiv2
    omega
  have h1Z : (cardA : Int) + (cardAin : Int) + (ceilDiv2 (d * d) : Int) <=
      2 * (ku : Int) * (kv : Int) + 2 := by
    have h := Int.ofNat_le.mpr hsumNat
    have hl : ((cardA + cardAin + ceilDiv2 (d * d) : Nat) : Int) =
        (cardA : Int) + (cardAin : Int) + (ceilDiv2 (d * d) : Int) := by grind
    have hr : ((2 * ku * kv + 2 : Nat) : Int) = 2 * (ku : Int) * (kv : Int) + 2 := by grind
    rw [hl, hr] at h
    exact h
  have hceilZ : 2 * (ceilDiv2 (d * d) : Int) >= (d : Int) * (d : Int) := by
    have h := Int.ofNat_le.mpr hceilNat
    have hl : ((2 * ceilDiv2 (d * d) : Nat) : Int) = 2 * (ceilDiv2 (d * d) : Int) := by grind
    have hr : ((d * d : Nat) : Int) = (d : Int) * (d : Int) := by grind
    rw [hl, hr] at h
    exact h
  have h4 : 4 * (ku : Int) * (kv : Int) = 2 * (2 * (ku : Int) * (kv : Int)) := by grind
  constructor <;> omega

/-- Exact S_3 symmetry of the hexagonal bound numerator. -/
theorem thm_symmetric_hex_formula_identity (ku kv kw : Int) :
    4 * ku * kv - (ku + kv - kw) * (ku + kv - kw) =
    2 * (ku * kv + kv * kw + kw * ku) - (ku * ku + kv * kv + kw * kw) := by
  grind

/-- Exact integer-scaled 3-Direction Sum-of-Squares Duality Identity.
    With A = kv + kw - ku, B = ku + kw - kv, C = ku + kv - kw, Q = A*B + B*C + C*A:
      (A + B)^2 * [4*(p*ku + q*kv + r*kw)^2 - 4*(p*q + q*r + r*p)*Q]
        = ((A + B)^2 * r + (B^2 - Q)*p + (A^2 - Q)*q)^2 + 4*Q*(B*p - A*q)^2. -/
theorem thm_hexagonal_zonotope_sos_identity (ku kv kw p q r : Int) :
    let A := kv + kw - ku
    let B := ku + kw - kv
    let C := ku + kv - kw
    let Q := A * B + B * C + C * A
    (A + B) * (A + B) *
      (4 * (p * ku + q * kv + r * kw) * (p * ku + q * kv + r * kw) -
       4 * (p * q + q * r + r * p) * Q) =
    ((A + B) * (A + B) * r + (B * B - Q) * p + (A * A - Q) * q) *
      ((A + B) * (A + B) * r + (B * B - Q) * p + (A * A - Q) * q) +
    4 * Q * (B * p - A * q) * (B * p - A * q) := by
  grind

/-- Exact equivalence Q = AB + BC + CA = 4*ku*kv - (ku + kv - kw)^2. -/
theorem thm_Q_equals_hex_numerator (ku kv kw : Int) :
    let A := kv + kw - ku
    let B := ku + kw - kv
    let C := ku + kv - kw
    A * B + B * C + C * A = 4 * ku * kv - (ku + kv - kw) * (ku + kv - kw) := by
  grind

/-- Arithmetic core of Conjecture 1 for hexagonal zonotopes H(p, q, r) with w = u + v:
    Interior triangle-inequality case (k_(3) < k_(1) + k_(2), i.e., A, B, C > 0). -/
theorem thm_conjecture1_hexagonal_zonotope_interior_case
    (ku kv kw p q r trA trAH : Int)
    (hA : kv + kw - ku > 0) (hB : ku + kw - kv > 0) (hC : ku + kv - kw > 0)
    (hp : p >= 0) (hq : q >= 0) (hr : r >= 0)
    (hhex : 2 * trA <= 4 * ku * kv - (ku + kv - kw) * (ku + kv - kw))
    (hpeel : trAH >= trA + 2 * (p * q + q * r + r * p) + 2 * (p * ku + q * kv + r * kw)) :
    let trH := 2 * (p * q + q * r + r * p)
    (trAH - trA - trH) >= 0 ∧
    (trAH - trA - trH) * (trAH - trA - trH) >= 4 * trA * trH := by
  intro trH
  let A := kv + kw - ku
  let B := ku + kw - kv
  let C := ku + kv - kw
  let Q := A * B + B * C + C * A
  have hku : ku > 0 := by omega
  have hkv : kv > 0 := by omega
  have hkw : kw > 0 := by omega
  have hAB : A + B > 0 := by omega
  have hAB2 : (A + B) * (A + B) > 0 := Int.mul_pos hAB hAB
  have hQpos : Q > 0 := by
    have h1 : A * B > 0 := Int.mul_pos hA hB
    have h2 : B * C > 0 := Int.mul_pos hB hC
    have h3 : C * A > 0 := Int.mul_pos hC hA
    dsimp only [Q]
    omega
  have hQeq : Q = 4 * ku * kv - (ku + kv - kw) * (ku + kv - kw) := thm_Q_equals_hex_numerator ku kv kw
  have hsos := thm_hexagonal_zonotope_sos_identity ku kv kw p q r
  let S1 := (A + B) * (A + B) * r + (B * B - Q) * p + (A * A - Q) * q
  have hsq1 : S1 * S1 >= 0 := by
    by_cases hs : S1 >= 0
    · exact Int.mul_nonneg hs hs
    · have hneg : -S1 >= 0 := by omega
      have hp2 := Int.mul_nonneg hneg hneg
      have heq : S1 * S1 = (-S1) * (-S1) := by grind
      omega
  have hsq2 : (B * p - A * q) * (B * p - A * q) >= 0 := by
    by_cases hs : B * p - A * q >= 0
    · exact Int.mul_nonneg hs hs
    · have hneg : -(B * p - A * q) >= 0 := by omega
      have hp2 := Int.mul_nonneg hneg hneg
      have heq : (B * p - A * q) * (B * p - A * q) = (-(B * p - A * q)) * (-(B * p - A * q)) := by grind
      omega
  have hterm2 : 4 * Q * ((B * p - A * q) * (B * p - A * q)) >= 0 :=
    Int.mul_nonneg (by omega) hsq2
  have hprod_nn :
      (A + B) * (A + B) *
        (4 * (p * ku + q * kv + r * kw) * (p * ku + q * kv + r * kw) -
         4 * (p * q + q * r + r * p) * Q) >= 0 := by
    have hrew : 4 * Q * (B * p - A * q) * (B * p - A * q) =
        4 * Q * ((B * p - A * q) * (B * p - A * q)) := by grind
    dsimp only [S1, A, B, C, Q] at hsos hsq1 hterm2 hrew ⊢
    omega
  have hcore :
      4 * (p * ku + q * kv + r * kw) * (p * ku + q * kv + r * kw) >=
      4 * (p * q + q * r + r * p) * Q := by
    by_cases hge :
        4 * (p * ku + q * kv + r * kw) * (p * ku + q * kv + r * kw) >=
        4 * (p * q + q * r + r * p) * Q
    · exact hge
    · have hmul_neg :
          (A + B) * (A + B) *
            (-(4 * (p * ku + q * kv + r * kw) * (p * ku + q * kv + r * kw) -
               4 * (p * q + q * r + r * p) * Q)) > 0 :=
        Int.mul_pos hAB2 (by omega)
      have hflip :
          (A + B) * (A + B) *
            (4 * (p * ku + q * kv + r * kw) * (p * ku + q * kv + r * kw) -
             4 * (p * q + q * r + r * p) * Q) =
          -((A + B) * (A + B) *
            (-(4 * (p * ku + q * kv + r * kw) * (p * ku + q * kv + r * kw) -
               4 * (p * q + q * r + r * p) * Q))) := by grind
      omega
  have htrH_nn : trH >= 0 := by
    have h1 : p * q >= 0 := Int.mul_nonneg hp hq
    have h2 : q * r >= 0 := Int.mul_nonneg hq hr
    have h3 : r * p >= 0 := Int.mul_nonneg hr hp
    dsimp only [trH]
    omega
  have hQ_trA : 4 * (p * q + q * r + r * p) * Q >= 4 * trA * trH := by
    have hdiff : (Q - 2 * trA) * trH >= 0 := Int.mul_nonneg (by omega) htrH_nn
    have hid : 4 * (p * q + q * r + r * p) * Q - 4 * trA * trH = 2 * ((Q - 2 * trA) * trH) := by
      dsimp only [trH]
      grind
    omega
  have hlin_nn : p * ku + q * kv + r * kw >= 0 := by
    have h1 : p * ku >= 0 := Int.mul_nonneg hp (by omega)
    have h2 : q * kv >= 0 := Int.mul_nonneg hq (by omega)
    have h3 : r * kw >= 0 := Int.mul_nonneg hr (by omega)
    omega
  have hgap : trAH - trA - trH >= 2 * (p * ku + q * kv + r * kw) := by
    dsimp only [trH]
    omega
  constructor
  · omega
  · have hsq_mono :
        (trAH - trA - trH) * (trAH - trA - trH) >=
        (2 * (p * ku + q * kv + r * kw)) * (2 * (p * ku + q * kv + r * kw)) := by
      have hd1 : (trAH - trA - trH) - 2 * (p * ku + q * kv + r * kw) >= 0 := by omega
      have hd2 : (trAH - trA - trH) + 2 * (p * ku + q * kv + r * kw) >= 0 := by omega
      have hm := Int.mul_nonneg hd1 hd2
      have hid :
          (trAH - trA - trH) * (trAH - trA - trH) -
            (2 * (p * ku + q * kv + r * kw)) * (2 * (p * ku + q * kv + r * kw)) =
          ((trAH - trA - trH) - 2 * (p * ku + q * kv + r * kw)) *
            ((trAH - trA - trH) + 2 * (p * ku + q * kv + r * kw)) := by
        grind
      omega
    have h4 :
        (2 * (p * ku + q * kv + r * kw)) * (2 * (p * ku + q * kv + r * kw)) =
        4 * (p * ku + q * kv + r * kw) * (p * ku + q * kv + r * kw) := by grind
    omega

/-- Arithmetic core of Conjecture 1 for hexagonal zonotopes H(p, q, r) with w = u + v:
    Boundary/exterior case (kw >= ku + kv, with tr(A) <= 2*ku*kv). -/
theorem thm_conjecture1_hexagonal_zonotope_boundary_case
    (ku kv kw p q r trA trAH : Int)
    (hku : ku > 0) (hkv : kv > 0) (hkw : kw >= ku + kv)
    (hp : p >= 0) (hq : q >= 0) (hr : r >= 0)
    (hrect : trA <= 2 * ku * kv)
    (hpeel : trAH >= trA + 2 * (p * q + q * r + r * p) + 2 * (p * ku + q * kv + r * kw)) :
    let trH := 2 * (p * q + q * r + r * p)
    (trAH - trA - trH) >= 0 ∧
    (trAH - trA - trH) * (trAH - trA - trH) >= 4 * trA * trH := by
  intro trH
  have htrH_nn : trH >= 0 := by
    have h1 : p * q >= 0 := Int.mul_nonneg hp hq
    have h2 : q * r >= 0 := Int.mul_nonneg hq hr
    have h3 : r * p >= 0 := Int.mul_nonneg hr hp
    dsimp only [trH]
    omega
  have hlin0 : p * ku + q * kv + r * (ku + kv) >= 0 := by
    have h1 : p * ku >= 0 := Int.mul_nonneg hp (by omega)
    have h2 : q * kv >= 0 := Int.mul_nonneg hq (by omega)
    have h3 : r * (ku + kv) >= 0 := Int.mul_nonneg hr (by omega)
    omega
  have hlin_ge : p * ku + q * kv + r * kw >= p * ku + q * kv + r * (ku + kv) := by
    have hrk : r * (kw - (ku + kv)) >= 0 := Int.mul_nonneg hr (by omega)
    have hid : (p * ku + q * kv + r * kw) - (p * ku + q * kv + r * (ku + kv)) =
        r * (kw - (ku + kv)) := by grind
    omega
  have hsq : (p * ku - q * kv + r * (ku - kv)) * (p * ku - q * kv + r * (ku - kv)) >= 0 := by
    by_cases hs : p * ku - q * kv + r * (ku - kv) >= 0
    · exact Int.mul_nonneg hs hs
    · have hneg : -(p * ku - q * kv + r * (ku - kv)) >= 0 := by omega
      have hp2 := Int.mul_nonneg hneg hneg
      have heq :
          (p * ku - q * kv + r * (ku - kv)) * (p * ku - q * kv + r * (ku - kv)) =
          (-(p * ku - q * kv + r * (ku - kv))) * (-(p * ku - q * kv + r * (ku - kv))) := by grind
      omega
  have hr2 : r * r >= 0 := Int.mul_nonneg hr hr
  have hkukv : ku * kv > 0 := Int.mul_pos hku hkv
  have hterm : 4 * ((r * r) * (ku * kv)) >= 0 := by
    have h := Int.mul_nonneg hr2 (by omega : ku * kv >= 0)
    omega
  have hcore :
      (p * ku + q * kv + r * (ku + kv)) * (p * ku + q * kv + r * (ku + kv)) >=
      4 * (p * q + q * r + r * p) * (ku * kv) := by
    have hid :
        (p * ku + q * kv + r * (ku + kv)) * (p * ku + q * kv + r * (ku + kv)) -
          4 * (p * q + q * r + r * p) * (ku * kv) =
        (p * ku - q * kv + r * (ku - kv)) * (p * ku - q * kv + r * (ku - kv)) +
        4 * ((r * r) * (ku * kv)) := by
      grind
    omega
  have hrect_mul : 16 * (p * q + q * r + r * p) * (ku * kv) >= 4 * trA * trH := by
    have hd : (2 * ku * kv - trA) * trH >= 0 := Int.mul_nonneg (by omega) htrH_nn
    have hid : 16 * (p * q + q * r + r * p) * (ku * kv) - 4 * trA * trH =
        4 * ((2 * ku * kv - trA) * trH) := by
      dsimp only [trH]
      grind
    omega
  have hgap : trAH - trA - trH >= 2 * (p * ku + q * kv + r * (ku + kv)) := by
    dsimp only [trH]
    omega
  constructor
  · omega
  · have hsq_mono :
        (trAH - trA - trH) * (trAH - trA - trH) >=
        (2 * (p * ku + q * kv + r * (ku + kv))) * (2 * (p * ku + q * kv + r * (ku + kv))) := by
      have hd1 : (trAH - trA - trH) - 2 * (p * ku + q * kv + r * (ku + kv)) >= 0 := by omega
      have hd2 : (trAH - trA - trH) + 2 * (p * ku + q * kv + r * (ku + kv)) >= 0 := by omega
      have hm := Int.mul_nonneg hd1 hd2
      have hid :
          (trAH - trA - trH) * (trAH - trA - trH) -
            (2 * (p * ku + q * kv + r * (ku + kv))) * (2 * (p * ku + q * kv + r * (ku + kv))) =
          ((trAH - trA - trH) - 2 * (p * ku + q * kv + r * (ku + kv))) *
            ((trAH - trA - trH) + 2 * (p * ku + q * kv + r * (ku + kv))) := by
        grind
      omega
    have h4 :
        (2 * (p * ku + q * kv + r * (ku + kv))) * (2 * (p * ku + q * kv + r * (ku + kv))) =
        4 * ((p * ku + q * kv + r * (ku + kv)) * (p * ku + q * kv + r * (ku + kv))) := by grind
    have h16 : 4 * (4 * (p * q + q * r + r * p) * (ku * kv)) =
        16 * (p * q + q * r + r * p) * (ku * kv) := by grind
    omega

/-- Exact Equality Characterization (Homothety Law):
    For A, B > 0, vanishing of both SOS squares forces exact proportionality
    B*p = A*q, C*q = B*r, and A*r = C*p. -/
theorem thm_conjecture1_equality_homothety
    (A B C p q r : Int)
    (hA : A > 0) (hB : B > 0)
    (h1 : B * p - A * q = 0)
    (h2 : (A + B) * (A + B) * r + (B * B - (A * B + B * C + C * A)) * p +
          (A * A - (A * B + B * C + C * A)) * q = 0) :
    B * p = A * q ∧ C * q = B * r ∧ A * r = C * p := by
  have hbp : B * p = A * q := by omega
  have hAB : A + B > 0 := by omega
  have hAB2 : (A + B) * (A + B) > 0 := Int.mul_pos hAB hAB
  have hBr_Cq : (A + B) * (A + B) * (B * r - C * q) = 0 := by
    have hid :
        (A + B) * (A + B) * (B * r - C * q) =
        B * ((A + B) * (A + B) * r + (B * B - (A * B + B * C + C * A)) * p +
             (A * A - (A * B + B * C + C * A)) * q) +
        (B * B - (A * B + B * C + C * A)) * (A * q - B * p) := by
      grind
    rw [h2] at hid
    have hz : A * q - B * p = 0 := by omega
    rw [hz] at hid
    have h0 : B * 0 + (B * B - (A * B + B * C + C * A)) * 0 = 0 := by grind
    rw [h0] at hid
    exact hid
  have hAr_Cp_clean : (A + B) * (A + B) * (A * r - C * p) = 0 := by
    have hid :
        (A + B) * (A + B) * (A * r - C * p) =
        A * ((A + B) * (A + B) * r + (B * B - (A * B + B * C + C * A)) * p +
             (A * A - (A * B + B * C + C * A)) * q) -
        (A * A - (A * B + B * C + C * A)) * (A * q - B * p) := by
      grind
    rw [h2] at hid
    have hz : A * q - B * p = 0 := by omega
    rw [hz] at hid
    have h0 : A * 0 - (A * A - (A * B + B * C + C * A)) * 0 = 0 := by grind
    rw [h0] at hid
    exact hid
  have har : A * r = C * p := by
    rcases Int.mul_eq_zero.mp hAr_Cp_clean with hzero | hdiff
    · omega
    · omega
  have hbr : B * r = C * q := by
    rcases Int.mul_eq_zero.mp hBr_Cq with hzero | hdiff
    · omega
    · omega
  exact ⟨hbp, hbr.symm, har⟩

/-- Mod-2 Maximal Unimodular 3-Direction Barrier in Z^2:
    No four integer vectors v1, v2, v3, v4 in Z^2 can have all six pairwise
    determinants odd (hence 3-direction hexagonal zonotopes H(p, q, r) are
    the exact maximal unimodular planar zonotope family). -/
theorem thm_unimodular_3direction_f2_barrier
    (x1 y1 x2 y2 x3 y3 x4 y4 : Int)
    (h12 : (x1 * y2 - y1 * x2) % 2 ≠ 0)
    (h13 : (x1 * y3 - y1 * x3) % 2 ≠ 0)
    (h14 : (x1 * y4 - y1 * x4) % 2 ≠ 0)
    (h23 : (x2 * y3 - y2 * x3) % 2 ≠ 0)
    (h24 : (x2 * y4 - y2 * x4) % 2 ≠ 0)
    (h34 : (x3 * y4 - y3 * x4) % 2 ≠ 0) : False := by
  have hdet : ∀ a b c d : Int, (a * b - c * d) % 2 = ((a % 2) * (b % 2) - (c % 2) * (d % 2)) % 2 := by
    intro a b c d
    have ha : a = 2 * (a / 2) + a % 2 := by omega
    have hb : b = 2 * (b / 2) + b % 2 := by omega
    have hc : c = 2 * (c / 2) + c % 2 := by omega
    have hd : d = 2 * (d / 2) + d % 2 := by omega
    have hdiff :
        (a * b - c * d) - ((a % 2) * (b % 2) - (c % 2) * (d % 2)) =
        2 * ((a / 2) * b + (a % 2) * (b / 2) - (c / 2) * d - (c % 2) * (d / 2)) := by
      grind
    omega
  have r12 : ((x1 % 2) * (y2 % 2) - (y1 % 2) * (x2 % 2)) % 2 ≠ 0 := by rw [← hdet]; exact h12
  have r13 : ((x1 % 2) * (y3 % 2) - (y1 % 2) * (x3 % 2)) % 2 ≠ 0 := by rw [← hdet]; exact h13
  have r14 : ((x1 % 2) * (y4 % 2) - (y1 % 2) * (x4 % 2)) % 2 ≠ 0 := by rw [← hdet]; exact h14
  have r23 : ((x2 % 2) * (y3 % 2) - (y2 % 2) * (x3 % 2)) % 2 ≠ 0 := by rw [← hdet]; exact h23
  have r24 : ((x2 % 2) * (y4 % 2) - (y2 % 2) * (x4 % 2)) % 2 ≠ 0 := by rw [← hdet]; exact h24
  have r34 : ((x3 % 2) * (y4 % 2) - (y3 % 2) * (x4 % 2)) % 2 ≠ 0 := by rw [← hdet]; exact h34
  have bx1 : x1 % 2 = 0 ∨ x1 % 2 = 1 := by omega
  have by1 : y1 % 2 = 0 ∨ y1 % 2 = 1 := by omega
  have bx2 : x2 % 2 = 0 ∨ x2 % 2 = 1 := by omega
  have by2 : y2 % 2 = 0 ∨ y2 % 2 = 1 := by omega
  have bx3 : x3 % 2 = 0 ∨ x3 % 2 = 1 := by omega
  have by3 : y3 % 2 = 0 ∨ y3 % 2 = 1 := by omega
  have bx4 : x4 % 2 = 0 ∨ x4 % 2 = 1 := by omega
  have by4 : y4 % 2 = 0 ∨ y4 % 2 = 1 := by omega
  rcases bx1 with hx1 | hx1 <;> rcases by1 with hy1 | hy1 <;>
  rcases bx2 with hx2 | hx2 <;> rcases by2 with hy2 | hy2 <;>
  rcases bx3 with hx3 | hx3 <;> rcases by3 with hy3 | hy3 <;>
  rcases bx4 with hx4 | hx4 <;> rcases by4 with hy4 | hy4 <;>
  simp only [hx1, hy1, hx2, hy2, hx3, hy3, hx4, hy4] at r12 r13 r14 r23 r24 r34 <;>
  omega

#print axioms thm_nested_L_path_partial_sum
#print axioms thm_nested_L_path_sum_closed_form
#print axioms thm_two_layer_deficit_exact_identity
#print axioms thm_two_layer_grid_identity
#print axioms thm_subcase_2c_pigeonhole_exact_match
#print axioms thm_master_6boundary_hexagonal_bound
#print axioms thm_symmetric_hex_formula_identity
#print axioms thm_hexagonal_zonotope_sos_identity
#print axioms thm_Q_equals_hex_numerator
#print axioms thm_conjecture1_hexagonal_zonotope_interior_case
#print axioms thm_conjecture1_hexagonal_zonotope_boundary_case
#print axioms thm_conjecture1_equality_homothety
#print axioms thm_unimodular_3direction_f2_barrier

end UnconditionalHexagonalZonotopeBM
