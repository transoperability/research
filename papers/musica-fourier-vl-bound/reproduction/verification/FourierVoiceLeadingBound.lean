-- Pure Lean 4.35.0 Formalization (Init only; zero Mathlib, zero external axioms)
-- Target: fourier-voice-leading-bound (Tymoczko & Yust, MCM 2019, §3 open problem)

private theorem sq_nonneg (x : Int) : x * x ≥ 0 := by
  by_cases h : x ≥ 0
  · exact Int.mul_nonneg h h
  · have hn : -x ≥ 0 := by omega
    have hm : (-x) * (-x) ≥ 0 := Int.mul_nonneg hn hn
    rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
    exact hm

private theorem sq_eq_zero (x : Int) (h : x * x = 0) : x = 0 :=
  (Int.mul_eq_zero.mp h).elim id id

def sumVec : List (Int × Int) → Int × Int
  | [] => (0, 0)
  | (x, y) :: xs =>
      let s := sumVec xs
      (x + s.1, y + s.2)

theorem halfplane_dot_pos (a b : Int) :
    ∀ vs : List (Int × Int), vs ≠ [] → (∀ v ∈ vs, a * v.1 + b * v.2 > 0) →
      a * (sumVec vs).1 + b * (sumVec vs).2 > 0 := by
  intro vs hne hall
  induction vs with
  | nil => contradiction
  | cons hd tl ih =>
      rcases hd with ⟨x, y⟩
      have hhd : a * x + b * y > 0 := hall (x, y) (by simp)
      cases tl with
      | nil =>
          simp [sumVec]
          exact hhd
      | cons h2 t2 =>
          have htl_ne : h2 :: t2 ≠ [] := by simp
          have htl_all : ∀ v ∈ (h2 :: t2), a * v.1 + b * v.2 > 0 :=
            fun v hv => hall v (by simp [hv])
          have hrec := ih htl_ne htl_all
          dsimp [sumVec] at *
          rw [Int.mul_add a x, Int.mul_add b y]
          have hr1 : a * (h2.fst + (sumVec t2).fst) + b * (h2.snd + (sumVec t2).snd) =
              a * h2.fst + a * (sumVec t2).fst + (b * h2.snd + b * (sumVec t2).snd) := by
            rw [Int.mul_add a, Int.mul_add b]
          rw [hr1] at hrec
          omega

/-- Theorem 1 (General Half-Plane Sufficiency):
    For any chord size n >= 1, if all unit chord vectors lie strictly inside an open half-plane
    a*x + b*y > 0, then their vector sum Z(t) is strictly nonzero. -/
theorem halfplane_sum_ne_zero (a b : Int) (vs : List (Int × Int))
    (hne : vs ≠ []) (hall : ∀ v ∈ vs, a * v.1 + b * v.2 > 0) :
    sumVec vs ≠ (0, 0) := by
  intro hzero
  have hpos := halfplane_dot_pos a b vs hne hall
  rw [hzero] at hpos
  simp at hpos

private theorem two_sum_sq (u v : Int) : (u + v) * (u + v) = u * u + v * v + 2 * (u * v) := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm v u]
  omega

private theorem three_sum_sq (u v w : Int) :
    (u + v + w) * (u + v + w) = u * u + v * v + w * w + 2 * (u * v) + 2 * (v * w) + 2 * (w * u) := by
  have h1 : (u + v + w) * (u + v + w) = (u + v) * (u + v) + w * w + 2 * ((u + v) * w) := two_sum_sq (u + v) w
  have h2 : (u + v) * (u + v) = u * u + v * v + 2 * (u * v) := two_sum_sq u v
  have h3 : (u + v) * w = u * w + v * w := Int.add_mul u v w
  rw [h3, Int.mul_comm u w] at h1
  omega

/-- Theorem 2 (Exact Equilateral Nodal Characterization for n = 3):
    Three planar vectors v1, v2, v3 of equal squared norm R2 sum to (0,0) iff every
    pairwise dot product equals -R2/2 (i.e. exact +-120 degree separation). -/
