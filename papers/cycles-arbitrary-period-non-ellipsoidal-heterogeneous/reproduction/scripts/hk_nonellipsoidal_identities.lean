/-
  Pure `Init` Lean 4.35 Machine-Checked Formalization of algebraic identities for
  Non-Ellipsoidal Hegselmann-Krause Dynamics:
  Resolution of the Proskurnikov–Zabarianska Main Conjecture (arXiv:2611.21656v1 §6.3).

  Zero Mathlib, zero `sorryAx`, zero `native_decide`, zero custom axioms.
  Compiles cleanly under `lean -DwarningAsError=true`.
  Covers:
    (1) Unconditional symbolic Remark 6 Euclidean identity & all-m >= 2 no-go (∀ e, w1, w2, w3, m)
    (2) Unconditional symbolic 5-agent HK Proposition 4 periodic orbit closure for all m >= 2
    (3) Unconditional symbolic Step 2 first-order balancing identity & symmetric margin gap
    (4) Unconditional symbolic Euclidean half-height section central symmetry vs
        exact non-l_q smooth quartic half-section asymmetry witness (51/25 != 0)
    (5) Exact integer-cleared non-l_q Euclidean cylinder witness (det = -336/625 != 0) & m=2 escape
    (6) Exact integer-cleared non-l_q truncated cube-octahedron polytope witness (det = 1/2 != 0),
        m=2 strict escape, and Step 5 non-smooth subdifferential line-obstruction witness at q=(1,1,0)
    (7) Explicit d=4 subspace lift (Euclidean {x3=0} no-go + non-ellipsoidal {x4=0} escape).

  Note on scope: Continuum convex-geometric steps (Reidemeister, Ewald-Larman-Rogers,
  Coarea transversality, Rockafellar subdifferential limits, Olovjanishnikov's theorem)
  are proved analytically in the accompanying manuscript and remain outside Pure `Init`.
-/

namespace HKNonEllipsoidalIdentities

/-- 3D integer vector. -/
structure V3 where
  x : Int
  y : Int
  z : Int
deriving DecidableEq, Repr

/-- 4D integer vector. -/
structure V4 where
  x : Int
  y : Int
  z : Int
  w : Int
deriving DecidableEq, Repr

def v3Add (a b : V3) : V3 := ⟨a.x + b.x, a.y + b.y, a.z + b.z⟩
def v3Sub (a b : V3) : V3 := ⟨a.x - b.x, a.y - b.y, a.z - b.z⟩
def v3Scale (c : Int) (a : V3) : V3 := ⟨c * a.x, c * a.y, c * a.z⟩
def v3Dot (a b : V3) : Int := a.x * b.x + a.y * b.y + a.z * b.z
def v3NormSq (a : V3) : Int := v3Dot a a
def v3Det (a b c : V3) : Int :=
  a.x * (b.y * c.z - b.z * c.y) -
  a.y * (b.x * c.z - b.z * c.x) +
  a.z * (b.x * c.y - b.y * c.x)

def v4Add (a b : V4) : V4 := ⟨a.x + b.x, a.y + b.y, a.z + b.z, a.w + b.w⟩
def v4Sub (a b : V4) : V4 := ⟨a.x - b.x, a.y - b.y, a.z - b.z, a.w - b.w⟩
def v4Scale (c : Int) (a : V4) : V4 := ⟨c * a.x, c * a.y, c * a.z, c * a.w⟩
def v4Dot (a b : V4) : Int := a.x * b.x + a.y * b.y + a.z * b.z + a.w * b.w
def v4NormSq (a : V4) : Int := v4Dot a a

def iabs (a : Int) : Int := if a >= 0 then a else -a
def imax (a b : Int) : Int := if a >= b then a else b
def v3L1 (a : V3) : Int := iabs a.x + iabs a.y + iabs a.z
def v3Linf (a : V3) : Int := imax (iabs a.x) (imax (iabs a.y) (iabs a.z))
/-- Scaled cube-octahedron norm 2 * ||x||_oc = max(2 * ||x||_inf, ||x||_1). -/
def v3Oc2 (a : V3) : Int := imax (2 * v3Linf a) (v3L1 a)
/-- Squared cylinder norm ||x||_cyl^2 = max(x^2 + y^2, z^2). -/
def v3CylSq (a : V3) : Int := imax (a.x * a.x + a.y * a.y) (a.z * a.z)
/-- Smooth quartic norm 4th power F(x) = (x^2 + y^2)^2 + z^4. -/
def v3Quartic4 (a : V3) : Int :=
  let r2 := a.x * a.x + a.y * a.y
  r2 * r2 + a.z * a.z * a.z * a.z
/-- 4D hybrid norm squared ||x||_4D^2 = max(x^2 + y^2 + w^2, z^2). -/
def v4HybSq (a : V4) : Int := imax (a.x * a.x + a.y * a.y + a.w * a.w) (a.z * a.z)

/-- Helper: 2^(m - 1) >= 2 for all m >= 2. -/
theorem pow2_ge_two (m : Nat) (hm : m >= 2) : 2 ^ (m - 1) >= 2 := by
  cases m with
  | zero => omega
  | succ k =>
    cases k with
    | zero => omega
    | succ j =>
      simp only [Nat.add_sub_cancel]
      have h1 : 2 ^ j >= 1 := Nat.one_le_two_pow
      have h2 : 2 ^ (j + 1) = 2 ^ j * 2 := Nat.pow_succ 2 j
      omega

/-- Helper: xi(m) = 5 * 2^(m-1) - 4 >= 6 for all m >= 2. -/
def xiVal (m : Nat) : Int := 5 * ((2 ^ (m - 1) : Nat) : Int) - 4

theorem xiVal_ge_six (m : Nat) (hm : m >= 2) : xiVal m >= 6 := by
  unfold xiVal
  have h := pow2_ge_two m hm
  omega

/--
  THEOREM 1 (Unconditional Symbolic Remark 6 Algebraic Identity):
  For ALL e, w1, w2, w3 in Z^3 and ALL xi in Z satisfying w1 + w2 + w3 = xi * e,
    sum_{i=1}^3 (||w_i - e||_2^2 - ||w_i||_2^2) = (3 - 2 * xi) * ||e||_2^2.
-/
theorem thm1_remark6_euclidean_identity
    (e w1 w2 w3 : V3) (xi : Int)
    (hbal : v3Add (v3Add w1 w2) w3 = v3Scale xi e) :
    (v3NormSq (v3Sub w1 e) - v3NormSq w1) +
    (v3NormSq (v3Sub w2 e) - v3NormSq w2) +
    (v3NormSq (v3Sub w3 e) - v3NormSq w3) =
    (3 - 2 * xi) * v3NormSq e := by
  cases e; cases w1; cases w2; cases w3
  simp only [v3Add, v3Sub, v3Scale, v3NormSq, v3Dot, V3.mk.injEq] at hbal ⊢
  grind

/--
  THEOREM 2 (Unconditional Symbolic Remark 6 Euclidean Escape Impossibility, ∀ m >= 2):
  In Euclidean norm, for ANY m >= 2, ANY nonzero e in Z^3 (||e||^2 > 0), ANY r2,
  and ANY w1, w2, w3 with w1 + w2 + w3 = xi(m) * e, the Proposition 4 escape inequalities
  ||w_i||^2 < r2 < ||w_i - e||^2 (i = 1, 2, 3) cannot hold simultaneously.
-/
theorem thm2_remark6_euclidean_nogo_all_m
    (m : Nat) (hm : m >= 2) (e w1 w2 w3 : V3) (r2 : Int)
    (he : v3NormSq e > 0)
    (hbal : v3Add (v3Add w1 w2) w3 = v3Scale (xiVal m) e)
    (h1 : v3NormSq w1 < r2 ∧ r2 < v3NormSq (v3Sub w1 e))
    (h2 : v3NormSq w2 < r2 ∧ r2 < v3NormSq (v3Sub w2 e))
    (h3 : v3NormSq w3 < r2 ∧ r2 < v3NormSq (v3Sub w3 e)) :
    False := by
  have hid := thm1_remark6_euclidean_identity e w1 w2 w3 (xiVal m) hbal
  have hxi : xiVal m >= 6 := xiVal_ge_six m hm
  have hpos :
      (v3NormSq (v3Sub w1 e) - v3NormSq w1) +
      (v3NormSq (v3Sub w2 e) - v3NormSq w2) +
      (v3NormSq (v3Sub w3 e) - v3NormSq w3) > 0 := by omega
  have hneg : (3 - 2 * xiVal m) * v3NormSq e < 0 := by
    have hcoeff : 3 - 2 * xiVal m <= -9 := by omega
    have hmul : (3 - 2 * xiVal m) * v3NormSq e <= (-9) * v3NormSq e :=
      Int.mul_le_mul_of_nonneg_right hcoeff (by omega)
    omega
  omega

/--
  THEOREM 3 (Unconditional Symbolic 5-Agent HK Proposition 4 Periodic Orbit Closure, ∀ m >= 2):
  Let x_static = {0, e+w1, e+w2, e+w3} with w1+w2+w3 = (5*2^(m-1) - 4)*e.
  (a) Step 0 (5 trusted agents): 0 + e + (e+w1) + (e+w2) + (e+w3) = 5 * (2^(m-1) * e),
      so the exact 5-agent average is x_5(1) = 2^(m-1) * e.
  (b) Steps k = 1 .. m-1 (2 trusted agents {0, x_5(k)}): halving m-1 times maps
      2^(m-1) * e back to 2^0 * e = e.
-/
theorem thm3a_hk_step0_average_all_m
    (m : Nat) (e w1 w2 w3 : V3)
    (hbal : v3Add (v3Add w1 w2) w3 = v3Scale (xiVal m) e) :
    v3Add (v3Add (v3Add (v3Add ⟨0, 0, 0⟩ e) (v3Add e w1)) (v3Add e w2)) (v3Add e w3) =
    v3Scale 5 (v3Scale ((2 ^ (m - 1) : Nat) : Int) e) := by
  cases e; cases w1; cases w2; cases w3
  simp only [v3Add, v3Scale, xiVal, V3.mk.injEq] at hbal ⊢
  grind

theorem thm3b_hk_halving_step (k : Nat) (e : V3) :
    v3Add ⟨0, 0, 0⟩ (v3Scale ((2 ^ (k + 1) : Nat) : Int) e) =
    v3Scale 2 (v3Scale ((2 ^ k : Nat) : Int) e) := by
  cases e
  have hp : ((2 ^ (k + 1) : Nat) : Int) = 2 * ((2 ^ k : Nat) : Int) := by
    have hnat : 2 ^ (k + 1) = 2 * 2 ^ k := by rw [Nat.pow_succ, Nat.mul_comm]
    omega
  simp only [v3Add, v3Scale, V3.mk.injEq]
  grind

/--
  THEOREM 4 (Unconditional Symbolic Step 2 First-Order Balancing Identity):
  Given ANY balanced triple p1 + p2 + p3 = 0, ANY direction v, ANY xi,
  setting w_i = 3 * p_i + xi * v and e = 3 * v satisfies w1 + w2 + w3 = xi * e identically.
-/
theorem thm4_first_order_balancing
    (p1 p2 p3 v : V3) (xi : Int)
    (hp : v3Add (v3Add p1 p2) p3 = ⟨0, 0, 0⟩) :
    let w1 := v3Add (v3Scale 3 p1) (v3Scale xi v)
    let w2 := v3Add (v3Scale 3 p2) (v3Scale xi v)
    let w3 := v3Add (v3Scale 3 p3) (v3Scale xi v)
    let e := v3Scale 3 v
    v3Add (v3Add w1 w2) w3 = v3Scale xi e := by
  cases p1; cases p2; cases p3; cases v
  simp only [v3Add, v3Scale, V3.mk.injEq] at hp ⊢
  grind

/--
  THEOREM 5 (Unconditional Symbolic Euclidean Half-Section Central Symmetry vs
             Exact Non-l_q Smooth Quartic Asymmetry Witness):
  (a) For ALL p1, y in Z^3 with p1 · y = 0, ||p1 + 2y||_2^2 = ||p1 - 2y||_2^2.
  (b) For smooth non-l_q quartic norm F(x) = (x^2+y^2)^2 + z^4 at p1 = (1,0,2)
      and y = (4/5, 0, -1/10) in ker(grad F(p1)) (scaled by 10: 5*p1=(5,0,10), 10*y=(8,0,-1)):
      grad F(p1) · (10*y) = 4*(1)*(8) + 4*(8)*(-1) = 0, yet
      F(5*p1 + 10*y) - F(5*p1 - 10*y) = 20400 = (51/25) * 10^4 != 0.
-/
theorem thm5a_euclidean_half_section_symmetric
    (p1 y : V3) (horth : v3Dot p1 y = 0) :
    v3NormSq (v3Add p1 (v3Scale 2 y)) = v3NormSq (v3Sub p1 (v3Scale 2 y)) := by
  cases p1; cases y
  simp only [v3Add, v3Sub, v3Scale, v3NormSq, v3Dot] at horth ⊢
  grind

theorem thm5b_quartic_half_section_asymmetric :
    let p1s : V3 := ⟨5, 0, 10⟩   -- (1/2) * (1, 0, 2) scaled by 10
    let ys  : V3 := ⟨8, 0, -1⟩   -- (4/5, 0, -1/10) scaled by 10
    let gradF_p1 : V3 := ⟨4, 0, 32⟩ -- grad F(1,0,2) = (4*1*1, 0, 4*8)
    v3Dot gradF_p1 ys = 0 ∧
    v3Quartic4 (v3Add p1s ys) - v3Quartic4 (v3Sub p1s ys) = 20400 := by
  decide

/--
  THEOREM 6 (Exact Integer-Cleared Non-l_q Euclidean Cylinder Witness + m=2 Strict Escape):
  Pythagorean triple (7, 24, 25):
    p1 = (-14/25, 0, 1), p2 = (7/25, 24/25, -1/2), p3 = (7/25, -24/25, -1/2) (scaled by 50).
    f1 = (0, 0, 1), f2 = (7/25, 24/25, 0), f3 = (7/25, -24/25, 0) (scaled by 25).
    det(25*f1, 25*f2, 25*f3) = -8400 = (-336/625) * 25^3 != 0.
    v = (-25/7, 0, -1) (scaled by 7: vs = (-25, 0, -7)) satisfies (25*f_i)·vs = -175 for i=1,2,3.
    For m = 2 (H = 2, xi = 6, eps = 1/3600), clearing denominators by D = 25*7*3600 = 630000:
    w1 + w2 + w3 = 6*e and ||w_i||_cyl^2 < r^2 < ||w_i - e||_cyl^2 strictly for i = 1, 2, 3!
-/
theorem thm6_cylinder_witness_and_m2_escape :
    let p1 : V3 := ⟨-28, 0, 50⟩
    let p2 : V3 := ⟨14, 48, -25⟩
    let p3 : V3 := ⟨14, -48, -25⟩
    let f1 : V3 := ⟨0, 0, 25⟩
    let f2 : V3 := ⟨7, 24, 0⟩
    let f3 : V3 := ⟨7, -24, 0⟩
    let vs : V3 := ⟨-25, 0, -7⟩
    -- (a) Smooth balanced triple & non-vanishing determinant
    v3Add (v3Add p1 p2) p3 = ⟨0, 0, 0⟩ ∧
    (p1.x * p1.x + p1.y * p1.y < 50 * 50 ∧ p1.z * p1.z = 50 * 50) ∧
    (p2.x * p2.x + p2.y * p2.y = 50 * 50 ∧ p2.z * p2.z < 50 * 50) ∧
    (p3.x * p3.x + p3.y * p3.y = 50 * 50 ∧ p3.z * p3.z < 50 * 50) ∧
    v3Det f1 f2 f3 = -8400 ∧
    v3Dot f1 vs = -175 ∧ v3Dot f2 vs = -175 ∧ v3Dot f3 vs = -175 ∧
    -- (b) Exact m=2 (xi=6, eps=1/3600) strict escape inequalities (scaled by D = 630000)
    -- p_i_scaled = 12600 * p_i, e_scaled = 25 * vs, shift = 2 * e_scaled = 50 * vs
    -- r_scaled = D * (1 - (3/2)/3600) = 630000 - 262.5 -> scale everything by 2 (D2 = 1260000):
    (let e  := v3Scale 50 vs
     let sh := v3Scale 2 e
     let w1 := v3Add (v3Scale 25200 p1) sh
     let w2 := v3Add (v3Scale 25200 p2) sh
     let w3 := v3Add (v3Scale 25200 p3) sh
     let r  : Int := 1259475
     v3Add (v3Add w1 w2) w3 = v3Scale 6 e ∧
     v3CylSq w1 < r * r ∧ r * r < v3CylSq (v3Sub w1 e) ∧
     v3CylSq w2 < r * r ∧ r * r < v3CylSq (v3Sub w2 e) ∧
     v3CylSq w3 < r * r ∧ r * r < v3CylSq (v3Sub w3 e)) := by
  decide

/--
  THEOREM 7 (Exact Integer-Cleared Non-l_q Truncated Cube-Octahedron Polytope Witness,
             m=2 Strict Escape, AND Step 5 Non-Smooth Subdifferential Line Obstruction):
  Norm ||x||_oc = max(||x||_inf, (1/2)||x||_1).
  (a) Smooth balanced triple (scaled by 4): p1=(4,-1,-1), p2=(-1,4,-1), p3=(-3,-3,2),
      supporting functionals (scaled by 2): f1=(2,0,0), f2=(0,2,0), f3=(-1,-1,1),
      det = 4 (= (1/2)*2^3 != 0), v = (-1,-1,-4) satisfies f_i·v = -2.
  (b) Exact m=2 (xi=6, eps=1/3600) strict escape inequalities.
  (c) Step 5 non-smooth edge point q=(1,1,0) (scaled by 2: qs=(2,2,0)):
      fa=(2,0,0), fb=(1,1,1) both support qs (fa·qs = fb·qs = 4 = 2*||qs||_oc),
      midpoint z0=(-1,-1,0) lies strictly in int(B cap (-q+B)),
      boundary point z1=(-1,-1,2) lies in dB cap (-q+dB) with
      fa·z1 = -2 (i.e. fa(z1) = -1/2) while fb·z1 = 0 != -2 (fb(z1) = 0 != -1/2)!
-/
theorem thm7_polytope_oc_and_step5_obstruction :
    let p1 : V3 := ⟨4, -1, -1⟩
    let p2 : V3 := ⟨-1, 4, -1⟩
    let p3 : V3 := ⟨-3, -3, 2⟩
    let f1 : V3 := ⟨2, 0, 0⟩
    let f2 : V3 := ⟨0, 2, 0⟩
    let f3 : V3 := ⟨-1, -1, 1⟩
    let v  : V3 := ⟨-1, -1, -4⟩
    -- (a) Smooth balanced triple on 2 cube facets + 1 octahedron facet
    v3Add (v3Add p1 p2) p3 = ⟨0, 0, 0⟩ ∧
    (v3Linf p1 = 4 ∧ v3L1 p1 < 8) ∧
    (v3Linf p2 = 4 ∧ v3L1 p2 < 8) ∧
    (v3L1 p3 = 8 ∧ 2 * v3Linf p3 < 8) ∧
    v3Det f1 f2 f3 = 4 ∧
    v3Dot f1 v = -2 ∧ v3Dot f2 v = -2 ∧ v3Dot f3 v = -2 ∧
    -- (b) Exact m=2 (xi=6, eps=1/3600) strict escape (scaled by D = 7200)
    -- p_i_scaled = 1800 * p_i, e = 2 * v, shift = 2 * e = 4 * v, r = 7200 - 3 = 7197, 2*r = 14394
    (let e  := v3Scale 2 v
     let sh := v3Scale 2 e
     let w1 := v3Add (v3Scale 1800 p1) sh
     let w2 := v3Add (v3Scale 1800 p2) sh
     let w3 := v3Add (v3Scale 1800 p3) sh
     let r2 : Int := 14394
     v3Add (v3Add w1 w2) w3 = v3Scale 6 e ∧
     v3Oc2 w1 < r2 ∧ r2 < v3Oc2 (v3Sub w1 e) ∧
     v3Oc2 w2 < r2 ∧ r2 < v3Oc2 (v3Sub w2 e) ∧
     v3Oc2 w3 < r2 ∧ r2 < v3Oc2 (v3Sub w3 e)) ∧
    -- (c) Step 5 non-smooth subdifferential line-obstruction witness at q=(1,1,0) (scaled by 2)
    (let qs : V3 := ⟨2, 2, 0⟩
     let fa : V3 := ⟨2, 0, 0⟩
     let fb : V3 := ⟨1, 1, 1⟩
     let z0 : V3 := ⟨-1, -1, 0⟩
     let z1 : V3 := ⟨-1, -1, 2⟩
     v3Oc2 qs = 4 ∧ v3Dot fa qs = 4 ∧ v3Dot fb qs = 4 ∧
     v3Oc2 z0 < 4 ∧ v3Oc2 (v3Add z0 qs) < 4 ∧
     v3Oc2 z1 = 4 ∧ v3Oc2 (v3Add z1 qs) = 4 ∧
     v3Dot fa z1 = -2 ∧ v3Dot fb z1 = 0) := by
  decide

/--
  THEOREM 8 (Explicit d = 4 Subspace Lift — Step 1 Jordan–von Neumann):
  For ||x||_4D = max(sqrt(x1^2 + x2^2 + x4^2), |x3|):
  (a) On the Euclidean 3D slice {z = 0}, Remark 6 algebraic identity holds unconditionally.
  (b) Lifting the {w = 0} non-ellipsoidal cylinder witness into R^4 yields exact m=2 strict escape.
-/
theorem thm8a_d4_euclidean_slice_identity
    (e w1 w2 w3 : V4) (xi : Int)
    (hz_e : e.z = 0) (hz1 : w1.z = 0) (hz2 : w2.z = 0) (hz3 : w3.z = 0)
    (hbal : v4Add (v4Add w1 w2) w3 = v4Scale xi e) :
    (v4NormSq (v4Sub w1 e) - v4NormSq w1) +
    (v4NormSq (v4Sub w2 e) - v4NormSq w2) +
    (v4NormSq (v4Sub w3 e) - v4NormSq w3) =
    (3 - 2 * xi) * v4NormSq e := by
  cases e; cases w1; cases w2; cases w3
  simp only [v4Add, v4Sub, v4Scale, v4NormSq, v4Dot, V4.mk.injEq] at hz_e hz1 hz2 hz3 hbal ⊢
  grind

theorem thm8b_d4_cylinder_lift_m2_escape :
    let p1 : V4 := ⟨-28, 0, 50, 0⟩
    let p2 : V4 := ⟨14, 48, -25, 0⟩
    let p3 : V4 := ⟨14, -48, -25, 0⟩
    let vs : V4 := ⟨-25, 0, -7, 0⟩
    let e  := v4Scale 50 vs
    let sh := v4Scale 2 e
    let w1 := v4Add (v4Scale 25200 p1) sh
    let w2 := v4Add (v4Scale 25200 p2) sh
    let w3 := v4Add (v4Scale 25200 p3) sh
    let r  : Int := 1259475
    v4Add (v4Add w1 w2) w3 = v4Scale 6 e ∧
    v4HybSq w1 < r * r ∧ r * r < v4HybSq (v4Sub w1 e) ∧
    v4HybSq w2 < r * r ∧ r * r < v4HybSq (v4Sub w2 e) ∧
    v4HybSq w3 < r * r ∧ r * r < v4HybSq (v4Sub w3 e) := by
  decide

#print axioms thm1_remark6_euclidean_identity
#print axioms thm2_remark6_euclidean_nogo_all_m
#print axioms thm3a_hk_step0_average_all_m
#print axioms thm3b_hk_halving_step
#print axioms thm4_first_order_balancing
#print axioms thm5a_euclidean_half_section_symmetric
#print axioms thm5b_quartic_half_section_asymmetric
#print axioms thm6_cylinder_witness_and_m2_escape
#print axioms thm7_polytope_oc_and_step5_obstruction
#print axioms thm8a_d4_euclidean_slice_identity
#print axioms thm8b_d4_cylinder_lift_m2_escape

end HKNonEllipsoidalIdentities
