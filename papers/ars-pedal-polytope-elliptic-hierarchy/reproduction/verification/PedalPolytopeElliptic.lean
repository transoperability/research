/-
  PedalPolytopeElliptic.lean (Init-only, 0 sorryAx)
  Formal certification of core algebraic, finite-field, and Weierstrass identities
  extending arXiv:2611.01247v1 (Zwierzynski, "When Pedal Shapes Come Back: a Complex Story").
-/

namespace PedalPolytopeElliptic

/-! ## 1. Exact Sum-of-Squares Lower Bound I(x, y) >= 16 -/

private theorem sq_nonneg (a : Int) : 0 ≤ a * a := by
  rcases Int.le_total 0 a with ha | ha
  · exact Int.mul_nonneg ha ha
  · have h : -a * -a = a * a := Int.neg_mul_neg a a
    rw [← h]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos ha) (Int.neg_nonneg_of_nonpos ha)

theorem invariant_excess_sos (p q d : Int) :
    (d * d + 2 * (p + q) * (p + q)) * (d * d) - 16 * p * q * (d * d - p * q)
      = 2 * (p - q) * (p - q) * (d * d) + (d * d - 4 * p * q) * (d * d - 4 * p * q) := by
  have hpq : q * p = p * q := Int.mul_comm q p
  have h1 : (p + q) * (p + q) = p * p + 2 * (p * q) + q * q := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, hpq]
    have ha : 2 * (p * q) = p * q + p * q := Int.two_mul (p * q)
    omega
  have h2 : (p - q) * (p - q) = p * p - 2 * (p * q) + q * q := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, hpq]
    have ha : 2 * (p * q) = p * q + p * q := Int.two_mul (p * q)
    omega
  have ha1 : 2 * (p + q) * (p + q) = 2 * ((p + q) * (p + q)) := Int.mul_assoc 2 (p + q) (p + q)
  have ha2 : 2 * (p - q) * (p - q) = 2 * ((p - q) * (p - q)) := Int.mul_assoc 2 (p - q) (p - q)
  rw [ha1, h1, ha2, h2]
  simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub]
  have e2 : 2 * (2 * (p * q)) * (d * d) = 4 * ((p * q) * (d * d)) := by
    calc 2 * (2 * (p * q)) * (d * d) = (2 * 2) * ((p * q) * (d * d)) := by ac_rfl
    _ = 4 * ((p * q) * (d * d)) := rfl
  have e3 : 2 * (p * p) * (d * d) = 2 * (p * p * (d * d)) := by ac_rfl
  have e4 : 2 * (q * q) * (d * d) = 2 * (q * q * (d * d)) := by ac_rfl
  have e5 : 16 * p * q * (d * d) = 16 * ((p * q) * (d * d)) := by ac_rfl
  have e6 : 16 * p * q * (p * q) = 16 * ((p * q) * (p * q)) := by ac_rfl
  have e7 : d * d * (4 * p * q) = 4 * ((p * q) * (d * d)) := by ac_rfl
  have e8 : 4 * p * q * (d * d) = 4 * ((p * q) * (d * d)) := by ac_rfl
  have e9 : 4 * p * q * (4 * p * q) = 16 * ((p * q) * (p * q)) := by
    calc 4 * p * q * (4 * p * q) = (4 * 4) * ((p * q) * (p * q)) := by ac_rfl
    _ = 16 * ((p * q) * (p * q)) := rfl
  rw [e2, e3, e4, e5, e6, e7, e8, e9]
  omega

theorem invariant_excess_nonneg (p q d : Int) :
    0 ≤ (d * d + 2 * (p + q) * (p + q)) * (d * d) - 16 * p * q * (d * d - p * q) := by
  rw [invariant_excess_sos]
  have hsq1 : 0 ≤ (p - q) * (p - q) := sq_nonneg (p - q)
  have hsq2 : 0 ≤ d * d := sq_nonneg d
  have hsq3 : 0 ≤ (d * d - 4 * p * q) * (d * d - 4 * p * q) := sq_nonneg (d * d - 4 * p * q)
  have h2 : 0 ≤ 2 * (p - q) * (p - q) := by
    rw [Int.mul_assoc]
    exact Int.mul_nonneg (by decide) hsq1
  exact Int.add_nonneg (Int.mul_nonneg h2 hsq2) hsq3

/-! ## 2. Exact QRT Conservation Identity (Cross-Multiplied) -/