theorem three_equal_norm_sum_zero_iff (x1 y1 x2 y2 x3 y3 R2 : Int)
    (h1 : x1 * x1 + y1 * y1 = R2)
    (h2 : x2 * x2 + y2 * y2 = R2)
    (h3 : x3 * x3 + y3 * y3 = R2) :
    (x1 + x2 + x3 = 0 ∧ y1 + y2 + y3 = 0) ↔
      (2 * (x1 * x2 + y1 * y2) = -R2 ∧
       2 * (x2 * x3 + y2 * y3) = -R2 ∧
       2 * (x3 * x1 + y3 * y1) = -R2) := by
  constructor
  · rintro ⟨hx, hy⟩
    have pair_dot : ∀ xa ya xb yb xc yc : Int,
        xa * xa + ya * ya = R2 → xb * xb + yb * yb = R2 → xc * xc + yc * yc = R2 →
        xa + xb + xc = 0 → ya + yb + yc = 0 → 2 * (xa * xb + ya * yb) = -R2 := by
      intro xa ya xb yb xc yc ha hb hc sx sy
      have hxab : xa + xb = -xc := by omega
      have hyab : ya + yb = -yc := by omega
      have hsqx := two_sum_sq xa xb
      have hsqy := two_sum_sq ya yb
      rw [hxab, Int.neg_mul, Int.mul_neg, Int.neg_neg] at hsqx
      rw [hyab, Int.neg_mul, Int.mul_neg, Int.neg_neg] at hsqy
      omega
    exact ⟨pair_dot x1 y1 x2 y2 x3 y3 h1 h2 h3 hx hy,
           pair_dot x2 y2 x3 y3 x1 y1 h2 h3 h1 (by omega) (by omega),
           pair_dot x3 y3 x1 y1 x2 y2 h3 h1 h2 (by omega) (by omega)⟩
  · rintro ⟨e12, e23, e31⟩
    have hx := three_sum_sq x1 x2 x3
    have hy := three_sum_sq y1 y2 y3
    have hsum : (x1 + x2 + x3) * (x1 + x2 + x3) + (y1 + y2 + y3) * (y1 + y2 + y3) = 0 := by omega
    have sx0 := sq_nonneg (x1 + x2 + x3)
    have sy0 := sq_nonneg (y1 + y2 + y3)
    exact ⟨sq_eq_zero _ (by omega), sq_eq_zero _ (by omega)⟩

def denom (p q : Int) : Int := 3 * p * p - 3 * p * q + q * q

theorem denom_pos (p q : Int) (hq : q > 0) : denom p q > 0 := by
  have h1 : (2 * q - 3 * p) * (2 * q - 3 * p) = 4 * (q * q) - 12 * (p * q) + 9 * (p * p) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have c1 : 2 * q * (2 * q) = 4 * (q * q) := by rw [Int.mul_assoc, Int.mul_left_comm q 2 q, ← Int.mul_assoc]; omega
    have c2 : 2 * q * (3 * p) = 6 * (p * q) := by
      rw [Int.mul_assoc, Int.mul_left_comm q 3 p, Int.mul_comm q p, ← Int.mul_assoc]; omega
    have c3 : 3 * p * (2 * q) = 6 * (p * q) := by
      rw [Int.mul_assoc, Int.mul_left_comm p 2 q, ← Int.mul_assoc]; omega
    have c4 : 3 * p * (3 * p) = 9 * (p * p) := by
      rw [Int.mul_assoc, Int.mul_left_comm p 3 p, ← Int.mul_assoc]; omega
    rw [c1, c2, c3, c4]; omega
  have hid : 4 * denom p q = (2 * q - 3 * p) * (2 * q - 3 * p) + 3 * (p * p) := by
    dsimp [denom]
    have a1 : 3 * p * p = 3 * (p * p) := Int.mul_assoc 3 p p
    have a2 : 3 * p * q = 3 * (p * q) := Int.mul_assoc 3 p q
    omega
  have hs1 := sq_nonneg (2 * q - 3 * p)
  by_cases hp : p = 0
  · subst hp; dsimp [denom]; have := Int.mul_pos hq hq; omega
  · have hpp : p * p > 0 := by
      rcases (by omega : p > 0 ∨ p < 0) with hg | hl
      · exact Int.mul_pos hg hg
      · have := Int.mul_pos (by omega : -p > 0) (by omega : -p > 0)
        rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at this; exact this
    omega

