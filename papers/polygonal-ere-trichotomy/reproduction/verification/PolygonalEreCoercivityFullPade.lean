/-
  PolygonalEreCoercivity.lean — Init-only Lean 4 formalization of:
  1. Algebraic reflection duality on T(H) and det(H + h*I) (Section 8.1)
  2. Exact tridiagonal identities S_e(1) = y, S_e(y) = (2y - 1)y (Appendix B)
  3. Exact Padé [2,1] square gap identity (U_+^2 - R_+^2, U_-^2 - R_-^2)
  4. Universal k >= 2 inequalities L_0_lb(k) >= 1/8 and L_1_lb(k) >= k/2
  5. Universal (U2) bivariate (m, s) nonnegativity for E = 1/2 and E = 1/10 (ALL m, s >= 0)
  6. General 2x2 weighted M-matrix energy splitting identity (B.2)

  All proofs use Lean 4 core `Init` only, `-DwarningAsError=true`, `0 sorryAx`.
-/

namespace PolygonalEre

/-! ## 0. Verified Univariate & Bivariate Polynomial Reflection Kernel (Init-only) -/

abbrev Poly1 := List Int

def Poly1.eval (p : Poly1) (x : Int) : Int :=
  match p with
  | [] => 0
  | c :: cs => c + x * Poly1.eval cs x

def Poly1.add (p q : Poly1) : Poly1 :=
  match p, q with
  | [], q => q
  | p, [] => p
  | a :: as, b :: bs => (a + b) :: Poly1.add as bs

def Poly1.sub (p q : Poly1) : Poly1 :=
  match p, q with
  | p, [] => p
  | [], b :: bs => (-b) :: Poly1.sub [] bs
  | a :: as, b :: bs => (a - b) :: Poly1.sub as bs

def Poly1.scale (c : Int) (p : Poly1) : Poly1 :=
  p.map (fun a => c * a)

def Poly1.mul (p q : Poly1) : Poly1 :=
  match p with
  | [] => []
  | a :: as => Poly1.add (Poly1.scale a q) (0 :: Poly1.mul as q)

def Poly1.nonnegCoeffs : Poly1 -> Bool
  | [] => true
  | c :: cs => decide (c >= 0) && Poly1.nonnegCoeffs cs

def Poly1.allZero : Poly1 -> Bool
  | [] => true
  | c :: cs => decide (c = 0) && Poly1.allZero cs

theorem Poly1.eval_add (p q : Poly1) (x : Int) :
    Poly1.eval (Poly1.add p q) x = Poly1.eval p x + Poly1.eval q x := by
  induction p generalizing q with
  | nil => simp [Poly1.add, Poly1.eval]
  | cons a as ih =>
    cases q with
    | nil => simp [Poly1.add, Poly1.eval]
    | cons b bs =>
      simp only [Poly1.add, Poly1.eval, ih, Int.mul_add]
      omega

theorem Poly1.eval_sub (p q : Poly1) (x : Int) :
    Poly1.eval (Poly1.sub p q) x = Poly1.eval p x - Poly1.eval q x := by
  induction p generalizing q with
  | nil =>
    induction q with
    | nil => rfl
    | cons b bs ihq =>
      simp only [Poly1.sub, Poly1.eval] at ihq ⊢
      rw [ihq, Int.zero_sub, Int.mul_neg]
      omega
  | cons a as ih =>
    cases q with
    | nil => simp [Poly1.sub, Poly1.eval]
    | cons b bs =>
      simp only [Poly1.sub, Poly1.eval, ih, Int.mul_sub]
      omega

theorem Poly1.eval_scale (c : Int) (p : Poly1) (x : Int) :
    Poly1.eval (Poly1.scale c p) x = c * Poly1.eval p x := by
  induction p with
  | nil => simp [Poly1.scale, Poly1.eval]
  | cons a as ih =>
    simp only [Poly1.scale] at ih
    simp only [Poly1.scale, List.map_cons, Poly1.eval]
    rw [ih, Int.mul_add, ← Int.mul_assoc c x _, Int.mul_comm c x, Int.mul_assoc x c _]

