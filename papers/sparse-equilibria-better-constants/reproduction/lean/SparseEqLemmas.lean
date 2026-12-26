/-
  Arithmetic lemmas for a note on arXiv:2612.12219v1 (sparse equilibria in
  two-player normal-form games).  Core Lean 4 only, no imports.
  These are the integer identities and inequalities used in the note.  Games,
  Ramsey numbers and the linear program itself are not formalised here.
-/

namespace SparseEqLemmas


/-- Cardinality of the truncated square (pentagon) P_{r, m} = {(l, j) : l < m, j < m, l + j <= r}. -/
def pentArea (r m : Nat) : Nat :=
  let cut := (2 * m - 2) - r
  m * m - cut * (cut + 1) / 2

/-- Helper: k * (k + 1) is always even for all k : Nat. -/
private theorem mul_succ_even (k : Nat) : 2 ∣ k * (k + 1) := by
  induction k with
  | zero => exact ⟨0, rfl⟩
  | succ n ih =>
    rcases ih with ⟨t, ht⟩
    refine ⟨t + n + 1, ?_⟩
    grind

/-- Twice the number of cells l, j < m with l + j <= r, as a polynomial in r and m. -/
theorem thm01_pentagon_area_exact_identity (r m : Nat)
    (hlo : r + 2 ≤ 2 * m) (hhi : m ≤ r + 1) :
    2 * pentArea r m + 2 * m * m + (r + 1) * (r + 2) = 2 * (2 * r + 3) * m := by
  unfold pentArea
  dsimp only
  let k := (2 * m - 2) - r
  have hk_def : (2 * m - 2) - r = k := rfl
  rw [hk_def]
  have hk_eq : k + r + 2 = 2 * m := by grind
  have hdiv : 2 * (k * (k + 1) / 2) = k * (k + 1) := Nat.mul_div_cancel' (mul_succ_even k)
  have hk_le_m : k ≤ m := by grind
  have hkp1_le : k + 1 ≤ 2 * m := by grind
  have hmul_le : k * (k + 1) ≤ 2 * (m * m) := by
    have h1 : k * (k + 1) ≤ m * (2 * m) := Nat.mul_le_mul hk_le_m hkp1_le
    grind
  have hdiv_le : k * (k + 1) / 2 ≤ m * m := by grind
  have hadd : 2 * (m * m - k * (k + 1) / 2) + k * (k + 1) = 2 * (m * m) := by grind
  have hpoly : 2 * (m * m) + 2 * m * m + (r + 1) * (r + 2) =
      2 * (2 * r + 3) * m + k * (k + 1) := by
    have h1 : (k + r + 2) * (k + r + 2) = (2 * m) * (2 * m) := by rw [hk_eq]
    grind
  grind

/-- Helper: every integer square is nonnegative. -/
private theorem int_sq_nonneg (z : Int) : 0 ≤ z * z := by
  by_cases hz : 0 ≤ z
  · exact Int.mul_nonneg hz hz
  · have h : 0 ≤ -z := by grind
    have hm := Int.mul_nonneg h h
    grind

/-- Helper: 4*a*b <= (a+b)^2 for all a, b : Nat via integer square nonnegativity. -/
private theorem nat_amgm (a b : Nat) : 4 * a * b ≤ (a + b) * (a + b) := by
  have hsq := int_sq_nonneg ((a : Int) - (b : Int))
  have hZ : ((4 * a * b : Nat) : Int) ≤ (((a + b) * (a + b) : Nat) : Int) := by
    simp only [Int.natCast_mul, Int.natCast_add]
    grind
  exact Int.ofNat_le.mp hZ

/-- Square form of the AM-GM lower bound for m / |P(r,m)|. -/
theorem thm02_pentagon_sos_amgm_lower_bound (r m : Nat)
    (hlo : r + 2 ≤ 2 * m) (hhi : m ≤ r + 1) :
    (2 * (2 * r + 3) * m - 2 * pentArea r m) ^ 2 ≥ 8 * (r + 1) * (r + 2) * m ^ 2 := by
  have hid := thm01_pentagon_area_exact_identity r m hlo hhi
  have hdiff : 2 * (2 * r + 3) * m - 2 * pentArea r m = 2 * m * m + (r + 1) * (r + 2) := by grind
  rw [hdiff]
  have h_amgm := nat_amgm (2 * m * m) ((r + 1) * (r + 2))
  grind

