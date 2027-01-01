/-!
Smale6TriangleCongruence.lean
Pure Init-only Lean 4.35.0 formalization (0 sorryAx) of:
1. Purely structural multivariate polynomial kernel normalizer over Int (`poly_eq_of_norm`),
2. Exact One-Sided Triangle Shape Elimination (`triangle_step1_elim_w`,
   `triangle_step2_elim_q23`, `circulant3_norm`),
3. O(eps) Cluster Congruence Ratio (`congruence_ratio_neg`, `congruence_ratio_pos`,
   `pHom_transfer_pos`, `pHom_transfer_neg`),
4. 12x12 Sylvester Common-Root Annihilator (`sylvester12_row_annihilates`).
-/

namespace Smale6TriangleCongruence

abbrev Mono := List (Nat × Nat)
abbrev MPoly := List (Mono × Int)

inductive RExpr where
  | const : Int -> RExpr
  | var : Nat -> RExpr
  | add : RExpr -> RExpr -> RExpr
  | neg : RExpr -> RExpr
  | mul : RExpr -> RExpr -> RExpr
  deriving Repr, DecidableEq

def RExpr.sub (a b : RExpr) : RExpr := RExpr.add a (RExpr.neg b)
def RExpr.pow (a : RExpr) : Nat -> RExpr
  | 0 => RExpr.const 1
  | n + 1 => RExpr.mul a (RExpr.pow a n)

def evalR (env : Nat -> Int) : RExpr -> Int
  | .const c => c
  | .var i => env i
  | .add a b => evalR env a + evalR env b
  | .neg a => -(evalR env a)
  | .mul a b => evalR env a * evalR env b

theorem evalR_sub (env : Nat -> Int) (a b : RExpr) :
    evalR env (RExpr.sub a b) = evalR env a - evalR env b := by
  simp [RExpr.sub, evalR, Int.sub_eq_add_neg]

theorem evalR_pow (env : Nat -> Int) (a : RExpr) (n : Nat) :
    evalR env (RExpr.pow a n) = (evalR env a) ^ n := by
  induction n with
  | zero => simp [RExpr.pow, evalR]
  | succ k ih => simp [RExpr.pow, evalR, ih, Int.pow_succ, Int.mul_comm]

def evalMono (env : Nat -> Int) : Mono -> Int
  | [] => 1
  | (i, e) :: rest => (env i) ^ e * evalMono env rest

def evalPoly (env : Nat -> Int) : MPoly -> Int
  | [] => 0
  | (m, c) :: rest => c * evalMono env m + evalPoly env rest

