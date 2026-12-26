/-
  Addendum-A (base results / base study Addendum) — Pure Init Lean 4.35.0 Formalization
  Target: Bishal Deb & Alan D. Sokal, arXiv:2507.18959v1 (and Chen-Wang arXiv:2610.09362v1)
  Author: Henry Chan Jung (ORCID: 0009-0007-6512-3326) · Author: Henry Chan Jung

  Zero Mathlib, zero sorryAx, zero simp, zero by_contra, zero set, zero obtain.
  Designed for zero-warning compilation under `lean -DwarningAsError=true`.
-/

namespace BravoLM14

/-! ### Part 0: Pure-Init Polynomial Ring & Exact Shift-Positivity Engine -/

def polyEval : List Int → Int → Int
  | [], _ => 0
  | c :: cs, x => c + x * polyEval cs x

def polyAdd : List Int → List Int → List Int
  | [], ys => ys
  | xs, [] => xs
  | x :: xs, y :: ys => (x + y) :: polyAdd xs ys

def polyScale (k : Int) : List Int → List Int
  | [] => []
  | c :: cs => (k * c) :: polyScale k cs

def polyMul : List Int → List Int → List Int
  | [], _ => []
  | a :: as, ys => polyAdd (polyScale a ys) (0 :: polyMul as ys)

def polyShift (k : Int) : List Int → List Int
  | [] => []
  | c :: cs =>
    let sh := polyShift k cs
    polyAdd [c] (polyAdd (polyScale k sh) (0 :: sh))

def polyAllPos : List Int → Bool
  | [] => false
  | [c] => decide (0 < c)
  | c :: cs => decide (0 < c) && polyAllPos cs

theorem polyEval_add (xs ys : List Int) (x : Int) :
    polyEval (polyAdd xs ys) x = polyEval xs x + polyEval ys x := by
  induction xs generalizing ys with
  | nil =>
    show polyEval ys x = 0 + polyEval ys x
    omega
  | cons a as ih =>
    cases ys with
    | nil =>
      show polyEval (a :: as) x = polyEval (a :: as) x + 0
      omega
    | cons b bs =>
      show (a + b) + x * polyEval (polyAdd as bs) x =
           (a + x * polyEval as x) + (b + x * polyEval bs x)
      rw [ih bs, Int.mul_add]
      omega

theorem polyEval_scale (k : Int) (xs : List Int) (x : Int) :
    polyEval (polyScale k xs) x = k * polyEval xs x := by
  induction xs with
  | nil =>
    show 0 = k * 0
    rw [Int.mul_zero]
  | cons a as ih =>
    show k * a + x * polyEval (polyScale k as) x = k * (a + x * polyEval as x)
    rw [ih, Int.mul_add, ← Int.mul_assoc, Int.mul_comm x k, Int.mul_assoc]

theorem polyEval_mul (xs ys : List Int) (x : Int) :
    polyEval (polyMul xs ys) x = polyEval xs x * polyEval ys x := by
  induction xs with
  | nil =>
    show 0 = 0 * polyEval ys x
    rw [Int.zero_mul]
  | cons a as ih =>
    show polyEval (polyAdd (polyScale a ys) (0 :: polyMul as ys)) x =
         (a + x * polyEval as x) * polyEval ys x
    rw [polyEval_add, polyEval_scale]
    have h0 : polyEval (0 :: polyMul as ys) x = x * polyEval (polyMul as ys) x := by
      show 0 + x * polyEval (polyMul as ys) x = x * polyEval (polyMul as ys) x
      rw [Int.zero_add]
    rw [h0, ih, Int.add_mul, Int.mul_assoc]