theorem Poly1.eval_mul (p q : Poly1) (x : Int) :
    Poly1.eval (Poly1.mul p q) x = Poly1.eval p x * Poly1.eval q x := by
  induction p with
  | nil => simp [Poly1.mul, Poly1.eval]
  | cons a as ih =>
    simp only [Poly1.mul, Poly1.eval_add, Poly1.eval_scale, Poly1.eval, ih]
    rw [Int.zero_add, Int.add_mul, Int.mul_assoc x (Poly1.eval as x) (Poly1.eval q x)]

theorem Poly1.nonneg_eval (p : Poly1) (x : Int) (hx : 0 <= x)
    (hp : Poly1.nonnegCoeffs p = true) : 0 <= Poly1.eval p x := by
  induction p with
  | nil => simp [Poly1.eval]
  | cons c cs ih =>
    simp only [Poly1.nonnegCoeffs, Bool.and_eq_true, decide_eq_true_eq] at hp
    simp only [Poly1.eval]
    have hcs := ih hp.2
    have hmul : 0 <= x * Poly1.eval cs x := Int.mul_nonneg hx hcs
    omega

theorem Poly1.allZero_eval (p : Poly1) (x : Int) (hp : Poly1.allZero p = true) :
    Poly1.eval p x = 0 := by
  induction p with
  | nil => rfl
  | cons c cs ih =>
    simp only [Poly1.allZero, Bool.and_eq_true, decide_eq_true_eq] at hp
    simp only [Poly1.eval, hp.1, ih hp.2, Int.mul_zero, Int.add_zero]

inductive Expr1 where
  | const : Int -> Expr1
  | var : Expr1
  | add : Expr1 -> Expr1 -> Expr1
  | sub : Expr1 -> Expr1 -> Expr1
  | neg : Expr1 -> Expr1
  | mul : Expr1 -> Expr1 -> Expr1

def Expr1.eval (x : Int) : Expr1 -> Int
  | .const c => c
  | .var => x
  | .add a b => a.eval x + b.eval x
  | .sub a b => a.eval x - b.eval x
  | .neg a => -(a.eval x)
  | .mul a b => a.eval x * b.eval x

def Expr1.norm : Expr1 -> Poly1
  | .const c => [c]
  | .var => [0, 1]
  | .add a b => Poly1.add a.norm b.norm
  | .sub a b => Poly1.sub a.norm b.norm
  | .neg a => Poly1.sub [] a.norm
  | .mul a b => Poly1.mul a.norm b.norm

theorem Expr1.eval_norm (e : Expr1) (x : Int) : e.norm.eval x = e.eval x := by
  induction e with
  | const c => simp [Expr1.norm, Expr1.eval, Poly1.eval]
  | var => simp [Expr1.norm, Expr1.eval, Poly1.eval]
  | add a b iha ihb => simp [Expr1.norm, Expr1.eval, Poly1.eval_add, iha, ihb]
  | sub a b iha ihb => simp [Expr1.norm, Expr1.eval, Poly1.eval_sub, iha, ihb]
  | neg a iha =>
    simp only [Expr1.norm, Expr1.eval, Poly1.eval_sub, Poly1.eval, iha]
    omega
  | mul a b iha ihb => simp [Expr1.norm, Expr1.eval, Poly1.eval_mul, iha, ihb]

theorem Expr1.eq_of_norm (a b : Expr1) (h : (Expr1.sub a b).norm.allZero = true) (x : Int) :
    a.eval x = b.eval x := by
  have hz := Poly1.allZero_eval _ x h
  rw [Expr1.eval_norm] at hz
  simp only [Expr1.eval] at hz
  omega

abbrev Poly2 := List Poly1

def Poly2.eval (P : Poly2) (m s : Int) : Int :=
  match P with
  | [] => 0
  | row :: rest => row.eval s + m * Poly2.eval rest m s

def Poly2.add (P Q : Poly2) : Poly2 :=
  match P, Q with
  | [], Q => Q
  | P, [] => P
  | r1 :: rs1, r2 :: rs2 => Poly1.add r1 r2 :: Poly2.add rs1 rs2

def Poly2.sub (P Q : Poly2) : Poly2 :=
  match P, Q with
  | P, [] => P
  | [], r2 :: rs2 => Poly1.sub [] r2 :: Poly2.sub [] rs2
  | r1 :: rs1, r2 :: rs2 => Poly1.sub r1 r2 :: Poly2.sub rs1 rs2