/-- For m nearest to sqrt((r+1)(r+2)/2): 2m/|P(r,m)| < (2 + sqrt 2)/(r+1), written without roots. -/
theorem thm03_strict_upper_bound (r m : Nat)
    (hr : 2 ≤ r)
    (hlo : r + 2 ≤ 2 * m) (hhi : m ≤ r + 1)
    (hnear_lo : (2 * m - 1) ^ 2 ≤ 2 * (r + 1) * (r + 2))
    (hnear_hi : 2 * (r + 1) * (r + 2) ≤ (2 * m + 1) ^ 2) :
    m * (r + 1) ≥ pentArea r m ∧
      2 * (m * (r + 1) - pentArea r m) ^ 2 < (pentArea r m) ^ 2 := by
  have hid := thm01_pentagon_area_exact_identity r m hlo hhi
  let A := pentArea r m
  have hA_def : pentArea r m = A := rfl
  rw [hA_def] at hid ⊢
  have hm_ge2 : 2 ≤ m := by grind
  have hidZ : (2 * (A : Int) + 2 * (m : Int) * m + ((r : Int) + 1) * ((r : Int) + 2)) =
      2 * (2 * (r : Int) + 3) * (m : Int) := by
    have h0 : ((2 * A + 2 * m * m + (r + 1) * (r + 2) : Nat) : Int) =
        ((2 * (2 * r + 3) * m : Nat) : Int) := congrArg Int.ofNat hid
    simp only [Int.natCast_add, Int.natCast_mul] at h0
    grind
  have hge : m * (r + 1) ≥ A := by
    have hsq := int_sq_nonneg (2 * (m : Int) - ((r : Int) + 2))
    have hpos : (0 : Int) ≤ (r : Int) * ((r : Int) + 2) := Int.mul_nonneg (by grind) (by grind)
    have hZ : (2 * (m : Int) * ((r : Int) + 1) - 2 * (A : Int)) * 2 =
        (2 * (m : Int) - ((r : Int) + 2)) * (2 * (m : Int) - ((r : Int) + 2)) +
          (r : Int) * ((r : Int) + 2) := by grind
    have hgeZ : ((A : Nat) : Int) ≤ ((m * (r + 1) : Nat) : Int) := by
      simp only [Int.natCast_mul, Int.natCast_add]
      grind
    exact Int.ofNat_le.mp hgeZ
  refine ⟨hge, ?_⟩
  have hloN : (2 * m - 1) * (2 * m - 1) ≤ 2 * (r + 1) * (r + 2) := by
    simpa [Nat.pow_two] using hnear_lo
  have hhiN : 2 * (r + 1) * (r + 2) ≤ (2 * m + 1) * (2 * m + 1) := by
    simpa [Nat.pow_two] using hnear_hi
  have hloZ : (2 * (m : Int) - 1) * (2 * (m : Int) - 1) ≤
      2 * ((r : Int) + 1) * ((r : Int) + 2) := by
    have h1 : (((2 * m - 1) * (2 * m - 1) : Nat) : Int) ≤
        ((2 * (r + 1) * (r + 2) : Nat) : Int) := Int.ofNat_le.mpr hloN
    have h2 : ((2 * m - 1 : Nat) : Int) = 2 * (m : Int) - 1 := by grind
    grind
  have hhiZ : 2 * ((r : Int) + 1) * ((r : Int) + 2) ≤
      (2 * (m : Int) + 1) * (2 * (m : Int) + 1) := by
    have h1 : ((2 * (r + 1) * (r + 2) : Nat) : Int) ≤
        (((2 * m + 1) * (2 * m + 1) : Nat) : Int) := Int.ofNat_le.mpr hhiN
    grind
  let u : Int := ((r : Int) + 1) * ((r : Int) + 2) - 2 * (m : Int) * m
  have hu_lo : 1 - 4 * (m : Int) ≤ 2 * u := by grind
  have hu_hi : 2 * u ≤ 4 * (m : Int) + 1 := by grind
  have hpoly :
      (2 * (A : Int)) * (2 * (A : Int)) -
        2 * (2 * (m : Int) * ((r : Int) + 1) - 2 * (A : Int)) *
            (2 * (m : Int) * ((r : Int) + 1) - 2 * (A : Int)) =
        16 * (m : Int) * m * m - 4 * (m : Int) * m * (2 * (r : Int) + 3) + 4 * m * u - u * u := by
    grind
  have hquad_u : 4 * (4 * (m : Int) * u - u * u) ≥ -48 * (m : Int) * m + 16 * m - 1 := by
    have h1 : 0 ≤ 2 * u - (1 - 4 * (m : Int)) := by grind
    have h2 : 0 ≤ (12 * (m : Int) - 1) - 2 * u := by grind
    have hprod := Int.mul_nonneg h1 h2
    grind
  have hpos :
      0 < 16 * (m : Int) * m * m - 4 * (m : Int) * m * (2 * (r : Int) + 3) + 4 * m * u - u * u := by
    by_cases hm5 : 5 ≤ m
    · have h2r3_sq : (2 * (r : Int) + 3) * (2 * (r : Int) + 3) ≤
          2 * (2 * (m : Int) + 1) * (2 * (m : Int) + 1) + 1 := by grind
      have h4m3_sq : 2 * (2 * (m : Int) + 1) * (2 * (m : Int) + 1) + 1 <
          (4 * (m : Int) - 3) * (4 * (m : Int) - 3) := by
        have hm4 : (0 : Int) < (m : Int) * ((m : Int) - 4) :=
          Int.mul_pos (by grind) (by grind)
        grind
      have h2r3_lt : 2 * (r : Int) + 3 < 4 * (m : Int) - 3 := by
        by_cases hlt : 2 * (r : Int) + 3 < 4 * (m : Int) - 3
        · exact hlt
        · have hge_c : 4 * (m : Int) - 3 ≤ 2 * (r : Int) + 3 := by grind
          have h0 : 0 ≤ 4 * (m : Int) - 3 := by grind
          have hsq_ge : (4 * (m : Int) - 3) * (4 * (m : Int) - 3) ≤
              (2 * (r : Int) + 3) * (2 * (r : Int) + 3) :=
            Int.mul_le_mul hge_c hge_c h0 (by grind)
          grind
      have h16m2_nn : (0 : Int) ≤ 16 * (m : Int) * m :=
        Int.mul_nonneg (Int.mul_nonneg (by grind) (by grind)) (by grind)
      have hgap : (1 : Int) ≤ 4 * (m : Int) - (2 * (r : Int) + 3) - 3 := by grind
      have hterm := Int.mul_le_mul_of_nonneg_left hgap h16m2_nn
      grind
    · have hm_cases : m = 2 ∨ m = 3 ∨ m = 4 := by grind
      have hr_cases : r = 2 ∨ r = 3 ∨ r = 4 ∨ r = 5 ∨ r = 6 := by grind
      rcases hm_cases with rfl | rfl | rfl <;>
        rcases hr_cases with rfl | rfl | rfl | rfl | rfl <;> grind
  have hmain : 2 * ((m : Int) * ((r : Int) + 1) - (A : Int)) *
      ((m : Int) * ((r : Int) + 1) - (A : Int)) < (A : Int) * (A : Int) := by
    have h4 :
        (2 * (A : Int)) * (2 * (A : Int)) -
          2 * (2 * (m : Int) * ((r : Int) + 1) - 2 * (A : Int)) *
              (2 * (m : Int) * ((r : Int) + 1) - 2 * (A : Int)) =
        4 * ((A : Int) * (A : Int) -
          2 * ((m : Int) * ((r : Int) + 1) - (A : Int)) *
              ((m : Int) * ((r : Int) + 1) - (A : Int))) := by grind
    grind
  have hsubZ : ((m * (r + 1) - A : Nat) : Int) = (m : Int) * ((r : Int) + 1) - (A : Int) := by
    have h0 : ((m * (r + 1) - A : Nat) : Int) = ((m * (r + 1) : Nat) : Int) - (A : Int) := by grind
    simp only [Int.natCast_mul, Int.natCast_add] at h0
    exact h0
  have hnatZ : ((2 * (m * (r + 1) - A) * (m * (r + 1) - A) : Nat) : Int) <
      ((A * A : Nat) : Int) := by
    have hlhs : ((2 * (m * (r + 1) - A) * (m * (r + 1) - A) : Nat) : Int) =
        2 * ((m * (r + 1) - A : Nat) : Int) * ((m * (r + 1) - A : Nat) : Int) := by
      simp [Int.natCast_mul]
    have hrhs : ((A * A : Nat) : Int) = (A : Int) * (A : Int) := by
      simp [Int.natCast_mul]
    rw [hlhs, hrhs, hsubZ]
    exact hmain
  have hnat : 2 * (m * (r + 1) - A) * (m * (r + 1) - A) < A * A := Int.ofNat_lt.mp hnatZ
  simpa [Nat.pow_two, Nat.mul_assoc] using hnat