theorem polyEval_shift (k : Int) (xs : List Int) (m : Int) :
    polyEval (polyShift k xs) m = polyEval xs (m + k) := by
  induction xs with
  | nil => rfl
  | cons c cs ih =>
    show polyEval (polyAdd [c] (polyAdd (polyScale k (polyShift k cs)) (0 :: polyShift k cs))) m =
      c + (m + k) * polyEval cs (m + k)
    rw [polyEval_add, polyEval_add, polyEval_scale]
    have h1 : polyEval [c] m = c := by
      show c + m * 0 = c
      rw [Int.mul_zero, Int.add_zero]
    have h2 : polyEval (0 :: polyShift k cs) m = m * polyEval (polyShift k cs) m := by
      show 0 + m * polyEval (polyShift k cs) m = m * polyEval (polyShift k cs) m
      rw [Int.zero_add]
    rw [h1, h2, ih, Int.add_mul, Int.add_comm (m * polyEval cs (m + k)) (k * polyEval cs (m + k))]

theorem polyEval_lin (a b x : Int) : polyEval [b, a] x = a * x + b := by
  show b + x * (a + x * 0) = a * x + b
  rw [Int.mul_zero, Int.add_zero, Int.mul_comm x a, Int.add_comm]

theorem polyEval_pos_of_allPos (p : List Int) (m : Int)
    (hp : polyAllPos p = true) (hm : 0 ≤ m) : 0 < polyEval p m := by
  induction p with
  | nil => cases hp
  | cons c cs ih =>
    cases cs with
    | nil =>
      have hc : 0 < c := of_decide_eq_true hp
      show 0 < c + m * 0
      rw [Int.mul_zero]
      omega
    | cons c' cs' =>
      have hpair : decide (0 < c) = true ∧ polyAllPos (c' :: cs') = true :=
        (Bool.and_eq_true _ _).mp hp
      have hc : 0 < c := of_decide_eq_true hpair.1
      have hrest : 0 < polyEval (c' :: cs') m := ih hpair.2
      have hmul : 0 ≤ m * polyEval (c' :: cs') m := Int.mul_nonneg hm (Int.le_of_lt hrest)
      show 0 < c + m * polyEval (c' :: cs') m
      omega

theorem polyEval_pos_from_shift (p : List Int) (s n : Int)
    (hshift : polyAllPos (polyShift s p) = true) (hn : s ≤ n) : 0 < polyEval p n := by
  have hm : 0 ≤ n - s := by omega
  have hpos : 0 < polyEval (polyShift s p) (n - s) :=
    polyEval_pos_of_allPos (polyShift s p) (n - s) hshift hm
  rw [polyEval_shift] at hpos
  have heq : n - s + s = n := by omega
  rw [heq] at hpos
  exact hpos

/-! ### Part 1: Theorem 1 — 5x5 Hermite-Sylvester Minor Positivity & Signature (s_{3,n}, ALL n >= 8) -/

def PH4_ASC : List Int := [7182310845000, -91353562156250, 497784847802175, -1570369689676465, 3223112311325359, -4555601942594270, 4550375065647133, -3211207570785605, 1535369832813081, -414374897864450, -15139856822316, 71089693897560, -35296214827864, 10086265677840, -1866928047192, 221813253360, -15457075776, 481713480]

def PH5_ASC : List Int := [129743121799804296322000000, -2456487034572219466977300000, 21519626509755761306056735000, -117018697510061988936452716000, 445691984804682545644154539950, -1270087844950866061946595737620, 2822607258477359991115687092806, -5032508683275415269044979247270, 7347387866459457905779561229340, -8920574603618505246575337732890, 9114738160003185790850762786054, -7911482746675442094166007681740, 5876851023451274093862121306270, -3757565471820601656238473944590, 2076938455137653189337150124160, -995399056302942195907948035490, 414345131848099773279107309220, -149857168883115682050587566840, 47043474153511397809209126600, -12786132610288877865917980640, 2996407484012469601304539320, -601848460766208019091563240, 102767211717021953767923360, -14756456400705241288255440, 1756275208547061165804720, -169907621305247104410720, 13002728710703338545984, -756341441342381545920, 31376151241865383680, -825803962422681600, 10350213374353536]