def Poly2.scale1 (c : Poly1) (P : Poly2) : Poly2 :=
  P.map (fun row => Poly1.mul c row)

def Poly2.mul (P Q : Poly2) : Poly2 :=
  match P with
  | [] => []
  | r :: rs => Poly2.add (Poly2.scale1 r Q) ([] :: Poly2.mul rs Q)

def Poly2.nonnegCoeffs : Poly2 -> Bool
  | [] => true
  | r :: rs => r.nonnegCoeffs && Poly2.nonnegCoeffs rs

def Poly2.allZero : Poly2 -> Bool
  | [] => true
  | r :: rs => r.allZero && Poly2.allZero rs

theorem Poly2.eval_add (P Q : Poly2) (m s : Int) :
    Poly2.eval (Poly2.add P Q) m s = Poly2.eval P m s + Poly2.eval Q m s := by
  induction P generalizing Q with
  | nil => simp [Poly2.add, Poly2.eval]
  | cons r1 rs1 ih =>
    cases Q with
    | nil => simp [Poly2.add, Poly2.eval]
    | cons r2 rs2 =>
      simp only [Poly2.add, Poly2.eval, Poly1.eval_add, ih, Int.mul_add]
      omega

theorem Poly2.eval_sub (P Q : Poly2) (m s : Int) :
    Poly2.eval (Poly2.sub P Q) m s = Poly2.eval P m s - Poly2.eval Q m s := by
  induction P generalizing Q with
  | nil =>
    induction Q with
    | nil => rfl
    | cons r2 rs2 ihq =>
      simp only [Poly2.sub, Poly2.eval, Poly1.eval_sub, Poly1.eval] at ihq ⊢
      rw [ihq, Int.zero_sub, Int.zero_sub]
      have hneg : m * (-Poly2.eval rs2 m s) = -(m * Poly2.eval rs2 m s) := Int.mul_neg _ _
      rw [hneg]
      omega
  | cons r1 rs1 ih =>
    cases Q with
    | nil => simp [Poly2.sub, Poly2.eval]
    | cons r2 rs2 =>
      simp only [Poly2.sub, Poly2.eval, Poly1.eval_sub, ih, Int.mul_sub]
      omega

theorem Poly2.eval_scale1 (c : Poly1) (P : Poly2) (m s : Int) :
    Poly2.eval (Poly2.scale1 c P) m s = c.eval s * Poly2.eval P m s := by
  induction P with
  | nil => simp [Poly2.scale1, Poly2.eval]
  | cons r rs ih =>
    simp only [Poly2.scale1] at ih
    simp only [Poly2.scale1, List.map_cons, Poly2.eval, Poly1.eval_mul]
    rw [ih, Int.mul_add, ← Int.mul_assoc (c.eval s) m _, Int.mul_comm (c.eval s) m, Int.mul_assoc m (c.eval s) _]

theorem Poly2.eval_mul (P Q : Poly2) (m s : Int) :
    Poly2.eval (Poly2.mul P Q) m s = Poly2.eval P m s * Poly2.eval Q m s := by
  induction P with
  | nil => simp [Poly2.mul, Poly2.eval]
  | cons r rs ih =>
    simp only [Poly2.mul, Poly2.eval_add, Poly2.eval_scale1, Poly2.eval, Poly1.eval, ih]
    rw [Int.zero_add, Int.add_mul, Int.mul_assoc m (Poly2.eval rs m s) (Poly2.eval Q m s)]

theorem Poly2.nonneg_eval (P : Poly2) (m s : Int) (hm : 0 <= m) (hs : 0 <= s)
    (hP : Poly2.nonnegCoeffs P = true) : 0 <= Poly2.eval P m s := by
  induction P with
  | nil => simp [Poly2.eval]
  | cons r rs ih =>
    simp only [Poly2.nonnegCoeffs, Bool.and_eq_true] at hP
    simp only [Poly2.eval]
    have hr := Poly1.nonneg_eval r s hs hP.1
    have hrs := ih hP.2
    have hmul : 0 <= m * Poly2.eval rs m s := Int.mul_nonneg hm hrs
    omega