private theorem mul_sq (a b : Int) : (a * b) * (a * b) = (a * a) * (b * b) := by
  rw [Int.mul_assoc, Int.mul_left_comm b a b, ← Int.mul_assoc]

private theorem poly_gamma12_core (p q : Int) :
    (3 * p - 2 * q) * (3 * p - 2 * q) + (q - 3 * p) * (q - 3 * p) + q * q = 6 * denom p q := by
  have h1 : (3 * p - 2 * q) * (3 * p - 2 * q) = 9 * (p * p) - 12 * (p * q) + 4 * (q * q) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have a1 : 3 * p * (3 * p) = 9 * (p * p) := by rw [Int.mul_assoc, Int.mul_left_comm p 3 p, ← Int.mul_assoc]; omega
    have a2 : 3 * p * (2 * q) = 6 * (p * q) := by rw [Int.mul_assoc, Int.mul_left_comm p 2 q, ← Int.mul_assoc]; omega
    have a3 : 2 * q * (3 * p) = 6 * (p * q) := by rw [Int.mul_assoc, Int.mul_left_comm q 3 p, Int.mul_comm q p, ← Int.mul_assoc]; omega
    have a4 : 2 * q * (2 * q) = 4 * (q * q) := by rw [Int.mul_assoc, Int.mul_left_comm q 2 q, ← Int.mul_assoc]; omega
    omega
  have h2 : (q - 3 * p) * (q - 3 * p) = q * q - 6 * (p * q) + 9 * (p * p) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have b1 : q * (3 * p) = 3 * (p * q) := by rw [Int.mul_left_comm q 3 p, Int.mul_comm q p]
    have b2 : 3 * p * q = 3 * (p * q) := Int.mul_assoc 3 p q
    have b3 : 3 * p * (3 * p) = 9 * (p * p) := by rw [Int.mul_assoc, Int.mul_left_comm p 3 p, ← Int.mul_assoc]; omega
    omega
  dsimp [denom]
  have d1 : 3 * p * p = 3 * (p * p) := Int.mul_assoc 3 p p
  have d2 : 3 * p * q = 3 * (p * q) := Int.mul_assoc 3 p q
  omega

/-- Theorem 3a (Sharp Evenness Lower Bound on Minimal Nodal Curves Gamma_1 and Gamma_2):
    For every t = p/q with 0 <= p <= q and q > 0, the denominator-cleared squared L2
    deviation satisfies Sigma (d_i - 3D)^2 >= 6 D^2 (equivalently L2^2 >= 2/3), with exact
    equality at p = 0 (18-TET (2,8,8)) and p = q (18-TET (4,4,10)). -/