/-- For the same m and r >= 3: 2m/|P(r,m)| < 4/(r+2). -/
theorem thm04_below_four_over_r_plus_two (r m : Nat)
    (hr : 3 ≤ r)
    (hlo : r + 2 ≤ 2 * m) (hhi : m ≤ r + 1)
    (hnear_lo : (2 * m - 1) ^ 2 ≤ 2 * (r + 1) * (r + 2))
    (hnear_hi : 2 * (r + 1) * (r + 2) ≤ (2 * m + 1) ^ 2) :
    2 * m * (r + 2) < 4 * pentArea r m := by
  by_cases hr5 : 5 ≤ r
  · have ⟨hge, hstrict⟩ :=
      thm03_strict_upper_bound r m (by grind) hlo hhi hnear_lo hnear_hi
    let A := pentArea r m
    have hA_def : pentArea r m = A := rfl
    rw [hA_def] at hge hstrict ⊢
    by_cases hgoal : 2 * m * (r + 2) < 4 * A
    · exact hgoal
    · have h2 : 2 * A ≤ m * (r + 2) := by
        have hassoc : 2 * m * (r + 2) = 2 * (m * (r + 2)) := by grind
        grind
      have hmul : r * A ≤ (r + 2) * (m * (r + 1) - A) := by
        have hstep : 2 * A * (r + 1) ≤ m * (r + 2) * (r + 1) := Nat.mul_le_mul_right (r + 1) h2
        have h1 : (r + 2) * A + r * A ≤ (r + 2) * (m * (r + 1)) := by grind
        have h2' : (r + 2) * (m * (r + 1) - A) = (r + 2) * (m * (r + 1)) - (r + 2) * A :=
          Nat.mul_sub_left_distrib (r + 2) (m * (r + 1)) A
        grind
      have hsq1 : (r * A) * (r * A) ≤
          ((r + 2) * (m * (r + 1) - A)) * ((r + 2) * (m * (r + 1) - A)) :=
        Nat.mul_le_mul hmul hmul
      have hstrict' : 2 * ((m * (r + 1) - A) * (m * (r + 1) - A)) < A * A := by
        simpa [Nat.pow_two, Nat.mul_assoc] using hstrict
      have hr2_pos : 0 < (r + 2) * (r + 2) := Nat.mul_pos (by grind) (by grind)
      have hsq2 : (r + 2) * (r + 2) * (2 * ((m * (r + 1) - A) * (m * (r + 1) - A))) <
          (r + 2) * (r + 2) * (A * A) := Nat.mul_lt_mul_of_pos_left hstrict' hr2_pos
      have hlt : 2 * (r * r) * (A * A) < (r + 2) * (r + 2) * (A * A) := by grind
      have hge_r : (r + 2) * (r + 2) ≤ 2 * (r * r) := by
        have : r * r ≥ 5 * r := Nat.mul_le_mul_right r hr5
        grind
      have hge_mul : (r + 2) * (r + 2) * (A * A) ≤ 2 * (r * r) * (A * A) :=
        Nat.mul_le_mul_right (A * A) hge_r
      grind
  · have hr34 : r = 3 ∨ r = 4 := by grind
    rcases hr34 with rfl | rfl
    · have h1 : (2 * m - 1) * (2 * m - 1) ≤ 40 := by simpa [Nat.pow_two] using hnear_lo
      have h2 : 40 ≤ (2 * m + 1) * (2 * m + 1) := by simpa [Nat.pow_two] using hnear_hi
      have hm_rng : m = 3 ∨ m = 4 := by grind
      rcases hm_rng with rfl | rfl
      · decide
      · grind
    · have h1 : (2 * m - 1) * (2 * m - 1) ≤ 60 := by simpa [Nat.pow_two] using hnear_lo
      have h2 : 60 ≤ (2 * m + 1) * (2 * m + 1) := by simpa [Nat.pow_two] using hnear_hi
      have hm_rng : m = 3 ∨ m = 4 ∨ m = 5 := by grind
      rcases hm_rng with rfl | rfl | rfl
      · grind
      · decide
      · grind