theorem Poly2.allZero_eval (P : Poly2) (m s : Int) (hP : Poly2.allZero P = true) :
    Poly2.eval P m s = 0 := by
  induction P with
  | nil => rfl
  | cons r rs ih =>
    simp only [Poly2.allZero, Bool.and_eq_true] at hP
    simp only [Poly2.eval, Poly1.allZero_eval r s hP.1, ih hP.2, Int.mul_zero, Int.add_zero]

inductive Expr2 where
  | const : Int -> Expr2
  | x : Expr2
  | y : Expr2
  | add : Expr2 -> Expr2 -> Expr2
  | sub : Expr2 -> Expr2 -> Expr2
  | neg : Expr2 -> Expr2
  | mul : Expr2 -> Expr2 -> Expr2

def Expr2.eval (xv yv : Int) : Expr2 -> Int
  | .const c => c
  | .x => xv
  | .y => yv
  | .add a b => a.eval xv yv + b.eval xv yv
  | .sub a b => a.eval xv yv - b.eval xv yv
  | .neg a => -(a.eval xv yv)
  | .mul a b => a.eval xv yv * b.eval xv yv

def Expr2.norm : Expr2 -> Poly2
  | .const c => [[c]]
  | .x => [[], [1]]
  | .y => [[0, 1]]
  | .add a b => Poly2.add a.norm b.norm
  | .sub a b => Poly2.sub a.norm b.norm
  | .neg a => Poly2.sub [] a.norm
  | .mul a b => Poly2.mul a.norm b.norm

theorem Expr2.eval_norm (e : Expr2) (xv yv : Int) : e.norm.eval xv yv = e.eval xv yv := by
  induction e with
  | const c => simp [Expr2.norm, Expr2.eval, Poly2.eval, Poly1.eval]
  | x => simp [Expr2.norm, Expr2.eval, Poly2.eval, Poly1.eval]
  | y => simp [Expr2.norm, Expr2.eval, Poly2.eval, Poly1.eval]
  | add a b iha ihb => simp [Expr2.norm, Expr2.eval, Poly2.eval_add, iha, ihb]
  | sub a b iha ihb => simp [Expr2.norm, Expr2.eval, Poly2.eval_sub, iha, ihb]
  | neg a iha =>
    simp only [Expr2.norm, Expr2.eval, Poly2.eval_sub, Poly2.eval, iha]
    omega
  | mul a b iha ihb => simp [Expr2.norm, Expr2.eval, Poly2.eval_mul, iha, ihb]

theorem Expr2.eq_of_norm (a b : Expr2) (h : (Expr2.sub a b).norm.allZero = true) (xv yv : Int) :
    a.eval xv yv = b.eval xv yv := by
  have hz := Poly2.allZero_eval _ xv yv h
  rw [Expr2.eval_norm] at hz
  simp only [Expr2.eval] at hz
  omega

/-! ## 1. Reflection Duality & Spectral Identities (Section 8.1) -/

def resonantPoly (a b cSq : Int) : Int :=
  3 * (a - b) * (a - b) + 6 * (a + b) - 4 * cSq - 9

def detShifted (a b cSq h : Int) : Int :=
  (a + h) * (b + h) - cSq

theorem reflection_preserves_resonantPoly (a b cSq : Int) :
    resonantPoly b a cSq = resonantPoly a b cSq := by
  unfold resonantPoly
  have h1 : (b - a) * (b - a) = (a - b) * (a - b) := by
    have hneg : b - a = -(a - b) := by omega
    rw [hneg, Int.neg_mul_neg]
  have h2 : b + a = a + b := Int.add_comm b a
  have h1s : 3 * (b - a) * (b - a) = 3 * ((b - a) * (b - a)) := Int.mul_assoc _ _ _
  have h1t : 3 * (a - b) * (a - b) = 3 * ((a - b) * (a - b)) := Int.mul_assoc _ _ _
  rw [h1s, h1t, h1, h2]

theorem reflection_preserves_detShifted (a b cSq h : Int) :
    detShifted b a cSq h = detShifted a b cSq h := by
  unfold detShifted
  rw [Int.mul_comm (b + h) (a + h)]