-- Purely structural insertion into Mono so kernel reduction (rfl/decide) never blocks on WF.
def insertVarMono (i e : Nat) : Mono -> Mono
  | [] => [(i, e)]
  | (j, e') :: rest =>
    if i < j then (i, e) :: (j, e') :: rest
    else if i = j then (i, e + e') :: rest
    else (j, e') :: insertVarMono i e rest

def normMono : Mono -> Mono -> Mono
  | [], ys => ys
  | (i, e) :: xs, ys => insertVarMono i e (normMono xs ys)

def monoEq : Mono -> Mono -> Bool
  | [], [] => true
  | (i1, e1) :: xs, (i2, e2) :: ys => (i1 == i2) && (e1 == e2) && monoEq xs ys
  | _, _ => false

theorem monoEq_true {m1 m2 : Mono} (h : monoEq m1 m2 = true) : m1 = m2 := by
  induction m1 generalizing m2 with
  | nil =>
    cases m2 with
    | nil => rfl
    | cons _ _ => simp [monoEq] at h
  | cons x xs ih =>
    rcases x with ⟨i1, e1⟩
    cases m2 with
    | nil => simp [monoEq] at h
    | cons y ys =>
      rcases y with ⟨i2, e2⟩
      simp only [monoEq, Bool.and_eq_true, beq_iff_eq] at h
      rcases h with ⟨⟨rfl, rfl⟩, hrest⟩
      rw [ih hrest]

def monoLt : Mono -> Mono -> Bool
  | [], _ :: _ => true
  | (i1, e1) :: xs, (i2, e2) :: ys =>
    if i1 < i2 then true
    else if i1 = i2 then
      if e1 < e2 then true
      else if e1 = e2 then monoLt xs ys
      else false
    else false
  | _, _ => false

-- Purely structural term insertion into MPoly.
def insertTerm (m : Mono) (c : Int) : MPoly -> MPoly
  | [] => if c == 0 then [] else [(m, c)]
  | (m2, c2) :: rest =>
    if monoEq m m2 then
      let c' := c + c2
      if c' == 0 then rest else (m2, c') :: rest
    else if monoLt m m2 then
      if c == 0 then (m2, c2) :: rest else (m, c) :: (m2, c2) :: rest
    else
      (m2, c2) :: insertTerm m c rest

def addPoly : MPoly -> MPoly -> MPoly
  | [], ys => ys
  | (m, c) :: xs, ys => insertTerm m c (addPoly xs ys)

def negPoly : MPoly -> MPoly
  | [] => []
  | (m, c) :: rest => (m, -c) :: negPoly rest

def scaleMonoPoly (m : Mono) (c : Int) : MPoly -> MPoly
  | [] => []
  | (m', c') :: rest =>
    let k := c * c'
    if k == 0 then scaleMonoPoly m c rest
    else insertTerm (normMono m m') k (scaleMonoPoly m c rest)

def mulPoly : MPoly -> MPoly -> MPoly
  | [], _ => []
  | (m, c) :: rest, q => addPoly (scaleMonoPoly m c q) (mulPoly rest q)

def mpolyEq : MPoly -> MPoly -> Bool
  | [], [] => true
  | (m1, c1) :: xs, (m2, c2) :: ys => monoEq m1 m2 && (c1 == c2) && mpolyEq xs ys
  | _, _ => false

theorem mpolyEq_true {p1 p2 : MPoly} (h : mpolyEq p1 p2 = true) : p1 = p2 := by
  induction p1 generalizing p2 with
  | nil =>
    cases p2 with
    | nil => rfl
    | cons _ _ => simp [mpolyEq] at h
  | cons x xs ih =>
    rcases x with ⟨m1, c1⟩
    cases p2 with
    | nil => simp [mpolyEq] at h
    | cons y ys =>
      rcases y with ⟨m2, c2⟩
      simp only [mpolyEq, Bool.and_eq_true, beq_iff_eq] at h
      rcases h with ⟨⟨hm, rfl⟩, hrest⟩
      rw [monoEq_true hm, ih hrest]

def toMPoly : RExpr -> MPoly
  | .const c => if c == 0 then [] else [([], c)]
  | .var i => [([(i, 1)], 1)]
  | .add a b => addPoly (toMPoly a) (toMPoly b)
  | .neg a => negPoly (toMPoly a)
  | .mul a b => mulPoly (toMPoly a) (toMPoly b)

theorem evalMono_insert (env : Nat -> Int) (i e : Nat) (m : Mono) :
    evalMono env (insertVarMono i e m) = (env i) ^ e * evalMono env m := by
  induction m with
  | nil => simp [insertVarMono, evalMono]
  | cons x xs ih =>
    rcases x with ⟨j, e'⟩
    simp only [insertVarMono]
    by_cases hlt : i < j
    · simp only [hlt, ↓reduceIte, evalMono]
    · by_cases heq : i = j
      · subst heq
        simp only [hlt, ↓reduceIte, evalMono, Int.pow_add, Int.mul_assoc]
      · simp only [hlt, heq, ↓reduceIte, evalMono, ih, Int.mul_left_comm]

theorem evalMono_norm (env : Nat -> Int) (m1 m2 : Mono) :
    evalMono env (normMono m1 m2) = evalMono env m1 * evalMono env m2 := by
  induction m1 with
  | nil => simp [normMono, evalMono]
  | cons x xs ih =>
    rcases x with ⟨i, e⟩
    simp only [normMono, evalMono_insert, ih, evalMono, Int.mul_assoc]

theorem evalPoly_insert (env : Nat -> Int) (m : Mono) (c : Int) (p : MPoly) :
    evalPoly env (insertTerm m c p) = c * evalMono env m + evalPoly env p := by
  induction p with
  | nil =>
    simp only [insertTerm]
    by_cases hc : c == 0
    · have hc0 : c = 0 := beq_iff_eq.mp hc
      subst hc0; simp [evalPoly]
    · simp [hc, evalPoly]
  | cons b ys ih =>
    rcases b with ⟨m2, c2⟩
    simp only [insertTerm]
    by_cases hm : monoEq m m2 = true
    · have hmeq := monoEq_true hm
      subst hmeq
      simp only [hm, ↓reduceIte]
      by_cases hc : (c + c2 == 0) = true
      · have hc0 : c + c2 = 0 := beq_iff_eq.mp hc
        simp only [hc, ↓reduceIte, evalPoly]
        have hdist : c * evalMono env m + c2 * evalMono env m = (c + c2) * evalMono env m := by
          rw [Int.add_mul]
        rw [hc0, Int.zero_mul] at hdist
        omega
      · simp only [hc, Bool.false_eq_true, ↓reduceIte, evalPoly]
        have hdist : (c + c2) * evalMono env m = c * evalMono env m + c2 * evalMono env m := by
          rw [Int.add_mul]
        omega
    · simp only [hm, Bool.false_eq_true, ↓reduceIte]
      by_cases hlt : monoLt m m2 = true
      · simp only [hlt, ↓reduceIte]
        by_cases hc : (c == 0) = true
        · have hc0 : c = 0 := beq_iff_eq.mp hc
          subst hc0; simp [evalPoly]
        · simp [hc, evalPoly]
      · simp only [hlt, Bool.false_eq_true, ↓reduceIte, evalPoly, ih]
        omega

theorem evalPoly_add (env : Nat -> Int) (p q : MPoly) :
    evalPoly env (addPoly p q) = evalPoly env p + evalPoly env q := by
  induction p with
  | nil => simp [addPoly, evalPoly]
  | cons a xs ih =>
    rcases a with ⟨m, c⟩
    simp only [addPoly, evalPoly_insert, ih, evalPoly]
    omega

theorem evalPoly_neg (env : Nat -> Int) (p : MPoly) :
    evalPoly env (negPoly p) = -(evalPoly env p) := by
  induction p with
  | nil => simp [negPoly, evalPoly]
  | cons a xs ih =>
    rcases a with ⟨m, c⟩
    simp only [negPoly, evalPoly, Int.neg_mul]
    rw [ih]
    omega

theorem evalPoly_scaleMono (env : Nat -> Int) (m : Mono) (c : Int) (p : MPoly) :
    evalPoly env (scaleMonoPoly m c p) = c * evalMono env m * evalPoly env p := by
  induction p with
  | nil => simp [scaleMonoPoly, evalPoly]
  | cons a xs ih =>
    rcases a with ⟨m', c'⟩
    simp only [scaleMonoPoly, evalPoly]
    by_cases hk : c * c' == 0
    · have hk0 : c * c' = 0 := beq_iff_eq.mp hk
      simp only [hk, ↓reduceIte, ih]
      rw [Int.mul_add]
      have hterm : c * evalMono env m * (c' * evalMono env m') = (c * c') * (evalMono env m * evalMono env m') := by
        simp only [Int.mul_assoc, Int.mul_left_comm]
      rw [hterm, hk0, Int.zero_mul, Int.zero_add]
    · simp only [hk, Bool.false_eq_true, ↓reduceIte, evalPoly_insert, evalMono_norm, ih]
      rw [Int.mul_add]
      simp only [Int.mul_assoc, Int.mul_left_comm]

theorem evalPoly_mul (env : Nat -> Int) (p q : MPoly) :
    evalPoly env (mulPoly p q) = evalPoly env p * evalPoly env q := by
  induction p with
  | nil => simp [mulPoly, evalPoly]
  | cons a xs ih =>
    rcases a with ⟨m, c⟩
    simp only [mulPoly, evalPoly_add, evalPoly_scaleMono, evalPoly, ih, Int.add_mul]

theorem evalPoly_toMPoly (env : Nat -> Int) (e : RExpr) :
    evalPoly env (toMPoly e) = evalR env e := by
  induction e with
  | const c =>
    by_cases hc : c == 0
    · have hc0 : c = 0 := beq_iff_eq.mp hc
      subst hc0; simp [toMPoly, evalPoly, evalR]
    · simp [toMPoly, hc, evalPoly, evalMono, evalR]
  | var i => simp [toMPoly, evalPoly, evalMono, Int.pow_one, Int.mul_one, evalR]
  | add a b iha ihb => simp [toMPoly, evalPoly_add, iha, ihb, evalR]
  | neg a iha => simp [toMPoly, evalPoly_neg, iha, evalR]
  | mul a b iha ihb => simp [toMPoly, evalPoly_mul, iha, ihb, evalR]

theorem poly_eq_of_norm (env : Nat -> Int) (lhs rhs : RExpr)
    (h : mpolyEq (toMPoly lhs) (toMPoly rhs) = true) : evalR env lhs = evalR env rhs := by
  rw [← evalPoly_toMPoly env lhs, ← evalPoly_toMPoly env rhs, mpolyEq_true h]

-- Closed public ASTs for instantaneous rfl/decide reduction.
def s1Lhs : RExpr :=
  RExpr.sub
    (RExpr.mul (RExpr.mul (RExpr.mul (RExpr.pow (.var 2) 2) (.var 5)) (RExpr.mul (RExpr.pow (.var 0) 2) (.var 3)))
      (RExpr.mul (RExpr.mul (RExpr.pow (.var 1) 2) (.var 4)) (.var 7)))
    (RExpr.mul (RExpr.mul (RExpr.mul (RExpr.pow (.var 2) 2) (.var 5)) (RExpr.mul (RExpr.pow (.var 1) 2) (.var 4)))
      (RExpr.mul (RExpr.pow (.var 0) 2) (RExpr.mul (.var 3) (.var 6))))

def s1Rhs : RExpr :=
  RExpr.mul (RExpr.mul (RExpr.mul (RExpr.mul (RExpr.pow (.var 0) 2) (RExpr.pow (.var 1) 2)) (.var 3)) (.var 4))
    (RExpr.mul (RExpr.mul (RExpr.pow (.var 2) 2) (.var 5)) (RExpr.sub (.var 7) (.var 6)))

/-- Step 1: Eliminating w12, w13, w23 from metric and triangle equations. -/
theorem triangle_step1_elim_w
    (q12 q13 q23 z12 z13 z23 w12 w13 w23 : Int)
    (hm12 : q12^2 * z12 * w12 = 1)
    (hm13 : q13^2 * z13 * w13 = 1)
    (hm23 : q23^2 * z23 * w23 = 1)
    (htz : z23 = z13 - z12)
    (htw : w23 = w13 - w12) :
    q23^2 * (z13 - z12) * (q12^2 * z12 - q13^2 * z13) = q12^2 * q13^2 * z12 * z13 := by
  have h1 : q23^2 * (z13 - z12) * (q12^2 * z12 - q13^2 * z13)
          = q23^2 * z23 * (q12^2 * z12) * (q13^2 * z13 * w13)
            - q23^2 * z23 * (q13^2 * z13) * (q12^2 * z12 * w12) := by
    rw [← htz, hm13, hm12, Int.mul_one, Int.mul_one, Int.mul_sub]
  have h2 : q23^2 * z23 * (q12^2 * z12) * (q13^2 * z13 * w13)
            - q23^2 * z23 * (q13^2 * z13) * (q12^2 * z12 * w12)
          = q12^2 * q13^2 * z12 * z13 * (q23^2 * z23 * (w13 - w12)) := by
    let env : Nat -> Int := fun
      | 0 => q12 | 1 => q13 | 2 => q23 | 3 => z12 | 4 => z13 | 5 => z23 | 6 => w12 | _ => w13
    have heq := poly_eq_of_norm env s1Lhs s1Rhs rfl
    simpa [s1Lhs, s1Rhs, env, evalR, evalR_sub, evalR_pow, Int.mul_assoc] using heq
  rw [h1, h2, ← htw, hm23, Int.mul_one]

def dze : RExpr := RExpr.sub (.var 6) (.var 5)
def e2Core : RExpr :=
  RExpr.sub
    (RExpr.mul (RExpr.mul (RExpr.pow (.var 0) 2) dze)
      (RExpr.pow (RExpr.sub (RExpr.mul (RExpr.pow (.var 2) 2) (.var 5)) (RExpr.mul (RExpr.pow (.var 3) 2) (.var 6))) 3))
    (RExpr.mul (RExpr.mul (RExpr.mul (RExpr.pow (.var 1) 2) (.var 5)) (RExpr.pow (.var 6) 3)) (RExpr.pow (.var 3) 6))

def s2A1 : RExpr :=
  RExpr.mul (RExpr.mul (RExpr.mul (RExpr.mul (RExpr.pow (.var 0) 2) (RExpr.pow (.var 5) 2)) (RExpr.pow (.var 2) 6)) dze)
    (RExpr.pow (RExpr.sub (RExpr.mul (RExpr.pow (.var 2) 2) (.var 5)) (RExpr.mul (RExpr.pow (.var 3) 2) (.var 6))) 3)
def s2A2 : RExpr :=
  RExpr.mul (RExpr.mul (RExpr.pow (RExpr.mul (RExpr.mul (.var 0) (.var 5)) (RExpr.pow (.var 2) 3)) 2) dze)
    (RExpr.pow (RExpr.sub (RExpr.mul (RExpr.pow (.var 2) 2) (.var 5)) (RExpr.mul (RExpr.pow (.var 3) 2) (.var 6))) 3)
def s2B1 : RExpr :=
  RExpr.mul (RExpr.mul (RExpr.pow (RExpr.mul (RExpr.mul (.var 1) dze) (RExpr.pow (.var 4) 3)) 2) dze)
    (RExpr.pow (RExpr.sub (RExpr.mul (RExpr.pow (.var 2) 2) (.var 5)) (RExpr.mul (RExpr.pow (.var 3) 2) (.var 6))) 3)
def s2B2 : RExpr :=
  RExpr.mul (RExpr.pow (.var 1) 2)
    (RExpr.pow (RExpr.mul (RExpr.mul (RExpr.pow (.var 4) 2) dze)
      (RExpr.sub (RExpr.mul (RExpr.pow (.var 2) 2) (.var 5)) (RExpr.mul (RExpr.pow (.var 3) 2) (.var 6)))) 3)
def s2R1 : RExpr :=
  RExpr.mul (RExpr.pow (.var 1) 2)
    (RExpr.pow (RExpr.mul (RExpr.mul (RExpr.mul (RExpr.pow (.var 2) 2) (RExpr.pow (.var 3) 2)) (.var 5)) (.var 6)) 3)
def s2R2 : RExpr :=
  RExpr.mul (RExpr.mul (RExpr.pow (.var 2) 6) (RExpr.pow (.var 5) 2))
    (RExpr.mul (RExpr.mul (RExpr.mul (RExpr.pow (.var 1) 2) (.var 5)) (RExpr.pow (.var 6) 3)) (RExpr.pow (.var 3) 6))
def s2F1 : RExpr :=
  RExpr.mul (RExpr.mul (RExpr.pow (.var 2) 6) (RExpr.pow (.var 5) 2)) e2Core
def s2F2 : RExpr := RExpr.sub s2A1 s2R2

/-- Step 2: Eliminating q23 via cubing Step 1 and substituting force row 2 (requires no z23 ≠ 0 division!). -/
theorem triangle_step2_elim_q23
    (mA mC u v q23 z12 z13 : Int)
    (h1 : q23^2 * (z13 - z12) * (u^2 * z12 - v^2 * z13) = u^2 * v^2 * z12 * z13)
    (hf2 : mC * (z13 - z12) * q23^3 = mA * z12 * u^3) :
    u^6 * z12^2 *
      (mA^2 * (z13 - z12) * (u^2 * z12 - v^2 * z13)^3 - mC^2 * z12 * z13^3 * v^6) = 0 := by
  have h1c : (q23^2 * (z13 - z12) * (u^2 * z12 - v^2 * z13))^3 = (u^2 * v^2 * z12 * z13)^3 := by rw [h1]
  have hf2s : (mC * (z13 - z12) * q23^3)^2 = (mA * z12 * u^3)^2 := by rw [hf2]
  let env : Nat -> Int := fun
    | 0 => mA | 1 => mC | 2 => u | 3 => v | 4 => q23 | 5 => z12 | _ => z13
  have hl := poly_eq_of_norm env s2A1 s2A2 rfl
  have hr := poly_eq_of_norm env s2B1 s2B2 rfl
  have hrhs := poly_eq_of_norm env s2R1 s2R2 rfl
  have hfr := poly_eq_of_norm env s2F1 s2F2 rfl
  simp only [s2A1, s2A2, s2B1, s2B2, s2R1, s2R2, s2F1, s2F2, e2Core, dze, env, evalR, evalR_sub, evalR_pow] at hl hr hrhs hfr
  have hsub : (mA * z12 * u^3)^2 * (z13 - z12) * (u^2 * z12 - v^2 * z13)^3
            = (mC * (z13 - z12) * q23^3)^2 * (z13 - z12) * (u^2 * z12 - v^2 * z13)^3 := by rw [hf2s]
  have hL : mA^2 * z12^2 * u^6 * (z13 - z12) * (u^2 * z12 - v^2 * z13)^3
          = mC^2 * (q23^2 * (z13 - z12) * (u^2 * z12 - v^2 * z13))^3 := by
    rw [hl, hsub, hr]
  rw [hfr, hL, h1c, hrhs, Int.sub_self]

def circLhs : RExpr :=
  RExpr.mul (RExpr.add (RExpr.add (.var 0) (.var 1)) (.var 2))
    (RExpr.sub (RExpr.sub (RExpr.sub (RExpr.add (RExpr.add (RExpr.pow (.var 0) 2) (RExpr.pow (.var 1) 2)) (RExpr.pow (.var 2) 2))
      (RExpr.mul (.var 0) (.var 1))) (RExpr.mul (.var 1) (.var 2))) (RExpr.mul (.var 2) (.var 0)))
def circRhs : RExpr :=
  RExpr.sub (RExpr.add (RExpr.add (RExpr.pow (.var 0) 3) (RExpr.pow (.var 1) 3)) (RExpr.pow (.var 2) 3))
    (RExpr.mul (RExpr.mul (RExpr.const 3) (.var 0)) (RExpr.mul (.var 1) (.var 2)))

/-- Exact 3x3 circulant norm factorization: X^3+Y^3+Z^3-3XYZ = (X+Y+Z)(X^2+Y^2+Z^2-XY-YZ-ZX). -/
theorem circulant3_norm (X Y Z : Int) :
    (X + Y + Z) * (X^2 + Y^2 + Z^2 - X * Y - Y * Z - Z * X)
    = X^3 + Y^3 + Z^3 - 3 * X * Y * Z := by
  let env : Nat -> Int := fun | 0 => X | 1 => Y | _ => Z
  have heq := poly_eq_of_norm env circLhs circRhs rfl
  simpa [circLhs, circRhs, env, evalR, evalR_sub, evalR_pow, Int.mul_assoc] using heq

/-- Explicit 30-term homogenized shape polynomial P_hom(mA, mB, mC, z13, z12). -/
def pHom (mA mB mC z13 z12 : Int) : Int :=
    mA^6 * mB^6 * z13^6
  - 3 * mA^6 * mB^6 * z13^5 * z12
  + 3 * mA^6 * mB^6 * z13^4 * z12^2
  - mA^6 * mB^6 * z13^3 * z12^3
  - 3 * mA^6 * mB^4 * mC^2 * z13^5 * z12
  + 9 * mA^6 * mB^4 * mC^2 * z13^4 * z12^2
  - 9 * mA^6 * mB^4 * mC^2 * z13^3 * z12^3
  + 3 * mA^6 * mB^4 * mC^2 * z13^2 * z12^4
  + 3 * mA^6 * mB^2 * mC^4 * z13^4 * z12^2
  - 9 * mA^6 * mB^2 * mC^4 * z13^3 * z12^3
  + 9 * mA^6 * mB^2 * mC^4 * z13^2 * z12^4
  - 3 * mA^6 * mB^2 * mC^4 * z13 * z12^5
  - mA^6 * mC^6 * z13^3 * z12^3
  + 3 * mA^6 * mC^6 * z13^2 * z12^4
  - 3 * mA^6 * mC^6 * z13 * z12^5
  + mA^6 * mC^6 * z12^6
  + 3 * mA^4 * mB^6 * mC^2 * z13^5 * z12
  - 6 * mA^4 * mB^6 * mC^2 * z13^4 * z12^2
  + 3 * mA^4 * mB^6 * mC^2 * z13^3 * z12^3
  + 21 * mA^4 * mB^4 * mC^4 * z13^4 * z12^2
  - 42 * mA^4 * mB^4 * mC^4 * z13^3 * z12^3
  + 21 * mA^4 * mB^4 * mC^4 * z13^2 * z12^4
  + 3 * mA^4 * mB^2 * mC^6 * z13^3 * z12^3
  - 6 * mA^4 * mB^2 * mC^6 * z13^2 * z12^4
  + 3 * mA^4 * mB^2 * mC^6 * z13 * z12^5
  + 3 * mA^2 * mB^6 * mC^4 * z13^4 * z12^2
  - 3 * mA^2 * mB^6 * mC^4 * z13^3 * z12^3
  - 3 * mA^2 * mB^4 * mC^6 * z13^3 * z12^3
  + 3 * mA^2 * mB^4 * mC^6 * z13^2 * z12^4
  + mB^6 * mC^6 * z13^3 * z12^3

def pHomExpr (eA eB eC x y : RExpr) : RExpr :=
  RExpr.add (RExpr.add (RExpr.add (RExpr.add (RExpr.add (RExpr.add (RExpr.add (RExpr.add (RExpr.add (RExpr.add
    (RExpr.add (RExpr.add (RExpr.add (RExpr.add (RExpr.add (RExpr.add (RExpr.add (RExpr.add (RExpr.add (RExpr.add
    (RExpr.add (RExpr.add (RExpr.add (RExpr.add (RExpr.add (RExpr.add (RExpr.add (RExpr.add (RExpr.add
      (RExpr.mul (RExpr.mul (RExpr.pow eA 6) (RExpr.pow eB 6)) (RExpr.pow x 6))
      (RExpr.mul (RExpr.const (-3)) (RExpr.mul (RExpr.mul (RExpr.pow eA 6) (RExpr.pow eB 6)) (RExpr.mul (RExpr.pow x 5) y))))
      (RExpr.mul (RExpr.const 3) (RExpr.mul (RExpr.mul (RExpr.pow eA 6) (RExpr.pow eB 6)) (RExpr.mul (RExpr.pow x 4) (RExpr.pow y 2)))))
      (RExpr.mul (RExpr.const (-1)) (RExpr.mul (RExpr.mul (RExpr.pow eA 6) (RExpr.pow eB 6)) (RExpr.mul (RExpr.pow x 3) (RExpr.pow y 3)))))
      (RExpr.mul (RExpr.const (-3)) (RExpr.mul (RExpr.mul (RExpr.pow eA 6) (RExpr.mul (RExpr.pow eB 4) (RExpr.pow eC 2))) (RExpr.mul (RExpr.pow x 5) y))))
      (RExpr.mul (RExpr.const 9) (RExpr.mul (RExpr.mul (RExpr.pow eA 6) (RExpr.mul (RExpr.pow eB 4) (RExpr.pow eC 2))) (RExpr.mul (RExpr.pow x 4) (RExpr.pow y 2)))))
      (RExpr.mul (RExpr.const (-9)) (RExpr.mul (RExpr.mul (RExpr.pow eA 6) (RExpr.mul (RExpr.pow eB 4) (RExpr.pow eC 2))) (RExpr.mul (RExpr.pow x 3) (RExpr.pow y 3)))))
      (RExpr.mul (RExpr.const 3) (RExpr.mul (RExpr.mul (RExpr.pow eA 6) (RExpr.mul (RExpr.pow eB 4) (RExpr.pow eC 2))) (RExpr.mul (RExpr.pow x 2) (RExpr.pow y 4)))))
      (RExpr.mul (RExpr.const 3) (RExpr.mul (RExpr.mul (RExpr.pow eA 6) (RExpr.mul (RExpr.pow eB 2) (RExpr.pow eC 4))) (RExpr.mul (RExpr.pow x 4) (RExpr.pow y 2)))))
      (RExpr.mul (RExpr.const (-9)) (RExpr.mul (RExpr.mul (RExpr.pow eA 6) (RExpr.mul (RExpr.pow eB 2) (RExpr.pow eC 4))) (RExpr.mul (RExpr.pow x 3) (RExpr.pow y 3)))))
      (RExpr.mul (RExpr.const 9) (RExpr.mul (RExpr.mul (RExpr.pow eA 6) (RExpr.mul (RExpr.pow eB 2) (RExpr.pow eC 4))) (RExpr.mul (RExpr.pow x 2) (RExpr.pow y 4)))))
      (RExpr.mul (RExpr.const (-3)) (RExpr.mul (RExpr.mul (RExpr.pow eA 6) (RExpr.mul (RExpr.pow eB 2) (RExpr.pow eC 4))) (RExpr.mul x (RExpr.pow y 5)))))
      (RExpr.mul (RExpr.const (-1)) (RExpr.mul (RExpr.mul (RExpr.pow eA 6) (RExpr.pow eC 6)) (RExpr.mul (RExpr.pow x 3) (RExpr.pow y 3)))))
      (RExpr.mul (RExpr.const 3) (RExpr.mul (RExpr.mul (RExpr.pow eA 6) (RExpr.pow eC 6)) (RExpr.mul (RExpr.pow x 2) (RExpr.pow y 4)))))
      (RExpr.mul (RExpr.const (-3)) (RExpr.mul (RExpr.mul (RExpr.pow eA 6) (RExpr.pow eC 6)) (RExpr.mul x (RExpr.pow y 5)))))
      (RExpr.mul (RExpr.mul (RExpr.pow eA 6) (RExpr.pow eC 6)) (RExpr.pow y 6)))
      (RExpr.mul (RExpr.const 3) (RExpr.mul (RExpr.mul (RExpr.pow eA 4) (RExpr.mul (RExpr.pow eB 6) (RExpr.pow eC 2))) (RExpr.mul (RExpr.pow x 5) y))))
      (RExpr.mul (RExpr.const (-6)) (RExpr.mul (RExpr.mul (RExpr.pow eA 4) (RExpr.mul (RExpr.pow eB 6) (RExpr.pow eC 2))) (RExpr.mul (RExpr.pow x 4) (RExpr.pow y 2)))))
      (RExpr.mul (RExpr.const 3) (RExpr.mul (RExpr.mul (RExpr.pow eA 4) (RExpr.mul (RExpr.pow eB 6) (RExpr.pow eC 2))) (RExpr.mul (RExpr.pow x 3) (RExpr.pow y 3)))))
      (RExpr.mul (RExpr.const 21) (RExpr.mul (RExpr.mul (RExpr.pow eA 4) (RExpr.mul (RExpr.pow eB 4) (RExpr.pow eC 4))) (RExpr.mul (RExpr.pow x 4) (RExpr.pow y 2)))))
      (RExpr.mul (RExpr.const (-42)) (RExpr.mul (RExpr.mul (RExpr.pow eA 4) (RExpr.mul (RExpr.pow eB 4) (RExpr.pow eC 4))) (RExpr.mul (RExpr.pow x 3) (RExpr.pow y 3)))))
      (RExpr.mul (RExpr.const 21) (RExpr.mul (RExpr.mul (RExpr.pow eA 4) (RExpr.mul (RExpr.pow eB 4) (RExpr.pow eC 4))) (RExpr.mul (RExpr.pow x 2) (RExpr.pow y 4)))))
      (RExpr.mul (RExpr.const 3) (RExpr.mul (RExpr.mul (RExpr.pow eA 4) (RExpr.mul (RExpr.pow eB 2) (RExpr.pow eC 6))) (RExpr.mul (RExpr.pow x 3) (RExpr.pow y 3)))))
      (RExpr.mul (RExpr.const (-6)) (RExpr.mul (RExpr.mul (RExpr.pow eA 4) (RExpr.mul (RExpr.pow eB 2) (RExpr.pow eC 6))) (RExpr.mul (RExpr.pow x 2) (RExpr.pow y 4)))))
      (RExpr.mul (RExpr.const 3) (RExpr.mul (RExpr.mul (RExpr.pow eA 4) (RExpr.mul (RExpr.pow eB 2) (RExpr.pow eC 6))) (RExpr.mul x (RExpr.pow y 5)))))
      (RExpr.mul (RExpr.const 3) (RExpr.mul (RExpr.mul (RExpr.pow eA 2) (RExpr.mul (RExpr.pow eB 6) (RExpr.pow eC 4))) (RExpr.mul (RExpr.pow x 4) (RExpr.pow y 2)))))
      (RExpr.mul (RExpr.const (-3)) (RExpr.mul (RExpr.mul (RExpr.pow eA 2) (RExpr.mul (RExpr.pow eB 6) (RExpr.pow eC 4))) (RExpr.mul (RExpr.pow x 3) (RExpr.pow y 3)))))
      (RExpr.mul (RExpr.const (-3)) (RExpr.mul (RExpr.mul (RExpr.pow eA 2) (RExpr.mul (RExpr.pow eB 4) (RExpr.pow eC 6))) (RExpr.mul (RExpr.pow x 3) (RExpr.pow y 3)))))
      (RExpr.mul (RExpr.const 3) (RExpr.mul (RExpr.mul (RExpr.pow eA 2) (RExpr.mul (RExpr.pow eB 4) (RExpr.pow eC 6))) (RExpr.mul (RExpr.pow x 2) (RExpr.pow y 4)))))
      (RExpr.mul (RExpr.mul (RExpr.pow eB 6) (RExpr.pow eC 6)) (RExpr.mul (RExpr.pow x 3) (RExpr.pow y 3)))

def pHomNegE : RExpr := pHomExpr (.var 0) (.var 1) (.var 2) (RExpr.neg (.var 3)) (RExpr.neg (.var 4))
def pHomPosE : RExpr := pHomExpr (.var 0) (.var 1) (.var 2) (.var 3) (.var 4)

/-- Congruence ratio laws for O(eps)-separated triangles (NO. 80/79 and NO. 5). -/
theorem congruence_ratio_neg {a1 a2 b1 b2 : Int}
    (h1 : a1 + b1 = 0) (h2 : a2 + b2 = 0) :
    a2 * b1 - a1 * b2 = 0 := by
  have hb1 : b1 = -a1 := by omega
  have hb2 : b2 = -a2 := by omega
  rw [hb1, hb2]
  simp only [Int.mul_neg, Int.mul_comm]
  omega

theorem congruence_ratio_pos {a1 a2 b1 b2 : Int}
    (h1 : a1 - b1 = 0) (h2 : a2 - b2 = 0) :
    a2 * b1 - a1 * b2 = 0 := by
  have hb1 : b1 = a1 := by omega
  have hb2 : b2 = a2 := by omega
  rw [hb1, hb2, Int.mul_comm]
  omega

theorem pHom_transfer_pos (mA mB mC a1 a2 b1 b2 : Int)
    (h1 : a1 - b1 = 0) (h2 : a2 - b2 = 0) :
    pHom mA mB mC a2 a1 = pHom mA mB mC b2 b1 := by
  have hb1 : b1 = a1 := by omega
  have hb2 : b2 = a2 := by omega
  rw [hb1, hb2]

theorem pHom_transfer_neg (mA mB mC a1 a2 : Int) :
    pHom mA mB mC (-a2) (-a1) = pHom mA mB mC a2 a1 := by
  let env : Nat -> Int := fun | 0 => mA | 1 => mB | 2 => mC | 3 => a2 | _ => a1
  have heq := poly_eq_of_norm env pHomNegE pHomPosE rfl
  simpa [pHom, pHomNegE, pHomPosE, pHomExpr, env, evalR, evalR_pow,
         Int.sub_eq_add_neg, Int.neg_mul, Int.mul_assoc] using heq

/-- Any homogenized root (x, y) of a degree-6 polynomial annihilates all 6 shifts in Sylvester(P, Q). -/
def evalHom6 (c0 c1 c2 c3 c4 c5 c6 x y : Int) : Int :=
  c6 * x^6 + c5 * x^5 * y + c4 * x^4 * y^2 + c3 * x^3 * y^3
    + c2 * x^2 * y^4 + c1 * x * y^5 + c0 * y^6

private def sylvEnv (c0 c1 c2 c3 c4 c5 c6 x y : Int) : Nat -> Int
  | 0 => c0 | 1 => c1 | 2 => c2 | 3 => c3 | 4 => c4 | 5 => c5 | 6 => c6 | 7 => x | _ => y

private def evalHom6E : RExpr :=
  RExpr.add (RExpr.add (RExpr.add (RExpr.add (RExpr.add (RExpr.add
    (RExpr.mul (.var 6) (RExpr.pow (.var 7) 6))
    (RExpr.mul (.var 5) (RExpr.mul (RExpr.pow (.var 7) 5) (.var 8))))
    (RExpr.mul (.var 4) (RExpr.mul (RExpr.pow (.var 7) 4) (RExpr.pow (.var 8) 2))))
    (RExpr.mul (.var 3) (RExpr.mul (RExpr.pow (.var 7) 3) (RExpr.pow (.var 8) 3))))
    (RExpr.mul (.var 2) (RExpr.mul (RExpr.pow (.var 7) 2) (RExpr.pow (.var 8) 4))))
    (RExpr.mul (.var 1) (RExpr.mul (.var 7) (RExpr.pow (.var 8) 5))))
    (RExpr.mul (.var 0) (RExpr.pow (.var 8) 6))

def sylvShiftL (k : Nat) : RExpr :=
  RExpr.mul (RExpr.mul (RExpr.pow (.var 7) k) (RExpr.pow (.var 8) (5 - k))) evalHom6E
def sylvShiftR (k : Nat) : RExpr :=
  RExpr.add (RExpr.add (RExpr.add (RExpr.add (RExpr.add (RExpr.add
    (RExpr.mul (RExpr.mul (.var 6) (RExpr.pow (.var 7) (k + 6))) (RExpr.pow (.var 8) (5 - k)))
    (RExpr.mul (RExpr.mul (.var 5) (RExpr.pow (.var 7) (k + 5))) (RExpr.pow (.var 8) (6 - k))))
    (RExpr.mul (RExpr.mul (.var 4) (RExpr.pow (.var 7) (k + 4))) (RExpr.pow (.var 8) (7 - k))))
    (RExpr.mul (RExpr.mul (.var 3) (RExpr.pow (.var 7) (k + 3))) (RExpr.pow (.var 8) (8 - k))))
    (RExpr.mul (RExpr.mul (.var 2) (RExpr.pow (.var 7) (k + 2))) (RExpr.pow (.var 8) (9 - k))))
    (RExpr.mul (RExpr.mul (.var 1) (RExpr.pow (.var 7) (k + 1))) (RExpr.pow (.var 8) (10 - k))))
    (RExpr.mul (RExpr.mul (.var 0) (RExpr.pow (.var 7) k)) (RExpr.pow (.var 8) (11 - k)))

theorem sylvester12_row_annihilates
    (c0 c1 c2 c3 c4 c5 c6 x y : Int) (k : Nat) (hk : k ≤ 5)
    (hroot : evalHom6 c0 c1 c2 c3 c4 c5 c6 x y = 0) :
    c6 * x^(k+6) * y^(5-k) + c5 * x^(k+5) * y^(6-k) + c4 * x^(k+4) * y^(7-k)
      + c3 * x^(k+3) * y^(8-k) + c2 * x^(k+2) * y^(9-k) + c1 * x^(k+1) * y^(10-k)
      + c0 * x^k * y^(11-k) = 0 := by
  let env := sylvEnv c0 c1 c2 c3 c4 c5 c6 x y
  have heval0 : evalR env evalHom6E = 0 := by
    simpa [evalHom6, evalHom6E, env, sylvEnv, evalR, evalR_pow, Int.mul_assoc] using hroot
  have hk' : k = 0 ∨ k = 1 ∨ k = 2 ∨ k = 3 ∨ k = 4 ∨ k = 5 := by omega
  rcases hk' with rfl | rfl | rfl | rfl | rfl | rfl
  · have heq := poly_eq_of_norm env (sylvShiftL 0) (sylvShiftR 0) rfl
    simp only [sylvShiftL, sylvShiftR, evalR, evalR_pow, heval0, Int.mul_zero] at heq
    simpa [env, sylvEnv] using heq.symm
  · have heq := poly_eq_of_norm env (sylvShiftL 1) (sylvShiftR 1) rfl
    simp only [sylvShiftL, sylvShiftR, evalR, evalR_pow, heval0, Int.mul_zero] at heq
    simpa [env, sylvEnv] using heq.symm
  · have heq := poly_eq_of_norm env (sylvShiftL 2) (sylvShiftR 2) rfl
    simp only [sylvShiftL, sylvShiftR, evalR, evalR_pow, heval0, Int.mul_zero] at heq
    simpa [env, sylvEnv] using heq.symm
  · have heq := poly_eq_of_norm env (sylvShiftL 3) (sylvShiftR 3) rfl
    simp only [sylvShiftL, sylvShiftR, evalR, evalR_pow, heval0, Int.mul_zero] at heq
    simpa [env, sylvEnv] using heq.symm
  · have heq := poly_eq_of_norm env (sylvShiftL 4) (sylvShiftR 4) rfl
    simp only [sylvShiftL, sylvShiftR, evalR, evalR_pow, heval0, Int.mul_zero] at heq
    simpa [env, sylvEnv] using heq.symm
  · have heq := poly_eq_of_norm env (sylvShiftL 5) (sylvShiftR 5) rfl
    simp only [sylvShiftL, sylvShiftR, evalR, evalR_pow, heval0, Int.mul_zero] at heq
    simpa [env, sylvEnv] using heq.symm

end Smale6TriangleCongruence

#print axioms Smale6TriangleCongruence.triangle_step1_elim_w
#print axioms Smale6TriangleCongruence.triangle_step2_elim_q23
#print axioms Smale6TriangleCongruence.circulant3_norm
#print axioms Smale6TriangleCongruence.congruence_ratio_neg
#print axioms Smale6TriangleCongruence.congruence_ratio_pos
#print axioms Smale6TriangleCongruence.pHom_transfer_pos
#print axioms Smale6TriangleCongruence.pHom_transfer_neg
#print axioms Smale6TriangleCongruence.sylvester12_row_annihilates