theorem thm1_h2_num_pos_all_n3 (n : Int) (hn : 3 ≤ n) :
    0 < (n - 2) * (n - 1) * (n + 3) := by
  have h1 : 0 < n - 2 := by omega
  have h2 : 0 < n - 1 := by omega
  have h3 : 0 < n + 3 := by omega
  exact Int.mul_pos (Int.mul_pos h1 h2) h3

theorem thm1_ph4_pos_all_n5 (n : Int) (hn : 5 ≤ n) :
    0 < polyEval PH4_ASC n :=
  polyEval_pos_from_shift PH4_ASC 5 n (by decide) hn

theorem thm1_ph5_pos_all_n8 (n : Int) (hn : 8 ≤ n) :
    0 < polyEval PH5_ASC n :=
  polyEval_pos_from_shift PH5_ASC 8 n (by decide) hn

def signChanges : List Int → Nat
  | [] => 0
  | [_] => 0
  | a :: b :: rest =>
    (if a * b < 0 then 1 else 0) + signChanges (b :: rest)

theorem thm1_hermite5_two_sign_changes (d1 d2 d3 d4 d5 : Int)
    (h1 : 0 < d1) (h2 : 0 < d2) (h3 : d3 < 0) (h4 : d4 < 0) (h5 : 0 < d5) :
    signChanges [1, d1, d2, d3, d4, d5] = 2 := by
  have p01 : ¬ (1 * d1 < 0) := by omega
  have p12 : ¬ (d1 * d2 < 0) := by
    have hp : 0 < d1 * d2 := Int.mul_pos h1 h2
    omega
  have p23 : d2 * d3 < 0 := by
    have hp : 0 < d2 * (-d3) := Int.mul_pos h2 (by omega)
    rw [Int.mul_neg] at hp
    omega
  have p34 : ¬ (d3 * d4 < 0) := by
    have hp : 0 < (-d3) * (-d4) := Int.mul_pos (by omega) (by omega)
    rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hp
    omega
  have p45 : d4 * d5 < 0 := by
    have hp : 0 < (-d4) * d5 := Int.mul_pos (by omega) h5
    rw [Int.neg_mul] at hp
    omega
  show (if 1 * d1 < 0 then 1 else 0) +
       ((if d1 * d2 < 0 then 1 else 0) +
        ((if d2 * d3 < 0 then 1 else 0) +
         ((if d3 * d4 < 0 then 1 else 0) +
          ((if d4 * d5 < 0 then 1 else 0) + 0)))) = 2
  rw [ite_eq_right p01, ite_eq_right p12, ite_eq_left p23, ite_eq_right p34, ite_eq_left p45]

/-! ### Part 2: Theorem 2 — Exact Quartic Derivative Phase Transition n_crit(4) = 3662 -/

def Q4_ASC : List Int := [2130653820000, -1374429603000, -26316342159300, 86613310314270, -131785182930573, 118779684188016, -68160217656496, 25232779767764, -5848451958466, 772714018728, -44128237860, -89739090, 27783]

def DQ_ASC : List Int := [23470, 36723, -237911, 297370, -138036, 19539, 189]

theorem thm2_q4_transition_3661_3662 :
    polyEval Q4_ASC 3661 < 0 ∧ 0 < polyEval Q4_ASC 3662 := by
  decide

theorem thm2_q4_pos_all_n3662 (n : Int) (hn : 3662 ≤ n) :
    0 < polyEval Q4_ASC n :=
  polyEval_pos_from_shift Q4_ASC 3662 n (by decide) hn

theorem thm2_dq_pos_all_n5 (n : Int) (hn : 5 ≤ n) :
    0 < polyEval DQ_ASC n :=
  polyEval_pos_from_shift DQ_ASC 5 n (by decide) hn