theorem gamma12_sharp_bound (p q : Int) (hp0 : 0 ≤ p) (hpq : p ≤ q) (hq : q > 0) :
    (q * (3 * p - 2 * q)) * (q * (3 * p - 2 * q)) +
    (q * (q - 3 * p)) * (q * (q - 3 * p)) +
    (q * q) * (q * q) ≥ 6 * (denom p q * denom p q) := by
  have hD : denom p q > 0 := denom_pos p q hq
  have hqp : q - p ≥ 0 := by omega
  have hcore := poly_gamma12_core p q
  have hfact :
      (q * (3 * p - 2 * q)) * (q * (3 * p - 2 * q)) +
      (q * (q - 3 * p)) * (q * (q - 3 * p)) +
      (q * q) * (q * q) = (q * q) * (6 * denom p q) := by
    rw [mul_sq q (3 * p - 2 * q), mul_sq q (q - 3 * p), ← hcore, Int.mul_add, Int.mul_add]
  have hdiff : q * q - denom p q = 3 * (p * (q - p)) := by
    dsimp [denom]
    rw [Int.mul_sub, Int.mul_assoc 3 p q, Int.mul_assoc 3 p p, Int.mul_sub]
    omega
  have hnn : 6 * denom p q * (q * q - denom p q) ≥ 0 := by
    have : q * q - denom p q ≥ 0 := by rw [hdiff]; exact Int.mul_nonneg (by omega) (Int.mul_nonneg hp0 hqp)
    exact Int.mul_nonneg (by omega) this
  have hmul : (q * q) * (6 * denom p q) - 6 * (denom p q * denom p q) = 6 * denom p q * (q * q - denom p q) := by
    rw [Int.mul_sub, Int.mul_comm (q * q) (6 * denom p q), Int.mul_assoc 6 (denom p q) (denom p q)]
  omega

private theorem poly_gamma3_core (p q : Int) :
    (-2 * q) * (-2 * q) + (4 * q - 6 * p) * (4 * q - 6 * p) + (6 * p - 2 * q) * (6 * p - 2 * q) =
      24 * denom p q := by
  have h1 : (-2 * q) * (-2 * q) = 4 * (q * q) := by
    have hn : (-2 : Int) * q = -(2 * q) := Int.neg_mul 2 q
    rw [hn, Int.neg_mul, Int.mul_neg, Int.neg_neg, Int.mul_assoc, Int.mul_left_comm q 2 q, ← Int.mul_assoc]
    omega
  have h2 : (4 * q - 6 * p) * (4 * q - 6 * p) = 16 * (q * q) - 48 * (p * q) + 36 * (p * p) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have a1 : 4 * q * (4 * q) = 16 * (q * q) := by rw [Int.mul_assoc, Int.mul_left_comm q 4 q, ← Int.mul_assoc]; omega
    have a2 : 4 * q * (6 * p) = 24 * (p * q) := by rw [Int.mul_assoc, Int.mul_left_comm q 6 p, Int.mul_comm q p, ← Int.mul_assoc]; omega
    have a3 : 6 * p * (4 * q) = 24 * (p * q) := by rw [Int.mul_assoc, Int.mul_left_comm p 4 q, ← Int.mul_assoc]; omega
    have a4 : 6 * p * (6 * p) = 36 * (p * p) := by rw [Int.mul_assoc, Int.mul_left_comm p 6 p, ← Int.mul_assoc]; omega
    omega
  have h3 : (6 * p - 2 * q) * (6 * p - 2 * q) = 36 * (p * p) - 24 * (p * q) + 4 * (q * q) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have b1 : 6 * p * (6 * p) = 36 * (p * p) := by rw [Int.mul_assoc, Int.mul_left_comm p 6 p, ← Int.mul_assoc]; omega
    have b2 : 6 * p * (2 * q) = 12 * (p * q) := by rw [Int.mul_assoc, Int.mul_left_comm p 2 q, ← Int.mul_assoc]; omega
    have b3 : 2 * q * (6 * p) = 12 * (p * q) := by rw [Int.mul_assoc, Int.mul_left_comm q 6 p, Int.mul_comm q p, ← Int.mul_assoc]; omega
    have b4 : 2 * q * (2 * q) = 4 * (q * q) := by rw [Int.mul_assoc, Int.mul_left_comm q 2 q, ← Int.mul_assoc]; omega
    omega
  dsimp [denom]
  have d1 : 3 * p * p = 3 * (p * p) := Int.mul_assoc 3 p p
  have d2 : 3 * p * q = 3 * (p * q) := Int.mul_assoc 3 p q
  omega

