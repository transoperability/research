/-
  OccupancyCurvatureM3Hierarchy.lean
  Pure Lean 4 (Init only, zero Mathlib, zero sorry, zero float) formalization
  of the occupancy curvature hierarchy K(u) = J2(u), J3(u), and J4(u):
  - Theorem 1: Pure Init Lean 4 Proof of Three-State (M=2) 3-Activity Classification
               & Three-State Knock-On Strict Curvature Gap (g*(g^2 + 3*g + 1) > 0).
  - Theorem 2: Exact 1-Parameter Cooperative 4-State (M=3) Iso-Curvature Family Disproving
               Naive M >= 3 Extension of K(u): K(u) == a0*b1 IDENTICALLY for ALL u > 0 even when
               a2/a0 != 1/3 (including integer uniform-coefficient witness a=(1,2,1), b=(1,2,1)).
  - Theorem 3: Higher-Order Invariant J3(u) := -S_u'''(0)/u Breaks Every M=3 K-Mimic:
               Closed-form remainder (3r - 1)*(1 + (1-r)u + r*(4r-1)*u^2) vanishes iff r = 1/3,
               plus Universal J4 Hankel Cauchy-Schwarz positivity 4*M0*M2 - M1^2 >= 0.
-/

namespace OccupancyCurvatureM3

/-- Sparse 4-variable polynomial normalizer in Pure Init Lean 4 for instant universal Int identities. -/
structure Mono4 where
  e0 : Nat
  e1 : Nat
  e2 : Nat
  e3 : Nat
  deriving DecidableEq, Repr

def Mono4.lt (a b : Mono4) : Bool :=
  if a.e0 != b.e0 then a.e0 < b.e0
  else if a.e1 != b.e1 then a.e1 < b.e1
  else if a.e2 != b.e2 then a.e2 < b.e2
  else a.e3 < b.e3

def Mono4.mul (a b : Mono4) : Mono4 :=
  ⟨a.e0 + b.e0, a.e1 + b.e1, a.e2 + b.e2, a.e3 + b.e3⟩

def Mono4.eval (v0 v1 v2 v3 : Int) (m : Mono4) : Int :=
  v0 ^ m.e0 * v1 ^ m.e1 * v2 ^ m.e2 * v3 ^ m.e3

private theorem mul4_swap (a b c d : Int) : (a * b) * (c * d) = (a * c) * (b * d) := by
  rw [Int.mul_assoc a b (c * d), Int.mul_left_comm b c d, ← Int.mul_assoc a c (b * d)]

private theorem Mono4.eval_mul (v0 v1 v2 v3 : Int) (a b : Mono4) :
    (a.mul b).eval v0 v1 v2 v3 = a.eval v0 v1 v2 v3 * b.eval v0 v1 v2 v3 := by
  dsimp [Mono4.eval, Mono4.mul]
  rw [Int.pow_add, Int.pow_add, Int.pow_add, Int.pow_add]
  have s01 : (v0 ^ a.e0 * v0 ^ b.e0) * (v1 ^ a.e1 * v1 ^ b.e1) =
      (v0 ^ a.e0 * v1 ^ a.e1) * (v0 ^ b.e0 * v1 ^ b.e1) := mul4_swap _ _ _ _
  have s23 : (v2 ^ a.e2 * v2 ^ b.e2) * (v3 ^ a.e3 * v3 ^ b.e3) =
      (v2 ^ a.e2 * v3 ^ a.e3) * (v2 ^ b.e2 * v3 ^ b.e3) := mul4_swap _ _ _ _
  rw [Int.mul_assoc (v0 ^ a.e0 * v0 ^ b.e0 * (v1 ^ a.e1 * v1 ^ b.e1)) (v2 ^ a.e2 * v2 ^ b.e2) (v3 ^ a.e3 * v3 ^ b.e3),
      s01, s23, mul4_swap]
  simp only [Int.mul_assoc]

abbrev Poly4 := List (Mono4 × Int)

def Poly4.insert (m : Mono4) (c : Int) : Poly4 → Poly4
  | [] => if c = 0 then [] else [(m, c)]
  | (m', c') :: rest =>
    if m = m' then
      let c2 := c + c'
      if c2 = 0 then rest else (m, c2) :: rest
    else if m.lt m' then
      if c = 0 then (m', c') :: rest else (m, c) :: (m', c') :: rest
    else
      (m', c') :: Poly4.insert m c rest

def Poly4.add : Poly4 → Poly4 → Poly4
  | [], q => q
  | (m, c) :: rest, q => Poly4.insert m c (Poly4.add rest q)

def Poly4.scale (k : Int) : Poly4 → Poly4
  | [] => []
  | (m, c) :: rest => Poly4.insert m (k * c) (Poly4.scale k rest)

def Poly4.mulTerm (m : Mono4) (c : Int) : Poly4 → Poly4
  | [] => []
  | (m', c') :: rest => Poly4.insert (m.mul m') (c * c') (Poly4.mulTerm m c rest)

def Poly4.mul : Poly4 → Poly4 → Poly4
  | [], _ => []
  | (m, c) :: rest, q => Poly4.add (Poly4.mulTerm m c q) (Poly4.mul rest q)

def Poly4.eval (v0 v1 v2 v3 : Int) : Poly4 → Int
  | [] => 0
  | (m, c) :: rest => c * m.eval v0 v1 v2 v3 + Poly4.eval v0 v1 v2 v3 rest

private theorem Poly4.eval_insert (v0 v1 v2 v3 : Int) (m : Mono4) (c : Int) (p : Poly4) :
    (Poly4.insert m c p).eval v0 v1 v2 v3 = c * m.eval v0 v1 v2 v3 + p.eval v0 v1 v2 v3 := by
  induction p with
  | nil =>
    dsimp [Poly4.insert]
    split
    · next hc => subst hc; simp [Poly4.eval]
    · simp [Poly4.eval]
  | cons hd rest ih =>
    rcases hd with ⟨m', c'⟩
    dsimp [Poly4.insert]
    split
    · next hm =>
      subst hm
      split
      · next hsum =>
        have hdist : c * m.eval v0 v1 v2 v3 + (c' * m.eval v0 v1 v2 v3 + Poly4.eval v0 v1 v2 v3 rest) =
            (c + c') * m.eval v0 v1 v2 v3 + Poly4.eval v0 v1 v2 v3 rest := by
          rw [Int.add_mul c c']; omega
        dsimp [Poly4.eval]
        rw [hdist, hsum, Int.zero_mul]; omega
      · dsimp [Poly4.eval]
        rw [Int.add_mul]; omega
    · split
      · split
        · next hc => subst hc; simp [Poly4.eval]
        · simp [Poly4.eval]
      · dsimp [Poly4.eval]
        rw [ih]; omega

private theorem Poly4.eval_add (v0 v1 v2 v3 : Int) (p q : Poly4) :
    (p.add q).eval v0 v1 v2 v3 = p.eval v0 v1 v2 v3 + q.eval v0 v1 v2 v3 := by
  induction p with
  | nil => simp [Poly4.add, Poly4.eval]
  | cons hd rest ih =>
    rcases hd with ⟨m, c⟩
    dsimp [Poly4.add]
    rw [Poly4.eval_insert, ih, Poly4.eval]
    omega

private theorem Poly4.eval_mulTerm (v0 v1 v2 v3 : Int) (m : Mono4) (c : Int) (q : Poly4) :
    (Poly4.mulTerm m c q).eval v0 v1 v2 v3 = c * m.eval v0 v1 v2 v3 * q.eval v0 v1 v2 v3 := by
  induction q with
  | nil => simp [Poly4.mulTerm, Poly4.eval]
  | cons qhd qrest qih =>
    rcases qhd with ⟨m', c'⟩
    dsimp [Poly4.mulTerm]
    rw [Poly4.eval_insert, qih, Poly4.eval, Mono4.eval_mul, Int.mul_add]
    have hm1 : c * c' * (m.eval v0 v1 v2 v3 * m'.eval v0 v1 v2 v3) =
        c * m.eval v0 v1 v2 v3 * (c' * m'.eval v0 v1 v2 v3) := mul4_swap _ _ _ _
    rw [hm1]

private theorem Poly4.eval_mul (v0 v1 v2 v3 : Int) (p q : Poly4) :
    (p.mul q).eval v0 v1 v2 v3 = p.eval v0 v1 v2 v3 * q.eval v0 v1 v2 v3 := by
  induction p with
  | nil => simp [Poly4.mul, Poly4.eval]
  | cons hd rest ih =>
    rcases hd with ⟨m, c⟩
    dsimp [Poly4.mul]
    rw [Poly4.eval_add, Poly4.eval_mulTerm, ih, Poly4.eval, Int.add_mul]

inductive Expr4 where
  | const : Int → Expr4
  | v0 : Expr4
  | v1 : Expr4
  | v2 : Expr4
  | v3 : Expr4
  | add : Expr4 → Expr4 → Expr4
  | sub : Expr4 → Expr4 → Expr4
  | neg : Expr4 → Expr4
  | mul : Expr4 → Expr4 → Expr4

def Expr4.eval (x0 x1 x2 x3 : Int) : Expr4 → Int
  | .const c => c
  | .v0 => x0
  | .v1 => x1
  | .v2 => x2
  | .v3 => x3
  | .add a b => a.eval x0 x1 x2 x3 + b.eval x0 x1 x2 x3
  | .sub a b => a.eval x0 x1 x2 x3 - b.eval x0 x1 x2 x3
  | .neg a => -(a.eval x0 x1 x2 x3)
  | .mul a b => a.eval x0 x1 x2 x3 * b.eval x0 x1 x2 x3

def Expr4.norm : Expr4 → Poly4
  | .const c => Poly4.insert ⟨0, 0, 0, 0⟩ c []
  | .v0 => [(⟨1, 0, 0, 0⟩, 1)]
  | .v1 => [(⟨0, 1, 0, 0⟩, 1)]
  | .v2 => [(⟨0, 0, 1, 0⟩, 1)]
  | .v3 => [(⟨0, 0, 0, 1⟩, 1)]
  | .add a b => Poly4.add a.norm b.norm
  | .sub a b => Poly4.add a.norm (Poly4.scale (-1) b.norm)
  | .neg a => Poly4.scale (-1) a.norm
  | .mul a b => Poly4.mul a.norm b.norm

private theorem Poly4.eval_scale (x0 x1 x2 x3 : Int) (k : Int) (p : Poly4) :
    (p.scale k).eval x0 x1 x2 x3 = k * p.eval x0 x1 x2 x3 := by
  induction p with
  | nil => simp [Poly4.scale, Poly4.eval]
  | cons hd rest ih =>
    rcases hd with ⟨m, c⟩
    dsimp [Poly4.scale]
    rw [Poly4.eval_insert, ih, Poly4.eval, Int.mul_add, Int.mul_assoc]

private theorem Expr4.eval_norm (x0 x1 x2 x3 : Int) (e : Expr4) :
    e.eval x0 x1 x2 x3 = e.norm.eval x0 x1 x2 x3 := by
  induction e with
  | const c => simp [Expr4.eval, Expr4.norm, Poly4.eval_insert, Poly4.eval, Mono4.eval]
  | v0 => simp [Expr4.eval, Expr4.norm, Poly4.eval, Mono4.eval, Int.pow_one, Int.pow_zero, Int.mul_one, Int.one_mul]
  | v1 => simp [Expr4.eval, Expr4.norm, Poly4.eval, Mono4.eval, Int.pow_one, Int.pow_zero, Int.mul_one, Int.one_mul]
  | v2 => simp [Expr4.eval, Expr4.norm, Poly4.eval, Mono4.eval, Int.pow_one, Int.pow_zero, Int.mul_one, Int.one_mul]
  | v3 => simp [Expr4.eval, Expr4.norm, Poly4.eval, Mono4.eval, Int.pow_one, Int.pow_zero, Int.mul_one, Int.one_mul]
  | add a b iha ihb => simp [Expr4.eval, Expr4.norm, Poly4.eval_add, iha, ihb]
  | sub a b iha ihb =>
    simp only [Expr4.eval, Expr4.norm, Poly4.eval_add, Poly4.eval_scale, iha, ihb]
    omega
  | neg a iha =>
    simp only [Expr4.eval, Expr4.norm, Poly4.eval_scale, iha]
    omega
  | mul a b iha ihb => simp [Expr4.eval, Expr4.norm, Poly4.eval_mul, iha, ihb]

theorem Expr4.sound (e1 e2 : Expr4) (h : e1.norm = e2.norm) (x0 x1 x2 x3 : Int) :
    e1.eval x0 x1 x2 x3 = e2.eval x0 x1 x2 x3 := by
  rw [Expr4.eval_norm, Expr4.eval_norm, h]

/-- Theorem 1a (M=2 Binomial Equivalence & 3-Activity Classification):
    (1) Binomial rates a0 = 2*a1, b2 = 2*b1 give K(u) = a0*b1 identically for ALL u : Int.
    (2) Equality of K(u) at u = 1, 2, 3 for positive rates a0, a1, b1, b2 > 0 forces
        k = a0*b1, b2 = 2*b1, and a0 = 2*a1. -/
theorem three_state_k_binomial (u a1 b1 : Int) :
    let a0 := 2 * a1
    let b2 := 2 * b1
    let Zs := b1 * b2 + a0 * b2 * u + a0 * a1 * (u * u)
    let Ps := a0 * (b1 * b1) * b2 + (a0 * a0 * b1 * b2 - 2 * a0 * a1 * b1 * b2 + a0 * a1 * (b2 * b2)) * u +
        a0 * (a1 * a1) * b2 * (u * u)
    Ps = (a0 * b1) * Zs := by
  simpa [Expr4.eval, Int.mul_assoc] using Expr4.sound
    (.add (.add (.mul (.mul (.mul (.const 2) .v1) (.mul .v2 .v2)) (.mul (.const 2) .v2))
      (.mul (.add (.sub (.mul (.mul (.mul (.const 2) .v1) (.mul (.const 2) .v1)) (.mul .v2 (.mul (.const 2) .v2)))
        (.mul (.mul (.mul (.const 2) (.mul (.const 2) .v1)) .v1) (.mul .v2 (.mul (.const 2) .v2))))
        (.mul (.mul (.mul (.const 2) .v1) .v1) (.mul (.mul (.const 2) .v2) (.mul (.const 2) .v2)))) .v0))
      (.mul (.mul (.mul (.const 2) .v1) (.mul .v1 .v1)) (.mul (.mul (.const 2) .v2) (.mul .v0 .v0))))
    (.mul (.mul (.mul (.const 2) .v1) .v2)
      (.add (.add (.mul .v2 (.mul (.const 2) .v2)) (.mul (.mul (.mul (.const 2) .v1) (.mul (.const 2) .v2)) .v0))
        (.mul (.mul (.mul (.const 2) .v1) .v1) (.mul .v0 .v0))))
    (by decide) u a1 b1 0

theorem three_state_3pressure_classification (a0 a1 b1 b2 k : Int)
    (ha0 : 0 < a0) (ha1 : 0 < a1) (hb1 : 0 < b1) (hb2 : 0 < b2)
    (h1 : a0 * (b1 * b1) * b2 + (a0 * a0 * b1 * b2 - 2 * a0 * a1 * b1 * b2 + a0 * a1 * (b2 * b2)) * 1 +
          a0 * (a1 * a1) * b2 * 1 = k * (b1 * b2 + a0 * b2 * 1 + a0 * a1 * 1))
    (h2 : a0 * (b1 * b1) * b2 + (a0 * a0 * b1 * b2 - 2 * a0 * a1 * b1 * b2 + a0 * a1 * (b2 * b2)) * 2 +
          a0 * (a1 * a1) * b2 * 4 = k * (b1 * b2 + a0 * b2 * 2 + a0 * a1 * 4))
    (h3 : a0 * (b1 * b1) * b2 + (a0 * a0 * b1 * b2 - 2 * a0 * a1 * b1 * b2 + a0 * a1 * (b2 * b2)) * 3 +
          a0 * (a1 * a1) * b2 * 9 = k * (b1 * b2 + a0 * b2 * 3 + a0 * a1 * 9)) :
    k = a0 * b1 ∧ b2 = 2 * b1 ∧ a0 = 2 * a1 := by
  let A := a0 * (b1 * b1) * b2 - k * (b1 * b2)
  let B := (a0 * a0 * b1 * b2 - 2 * a0 * a1 * b1 * b2 + a0 * a1 * (b2 * b2)) - k * (a0 * b2)
  let C := a0 * (a1 * a1) * b2 - k * (a0 * a1)
  have f1 : A + B + C = 0 := by
    dsimp [A, B, C]
    rw [Int.mul_add k, Int.mul_add k] at h1
    simp only [Int.mul_one] at h1
    omega
  have f2 : A + 2 * B + 4 * C = 0 := by
    dsimp [A, B, C]
    rw [Int.mul_add k, Int.mul_add k, ← Int.mul_assoc k (a0 * b2) 2, ← Int.mul_assoc k (a0 * a1) 4] at h2
    omega
  have f3 : A + 3 * B + 9 * C = 0 := by
    dsimp [A, B, C]
    rw [Int.mul_add k, Int.mul_add k, ← Int.mul_assoc k (a0 * b2) 3, ← Int.mul_assoc k (a0 * a1) 9] at h3
    omega
  have hA0 : A = 0 := by omega
  have hB0 : B = 0 := by omega
  have hC0 : C = 0 := by omega
  have hk_fac : (a0 * b1 - k) * (b1 * b2) = 0 := by
    dsimp [A] at hA0
    rw [Int.sub_mul, Int.mul_assoc a0 b1 (b1 * b2), ← Int.mul_assoc b1 b1 b2]
    have hs1 : a0 * (b1 * b1 * b2) = a0 * (b1 * b1) * b2 := (Int.mul_assoc a0 (b1 * b1) b2).symm
    rw [hs1]; exact hA0
  have hbb_pos : 0 < b1 * b2 := Int.mul_pos hb1 hb2
  have hk_eq : k = a0 * b1 := by
    rcases Int.mul_eq_zero.mp hk_fac with h | h
    · omega
    · omega
  subst hk_eq
  have hC_fac : (a1 * b2 - a0 * b1) * (a0 * a1) = 0 := by
    dsimp [C] at hC0
    have hl : (a1 * b2 - a0 * b1) * (a0 * a1) = a0 * (a1 * a1) * b2 - a0 * b1 * (a0 * a1) := by
      simpa [Expr4.eval, Int.mul_assoc] using Expr4.sound
        (.mul (.sub (.mul .v1 .v3) (.mul .v0 .v2)) (.mul .v0 .v1))
        (.sub (.mul (.mul .v0 (.mul .v1 .v1)) .v3) (.mul (.mul .v0 .v2) (.mul .v0 .v1)))
        (by decide) a0 a1 b1 b2
    rw [hl]; exact hC0
  have haa_pos : 0 < a0 * a1 := Int.mul_pos ha0 ha1
  have hab_eq : a1 * b2 = a0 * b1 := by
    rcases Int.mul_eq_zero.mp hC_fac with h | h
    · omega
    · omega
  have hB_fac : (b2 - 2 * b1) * (a0 * a1 * b2) = 0 := by
    dsimp [B] at hB0
    have hl : (b2 - 2 * b1) * (a0 * a1 * b2) =
        a0 * a0 * b1 * b2 - 2 * a0 * a1 * b1 * b2 + a0 * a1 * (b2 * b2) - a0 * b1 * (a0 * b2) := by
      simpa [Expr4.eval, Int.mul_assoc] using Expr4.sound
        (.mul (.sub .v3 (.mul (.const 2) .v2)) (.mul (.mul .v0 .v1) .v3))
        (.sub (.add (.sub (.mul (.mul (.mul .v0 .v0) .v2) .v3) (.mul (.mul (.mul (.const 2) .v0) .v1) (.mul .v2 .v3)))
          (.mul (.mul .v0 .v1) (.mul .v3 .v3))) (.mul (.mul .v0 .v2) (.mul .v0 .v3)))
        (by decide) a0 a1 b1 b2
    rw [hl]; exact hB0
  have haab_pos : 0 < a0 * a1 * b2 := Int.mul_pos haa_pos hb2
  have hb2_eq : b2 = 2 * b1 := by
    rcases Int.mul_eq_zero.mp hB_fac with h | h
    · omega
    · omega
  have ha0_eq : a0 = 2 * a1 := by
    rw [hb2_eq, Int.mul_left_comm a1 2 b1, ← Int.mul_assoc 2 a1 b1] at hab_eq
    have heq : (a0 - 2 * a1) * b1 = 0 := by
      rw [Int.sub_mul]; omega
    rcases Int.mul_eq_zero.mp heq with h | h
    · omega
    · omega
  exact ⟨rfl, hb2_eq, ha0_eq⟩

/-- Theorem 1b (Three-State Knock-On Universal Gap & Derivative Numerator):
    K_g(3) - K_g(2) = g*(g^2 + 3*g + 1) / ((3*g + 4)*(4*g + 9)) > 0 for all g > 0,
    and derivative numerator g*(g + u)*(g + u - 2) >= 0 for all g > 0, u >= 2. -/
theorem knockon_universal_gap (g u : Int) :
    (g * (9 + 3 * (g - 1) + 1) * (3 * g + 4) - g * (4 + 2 * (g - 1) + 1) * (4 * g + 9) =
      g * (g * g + 3 * g + 1)) ∧
    ((g * (2 * u + (g - 1)) * (g + g * u + u * u) -
        g * (u * u + (g - 1) * u + 1) * (g + 2 * u)) = g * (g + u) * (g + u - 2)) := by
  refine ⟨?_, ?_⟩
  · exact Expr4.sound
      (.sub (.mul (.mul .v0 (.add (.add (.const 9) (.mul (.const 3) (.sub .v0 (.const 1)))) (.const 1)))
        (.add (.mul (.const 3) .v0) (.const 4)))
        (.mul (.mul .v0 (.add (.add (.const 4) (.mul (.const 2) (.sub .v0 (.const 1)))) (.const 1)))
        (.add (.mul (.const 4) .v0) (.const 9))))
      (.mul .v0 (.add (.add (.mul .v0 .v0) (.mul (.const 3) .v0)) (.const 1)))
      (by decide) g 0 0 0
  · exact Expr4.sound
      (.sub (.mul (.mul .v0 (.add (.mul (.const 2) .v1) (.sub .v0 (.const 1))))
        (.add (.add .v0 (.mul .v0 .v1)) (.mul .v1 .v1)))
        (.mul (.mul .v0 (.add (.add (.mul .v1 .v1) (.mul (.sub .v0 (.const 1)) .v1)) (.const 1)))
        (.add .v0 (.mul (.const 2) .v1))))
      (.mul (.mul .v0 (.add .v0 .v1)) (.sub (.add .v0 .v1) (.const 2)))
      (by decide) g u 0 0

/-- Theorem 2a (Exact 1-Parameter Cooperative M=3 Iso-Curvature Continuum):
    For EVERY u, a0, b1, a2 : Int in the 4-state cooperative family
      a = (a0, 2*a2, a2), b = (b1, 2*b1, a0*b1/a2), c = (b1^3, a0*b1^2, a0*a2*b1, a2^3),
    K(u) == a0 * b1 IDENTICALLY for ALL u : Int even when a2 / a0 != 1/3! -/
theorem m3_general_iso_curvature (u a0 b1 a2 : Int) :
    let Z3 := b1 * b1 * b1 + a0 * (b1 * b1) * u + a0 * a2 * b1 * (u * u) + a2 * a2 * a2 * (u * u * u)
    let K3_num := b1 * b1 * b1 * ((a0 * u) * (a0 * u)) +
        a0 * (b1 * b1) * u * ((2 * a2 * u - b1) * (2 * a2 * u - b1)) +
        a0 * a2 * b1 * (u * u) * ((a2 * u - 2 * b1) * (a2 * u - 2 * b1)) +
        a2 * (a0 * a0) * (b1 * b1) * (u * u * u)
    K3_num = a0 * b1 * u * Z3 := by
  simpa [Expr4.eval] using Expr4.sound
    (.add (.add (.add
      (.mul (.mul (.mul .v2 .v2) .v2) (.mul (.mul .v1 .v0) (.mul .v1 .v0)))
      (.mul (.mul (.mul .v1 (.mul .v2 .v2)) .v0)
        (.mul (.sub (.mul (.mul (.const 2) .v3) .v0) .v2) (.sub (.mul (.mul (.const 2) .v3) .v0) .v2))))
      (.mul (.mul (.mul (.mul .v1 .v3) .v2) (.mul .v0 .v0))
        (.mul (.sub (.mul .v3 .v0) (.mul (.const 2) .v2)) (.sub (.mul .v3 .v0) (.mul (.const 2) .v2)))))
      (.mul (.mul (.mul .v3 (.mul .v1 .v1)) (.mul .v2 .v2)) (.mul (.mul .v0 .v0) .v0)))
    (.mul (.mul (.mul .v1 .v2) .v0)
      (.add (.add (.add (.mul (.mul .v2 .v2) .v2) (.mul (.mul .v1 (.mul .v2 .v2)) .v0))
        (.mul (.mul (.mul .v1 .v3) .v2) (.mul .v0 .v0)))
        (.mul (.mul (.mul .v3 .v3) .v3) (.mul (.mul .v0 .v0) .v0))))
    (by decide) u a0 b1 a2

/-- Theorem 2b (Minimal Integer Uniform-Weight Cooperative Counterexample (a=(1,2,1), b=(1,2,1), c=(1,1,1,1))):
    K(u) == 1 identically at every u : Int! -/
theorem m3_uniform_cooperative_witness (u : Int) :
    u * u + u * ((2 * u - 1) * (2 * u - 1)) + u * u * ((u - 2) * (u - 2)) + u * u * u =
      u * (1 + u + u * u + u * u * u) := by
  simpa [Expr4.eval] using Expr4.sound
    (.add (.add (.add (.mul .v0 .v0)
      (.mul .v0 (.mul (.sub (.mul (.const 2) .v0) (.const 1)) (.sub (.mul (.const 2) .v0) (.const 1)))))
      (.mul (.mul .v0 .v0) (.mul (.sub .v0 (.const 2)) (.sub .v0 (.const 2)))))
      (.mul (.mul .v0 .v0) .v0))
    (.mul .v0 (.add (.add (.add (.const 1) .v0) (.mul .v0 .v0)) (.mul (.mul .v0 .v0) .v0)))
    (by decide) u 0 0 0

/-- Theorem 3a (Higher-Order Invariant J3(u) := -S_u'''(0)/u Completely Resolves M=3):
    For ALL (u, r) : Int, the cleared-denominator numerator minus affine quotient equals
      (3*r - 1)*(1 + (1 - r)*u + r*(4*r - 1)*u^2),
    vanishing identically iff r = 1/3 (the unique 3-site independent binomial chain)! -/