private def eResLHS : Expr2 :=
  .sub (.mul (.const 4) (.mul .x .y))
       (.sub (.add (.mul (.mul (.const 3) (.sub .x .y)) (.sub .x .y))
                   (.mul (.const 6) (.add .x .y)))
             (.const 9))

private def eResRHS : Expr2 :=
  .mul (.neg (.add (.sub .x (.mul (.const 3) .y)) (.const 3)))
       (.sub (.sub (.mul (.const 3) .x) .y) (.const 3))

theorem resonant_det_identity (a b cSq : Int) (hT : resonantPoly a b cSq = 0) :
    4 * (a * b - cSq) = -(a - 3 * b + 3) * (3 * a - b - 3) := by
  unfold resonantPoly at hT
  have hEq := Expr2.eq_of_norm eResLHS eResRHS (by decide) a b
  change 4 * (a * b) - (3 * (a - b) * (a - b) + 6 * (a + b) - 9)
      = -(a - 3 * b + 3) * (3 * a - b - 3) at hEq
  have hm : 4 * (a * b - cSq) = 4 * (a * b) - 4 * cSq := Int.mul_sub 4 (a * b) cSq
  omega

/-! ## 2. Exact Tridiagonal Recurrence Identities & M-Matrix Split -/

private def eSeConstL : Expr2 :=
  .sub (.sub (.mul (.const 2) (.mul .x .x))
             (.mul (.mul .x (.sub .x (.const 1))) (.add (.const 1) .y)))
       (.mul (.mul .x (.add .x (.const 1))) (.sub (.const 1) .y))

private def eSeConstR : Expr2 :=
  .mul (.mul (.const 2) .y) .x

theorem se_constant_identity (k eta : Int) :
    2 * (k * k) - k * (k - 1) * (1 + eta) - k * (k + 1) * (1 - eta) = 2 * eta * k :=
  Expr2.eq_of_norm eSeConstL eSeConstR (by decide) k eta

private def eSeLinL : Expr2 :=
  .sub (.sub (.mul (.const 2) (.mul (.mul .x .x) .x))
             (.mul (.mul (.mul .x (.sub .x (.const 1))) (.add (.const 1) .y)) (.sub .x (.const 1))))
       (.mul (.mul (.mul .x (.add .x (.const 1))) (.sub (.const 1) .y)) (.add .x (.const 1)))

private def eSeLinR : Expr2 :=
  .mul (.mul (.const 2) (.sub (.mul (.mul (.const 2) .y) .x) (.const 1))) .x

theorem se_linear_identity (k eta : Int) :
    2 * (k * k * k)
      - k * (k - 1) * (1 + eta) * (k - 1)
      - k * (k + 1) * (1 - eta) * (k + 1)
    = 2 * (2 * eta * k - 1) * k :=
  Expr2.eq_of_norm eSeLinL eSeLinR (by decide) k eta

private theorem mul4_comm_m2 (x y z w : Int) : x * (y * (z * w)) = z * (x * (y * w)) := by
  rw [← Int.mul_assoc y z w, Int.mul_comm y z, Int.mul_assoc z y w]
  rw [← Int.mul_assoc x z (y * w), Int.mul_comm x z, Int.mul_assoc]