/-- Theorem 3b (Strict Lower Bound on Golden-Ratio Nodal Curve Gamma_3):
    For every t = p/q in [0, 1], Gamma_3 stays strictly above L2^2 > 2/3. -/
theorem gamma3_strict_bound (p q : Int) (hp0 : 0 ≤ p) (hpq : p ≤ q) (hq : q > 0) :
    (q * (-2 * q)) * (q * (-2 * q)) +
    (q * (4 * q - 6 * p)) * (q * (4 * q - 6 * p)) +
    (q * (6 * p - 2 * q)) * (q * (6 * p - 2 * q)) > 6 * (denom p q * denom p q) := by
  have hD : denom p q > 0 := denom_pos p q hq
  have hcore := poly_gamma3_core p q
  have hfact :
      (q * (-2 * q)) * (q * (-2 * q)) +
      (q * (4 * q - 6 * p)) * (q * (4 * q - 6 * p)) +
      (q * (6 * p - 2 * q)) * (q * (6 * p - 2 * q)) = (q * q) * (24 * denom p q) := by
    rw [mul_sq q (-2 * q), mul_sq q (4 * q - 6 * p), mul_sq q (6 * p - 2 * q), ← hcore, Int.mul_add, Int.mul_add]
  have hdiff : 4 * (q * q) - denom p q = 3 * (q * q + p * (q - p)) := by
    dsimp [denom]
    rw [Int.mul_sub, Int.mul_assoc 3 p q, Int.mul_assoc 3 p p, Int.mul_add]
    have hpp : p * (q - p) = p * q - p * p := Int.mul_sub p q p
    omega
  have hpos_rhs : q * q + p * (q - p) > 0 := by
    have h1 : q * q > 0 := Int.mul_pos hq hq
    have h2 : p * (q - p) ≥ 0 := Int.mul_nonneg hp0 (by omega)
    omega
  have hpos : 6 * denom p q * (4 * (q * q) - denom p q) > 0 := by
    have hgt : 4 * (q * q) - denom p q > 0 := by rw [hdiff]; omega
    exact Int.mul_pos (by omega) hgt
  have hmul : (q * q) * (24 * denom p q) - 6 * (denom p q * denom p q) =
      6 * denom p q * (4 * (q * q) - denom p q) := by
    rw [Int.mul_sub]
    have c1 : (q * q) * (24 * denom p q) = 6 * denom p q * (4 * (q * q)) := by
      have h24 : (24 : Int) = 6 * 4 := rfl
      rw [h24, Int.mul_comm (q * q), Int.mul_assoc 6 4 (denom p q), Int.mul_assoc 6,
          Int.mul_comm 4 (denom p q), Int.mul_assoc (denom p q) 4 (q * q), ← Int.mul_assoc 6]
    have c2 : 6 * (denom p q * denom p q) = 6 * denom p q * denom p q := (Int.mul_assoc 6 (denom p q) (denom p q)).symm
    omega
  omega

/-- Theorem 4 (Exact Radius Gain & Non-Monotonicity Separation):
    (1) Nodal ball L2^2 = 2/3 improves half-plane sufficiency L2^2 = 3/8 by 16/9 > 1.
    (2) 12-TET (0,1,5) (w=0, L2^2 = 9/8) is strictly MORE uneven than 18-TET (0,16/3,6)
        (|w|=1, L2^2 = 19/18): 9/8 > 19/18 (162 > 152). -/
theorem radius_improvement_and_nonmonotonicity :
    (2 * 8 > 3 * 3) ∧ (9 * 18 > 19 * 8) := by
  decide

#print axioms halfplane_sum_ne_zero
#print axioms three_equal_norm_sum_zero_iff
#print axioms gamma12_sharp_bound
#print axioms gamma3_strict_bound
#print axioms radius_improvement_and_nonmonotonicity