/-- Swap indices a < b in a Boolean indicator function. -/
def swapInd (f : Nat → Bool) (a b : Nat) (x : Nat) : Bool :=
  if x == a then f b else if x == b then f a else f x

/-- One-step shift inequality for a single partner index j. -/
theorem thm05_single_shift (r a b j : Nat) (f : Nat → Bool)
    (hab : a < b) (hfa : f a = false) (hfb : f b = true) :
    (if b + j ≤ r && f b && f j then 1 else 0) ≤
      (if a + j ≤ r && (swapInd f a b) a && (swapInd f a b) j then 1 else 0) +
      (if a + a ≤ r && (swapInd f a b) a && (swapInd f a b) a then 1 else 0) := by
  unfold swapInd
  by_cases hja : j = a
  · subst hja; simp [hfa]
  · by_cases hjb : j = b
    · subst hjb
      have hne : (j == a) = false := beq_false_of_ne hja
      by_cases hjj : j + j ≤ r
      · have haa : a + a ≤ r := by grind
        simp [hfb, hne, hjj, haa]
      · simp [hfb, hne, hjj]
    · have h1 : (j == a) = false := beq_false_of_ne hja
      have h2 : (j == b) = false := beq_false_of_ne hjb
      by_cases hbj : b + j ≤ r
      · have haj : a + j ≤ r := by grind
        cases f j <;> simp [hfb, h1, h2, hbj, haj]
      · simp [hfb, h1, h2, hbj]