theorem m_matrix_weighted_split (a b d p q u v : Int) :
    p * q * (a * (u * u) - 2 * d * (u * v) + b * (v * v))
    = q * (a * p - d * q) * (u * u)
      + p * (b * q - d * p) * (v * v)
      + d * ((q * u - p * v) * (q * u - p * v)) := by
  have hL : p * q * (a * (u * u) - 2 * d * (u * v) + b * (v * v))
      = p * q * a * (u * u) - 2 * d * p * q * (u * v) + p * q * b * (v * v) := by
    simp only [Int.mul_add, Int.mul_sub, Int.mul_assoc]
    have c1 : p * (q * (2 * (d * (u * v)))) = 2 * (d * (p * (q * (u * v)))) := by
      rw [← Int.mul_assoc q 2 _, Int.mul_comm q 2, Int.mul_assoc 2 q _]
      rw [← Int.mul_assoc p 2 _, Int.mul_comm p 2, Int.mul_assoc 2 p _]
      rw [mul4_comm_m2 p q d (u * v)]
    rw [c1]
  have hR1 : q * (a * p - d * q) * (u * u) = p * q * a * (u * u) - d * (q * q * (u * u)) := by
    simp only [Int.mul_sub, Int.sub_mul, Int.mul_assoc]
    have c1 : q * (a * (p * (u * u))) = p * (q * (a * (u * u))) :=
      mul4_comm_m2 q a p (u * u)
    have c2 : q * (d * (q * (u * u))) = d * (q * (q * (u * u))) := by
      rw [← Int.mul_assoc q d _, Int.mul_comm q d, Int.mul_assoc]
    rw [c1, c2]
  have hR2 : p * (b * q - d * p) * (v * v) = p * q * b * (v * v) - d * (p * p * (v * v)) := by
    simp only [Int.mul_sub, Int.sub_mul, Int.mul_assoc]
    have c1 : p * (b * (q * (v * v))) = p * (q * (b * (v * v))) := by
      congr 1; rw [← Int.mul_assoc b q _, Int.mul_comm b q, Int.mul_assoc]
    have c2 : p * (d * (p * (v * v))) = d * (p * (p * (v * v))) := by
      rw [← Int.mul_assoc p d _, Int.mul_comm p d, Int.mul_assoc]
    rw [c1, c2]
  have hR3 : d * ((q * u - p * v) * (q * u - p * v))
      = d * (q * q * (u * u)) - 2 * d * p * q * (u * v) + d * (p * p * (v * v)) := by
    have sq : (q * u - p * v) * (q * u - p * v) = q * q * (u * u) - 2 * (p * q * (u * v)) + p * p * (v * v) := by
      simp only [Int.sub_mul, Int.mul_sub, Int.mul_assoc]
      have x1 : q * (u * (q * u)) = q * (q * (u * u)) := by
        rw [← Int.mul_assoc u q u, Int.mul_comm u q, Int.mul_assoc]
      have x2 : q * (u * (p * v)) = p * (q * (u * v)) := by
        rw [← Int.mul_assoc u p v, Int.mul_comm u p, Int.mul_assoc p u v, ← Int.mul_assoc q p _, Int.mul_comm q p, Int.mul_assoc]
      have x3 : p * (v * (q * u)) = p * (q * (u * v)) := by
        congr 1; rw [← Int.mul_assoc v q u, Int.mul_comm v q, Int.mul_assoc q v u, Int.mul_comm v u]
      have x4 : p * (v * (p * v)) = p * (p * (v * v)) := by
        rw [← Int.mul_assoc v p v, Int.mul_comm v p, Int.mul_assoc]
      rw [x1, x2, x3, x4]
      omega
    rw [sq, Int.mul_add, Int.mul_sub, Int.mul_assoc]
    have c1 : d * (2 * (p * q * (u * v))) = 2 * d * p * q * (u * v) := by
      simp only [Int.mul_assoc]
      rw [← Int.mul_assoc d 2 _, Int.mul_comm d 2, Int.mul_assoc]
    rw [c1]
  rw [hL, hR1, hR2, hR3]
  omega

/-! ## 3. Padé [2,1] Square Certificate & Universal (U1): L0 >= 1/8, L1 >= k/2 -/

private def ePadeL : Expr1 :=
  let s1 := Expr1.add (.add (.const 8) (.mul (.const 8) .var)) (.mul .var .var)
  let s2 := Expr1.add (.const 8) (.mul (.const 4) .var)
  .sub (.mul s1 s1) (.mul (.mul s2 s2) (.add (.const 1) .var))

private def ePadeR : Expr1 :=
  .mul (.mul (.mul .var .var) .var) .var

theorem pade21_square_gap (x : Int) :
    (8 + 8 * x + x * x) * (8 + 8 * x + x * x)
    - (8 + 4 * x) * (8 + 4 * x) * (1 + x)
    = x * x * x * x :=
  Expr1.eq_of_norm ePadeL ePadeR (by decide) x