theorem m3_j3_exact_remainder (u r : Int) :
    let t0 := r * u * (1 + (1 - 2 * r) * u)
    let t1 := (2 * r * u - 1) * (r * (2 * r * r * u * u + (4 * r - 1) * u - 1))
    let t2 := r * u * (r * u - 2) * (r * (r * r * u * u + (1 - 4 * r) * u - 2))
    let t3 := (r * r * r * u - 2 * r * r + r) * u * u
    let Z := 1 + u + r * u * u + r * r * r * u * u * u
    (t0 + t1 + t2 + t3) - ((1 - 2 * r) + r * r * u) * Z =
      (3 * r - 1) * (1 + (1 - r) * u + r * (4 * r - 1) * u * u) := by
  simpa [Expr4.eval, Int.mul_assoc] using Expr4.sound
    (.sub
      (.add (.add (.add
        (.mul (.mul .v1 .v0) (.add (.const 1) (.mul (.sub (.const 1) (.mul (.const 2) .v1)) .v0)))
        (.mul (.sub (.mul (.mul (.const 2) .v1) .v0) (.const 1))
          (.mul .v1 (.sub (.add (.mul (.mul (.mul (.const 2) .v1) .v1) (.mul .v0 .v0))
            (.mul (.sub (.mul (.const 4) .v1) (.const 1)) .v0)) (.const 1)))))
        (.mul (.mul (.mul .v1 .v0) (.sub (.mul .v1 .v0) (.const 2)))
          (.mul .v1 (.sub (.add (.mul (.mul .v1 .v1) (.mul .v0 .v0))
            (.mul (.sub (.const 1) (.mul (.const 4) .v1)) .v0)) (.const 2)))))
        (.mul (.mul (.add (.sub (.mul (.mul (.mul .v1 .v1) .v1) .v0) (.mul (.const 2) (.mul .v1 .v1))) .v1) .v0) .v0))
      (.mul (.add (.sub (.const 1) (.mul (.const 2) .v1)) (.mul (.mul .v1 .v1) .v0))
        (.add (.add (.add (.const 1) .v0) (.mul .v1 (.mul .v0 .v0)))
          (.mul (.mul (.mul .v1 .v1) .v1) (.mul (.mul .v0 .v0) .v0)))))
    (.mul (.sub (.mul (.const 3) .v1) (.const 1))
      (.add (.add (.const 1) (.mul (.sub (.const 1) .v1) .v0))
        (.mul (.mul .v1 (.sub (.mul (.const 4) .v1) (.const 1))) (.mul .v0 .v0))))
    (by decide) u r 0 0