/-- Superadditivity of min. -/
theorem thm06_symmetrization_min_concavity (a b c d : Nat) :
    Nat.min a c + Nat.min b d ≤ Nat.min (a + b) (c + d) := by
  simp only [Nat.min_def]
  split <;> split <;> split <;> grind

/-- Finite sum of g(l) - f(l) over l = 0..L. -/
def sumDiff (g f : Nat → Int) : Nat → Int
  | 0     => g 0 - f 0
  | L + 1 => sumDiff g f L + (g (L + 1) - f (L + 1))

/-- Finite sum of shifted interior differences g(l) - f(l+1) over l = 0..L-1. -/
def sumInterior (g f : Nat → Int) : Nat → Int
  | 0     => 0
  | L + 1 => sumInterior g f L + (g L - f (L + 1))

/-- Finite telescoping identity. -/
theorem thm07_pentagon_telescoping_identity (g f : Nat → Int) (L : Nat) :
    sumDiff g f L = sumInterior g f L + g L - f 0 := by
  induction L with
  | zero => simp [sumDiff, sumInterior]
  | succ n ih =>
    simp [sumDiff, sumInterior]
    grind


/-- Iterated base-2 tower as in Section 2.1 of arXiv:2612.12219v1: twrIter 1 x = x, twrIter (i+1) x = 2^(twrIter i x). -/
def twrIter : Nat → Nat → Nat
  | 0, x     => x
  | 1, x     => x
  | i + 2, x => 2 ^ (twrIter (i + 1) x)

/-- Tower of k twos: twr k = twrIter (k + 1) 1 (twr 0 = 1, twr 1 = 2, twr 2 = 4, twr 3 = 16). -/
def twr (k : Nat) : Nat := twrIter (k + 1) 1