private def eL0L : Expr1 :=
  let k2 := Expr1.mul .var .var
  let t2km1 := Expr1.sub (.mul (.const 2) .var) (.const 1)
  let t2kp3 := Expr1.add (.mul (.const 2) .var) (.const 3)
  let term1 := Expr1.mul (.mul (.mul (.const 8) k2) t2km1) t2kp3
  let term2 := Expr1.mul (.mul (.sub .var (.const 1)) (.sub (.mul (.const 8) k2) (.const 1))) t2kp3
  let term3 := Expr1.mul (.mul .var (.add (.add (.mul (.const 8) k2) (.mul (.const 16) .var)) (.const 7))) t2km1
  let term4 := Expr1.mul t2km1 t2kp3
  .sub (.sub (.sub term1 term2) term3) term4

private def eL0R : Expr1 :=
  .mul (.const 4) .var

theorem l0_pade_cleared_identity (k : Int) :
    8 * (k * k) * (2 * k - 1) * (2 * k + 3)
      - (k - 1) * (8 * (k * k) - 1) * (2 * k + 3)
      - k * (8 * (k * k) + 16 * k + 7) * (2 * k - 1)
      - (2 * k - 1) * (2 * k + 3)
    = 4 * k :=
  Expr1.eq_of_norm eL0L eL0R (by decide) k

theorem l0_pade_nonneg_all_k_ge_2 (m : Int) (hm : 0 <= m) :
    0 <= 4 * (m + 2) := by omega

private def eL1Expr : Expr1 :=
  let k := Expr1.add .var (.const 2)
  let k2 := Expr1.mul k k
  let poly := Expr1.add (.add (.mul (.const 8) k2) (.mul (.const 16) k)) (.const 7)
  let den2 := Expr1.mul (.mul (.const 4) k) (.sub (.mul (.const 2) k) (.const 1))
  let t1 := Expr1.mul (.mul (.mul (.mul (.const 4) (.add k (.const 1))) (.add k (.const 1))) (.add (.mul (.const 2) k) (.const 1))) den2
  let t2 := Expr1.mul (.mul (.sub k (.const 1)) (.sub (.mul (.const 8) k2) (.const 1))) poly
  let t3 := Expr1.mul poly den2
  .sub (.sub t1 t2) t3

private def l1Coeffs : Poly1 := [415, 547, 232, 32]

theorem l1_pade_cleared_ge_half_k (m : Int) (hm : 0 <= m) :
    let k := m + 2
    0 <= 4 * (k + 1) * (k + 1) * (2 * k + 1) * (4 * k * (2 * k - 1))
         - (k - 1) * (8 * (k * k) - 1) * (8 * (k * k) + 16 * k + 7)
         - (8 * (k * k) + 16 * k + 7) * (4 * k * (2 * k - 1)) := by
  have hId := Poly1.allZero_eval (Poly1.sub eL1Expr.norm l1Coeffs) m (by decide)
  rw [Poly1.eval_sub, Expr1.eval_norm] at hId
  have hNN := Poly1.nonneg_eval l1Coeffs m hm (by decide)
  change 0 <= l1Coeffs.eval m at hNN
  have heq : eL1Expr.eval m = l1Coeffs.eval m := by omega
  change 0 <= eL1Expr.eval m
  omega

/-! ## 4. Universal (U2) Bivariate Nonnegativity for E = 1/2 and E = 1/10 (ALL m, s >= 0) -/