theorem qrt_invariant_cleared (x y : Int) :
    (1 + 2 * (x + y) * (x + y)) * (2 + y * y)
      = (2 * x + y) * (2 * x + y) + 2 * (y * (2 * x + y) + (1 - x * y)) * (y * (2 * x + y) + (1 - x * y)) := by
  have hs : y * (2 * x + y) + (1 - x * y) = 1 + x * y + y * y := by
    rw [Int.mul_add]
    have hxy : y * (2 * x) = 2 * (x * y) := by ac_rfl
    rw [hxy]
    omega
  rw [Int.mul_assoc 2 (y * (2 * x + y) + (1 - x * y)) _, hs]
  have hp : (x + y) * (x + y) = x * x + 2 * (x * y) + y * y := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm y x]
    have ha : 2 * (x * y) = x * y + x * y := Int.two_mul (x * y)
    omega
  have hl_inner : 1 + 2 * (x + y) * (x + y) = 1 + 2 * (x * x) + 4 * (x * y) + 2 * (y * y) := by
    rw [Int.mul_assoc 2 (x + y) (x + y), hp]
    simp only [Int.mul_add]
    have h4 : 2 * (2 * (x * y)) = 4 * (x * y) := by
      calc 2 * (2 * (x * y)) = (2 * 2) * (x * y) := by ac_rfl
      _ = 4 * (x * y) := rfl
    rw [h4]; omega
  rw [hl_inner]
  have lhs_exp : (1 + 2 * (x * x) + 4 * (x * y) + 2 * (y * y)) * (2 + y * y)
      = 2 + 4 * (x * x) + 8 * (x * y) + 5 * (y * y) + 2 * (x * x * (y * y))
          + 4 * (x * (y * y * y)) + 2 * (y * y * (y * y)) := by
    simp only [Int.add_mul, Int.mul_add, Int.one_mul]
    have a1 : 2 * (x * x) * 2 = 4 * (x * x) := by
      calc 2 * (x * x) * 2 = (2 * 2) * (x * x) := by ac_rfl
      _ = 4 * (x * x) := rfl
    have a2 : 4 * (x * y) * 2 = 8 * (x * y) := by
      calc 4 * (x * y) * 2 = (4 * 2) * (x * y) := by ac_rfl
      _ = 8 * (x * y) := rfl
    have a3 : 2 * (y * y) * 2 = 4 * (y * y) := by
      calc 2 * (y * y) * 2 = (2 * 2) * (y * y) := by ac_rfl
      _ = 4 * (y * y) := rfl
    have a4 : 2 * (x * x) * (y * y) = 2 * (x * x * (y * y)) := by ac_rfl
    have a5 : 4 * (x * y) * (y * y) = 4 * (x * (y * y * y)) := by ac_rfl
    have a6 : 2 * (y * y) * (y * y) = 2 * (y * y * (y * y)) := by ac_rfl
    rw [a1, a2, a3, a4, a5, a6]; omega
  have rhs_sq1 : (2 * x + y) * (2 * x + y) = 4 * (x * x) + 4 * (x * y) + y * y := by
    simp only [Int.add_mul, Int.mul_add]
    have b1 : (2 * x) * (2 * x) = 4 * (x * x) := by
      calc (2 * x) * (2 * x) = (2 * 2) * (x * x) := by ac_rfl
      _ = 4 * (x * x) := rfl
    have b2 : (2 * x) * y = 2 * (x * y) := by ac_rfl
    have b3 : y * (2 * x) = 2 * (x * y) := by ac_rfl
    rw [b1, b2, b3]; omega
  have rhs_sq2 : (1 + x * y + y * y) * (1 + x * y + y * y)
      = 1 + 2 * (x * y) + 2 * (y * y) + x * x * (y * y) + 2 * (x * (y * y * y)) + y * y * (y * y) := by
    simp only [Int.add_mul, Int.mul_add, Int.one_mul]
    have b4 : (x * y) * (x * y) = x * x * (y * y) := by ac_rfl
    have b5 : (x * y) * (y * y) = x * (y * y * y) := by ac_rfl
    have b6 : (y * y) * (x * y) = x * (y * y * y) := by ac_rfl
    rw [b4, b5, b6]; omega
  have rhs_exp : (2 * x + y) * (2 * x + y) + 2 * ((1 + x * y + y * y) * (1 + x * y + y * y))
      = 2 + 4 * (x * x) + 8 * (x * y) + 5 * (y * y) + 2 * (x * x * (y * y))
          + 4 * (x * (y * y * y)) + 2 * (y * y * (y * y)) := by
    rw [rhs_sq1, rhs_sq2]
    simp only [Int.mul_add]
    have c1 : 2 * (2 * (x * y)) = 4 * (x * y) := by
      calc 2 * (2 * (x * y)) = (2 * 2) * (x * y) := by ac_rfl
      _ = 4 * (x * y) := rfl
    have c2 : 2 * (2 * (y * y)) = 4 * (y * y) := by
      calc 2 * (2 * (y * y)) = (2 * 2) * (y * y) := by ac_rfl
      _ = 4 * (y * y) := rfl
    have c3 : 2 * (2 * (x * (y * y * y))) = 4 * (x * (y * y * y)) := by
      calc 2 * (2 * (x * (y * y * y))) = (2 * 2) * (x * (y * y * y)) := by ac_rfl
      _ = 4 * (x * (y * y * y)) := rfl
    rw [c1, c2, c3]; omega
  rw [lhs_exp, rhs_exp]

/-! ## 3. Exact Mod-7 6-Cycle Obstruction for Zwierzynski's T_0 = V(3, -2, 3) -/