/-- Composition and monotonicity of iterated powers of two. -/
theorem thm08_tower_composition_exact (a k x y : Nat) (ha : 1 ≤ a) (hxy : x ≤ y) :
    twrIter a (twr k) = twr (a + k - 1) ∧ twrIter a x ≤ twrIter a y := by
  have hcomp : ∀ n : Nat, twrIter (n + 1) (twr k) = twr (n + k) := by
    intro n
    induction n with
    | zero => simp [twrIter, twr]
    | succ m ih =>
      unfold twr at ih ⊢
      have hstep : twrIter (m + 2) (twrIter (k + 1) 1) =
          2 ^ (twrIter (m + 1) (twrIter (k + 1) 1)) := rfl
      have hidx : m + 1 + k + 1 = (m + k) + 2 := by grind
      have hrhs : twrIter (m + 1 + k + 1) 1 = 2 ^ (twrIter (m + k + 1) 1) := by
        rw [hidx]; rfl
      rw [hstep, ih, hrhs]
  have hmono : ∀ n : Nat, twrIter n x ≤ twrIter n y := by
    intro n
    induction n with
    | zero => exact hxy
    | succ m ih =>
      cases m with
      | zero => exact hxy
      | succ m' => exact Nat.pow_le_pow_right (by decide : 0 < 2) ih
  cases a with
  | zero => grind
  | succ a' =>
    have h1 := hcomp a'
    have h2 : a' + 1 + k - 1 = a' + k := by grind
    rw [h2]
    exact ⟨h1, hmono (a' + 1)⟩

/-- If x <= twr (k+1) then the r-fold tower over x is at most twr (r+k); plus four numeral facts. -/
theorem thm09_tower_height_bound (r k x d : Nat)
    (hr : 1 ≤ r) (hx : x ≤ twr (k + 1)) (hd : 5 ≤ d) :
    twrIter r x ≤ twr (r + k) ∧
      (11 * 17 < 193 ∧ 39 * 24 < 961 ∧ 347 * 27 < 9601 ∧ d + 5 < 6 * d + 1) := by
  have ⟨hcomp, hmono⟩ := thm08_tower_composition_exact r (k + 1) x (twr (k + 1)) hr hx
  have hsub : r + (k + 1) - 1 = r + k := by grind
  rw [hsub] at hcomp
  exact ⟨by rw [← hcomp]; exact hmono, by grind⟩


/-- Upper-triangular threshold payoff matrix U1(i, j) = 1 if i >= j else 0. -/
def upperTriPayoff (i j : Nat) : Nat := if j ≤ i then 1 else 0

/-- Threshold payoffs: the gain is 1 at the diagonal strategy and 0 at strategy 0. -/
theorem thm10_threshold_payoff (K k x : Nat)
    (hk : k < K) (hx : x < k) :
    upperTriPayoff k k - upperTriPayoff x k = 1 ∧
      upperTriPayoff k 0 - upperTriPayoff x 0 = 0 := by
  have _ : k < K := hk
  unfold upperTriPayoff
  have h2 : ¬ (k ≤ x) := by grind
  have h3 : 0 ≤ k := Nat.zero_le k
  have h4 : 0 ≤ x := Nat.zero_le x
  simp [h2, h3, h4]


/-- Finite integer sum over t = 0..T-1. -/
def sumFn (h : Nat → Int) : Nat → Int
  | 0     => 0
  | n + 1 => sumFn h n + h n

/-- Summation step of the weighted-gap estimate, from two per-round hypotheses. -/
theorem thm11_weighted_cce_exact_telescoping
    (w1 w2 : Int) (br1 u1_cur u1_nxt u2_cur u2_dev u1_yp a_err b_err : Nat → Int) (T : Nat)
    (hstep1 : ∀ t, w1 * (br1 t - u1_cur t) = w1 * (u1_nxt t - u1_cur t) + a_err t)
    (hstep2 : ∀ t, w2 * (u2_dev t - u2_cur t) ≤
        w1 * (u1_yp (t + 1) - u1_yp t) - w1 * (u1_nxt t - u1_cur t) + b_err t) :
    sumFn (fun t => w1 * (br1 t - u1_cur t) + w2 * (u2_dev t - u2_cur t)) T ≤
      w1 * (u1_yp T - u1_yp 0) + sumFn (fun t => a_err t + b_err t) T := by
  induction T with
  | zero => simp [sumFn]
  | succ n ih =>
    simp [sumFn]
    have s1 := hstep1 n
    have s2 := hstep2 n
    grind

/-- 8 e (E - 2 e) <= E^2 with equality iff 4 e = E. -/
theorem thm12_step_size_square (eps eta : Int)
    (heps : 0 < eps) (heta1 : 0 < eta) (heta2 : 2 * eta < eps) :
    8 * eta * (eps - 2 * eta) ≤ eps * eps ∧
      (8 * eta * (eps - 2 * eta) = eps * eps ↔ 4 * eta = eps) := by
  have _ : 0 < eps := heps
  have _ : 0 < eta := heta1
  have _ : 2 * eta < eps := heta2
  have hsos : eps * eps - 8 * eta * (eps - 2 * eta) = (eps - 4 * eta) * (eps - 4 * eta) := by grind
  have hsq_nn : 0 ≤ (eps - 4 * eta) * (eps - 4 * eta) := int_sq_nonneg (eps - 4 * eta)
  constructor
  · grind
  · constructor
    · intro heq
      have h0 : (eps - 4 * eta) * (eps - 4 * eta) = 0 := by grind
      have hzero : eps - 4 * eta = 0 := by
        rcases Int.mul_eq_zero.mp h0 with h | h <;> exact h
      grind
    · intro h4
      grind

/-- Mixing inequality for two weights C/D >= Cp/D, denominators cleared. -/
theorem thm13_generalized_cce_mixing_arbitrary_ratio
    (D C Cp eps a b ap ap_pos bp : Int)
    (hCp_pos : 0 < Cp) (hCpC : Cp ≤ C) (hCD : C ≤ D) (heps : 0 < eps)
    (ha_gt : eps < a) (hap_le : ap ≤ eps)
    (hap_pos1 : ap ≤ ap_pos) (hap_pos2 : 0 ≤ ap_pos)
    (h1 : (D - C) * a + C * b ≤ D * eps)
    (h2 : C * ((D - Cp) * ap_pos + Cp * bp) ≤ Cp * D * eps) :
    (eps - ap) * b + (a - eps) * bp ≤ (a - ap) * eps := by
  have _ : 0 < eps := heps
  have hC_pos : 0 < C := by grind
  have hDC_nn : 0 ≤ D - C := by grind
  have hstep1 : C * (b - eps) ≤ -(D - C) * (a - eps) := by grind
  have hcoeff : Cp * (D - C) ≤ C * (D - Cp) := by
    have hD_nn : 0 ≤ D := by grind
    have hCCp_nn : 0 ≤ C - Cp := by grind
    have hmul := Int.mul_nonneg hD_nn hCCp_nn
    grind
  have hap_bound : Cp * (D - C) * ap ≤ C * (D - Cp) * ap_pos := by
    have hA : Cp * (D - C) * ap ≤ Cp * (D - C) * ap_pos :=
      Int.mul_le_mul_of_nonneg_left hap_pos1 (Int.mul_nonneg (by grind) hDC_nn)
    have hB : Cp * (D - C) * ap_pos ≤ C * (D - Cp) * ap_pos :=
      Int.mul_le_mul_of_nonneg_right hcoeff hap_pos2
    grind
  have hstep2_mul : Cp * (C * (bp - eps)) ≤ Cp * ((D - C) * (eps - ap)) := by grind
  have hstep2 : C * (bp - eps) ≤ (D - C) * (eps - ap) := by
    by_cases hle : C * (bp - eps) ≤ (D - C) * (eps - ap)
    · exact hle
    · have hlt : (D - C) * (eps - ap) < C * (bp - eps) := by grind
      have hmul := Int.mul_lt_mul_of_pos_left hlt hCp_pos
      grind
  have hterm1 : (eps - ap) * (C * (b - eps)) ≤ (eps - ap) * (-(D - C) * (a - eps)) :=
    Int.mul_le_mul_of_nonneg_left hstep1 (by grind)
  have hterm2 : (a - eps) * (C * (bp - eps)) ≤ (a - eps) * ((D - C) * (eps - ap)) :=
    Int.mul_le_mul_of_nonneg_left hstep2 (by grind)
  have hcomb : C * ((eps - ap) * (b - eps) + (a - eps) * (bp - eps)) ≤ 0 := by grind
  have hfinal : (eps - ap) * (b - eps) + (a - eps) * (bp - eps) ≤ 0 := by
    by_cases hle : (eps - ap) * (b - eps) + (a - eps) * (bp - eps) ≤ 0
    · exact hle
    · have hpos : 0 < (eps - ap) * (b - eps) + (a - eps) * (bp - eps) := by grind
      have hmul := Int.mul_pos hC_pos hpos
      grind
  grind

/-- Termwise comparison of three deviation sums. -/
theorem thm14_one_sided_expost_ce_hierarchy
    (u1_cur u1_const u1_swap br1 : Nat → Int) (T : Nat)
    (hconst : ∀ t, u1_const t ≤ br1 t)
    (hswap  : ∀ t, u1_swap t ≤ br1 t) :
    sumFn (fun t => u1_const t - u1_cur t) T ≤ sumFn (fun t => br1 t - u1_cur t) T ∧
      sumFn (fun t => u1_swap t - u1_cur t) T ≤ sumFn (fun t => br1 t - u1_cur t) T := by
  induction T with
  | zero => simp [sumFn]
  | succ n ih =>
    simp [sumFn]
    have hc := hconst n
    have hs := hswap n
    exact ⟨by grind, by grind⟩

/-- Payoff matrix U1 (scaled by 4) of the 4x2 exact CCE-vs-CE separation game:
    row 0 = (2, 1), row 1 = (1, 2), row 2 = (4, 0), row 3 = (0, 4). -/
def sepU1 (x y : Nat) : Int :=
  match x, y with
  | 0, 0 => 2 | 0, 1 => 1
  | 1, 0 => 1 | 1, 1 => 2
  | 2, 0 => 4 | 2, 1 => 0
  | 3, 0 => 0 | 3, 1 => 4
  | _, _ => 0

/-- The 4x2 payoff table: constant deviations gain at most 0, one swap gains 4 (scale 8). -/
theorem thm15_four_by_two_exact_cce_vs_ce_separation (z : Nat) (hz : z < 4) :
    (sepU1 z 0 + sepU1 z 1) - (sepU1 0 0 + sepU1 1 1) ≤ 0 ∧
      (sepU1 2 0 + sepU1 3 1) - (sepU1 0 0 + sepU1 1 1) = 4 := by
  have hcases : z = 0 ∨ z = 1 ∨ z = 2 ∨ z = 3 := by grind
  rcases hcases with rfl | rfl | rfl | rfl <;> decide

/-- Numeral form of the mixture example, with the gaps of the first distribution assumed. -/
theorem thm16_mixture_numerals (eps16 : Int) (z : Nat)
    (heps_lo : 0 < eps16) (heps_hi : eps16 < 4) (hz : z < 4) :
    let cce_nu_p := (sepU1 z 0 + sepU1 z 1) - (sepU1 0 0 + sepU1 1 1)
    let ce_nu_p  := (sepU1 2 0 + sepU1 3 1) - (sepU1 0 0 + sepU1 1 1)
    (eps16 + cce_nu_p ≤ eps16) ∧
      (-eps16 ≤ 0) ∧
      (eps16 + ce_nu_p = eps16 + 4 ∧ eps16 < eps16 + ce_nu_p) := by
  have _ : 0 < eps16 := heps_lo
  have _ : eps16 < 4 := heps_hi
  have ⟨hcce, hce⟩ := thm15_four_by_two_exact_cce_vs_ce_separation z hz
  refine ⟨by grind, by grind, by grind, by grind⟩

#print axioms thm01_pentagon_area_exact_identity
#print axioms thm02_pentagon_sos_amgm_lower_bound
#print axioms thm03_strict_upper_bound
#print axioms thm04_below_four_over_r_plus_two
#print axioms thm05_single_shift
#print axioms thm06_symmetrization_min_concavity
#print axioms thm07_pentagon_telescoping_identity
#print axioms thm08_tower_composition_exact
#print axioms thm09_tower_height_bound
#print axioms thm10_threshold_payoff
#print axioms thm11_weighted_cce_exact_telescoping
#print axioms thm12_step_size_square
#print axioms thm13_generalized_cce_mixing_arbitrary_ratio
#print axioms thm14_one_sided_expost_ce_hierarchy
#print axioms thm15_four_by_two_exact_cce_vs_ce_separation
#print axioms thm16_mixture_numerals

end SparseEqLemmas