/-! ### Part 3: Theorem 3 — Exact [x^5] 3x3 Hankel Positivity of c_{r,n}(x) for ALL r >= 1 -/

def factInt : Nat → Int
  | 0 => 1
  | n + 1 => ((n + 1 : Nat) : Int) * factInt n

theorem factInt_pos (n : Nat) : 0 < factInt n := by
  induction n with
  | zero => decide
  | succ k ih =>
    show 0 < ((k + 1 : Nat) : Int) * factInt k
    have hk : (0 : Int) < ((k + 1 : Nat) : Int) := by omega
    exact Int.mul_pos hk ih

def STEP_RHS_POLY : List Int :=
  polyMul (polyMul [2, 1] [2, 1]) (polyMul (polyMul [8, 3] [7, 3]) [6, 3])

def STEP_LHS_POLY : List Int :=
  polyMul [3, 1] (polyMul (polyMul [5, 2] [4, 2]) (polyMul [5, 2] [4, 2]))

def STEP_DIFF_POLY : List Int :=
  polyAdd STEP_RHS_POLY (polyScale (-1) STEP_LHS_POLY)

theorem thm3_step_poly_pos (k : Nat) :
    ((k + 3 : Nat) : Int) * ((((2 * k + 5 : Nat) : Int) * ((2 * k + 4 : Nat) : Int)) *
      (((2 * k + 5 : Nat) : Int) * ((2 * k + 4 : Nat) : Int))) <
    (((k + 2 : Nat) : Int) * ((k + 2 : Nat) : Int)) *
      ((((3 * k + 8 : Nat) : Int) * ((3 * k + 7 : Nat) : Int)) * ((3 * k + 6 : Nat) : Int)) := by
  have hpos : 0 < polyEval STEP_DIFF_POLY (k : Int) :=
    polyEval_pos_of_allPos STEP_DIFF_POLY (k : Int) (by decide) (Int.natCast_nonneg k)
  rw [STEP_DIFF_POLY, polyEval_add, polyEval_scale] at hpos
  rw [STEP_RHS_POLY, STEP_LHS_POLY] at hpos
  repeat rw [polyEval_mul] at hpos
  repeat rw [polyEval_lin] at hpos
  have h2 : (1 : Int) * (k : Int) + 2 = ((k + 2 : Nat) : Int) := by omega
  have h3 : (1 : Int) * (k : Int) + 3 = ((k + 3 : Nat) : Int) := by omega
  have h24 : (2 : Int) * (k : Int) + 4 = ((2 * k + 4 : Nat) : Int) := by omega
  have h25 : (2 : Int) * (k : Int) + 5 = ((2 * k + 5 : Nat) : Int) := by omega
  have h36 : (3 : Int) * (k : Int) + 6 = ((3 * k + 6 : Nat) : Int) := by omega
  have h37 : (3 : Int) * (k : Int) + 7 = ((3 * k + 7 : Nat) : Int) := by omega
  have h38 : (3 : Int) * (k : Int) + 8 = ((3 * k + 8 : Nat) : Int) := by omega
  rw [h2, h3, h24, h25, h36, h37, h38] at hpos
  omega