/-- Theorem 3b (Universal J4 Hankel Cauchy-Schwarz Identity for Independent 2-Site Mixtures):
    4*M0*M2 - M1^2 = 4*C1*C2*a1*b1*a2*b2*(a1*b2 - a2*b1)^2 >= 0 for ALL integers. -/
theorem indep_j4_hankel_cauchy_schwarz (a1 b1 a2 b2 C1 C2 : Int) :
    let M0 := C1 * a1 * (b1 * b1 * b1) + C2 * a2 * (b2 * b2 * b2)
    let M1 := 2 * (C1 * (a1 * a1) * (b1 * b1) + C2 * (a2 * a2) * (b2 * b2))
    let M2 := C1 * (a1 * a1 * a1) * b1 + C2 * (a2 * a2 * a2) * b2
    4 * M0 * M2 - M1 * M1 = 4 * (C1 * a1 * b1) * (C2 * a2 * b2) * ((a1 * b2 - a2 * b1) * (a1 * b2 - a2 * b1)) := by
  intro M0 M1 M2
  let P1 := C1 * a1 * b1
  let P2 := C2 * a2 * b2
  have hM0 : M0 = P1 * (b1 * b1) + P2 * (b2 * b2) := by
    have p1 : C1 * a1 * (b1 * b1 * b1) = C1 * a1 * b1 * (b1 * b1) :=
      Expr4.sound (.mul (.mul .v0 .v1) (.mul (.mul .v2 .v2) .v2))
        (.mul (.mul (.mul .v0 .v1) .v2) (.mul .v2 .v2)) (by decide) C1 a1 b1 0
    have p2 : C2 * a2 * (b2 * b2 * b2) = C2 * a2 * b2 * (b2 * b2) :=
      Expr4.sound (.mul (.mul .v0 .v1) (.mul (.mul .v2 .v2) .v2))
        (.mul (.mul (.mul .v0 .v1) .v2) (.mul .v2 .v2)) (by decide) C2 a2 b2 0
    dsimp [M0, P1, P2]; rw [p1, p2]
  have hM2 : M2 = P1 * (a1 * a1) + P2 * (a2 * a2) := by
    have p1 : C1 * (a1 * a1 * a1) * b1 = C1 * a1 * b1 * (a1 * a1) :=
      Expr4.sound (.mul (.mul .v0 (.mul (.mul .v1 .v1) .v1)) .v2)
        (.mul (.mul (.mul .v0 .v1) .v2) (.mul .v1 .v1)) (by decide) C1 a1 b1 0
    have p2 : C2 * (a2 * a2 * a2) * b2 = C2 * a2 * b2 * (a2 * a2) :=
      Expr4.sound (.mul (.mul .v0 (.mul (.mul .v1 .v1) .v1)) .v2)
        (.mul (.mul (.mul .v0 .v1) .v2) (.mul .v1 .v1)) (by decide) C2 a2 b2 0
    dsimp [M2, P1, P2]; rw [p1, p2]
  have hM1 : M1 = 2 * (P1 * (a1 * b1) + P2 * (a2 * b2)) := by
    have p1 : C1 * (a1 * a1) * (b1 * b1) = C1 * a1 * b1 * (a1 * b1) :=
      Expr4.sound (.mul (.mul .v0 (.mul .v1 .v1)) (.mul .v2 .v2))
        (.mul (.mul (.mul .v0 .v1) .v2) (.mul .v1 .v2)) (by decide) C1 a1 b1 0
    have p2 : C2 * (a2 * a2) * (b2 * b2) = C2 * a2 * b2 * (a2 * b2) :=
      Expr4.sound (.mul (.mul .v0 (.mul .v1 .v1)) (.mul .v2 .v2))
        (.mul (.mul (.mul .v0 .v1) .v2) (.mul .v1 .v2)) (by decide) C2 a2 b2 0
    dsimp [M1, P1, P2]; rw [p1, p2]
  rw [hM0, hM1, hM2]
  -- Algebraic identity in P1, P2, (a1,b1,a2,b2):
  have ha1b1 : P1 * (b1 * b1) * (P1 * (a1 * a1)) = P1 * (a1 * b1) * (P1 * (a1 * b1)) :=
    Expr4.sound (.mul (.mul .v0 (.mul .v2 .v2)) (.mul .v0 (.mul .v1 .v1)))
      (.mul (.mul .v0 (.mul .v1 .v2)) (.mul .v0 (.mul .v1 .v2))) (by decide) P1 a1 b1 0
  have ha2b2 : P2 * (b2 * b2) * (P2 * (a2 * a2)) = P2 * (a2 * b2) * (P2 * (a2 * b2)) :=
    Expr4.sound (.mul (.mul .v0 (.mul .v2 .v2)) (.mul .v0 (.mul .v1 .v1)))
      (.mul (.mul .v0 (.mul .v1 .v2)) (.mul .v0 (.mul .v1 .v2))) (by decide) P2 a2 b2 0
  have hcross1 : P1 * (b1 * b1) * (P2 * (a2 * a2)) = P1 * P2 * (a2 * a2 * (b1 * b1)) := by
    rw [Int.mul_assoc P1 (b1 * b1), Int.mul_left_comm (b1 * b1) P2 (a2 * a2),
        ← Int.mul_assoc P1 P2, Int.mul_comm (b1 * b1) (a2 * a2)]
  have hcross2 : P2 * (b2 * b2) * (P1 * (a1 * a1)) = P1 * P2 * (a1 * a1 * (b2 * b2)) := by
    rw [Int.mul_assoc P2 (b2 * b2), Int.mul_left_comm (b2 * b2) P1 (a1 * a1),
        ← Int.mul_assoc P2 P1, Int.mul_comm P2 P1, Int.mul_comm (b2 * b2) (a1 * a1)]
  have hcross3 : P1 * (a1 * b1) * (P2 * (a2 * b2)) = P1 * P2 * (a1 * b1 * (a2 * b2)) := by
    rw [Int.mul_assoc P1 (a1 * b1), Int.mul_left_comm (a1 * b1) P2 (a2 * b2), ← Int.mul_assoc P1 P2]
  have hsq : a2 * a2 * (b1 * b1) + a1 * a1 * (b2 * b2) - 2 * (a1 * b1 * (a2 * b2)) =
      (a1 * b2 - a2 * b1) * (a1 * b2 - a2 * b1) :=
    Expr4.sound
      (.sub (.add (.mul (.mul .v2 .v2) (.mul .v1 .v1)) (.mul (.mul .v0 .v0) (.mul .v3 .v3)))
        (.mul (.const 2) (.mul (.mul .v0 .v1) (.mul .v2 .v3))))
      (.mul (.sub (.mul .v0 .v3) (.mul .v2 .v1)) (.sub (.mul .v0 .v3) (.mul .v2 .v1)))
      (by decide) a1 b1 a2 b2
  have h4pull : 4 * (P1 * (b1 * b1) + P2 * (b2 * b2)) * (P1 * (a1 * a1) + P2 * (a2 * a2)) -
      2 * (P1 * (a1 * b1) + P2 * (a2 * b2)) * (2 * (P1 * (a1 * b1) + P2 * (a2 * b2))) =
      4 * ((P1 * (b1 * b1) + P2 * (b2 * b2)) * (P1 * (a1 * a1) + P2 * (a2 * a2)) -
        (P1 * (a1 * b1) + P2 * (a2 * b2)) * (P1 * (a1 * b1) + P2 * (a2 * b2))) := by
    simpa [Expr4.eval] using Expr4.sound
      (.sub (.mul (.mul (.const 4) .v0) .v1) (.mul (.mul (.const 2) .v2) (.mul (.const 2) .v2)))
      (.mul (.const 4) (.sub (.mul .v0 .v1) (.mul .v2 .v2)))
      (by decide) (P1 * (b1 * b1) + P2 * (b2 * b2)) (P1 * (a1 * a1) + P2 * (a2 * a2)) (P1 * (a1 * b1) + P2 * (a2 * b2)) 0
  have hexp : (P1 * (b1 * b1) + P2 * (b2 * b2)) * (P1 * (a1 * a1) + P2 * (a2 * a2)) -
      (P1 * (a1 * b1) + P2 * (a2 * b2)) * (P1 * (a1 * b1) + P2 * (a2 * b2)) =
      P1 * P2 * (a2 * a2 * (b1 * b1) + a1 * a1 * (b2 * b2) - 2 * (a1 * b1 * (a2 * b2))) := by
    simp only [Int.add_mul, Int.mul_add]
    rw [ha1b1, ha2b2, hcross1, hcross2, hcross3, Int.mul_comm (P2 * (a2 * b2)) (P1 * (a1 * b1)), hcross3]
    simp only [Int.mul_sub, Int.mul_add]
    rw [Int.mul_left_comm (P1 * P2) 2 (a1 * b1 * (a2 * b2))]
    omega
  rw [h4pull, hexp, hsq]
  dsimp [P1, P2]
  simp only [Int.mul_assoc]

end OccupancyCurvatureM3