def inv7 (a : Fin 7) : Fin 7 :=
  match a.val with
  | 1 => 1 | 2 => 4 | 3 => 5 | 4 => 2 | 5 => 3 | 6 => 6 | _ => 0

def step7 (p : Fin 7 × Fin 7) : Fin 7 × Fin 7 :=
  let (x, y) := p
  let denom : Fin 7 := 2 * x + y
  (y, (1 - x * y) * inv7 denom)

def orbit7 : Nat → Fin 7 × Fin 7
  | 0 => (3, 4)
  | k + 1 => step7 (orbit7 k)

theorem orbit7_period6 (k : Nat) : orbit7 (k + 6) = orbit7 k := by
  induction k with
  | zero => decide
  | succ k ih =>
    calc orbit7 (k + 1 + 6) = step7 (orbit7 (k + 6)) := rfl
    _ = step7 (orbit7 k) := by rw [ih]
    _ = orbit7 (k + 1) := rfl

private theorem orbit7_add_mul6 (q r : Nat) : orbit7 (6 * q + r) = orbit7 r := by
  induction q with
  | zero => simp
  | succ q ih =>
    have hstep : 6 * (q + 1) + r = (6 * q + r) + 6 := by omega
    rw [hstep, orbit7_period6, ih]

theorem orbit7_mod6 (k : Nat) : orbit7 k = orbit7 (k % 6) := by
  have hk : k = 6 * (k / 6) + k % 6 := (Nat.div_add_mod k 6).symm
  calc orbit7 k = orbit7 (6 * (k / 6) + k % 6) := by rw [← hk]
  _ = orbit7 (k % 6) := orbit7_add_mul6 (k / 6) (k % 6)

theorem mod7_denom_nonzero (k : Nat) :
    let (x, y) := orbit7 k
    2 * x + y ≠ 0 := by
  rw [orbit7_mod6 k]
  have hm : k % 6 < 6 := Nat.mod_lt k (by decide)
  match h : k % 6, hm with
  | 0, _ => decide | 1, _ => decide | 2, _ => decide
  | 3, _ => decide | 4, _ => decide | 5, _ => decide

theorem mod7_avoids_conjugate_regular (k : Nat) : orbit7 k ≠ (1, 4) := by
  rw [orbit7_mod6 k]
  have hm : k % 6 < 6 := Nat.mod_lt k (by decide)
  match h : k % 6, hm with
  | 0, _ => decide | 1, _ => decide | 2, _ => decide
  | 3, _ => decide | 4, _ => decide | 5, _ => decide

/-! ## 4. E_22 Weierstrass Model: Translation T = (132, 396) & 5T Non-Integrality -/

def onE22 (x_num x_den y_num y_den : Int) : Bool :=
  x_den != 0 && y_den != 0 &&
  (y_num * y_num * x_den * x_den * x_den
    == (x_num * x_num * x_num - 209 * x_num * x_num * x_den
        + 13200 * x_num * x_den * x_den - 243936 * x_den * x_den * x_den) * y_den * y_den)

def weierstrassAddCheck (x1 y1 x2 y2 x3 y3 d1x d1y d2x d2y d3x d3y : Int) : Bool :=
  onE22 x1 d1x y1 d1y && onE22 x2 d2x y2 d2y && onE22 x3 d3x y3 d3y &&
  (x1 * d2x != x2 * d1x) &&
  let Lnum := (y2 * d1y - y1 * d2y) * (d1x * d2x)
  let Lden := (x2 * d1x - x1 * d2x) * (d1y * d2y)
  (Lden != 0) &&
  (Lnum * Lnum * d1x * d2x * d3x
    == (x3 * d1x * d2x - 209 * d1x * d2x * d3x + x1 * d2x * d3x + x2 * d1x * d3x) * Lden * Lden) &&
  (y3 * d1x * d3x * Lden * d1y
    == (Lnum * (x1 * d3x - x3 * d1x) * d1y - y1 * d1x * d3x * Lden) * d3y)

theorem e22_witnesses_certified :
    onE22 429 4 (-297) 8 = true ∧
    onE22 276 1 (-2916) 1 = true ∧
    onE22 132 1 396 1 = true ∧
    onE22 114 1 (-162) 1 = true ∧
    onE22 924 1 (-24948) 1 = true ∧
    onE22 177 1 1044 1 = true ∧
    onE22 2684 25 (-5148) 125 = true ∧
    weierstrassAddCheck 429 (-297) 132 396 276 (-2916) 4 8 1 1 1 1 = true ∧
    weierstrassAddCheck 177 1044 132 396 2684 (-5148) 1 1 1 1 25 125 = true ∧
    (2684 % 25 ≠ 0) := by
  decide

end PedalPolytopeElliptic

#print axioms PedalPolytopeElliptic.invariant_excess_nonneg
#print axioms PedalPolytopeElliptic.qrt_invariant_cleared
#print axioms PedalPolytopeElliptic.mod7_avoids_conjugate_regular
#print axioms PedalPolytopeElliptic.e22_witnesses_certified
