/-
  General-M bound for the fourth-order cumulant inequality, over Rat.
  Model of arXiv:2612.27746v1 (Eqs. (2), (4), (5) of the PDF).  Init only.
  Input: the polynomial formulas for kappa_2, kappa_3, kappa_4 (not derived here).
-/
namespace GlkmBound

/-- `s_n = sum_j L_j * t_j^n` for a list of pairs `(L_j, t_j)`. -/
def pw (n : Nat) : List (Rat × Rat) → Rat
  | [] => 0
  | p :: xs => p.1 * p.2 ^ n + pw n xs

def Nonneg (xs : List (Rat × Rat)) : Prop := ∀ p ∈ xs, 0 ≤ p.1 ∧ 0 ≤ p.2

theorem sq_nonneg (a : Rat) : 0 ≤ a * a := by
  rcases Rat.le_total (a := 0) (b := a) with h | h
  · exact Rat.mul_nonneg h h
  · have := Rat.mul_nonneg (a := -a) (b := -a) (by grind) (by grind)
    grind

theorem pw_nonneg (n : Nat) (xs : List (Rat × Rat)) (h : Nonneg xs) : 0 ≤ pw n xs := by
  induction xs with
  | nil => simp only [pw]; grind
  | cons p xs ih =>
    have h1 := h p (by simp)
    have h2 := ih (fun q hq => h q (by simp [hq]))
    have h3 := Rat.mul_nonneg h1.1 (Rat.pow_nonneg h1.2 (n := n))
    simp only [pw]; grind

/-- `sum L_j t_j^2 (t_j - x)^2 >= 0`. -/
theorem quad_nonneg (x : Rat) (xs : List (Rat × Rat)) (h : Nonneg xs) :
    0 ≤ pw 4 xs - 2 * x * pw 3 xs + x * x * pw 2 xs := by
  induction xs with
  | nil => simp only [pw]; grind
  | cons p xs ih =>
    have h1 := h p (by simp)
    have h2 := ih (fun q hq => h q (by simp [hq]))
    have h3 := Rat.mul_nonneg h1.1 (sq_nonneg (p.2 * (p.2 - x)))
    simp only [pw]; grind