def u2ClearedPolyWithScale (eNum eDen rhsScale : Int) : Poly2 :=
  let kp : Poly2 := [[2], [1]]
  let sp : Poly2 := [[0, 1]]
  let one : Poly2 := [[1]]
  let onePs := Poly2.add one sp
  let kp1 := Poly2.add kp one
  let km1 := Poly2.sub kp one
  let pNum := Poly2.mul [[2]] (Poly2.mul kp (Poly2.mul (Poly2.mul kp1 kp1) (Poly2.add (Poly2.mul [[2]] kp) one)))
  let pDen := Poly2.add (Poly2.mul [[8]] (Poly2.mul kp kp)) (Poly2.add (Poly2.mul [[16]] kp) [[7]])
  let mNum := Poly2.mul km1 (Poly2.sub (Poly2.mul [[8]] (Poly2.mul kp kp)) one)
  let mDen := Poly2.mul [[8]] (Poly2.sub (Poly2.mul [[2]] kp) one)
  let dp := Poly2.add (Poly2.mul [[eDen]] onePs) (Poly2.mul [[eNum]] kp1)
  let dm := Poly2.add (Poly2.mul [[eDen]] onePs) (Poly2.mul [[eNum]] km1)
  let dy := Poly2.add (Poly2.mul [[eDen]] onePs) (Poly2.mul [[eNum]] kp)
  let fp := Poly2.add dp (Poly2.mul [[eNum]] sp)
  let fm := Poly2.add dm (Poly2.mul [[eNum]] (Poly2.add sp [[2]]))
  let t1 := Poly2.mul [[2 * eDen * eDen]] (Poly2.mul pNum (Poly2.mul fp (Poly2.mul mDen (Poly2.mul dm (Poly2.mul dy dy)))))
  let t2 := Poly2.mul [[2 * eDen * eDen]] (Poly2.mul mNum (Poly2.mul fm (Poly2.mul pDen (Poly2.mul dp (Poly2.mul dy dy)))))
  let t3 := Poly2.mul [[eDen * eDen]] (Poly2.mul kp (Poly2.mul pDen (Poly2.mul mDen (Poly2.mul dp (Poly2.mul dm (Poly2.mul dy dy))))))
  let rTerm := Poly2.add (Poly2.mul [[eDen * eDen]] onePs) (Poly2.mul [[eNum * (eDen - eNum)]] kp)
  let rNum := Poly2.mul [[2 * rhsScale]] (Poly2.mul kp (Poly2.mul onePs rTerm))
  let t4 := Poly2.mul rNum (Poly2.mul pDen (Poly2.mul mDen (Poly2.mul dp dm)))
  Poly2.sub (Poly2.add t1 t3) (Poly2.add t2 t4)

def u2ClearedPoly (eNum eDen : Int) : Poly2 :=
  u2ClearedPolyWithScale eNum eDen 1

theorem u2_half_nonneg_all_k_ge_2_all_eta (m s : Int) (hm : 0 <= m) (hs : 0 <= s) :
    0 <= Poly2.eval (u2ClearedPoly 1 2) m s :=
  Poly2.nonneg_eval (u2ClearedPoly 1 2) m s hm hs (by decide)

theorem u2_tenth_nonneg_all_k_ge_2_all_eta (m s : Int) (hm : 0 <= m) (hs : 0 <= s) :
    0 <= Poly2.eval (u2ClearedPoly 1 10) m s :=
  Poly2.nonneg_eval (u2ClearedPoly 1 10) m s hm hs (by decide)

/-- The full Padé numerator, without the weaker bound's factor 1/M². -/
theorem u2_strong_half_nonneg (m s : Int) (hm : 0 <= m) (hs : 0 <= s) :
    0 <= Poly2.eval (u2ClearedPolyWithScale 1 2 4) m s :=
  Poly2.nonneg_eval (u2ClearedPolyWithScale 1 2 4) m s hm hs (by decide)

theorem u2_strong_tenth_nonneg (m s : Int) (hm : 0 <= m) (hs : 0 <= s) :
    0 <= Poly2.eval (u2ClearedPolyWithScale 1 10 100) m s :=
  Poly2.nonneg_eval (u2ClearedPolyWithScale 1 10 100) m s hm hs (by decide)

end PolygonalEre

#print axioms PolygonalEre.reflection_preserves_resonantPoly
#print axioms PolygonalEre.reflection_preserves_detShifted
#print axioms PolygonalEre.resonant_det_identity
#print axioms PolygonalEre.se_constant_identity
#print axioms PolygonalEre.se_linear_identity
#print axioms PolygonalEre.m_matrix_weighted_split
#print axioms PolygonalEre.pade21_square_gap
#print axioms PolygonalEre.l0_pade_cleared_identity
#print axioms PolygonalEre.l1_pade_cleared_ge_half_k
#print axioms PolygonalEre.u2_half_nonneg_all_k_ge_2_all_eta
#print axioms PolygonalEre.u2_tenth_nonneg_all_k_ge_2_all_eta
#print axioms PolygonalEre.u2_strong_half_nonneg
#print axioms PolygonalEre.u2_strong_tenth_nonneg