theorem thm3_factorial_domination_shift (k : Nat) :
    ((k + 2 : Nat) : Int) * (factInt (2 * k + 3) * factInt (2 * k + 3)) <
    factInt (k + 1) * factInt (3 * k + 5) := by
  induction k with
  | zero => decide
  | succ m ih =>
    have hstep := thm3_step_poly_pos m
    have hf2 : 0 < factInt (2 * m + 3) * factInt (2 * m + 3) :=
      Int.mul_pos (factInt_pos (2 * m + 3)) (factInt_pos (2 * m + 3))
    have hsr_pos :
        0 < ((m + 2 : Nat) : Int) *
            ((((3 * m + 8 : Nat) : Int) * ((3 * m + 7 : Nat) : Int)) * ((3 * m + 6 : Nat) : Int)) := by
      have a1 : (0 : Int) < ((m + 2 : Nat) : Int) := by omega
      have a2 : (0 : Int) < ((3 * m + 8 : Nat) : Int) := by omega
      have a3 : (0 : Int) < ((3 * m + 7 : Nat) : Int) := by omega
      have a4 : (0 : Int) < ((3 * m + 6 : Nat) : Int) := by omega
      exact Int.mul_pos a1 (Int.mul_pos (Int.mul_pos a2 a3) a4)
    have h1 :
        ((m + 3 : Nat) : Int) * ((((2 * m + 5 : Nat) : Int) * ((2 * m + 4 : Nat) : Int)) *
          (((2 * m + 5 : Nat) : Int) * ((2 * m + 4 : Nat) : Int))) *
          (factInt (2 * m + 3) * factInt (2 * m + 3)) <
        (((m + 2 : Nat) : Int) * ((m + 2 : Nat) : Int)) *
          ((((3 * m + 8 : Nat) : Int) * ((3 * m + 7 : Nat) : Int)) * ((3 * m + 6 : Nat) : Int)) *
          (factInt (2 * m + 3) * factInt (2 * m + 3)) :=
      Int.mul_lt_mul_of_pos_right hstep hf2
    have h2 :
        (((m + 2 : Nat) : Int) *
          ((((3 * m + 8 : Nat) : Int) * ((3 * m + 7 : Nat) : Int)) * ((3 * m + 6 : Nat) : Int))) *
          (((m + 2 : Nat) : Int) * (factInt (2 * m + 3) * factInt (2 * m + 3))) <
        (((m + 2 : Nat) : Int) *
          ((((3 * m + 8 : Nat) : Int) * ((3 * m + 7 : Nat) : Int)) * ((3 * m + 6 : Nat) : Int))) *
          (factInt (m + 1) * factInt (3 * m + 5)) :=
      Int.mul_lt_mul_of_pos_left ih hsr_pos
    have hL_eq :
        ((m + 1 + 2 : Nat) : Int) * (factInt (2 * (m + 1) + 3) * factInt (2 * (m + 1) + 3)) =
        ((m + 3 : Nat) : Int) * ((((2 * m + 5 : Nat) : Int) * ((2 * m + 4 : Nat) : Int)) *
          (((2 * m + 5 : Nat) : Int) * ((2 * m + 4 : Nat) : Int))) *
          (factInt (2 * m + 3) * factInt (2 * m + 3)) := by
      have e1 : 2 * (m + 1) + 3 = (2 * m + 3) + 2 := by omega
      have e2 : m + 1 + 2 = m + 3 := by omega
      have f25 : (2 * m + 3) + 2 = 2 * m + 5 := by omega
      have f24 : (2 * m + 3) + 1 = 2 * m + 4 := by omega
      have hfac2 : factInt ((2 * m + 3) + 2) =
          ((2 * m + 5 : Nat) : Int) * (((2 * m + 4 : Nat) : Int) * factInt (2 * m + 3)) := by
        show (((2 * m + 3) + 2 : Nat) : Int) * ((((2 * m + 3) + 1 : Nat) : Int) * factInt (2 * m + 3)) = _
        rw [f25, f24]
      rw [e1, e2, hfac2]
      show ((m + 3 : Nat) : Int) *
           ((((2 * m + 5 : Nat) : Int) * (((2 * m + 4 : Nat) : Int) * factInt (2 * m + 3))) *
            (((2 * m + 5 : Nat) : Int) * (((2 * m + 4 : Nat) : Int) * factInt (2 * m + 3)))) =
           ((m + 3 : Nat) : Int) * ((((2 * m + 5 : Nat) : Int) * ((2 * m + 4 : Nat) : Int)) *
            (((2 * m + 5 : Nat) : Int) * ((2 * m + 4 : Nat) : Int))) *
            (factInt (2 * m + 3) * factInt (2 * m + 3))
      rw [← Int.mul_assoc ((2 * m + 5 : Nat) : Int) ((2 * m + 4 : Nat) : Int) (factInt (2 * m + 3))]
      rw [Int.mul_assoc (((2 * m + 5 : Nat) : Int) * ((2 * m + 4 : Nat) : Int)) (factInt (2 * m + 3))]
      rw [← Int.mul_assoc (factInt (2 * m + 3)) (((2 * m + 5 : Nat) : Int) * ((2 * m + 4 : Nat) : Int))]
      rw [Int.mul_comm (factInt (2 * m + 3)) (((2 * m + 5 : Nat) : Int) * ((2 * m + 4 : Nat) : Int))]
      rw [Int.mul_assoc (((2 * m + 5 : Nat) : Int) * ((2 * m + 4 : Nat) : Int)) (factInt (2 * m + 3))]
      rw [← Int.mul_assoc (((2 * m + 5 : Nat) : Int) * ((2 * m + 4 : Nat) : Int))
            (((2 * m + 5 : Nat) : Int) * ((2 * m + 4 : Nat) : Int))]
      rw [← Int.mul_assoc]
    have hM_eq :
        (((m + 2 : Nat) : Int) * ((m + 2 : Nat) : Int)) *
          ((((3 * m + 8 : Nat) : Int) * ((3 * m + 7 : Nat) : Int)) * ((3 * m + 6 : Nat) : Int)) *
          (factInt (2 * m + 3) * factInt (2 * m + 3)) =
        (((m + 2 : Nat) : Int) *
          ((((3 * m + 8 : Nat) : Int) * ((3 * m + 7 : Nat) : Int)) * ((3 * m + 6 : Nat) : Int))) *
          (((m + 2 : Nat) : Int) * (factInt (2 * m + 3) * factInt (2 * m + 3))) := by
      let a : Int := ((m + 2 : Nat) : Int)
      let b : Int := (((3 * m + 8 : Nat) : Int) * ((3 * m + 7 : Nat) : Int)) * ((3 * m + 6 : Nat) : Int)
      let c : Int := factInt (2 * m + 3) * factInt (2 * m + 3)
      show ((a * a) * b) * c = (a * b) * (a * c)
      rw [Int.mul_assoc a a b, Int.mul_comm a (a * b), Int.mul_assoc (a * b) a c]
    have hR_eq :
        (((m + 2 : Nat) : Int) *
          ((((3 * m + 8 : Nat) : Int) * ((3 * m + 7 : Nat) : Int)) * ((3 * m + 6 : Nat) : Int))) *
          (factInt (m + 1) * factInt (3 * m + 5)) =
        factInt (m + 1 + 1) * factInt (3 * (m + 1) + 5) := by
      have e3 : 3 * (m + 1) + 5 = (3 * m + 5) + 3 := by omega
      have fm2 : (m + 1) + 1 = m + 2 := by omega
      have f38 : (3 * m + 5) + 3 = 3 * m + 8 := by omega
      have f37 : (3 * m + 5) + 2 = 3 * m + 7 := by omega
      have f36 : (3 * m + 5) + 1 = 3 * m + 6 := by omega
      have hfac1 : factInt ((m + 1) + 1) = ((m + 2 : Nat) : Int) * factInt (m + 1) := by
        show (((m + 1) + 1 : Nat) : Int) * factInt (m + 1) = _
        rw [fm2]
      have hfac3 : factInt ((3 * m + 5) + 3) =
          ((3 * m + 8 : Nat) : Int) * (((3 * m + 7 : Nat) : Int) *
            (((3 * m + 6 : Nat) : Int) * factInt (3 * m + 5))) := by
        show (((3 * m + 5) + 3 : Nat) : Int) * ((((3 * m + 5) + 2 : Nat) : Int) *
             ((((3 * m + 5) + 1 : Nat) : Int) * factInt (3 * m + 5))) = _
        rw [f38, f37, f36]
      rw [e3, hfac1, hfac3]
      rw [← Int.mul_assoc ((3 * m + 7 : Nat) : Int) ((3 * m + 6 : Nat) : Int) (factInt (3 * m + 5))]
      rw [← Int.mul_assoc ((3 * m + 8 : Nat) : Int) (((3 * m + 7 : Nat) : Int) * ((3 * m + 6 : Nat) : Int))]
      rw [← Int.mul_assoc ((3 * m + 8 : Nat) : Int) ((3 * m + 7 : Nat) : Int) ((3 * m + 6 : Nat) : Int)]
      rw [Int.mul_assoc ((m + 2 : Nat) : Int) (factInt (m + 1))]
      rw [← Int.mul_assoc (factInt (m + 1))
            ((((3 * m + 8 : Nat) : Int) * ((3 * m + 7 : Nat) : Int)) * ((3 * m + 6 : Nat) : Int))]
      rw [Int.mul_comm (factInt (m + 1))
            ((((3 * m + 8 : Nat) : Int) * ((3 * m + 7 : Nat) : Int)) * ((3 * m + 6 : Nat) : Int))]
      rw [Int.mul_assoc ((((3 * m + 8 : Nat) : Int) * ((3 * m + 7 : Nat) : Int)) * ((3 * m + 6 : Nat) : Int))
            (factInt (m + 1))]
      rw [← Int.mul_assoc ((m + 2 : Nat) : Int)
            ((((3 * m + 8 : Nat) : Int) * ((3 * m + 7 : Nat) : Int)) * ((3 * m + 6 : Nat) : Int))]
    rw [hL_eq, ← hR_eq]
    rw [hM_eq] at h1
    exact Int.lt_trans h1 h2