/-- `s_2 s_4 - s_3^2 >= 0` for any number of mechanisms. -/
theorem hankel_nonneg (xs : List (Rat × Rat)) (h : Nonneg xs) :
    0 ≤ pw 2 xs * pw 4 xs - pw 3 xs * pw 3 xs := by
  induction xs with
  | nil => simp only [pw]; grind
  | cons p xs ih =>
    have h1 := h p (by simp)
    have h' : Nonneg xs := fun q hq => h q (by simp [hq])
    have h2 := ih h'
    have h3 := Rat.mul_nonneg (Rat.mul_nonneg h1.1 (sq_nonneg p.2)) (quad_nonneg p.2 xs h')
    simp only [pw]; grind

def k2 (e s1 s2 : Rat) : Rat := 2 * e * s1 ^ 2 + 2 * s2
def k3 (e s1 s2 s3 : Rat) : Rat := 12 * e ^ 2 * s1 ^ 3 + 12 * e * s1 * s2 + 6 * s3
def k4 (e s1 s2 s3 s4 : Rat) : Rat :=
  120 * e ^ 3 * s1 ^ 4 + 144 * e ^ 2 * s1 ^ 2 * s2 + 48 * e * s1 * s3 + 24 * e * s2 ^ 2 + 24 * s4

theorem identity (e s1 s2 s3 s4 : Rat) :
    s2 * (3 * k4 e s1 s2 s3 s4 * k2 e s1 s2 - 4 * k3 e s1 s2 s3 ^ 2
      - 36 * e ^ 2 * s1 ^ 2 * k2 e s1 s2 ^ 2) =
    144 * ((s2 + e * s1 ^ 2) * (s2 * s4 - s3 * s3)
      + e * ((s1 * s3 - s2 * (s2 + e * s1 ^ 2)) * (s1 * s3 - s2 * (s2 + e * s1 ^ 2)))) := by
  unfold k2 k3 k4; grind

/-- Bound with at least one active mechanism (`s_2 > 0`) and injection variance `I >= 0`. -/
theorem bound (tau e I : Rat) (xs : List (Rat × Rat)) (h : Nonneg xs)
    (ht : 0 ≤ tau) (he : 0 ≤ e) (hI : 0 ≤ I) (hs : 0 < pw 2 xs) :
    let s1 := tau + pw 1 xs
    4 * k3 e s1 (pw 2 xs) (pw 3 xs) ^ 2 + 36 * e ^ 2 * s1 ^ 2 * k2 e s1 (pw 2 xs) ^ 2
      ≤ 3 * k4 e s1 (pw 2 xs) (pw 3 xs) (pw 4 xs) * (k2 e s1 (pw 2 xs) + I) := by
  intro s1
  have hs1 : 0 ≤ s1 := by have := pw_nonneg 1 xs h; grind
  have p3 := pw_nonneg 3 xs h
  have p4 := pw_nonneg 4 xs h
  have hs' : 0 ≤ pw 2 xs := pw_nonneg 2 xs h
  have hh := hankel_nonneg xs h
  have id := identity e s1 (pw 2 xs) (pw 3 xs) (pw 4 xs)
  have e2 : 0 ≤ e * s1 ^ 2 := Rat.mul_nonneg he (Rat.pow_nonneg hs1)
  have q1 := Rat.mul_nonneg (a := pw 2 xs + e * s1 ^ 2) (by grind) hh
  have q2 := Rat.mul_nonneg he (sq_nonneg (s1 * pw 3 xs - pw 2 xs * (pw 2 xs + e * s1 ^ 2)))
  have k4n : 0 ≤ k4 e s1 (pw 2 xs) (pw 3 xs) (pw 4 xs) := by
    have a1 := Rat.mul_nonneg (Rat.pow_nonneg he (n := 3)) (Rat.pow_nonneg hs1 (n := 4))
    have a2 := Rat.mul_nonneg (Rat.mul_nonneg (Rat.pow_nonneg he (n := 2)) (Rat.pow_nonneg hs1 (n := 2))) hs'
    have a3 := Rat.mul_nonneg (Rat.mul_nonneg he hs1) p3
    have a4 := Rat.mul_nonneg he (Rat.pow_nonneg hs' (n := 2))
    unfold k4; grind
  have q3 := Rat.mul_nonneg k4n hI
  have key : 0 ≤ 3 * k4 e s1 (pw 2 xs) (pw 3 xs) (pw 4 xs) * k2 e s1 (pw 2 xs)
      - 4 * k3 e s1 (pw 2 xs) (pw 3 xs) ^ 2 - 36 * e ^ 2 * s1 ^ 2 * k2 e s1 (pw 2 xs) ^ 2 := by
    apply Rat.le_of_mul_le_mul_left (c := pw 2 xs) _ hs
    rw [id]; grind
  grind

/-- No retention (`s_2 = s_3 = s_4 = 0`), `I = 0`: the same bound is an equality. -/
theorem no_retention (e s1 : Rat) :
    3 * k4 e s1 0 0 0 * k2 e s1 0 = 4 * k3 e s1 0 0 ^ 2 + 36 * e ^ 2 * s1 ^ 2 * k2 e s1 0 ^ 2 := by
  unfold k2 k3 k4; grind

/-- Equality is attained with positive dispersion: `e = 1/4`, `tau = L = t = 1`. -/
theorem attained :
    3 * k4 (1/4) 2 1 1 1 * k2 (1/4) 2 1
      = 4 * k3 (1/4) 2 1 1 ^ 2 + 36 * (1/4) ^ 2 * 2 ^ 2 * k2 (1/4) 2 1 ^ 2 := by
  unfold k2 k3 k4; grind

/-- The ratio `5/3` also occurs with retention: `e = 1/324`, `tau = 31`, `L = 5`, `t = 1`. -/
theorem five_thirds_with_retention :
    3 * k4 (1/324) 36 5 5 5 * k2 (1/324) 36 5 = 5 * k3 (1/324) 36 5 5 ^ 2 := by
  unfold k2 k3 k4; grind

#print axioms hankel_nonneg
#print axioms bound
#print axioms no_retention
#print axioms attained
#print axioms five_thirds_with_retention

end GlkmBound