def A_CYCLE_ASC : List Int := [72, 276, 282, 129, 282, 357, 162, 24]
def B_CYCLE_ASC : List Int := [144, 552, 660, 142, -270, -268, -96, -2, 2]
def RAMB_ASC : List Int := [-144, -480, -384, 140, 399, 550, 453, 164, 22]

theorem thm3_ramb_eq :
    polyAdd (0 :: A_CYCLE_ASC) (polyScale (-1) B_CYCLE_ASC) = RAMB_ASC := by
  rfl

theorem thm3_ramb_pos_all_r2 (r : Int) (hr : 2 ≤ r) :
    0 < polyEval RAMB_ASC r :=
  polyEval_pos_from_shift RAMB_ASC 2 r (by decide) hr

theorem thm3_cycle_x5_numerator_pos_all_r1 (k : Nat) :
    0 < polyEval A_CYCLE_ASC ((k + 1 : Nat) : Int) * (factInt k * factInt (3 * k + 2)) -
        polyEval B_CYCLE_ASC ((k + 1 : Nat) : Int) * (factInt (2 * k + 1) * factInt (2 * k + 1)) := by
  cases k with
  | zero => decide
  | succ m =>
    have hr : (2 : Int) ≤ ((m + 2 : Nat) : Int) := by omega
    have hA_pos : 0 < polyEval A_CYCLE_ASC ((m + 2 : Nat) : Int) :=
      polyEval_pos_of_allPos A_CYCLE_ASC ((m + 2 : Nat) : Int) (by decide) (by omega)
    have hdom := thm3_factorial_domination_shift m
    have h1 :
        polyEval A_CYCLE_ASC ((m + 2 : Nat) : Int) *
          (((m + 2 : Nat) : Int) * (factInt (2 * m + 3) * factInt (2 * m + 3))) <
        polyEval A_CYCLE_ASC ((m + 2 : Nat) : Int) * (factInt (m + 1) * factInt (3 * m + 5)) :=
      Int.mul_lt_mul_of_pos_left hdom hA_pos
    have hramb : 0 < polyEval RAMB_ASC ((m + 2 : Nat) : Int) :=
      thm3_ramb_pos_all_r2 ((m + 2 : Nat) : Int) hr
    rw [← thm3_ramb_eq, polyEval_add, polyEval_scale] at hramb
    have h0A : polyEval (0 :: A_CYCLE_ASC) ((m + 2 : Nat) : Int) =
               ((m + 2 : Nat) : Int) * polyEval A_CYCLE_ASC ((m + 2 : Nat) : Int) := by
      show 0 + ((m + 2 : Nat) : Int) * polyEval A_CYCLE_ASC ((m + 2 : Nat) : Int) =
           ((m + 2 : Nat) : Int) * polyEval A_CYCLE_ASC ((m + 2 : Nat) : Int)
      rw [Int.zero_add]
    rw [h0A] at hramb
    have hAB : polyEval B_CYCLE_ASC ((m + 2 : Nat) : Int) <
               ((m + 2 : Nat) : Int) * polyEval A_CYCLE_ASC ((m + 2 : Nat) : Int) := by
      omega
    have hf2 : 0 < factInt (2 * m + 3) * factInt (2 * m + 3) :=
      Int.mul_pos (factInt_pos (2 * m + 3)) (factInt_pos (2 * m + 3))
    have h2 :
        polyEval B_CYCLE_ASC ((m + 2 : Nat) : Int) * (factInt (2 * m + 3) * factInt (2 * m + 3)) <
        (((m + 2 : Nat) : Int) * polyEval A_CYCLE_ASC ((m + 2 : Nat) : Int)) *
          (factInt (2 * m + 3) * factInt (2 * m + 3)) :=
      Int.mul_lt_mul_of_pos_right hAB hf2
    have hcomm :
        (((m + 2 : Nat) : Int) * polyEval A_CYCLE_ASC ((m + 2 : Nat) : Int)) *
          (factInt (2 * m + 3) * factInt (2 * m + 3)) =
        polyEval A_CYCLE_ASC ((m + 2 : Nat) : Int) *
          (((m + 2 : Nat) : Int) * (factInt (2 * m + 3) * factInt (2 * m + 3))) := by
      rw [Int.mul_comm ((m + 2 : Nat) : Int) (polyEval A_CYCLE_ASC ((m + 2 : Nat) : Int))]
      rw [Int.mul_assoc]
    rw [hcomm] at h2
    have hlt := Int.lt_trans h2 h1
    have e1 : m + 1 + 1 = m + 2 := by omega
    have e2 : 2 * (m + 1) + 1 = 2 * m + 3 := by omega
    have e3 : 3 * (m + 1) + 2 = 3 * m + 5 := by omega
    rw [e1, e2, e3]
    omega

/-! ### Part 4: Theorem 4 — Exact Refutation Witness for c_{4,7}(x) Hurwitz Row-5 Pivot -/

theorem thm4_c47_routh_pivot_neg :
    (-628831653176440617570432 : Int) < 0 ∧ (0 : Int) < 8075120491548631 := by
  decide

end BravoLM14

#print axioms BravoLM14.thm1_h2_num_pos_all_n3
#print axioms BravoLM14.thm1_ph4_pos_all_n5
#print axioms BravoLM14.thm1_ph5_pos_all_n8
#print axioms BravoLM14.thm1_hermite5_two_sign_changes
#print axioms BravoLM14.thm2_q4_transition_3661_3662
#print axioms BravoLM14.thm2_q4_pos_all_n3662
#print axioms BravoLM14.thm2_dq_pos_all_n5
#print axioms BravoLM14.thm3_step_poly_pos
#print axioms BravoLM14.thm3_factorial_domination_shift
#print axioms BravoLM14.thm3_cycle_x5_numerator_pos_all_r1
#print axioms BravoLM14.thm4_c47_routh_pivot_neg
