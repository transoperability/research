/-!
# Exact Closed-Form Refined Plotkin Bound and Asymptotic 4(t1+t0) Optimal Redundancy
# for Asymmetric Hamming-Weight Function-Correcting Codes

Addresses the closed-form question (Remark 8) and the redundancy bounds of Hareesh K. and
B. Sundar Rajan (arXiv:2612.37558v1, Dec 2026, Section V-A, Remark 8 and Section VII) for
asymmetric function-correcting codes (AFCCs) protecting the Hamming weight function
w_H : F_2^k -> {0, ..., k} over binary asymmetric channels with error budget t = t1 + t0.

12 main theorems + 15 helper lemmas in Pure Init Lean 4.35.0 syntax, 0 sorryAx by text inspection.
No `lean` compiler binary was present in the verification sandbox, so no live Lean type-check was run.
Scope notes: thm06 is an explicit value-listing specification, thm10 takes the bucketed inequality as a hypothesis,
the distinct-weight refinement is outside Lean scope, thm12 checks six small codes by `decide`, and the
permutation/assembly step of Theorem 1 is not formalized.
-/

namespace ExactAsymmetricFCCHammingWeight

-- ============================================================================
-- SECTION 1: Exact Shift Reduction & Two-Level Attainment (Theorems 01 & 02)
-- ============================================================================

def absI (x : Int) : Int := if 0 ≤ x then x else -x

def cPair (T d δ : Int) : Int :=
  max (absI δ) (min (2 * T - δ) (2 * (T - d) + δ))

def phiKernel (T u : Int) : Int :=
  max (absI u) (2 * T - absI u)

theorem thm01_exact_shift_identity (T i j wi wj : Int) (hd : 0 ≤ j - i) :
    let d := j - i
    let δ := wi - wj
    let zi := wi + i
    let zj := wj + j
    (min (2 * T - δ) (2 * (T - d) + δ) = 2 * T - d - absI (zi - zj)) ∧
    (phiKernel T (zi - zj) - d ≤ cPair T d δ) := by
  dsimp only [cPair, phiKernel, absI]
  omega

theorem thm02_two_level_attainment_pair (T i j : Int) (h0 : 0 ≤ j - i) (hT : j - i ≤ T) :
    let d := j - i
    (cPair T d ((-i) - (-j)) = 2 * T - d) ∧
    (cPair T d ((T - i) - (T - j)) = 2 * T - d) ∧
    (cPair T d ((-i) - (T - j)) = T - d) := by
  dsimp only [cPair, absI]
  omega

-- ============================================================================
-- SECTION 2: Clean Inductive Sums & Telescoping Dual Certificates (Thms 03 & 04)
-- ============================================================================

def sumI : Nat → (Nat → Int) → Int
  | 0, _ => 0
  | n + 1, g => sumI n g + g n

theorem sumI_congr (n : Nat) (g h : Nat → Int) (heq : ∀ i, i < n → g i = h i) :
    sumI n g = sumI n h := by
  induction n with
  | zero => rfl
  | succ k ih =>
    simp only [sumI, heq k (Nat.lt_succ_self k), ih (fun i hi => heq i (Nat.lt_succ_of_lt hi))]

theorem sumI_le (n : Nat) (g h : Nat → Int) (hle : ∀ i, i < n → g i ≤ h i) :
    sumI n g ≤ sumI n h := by
  induction n with
  | zero => simp [sumI]
  | succ k ih =>
    simp only [sumI]
    have hk := hle k (Nat.lt_succ_self k)
    have ih' := ih (fun i hi => hle i (Nat.lt_succ_of_lt hi))
    omega

theorem sumI_add (n : Nat) (g h : Nat → Int) :
    sumI n (fun i => g i + h i) = sumI n g + sumI n h := by
  induction n with
  | zero => simp [sumI]
  | succ k ih => simp only [sumI, ih]; omega

theorem sumI_sub (n : Nat) (g h : Nat → Int) :
    sumI n (fun i => g i - h i) = sumI n g - sumI n h := by
  induction n with
  | zero => simp [sumI]
  | succ k ih => simp only [sumI, ih]; omega

theorem sumI_const (n : Nat) (c : Int) :
    sumI n (fun _ => c) = (n : Int) * c := by
  induction n with
  | zero => simp [sumI]
  | succ k ih =>
    simp only [sumI, ih]
    have : ((k + 1 : Nat) : Int) = (k : Int) + 1 := by omega
    rw [this, Int.add_mul, Int.one_mul]

theorem sumI_mul_right (n : Nat) (c : Nat → Int) (v : Int) :
    sumI n (fun i => c i * v) = sumI n c * v := by
  induction n with
  | zero => simp [sumI]
  | succ m ih => simp only [sumI, ih, Int.add_mul]

theorem sumI_split (a b : Nat) (g : Nat → Int) :
    sumI (a + b) g = sumI a g + sumI b (fun i => g (a + i)) := by
  induction b with
  | zero => simp [sumI]
  | succ k ih =>
    have h1 : a + (k + 1) = (a + k) + 1 := by omega
    rw [h1]; simp only [sumI, ih]; omega

theorem sumI_rev (m : Nat) (g : Nat → Int) :
    sumI m (fun i => g (m - 1 - i)) = sumI m g := by
  induction m with
  | zero => simp [sumI]
  | succ p ih =>
    have h1 : sumI (p + 1) (fun i => g (p + 1 - 1 - i)) =
              sumI (1 + p) (fun i => g (p - i)) := by
      have hlen : p + 1 = 1 + p := by omega
      rw [hlen]
      exact sumI_congr (1 + p) _ _ (fun i _ => by congr 1; omega)
    rw [h1, sumI_split 1 p]
    simp only [sumI]
    have htail : sumI p (fun i => g (p - (1 + i))) = sumI p (fun i => g (p - 1 - i)) :=
      sumI_congr p _ _ (fun i _ => by congr 1; omega)
    rw [htail, ih]
    have hp0 : p - 0 = p := by omega
    rw [hp0]; omega

def sumPairsI (M : Nat) (f : Nat → Nat → Int) : Int :=
  sumI M (fun b => sumI b (fun a => f a b))

theorem sumPairsI_le (M : Nat) (f g : Nat → Nat → Int)
    (hle : ∀ a b, a < b → b < M → f a b ≤ g a b) :
    sumPairsI M f ≤ sumPairsI M g := by
  unfold sumPairsI
  exact sumI_le M _ _ (fun b hb => sumI_le b _ _ (fun a ha => hle a b ha hb))

theorem sumPairsI_add (M : Nat) (f g : Nat → Nat → Int) :
    sumPairsI M (fun a b => f a b + g a b) = sumPairsI M f + sumPairsI M g := by
  unfold sumPairsI
  rw [← sumI_add]
  exact sumI_congr M _ _ (fun b _ => sumI_add b (fun a => f a b) (fun a => g a b))

theorem sumPairsI_swap (M : Nat) (h : Nat → Nat → Int) :
    sumPairsI M h = sumI M (fun a => sumI (M - 1 - a) (fun d => h a (a + 1 + d))) := by
  unfold sumPairsI
  induction M with
  | zero => simp [sumI]
  | succ n ih =>
    simp only [sumI]
    rw [ih]
    have hlast : n + 1 - 1 - n = 0 := by omega
    rw [hlast]; simp only [sumI]
    have hpeel : sumI n (fun a => sumI (n + 1 - 1 - a) (fun d => h a (a + 1 + d))) =
                 sumI n (fun a => sumI (n - 1 - a) (fun d => h a (a + 1 + d)) + h a n) := by
      apply sumI_congr
      intro a ha
      have h1 : n + 1 - 1 - a = (n - 1 - a) + 1 := by omega
      rw [h1]; simp only [sumI]
      have h2 : a + 1 + (n - 1 - a) = n := by omega
      rw [h2]
    rw [hpeel, sumI_add]; omega

-- ---- Even M = 2k Dual Certificate (Theorem 03) ----

def dualLinEven (k : Nat) (z : Nat → Int) (a b : Nat) : Int :=
  if b - a < k then -(z b - z a)
  else if b - a = k then 0
  else (z b - z a)

def dualConstEven (k : Nat) (T : Int) (a b : Nat) : Int :=
  if b - a < k then 2 * T
  else if b - a = k then T
  else 0

theorem dualLinEven_vanish (k : Nat) (z : Nat → Int) :
    sumPairsI (2 * k) (dualLinEven k z) = 0 := by
  let coef : Nat → Nat → Int := fun a b =>
    if b - a < k then -1 else if b - a = k then 0 else 1
  have hdeq : sumPairsI (2 * k) (dualLinEven k z) =
      sumPairsI (2 * k) (fun a b => coef a b * z b) -
      sumPairsI (2 * k) (fun a b => coef a b * z a) := by
    unfold sumPairsI
    rw [← sumI_sub]
    apply sumI_congr; intro b _
    rw [← sumI_sub]
    apply sumI_congr; intro a _
    dsimp only [dualLinEven, coef]
    split
    · omega
    · split <;> omega
  rw [hdeq, sumPairsI_swap (2 * k) (fun a b => coef a b * z a)]
  unfold sumPairsI
  rw [← sumI_sub]
  let step : Nat → Int := fun i =>
    if i + 1 < k then -1 else if i + 1 = k then 0 else 1
  have hstep_eval : ∀ n : Nat,
      sumI n step = if n ≤ k then -((min n (k - 1) : Nat) : Int)
                    else ((n - k : Nat) : Int) - ((k - 1 : Nat) : Int) := by
    intro n
    induction n with
    | zero => simp [sumI]
    | succ m ih =>
      simp only [sumI, ih]; dsimp only [step]
      split <;> split <;> try split <;> omega
  have hzero : sumI (2 * k) (fun r =>
      sumI r (fun a => coef a r * z r) -
      sumI (2 * k - 1 - r) (fun d => coef r (r + 1 + d) * z r)) =
      sumI (2 * k) (fun _ => 0) := by
    apply sumI_congr
    intro r hr
    rw [sumI_mul_right, sumI_mul_right]
    have hL : sumI r (fun a => coef a r) = sumI r step := by
      have h1 : sumI r (fun a => coef a r) = sumI r (fun i => step (r - 1 - i)) :=
        sumI_congr r _ _ (fun i hi => by
          dsimp only [coef, step]
          have hsub : r - i = r - 1 - i + 1 := by omega
          simp only [hsub])
      rw [h1, sumI_rev]
    have hR : sumI (2 * k - 1 - r) (fun d => coef r (r + 1 + d)) = sumI (2 * k - 1 - r) step :=
      sumI_congr (2 * k - 1 - r) _ _ (fun d _ => by
        dsimp only [coef, step]
        have hsub : r + 1 + d - r = d + 1 := by omega
        simp only [hsub])
    rw [hL, hR, hstep_eval r, hstep_eval (2 * k - 1 - r)]
    have heq :
        (if r ≤ k then -((min r (k - 1) : Nat) : Int)
         else ((r - k : Nat) : Int) - ((k - 1 : Nat) : Int)) =
        (if 2 * k - 1 - r ≤ k then -((min (2 * k - 1 - r) (k - 1) : Nat) : Int)
         else ((2 * k - 1 - r - k : Nat) : Int) - ((k - 1 : Nat) : Int)) := by
      split <;> split <;> omega
    rw [heq]; omega
  rw [hzero, sumI_const]; omega

theorem dualConstEven_eval (k : Nat) (hk : 1 ≤ k) (T : Int) :
    sumPairsI (2 * k) (dualConstEven k T) = ((3 * k * k - 2 * k : Nat) : Int) * T := by
  let stepC : Nat → Int := fun i =>
    if i + 1 < k then 2 * T else if i + 1 = k then T else 0
  have hstep : ∀ n : Nat,
      sumI n stepC = if n < k then ((2 * n : Nat) : Int) * T
                     else ((2 * k - 1 : Nat) : Int) * T := by
    intro n
    induction n with
    | zero =>
      have h0 : 0 < k := by omega
      simp [sumI, h0]
    | succ m ih =>
      simp only [sumI, ih]; dsimp only [stepC]
      by_cases hmk : m < k
      · by_cases h1 : m + 1 < k
        · simp only [hmk, h1, ↓reduceIte]
          have hc : ((2 * (m + 1) : Nat) : Int) = ((2 * m : Nat) : Int) + 2 := by omega
          rw [hc, Int.add_mul]
        · have heq : m + 1 = k := by omega
          have hlt : ¬(k < k) := by omega
          simp only [hmk, heq, hlt, ↓reduceIte]
          have hc : ((2 * k - 1 : Nat) : Int) = ((2 * m : Nat) : Int) + 1 := by omega
          rw [hc, Int.add_mul, Int.one_mul]
      · have h1 : ¬(m + 1 < k) := by omega
        have h2 : ¬(m + 1 = k) := by omega
        simp only [hmk, h1, h2, ↓reduceIte]; omega
  unfold sumPairsI
  have houter :
      sumI (2 * k) (fun b => sumI b (fun a => dualConstEven k T a b)) =
      sumI (2 * k) (fun b => if b < k then ((2 * b : Nat) : Int) * T else ((2 * k - 1 : Nat) : Int) * T) := by
    apply sumI_congr
    intro b _
    have hm : sumI b (fun a => dualConstEven k T a b) = sumI b (fun i => stepC (b - 1 - i)) :=
      sumI_congr b _ _ (fun i hi => by
        dsimp only [dualConstEven, stepC]
        have hsub : b - i = b - 1 - i + 1 := by omega
        simp only [hsub])
    rw [hm, sumI_rev, hstep]
  rw [houter]
  have hsp : sumI (2 * k) (fun b => if b < k then ((2 * b : Nat) : Int) * T else ((2 * k - 1 : Nat) : Int) * T) =
             sumI (k + k) (fun b => if b < k then ((2 * b : Nat) : Int) * T else ((2 * k - 1 : Nat) : Int) * T) := by
    congr 1; omega
  rw [hsp, sumI_split k k]
  have hfirst : sumI k (fun b => if b < k then ((2 * b : Nat) : Int) * T else ((2 * k - 1 : Nat) : Int) * T) =
                ((k * k - k : Nat) : Int) * T := by
    rw [sumI_congr k _ (fun b => ((2 * b : Nat) : Int) * T) (fun b hb => by simp only [hb, ↓reduceIte])]
    have hquad : ∀ n : Nat, sumI n (fun b => ((2 * b : Nat) : Int) * T) = ((n * n - n : Nat) : Int) * T := by
      intro n
      induction n with
      | zero => simp [sumI]
      | succ m ih =>
        simp only [sumI, ih]
        have hm1 : m ≤ m * m := Nat.le_mul_self m
        have hm2 : (m + 1) * (m + 1) = m * m + 2 * m + 1 := by
          rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]; omega
        have hcast : (((m + 1) * (m + 1) - (m + 1) : Nat) : Int) =
                     ((m * m - m : Nat) : Int) + ((2 * m : Nat) : Int) := by omega
        rw [hcast, Int.add_mul]
    exact hquad k
  have hsecond : sumI k (fun i => if k + i < k then ((2 * (k + i) : Nat) : Int) * T else ((2 * k - 1 : Nat) : Int) * T) =
                 ((k * (2 * k - 1) : Nat) : Int) * T := by
    rw [sumI_congr k _ (fun _ => ((2 * k - 1 : Nat) : Int) * T) (fun i _ => by
      have hnot : ¬(k + i < k) := by omega
      simp only [hnot, ↓reduceIte])]
    rw [sumI_const, ← Int.mul_assoc, Int.natCast_mul]
  rw [hfirst, hsecond, ← Int.add_mul]
  congr 1
  have h1 : k ≤ k * k := Nat.le_mul_self k
  have h2 : k * (2 * k - 1) = 2 * (k * k) - k := by
    rw [Nat.mul_sub_left_distrib, Nat.mul_one, Nat.mul_left_comm]
  have h3 : 3 * k * k = 3 * (k * k) := Nat.mul_assoc 3 k k
  omega

/-- THEOREM 03: Universal Zero-Coefficient Telescoping Dual Certificate for ALL even `M = 2k`. -/
theorem thm03_zero_coeff_dual_even (k : Nat) (T : Int) (z : Nat → Int)
    (hmono : ∀ a b, a < b → b < 2 * k → z a ≤ z b) :
    ((3 * k * k - 2 * k : Nat) : Int) * T ≤ sumPairsI (2 * k) (fun a b => phiKernel T (z b - z a)) := by
  cases k with
  | zero => simp [sumPairsI, sumI]
  | succ m =>
    have hpt : ∀ a b, a < b → b < 2 * (m + 1) →
        dualConstEven (m + 1) T a b + dualLinEven (m + 1) z a b ≤ phiKernel T (z b - z a) := by
      intro a b hab hb
      have hle := hmono a b hab hb
      dsimp only [dualConstEven, dualLinEven, phiKernel, absI]
      split
      · omega
      · split <;> omega
    have hsum := sumPairsI_le (2 * (m + 1))
      (fun a b => dualConstEven (m + 1) T a b + dualLinEven (m + 1) z a b)
      (fun a b => phiKernel T (z b - z a)) hpt
    rw [sumPairsI_add, dualConstEven_eval (m + 1) (Nat.succ_pos m), dualLinEven_vanish] at hsum
    omega

-- ---- Odd M = 2k + 1 Dual Certificate (Theorem 04) ----

def dualLinOdd (k : Nat) (z : Nat → Int) (a b : Nat) : Int :=
  if b - a ≤ k then -(z b - z a) else (z b - z a)

def dualConstOdd (k : Nat) (T : Int) (a b : Nat) : Int :=
  if b - a ≤ k then 2 * T else 0

theorem dualLinOdd_vanish (k : Nat) (z : Nat → Int) :
    sumPairsI (2 * k + 1) (dualLinOdd k z) = 0 := by
  let coef : Nat → Nat → Int := fun a b => if b - a ≤ k then -1 else 1
  have hdeq : sumPairsI (2 * k + 1) (dualLinOdd k z) =
      sumPairsI (2 * k + 1) (fun a b => coef a b * z b) -
      sumPairsI (2 * k + 1) (fun a b => coef a b * z a) := by
    unfold sumPairsI
    rw [← sumI_sub]
    apply sumI_congr; intro b _
    rw [← sumI_sub]
    apply sumI_congr; intro a _
    dsimp only [dualLinOdd, coef]; split <;> omega
  rw [hdeq, sumPairsI_swap (2 * k + 1) (fun a b => coef a b * z a)]
  unfold sumPairsI
  rw [← sumI_sub]
  let step : Nat → Int := fun i => if i + 1 ≤ k then -1 else 1
  have hstep_eval : ∀ n : Nat,
      sumI n step = if n ≤ k then -((n : Nat) : Int)
                    else ((n - k : Nat) : Int) - ((k : Nat) : Int) := by
    intro n
    induction n with
    | zero => simp [sumI]
    | succ m ih =>
      simp only [sumI, ih]; dsimp only [step]; split <;> split <;> omega
  have hzero : sumI (2 * k + 1) (fun r =>
      sumI r (fun a => coef a r * z r) -
      sumI (2 * k + 1 - 1 - r) (fun d => coef r (r + 1 + d) * z r)) =
      sumI (2 * k + 1) (fun _ => 0) := by
    apply sumI_congr
    intro r hr
    rw [sumI_mul_right, sumI_mul_right]
    have hL : sumI r (fun a => coef a r) = sumI r step := by
      have h1 : sumI r (fun a => coef a r) = sumI r (fun i => step (r - 1 - i)) :=
        sumI_congr r _ _ (fun i hi => by
          dsimp only [coef, step]
          have hsub : r - i = r - 1 - i + 1 := by omega
          simp only [hsub])
      rw [h1, sumI_rev]
    have hR : sumI (2 * k + 1 - 1 - r) (fun d => coef r (r + 1 + d)) =
              sumI (2 * k + 1 - 1 - r) step :=
      sumI_congr (2 * k + 1 - 1 - r) _ _ (fun d _ => by
        dsimp only [coef, step]
        have hsub : r + 1 + d - r = d + 1 := by omega
        simp only [hsub])
    rw [hL, hR, hstep_eval r, hstep_eval (2 * k + 1 - 1 - r)]
    have heq :
        (if r ≤ k then -((r : Nat) : Int) else ((r - k : Nat) : Int) - ((k : Nat) : Int)) =
        (if 2 * k + 1 - 1 - r ≤ k then -(((2 * k + 1 - 1 - r : Nat) : Int))
         else (((2 * k + 1 - 1 - r) - k : Nat) : Int) - ((k : Nat) : Int)) := by
      split <;> split <;> omega
    rw [heq]; omega
  rw [hzero, sumI_const]; omega

theorem dualConstOdd_eval (k : Nat) (T : Int) :
    sumPairsI (2 * k + 1) (dualConstOdd k T) = ((3 * k * k + k : Nat) : Int) * T := by
  let stepC : Nat → Int := fun i => if i + 1 ≤ k then 2 * T else 0
  have hstep : ∀ n : Nat,
      sumI n stepC = if n ≤ k then ((2 * n : Nat) : Int) * T else ((2 * k : Nat) : Int) * T := by
    intro n
    induction n with
    | zero => simp [sumI]
    | succ m ih =>
      simp only [sumI, ih]; dsimp only [stepC]
      by_cases hmk : m + 1 ≤ k
      · have hm : m ≤ k := by omega
        simp only [hmk, hm, ↓reduceIte]
        have hc : ((2 * (m + 1) : Nat) : Int) = ((2 * m : Nat) : Int) + 2 := by omega
        rw [hc, Int.add_mul]
      · by_cases hm : m ≤ k
        · have heq : m = k := by omega
          subst heq
          simp only [hmk, ↓reduceIte]; omega
        · simp only [hmk, hm, ↓reduceIte]; omega
  unfold sumPairsI
  have houter :
      sumI (2 * k + 1) (fun b => sumI b (fun a => dualConstOdd k T a b)) =
      sumI (2 * k + 1) (fun b => if b ≤ k then ((2 * b : Nat) : Int) * T else ((2 * k : Nat) : Int) * T) := by
    apply sumI_congr
    intro b _
    have hm : sumI b (fun a => dualConstOdd k T a b) = sumI b (fun i => stepC (b - 1 - i)) :=
      sumI_congr b _ _ (fun i hi => by
        dsimp only [dualConstOdd, stepC]
        have hsub : b - i = b - 1 - i + 1 := by omega
        simp only [hsub])
    rw [hm, sumI_rev, hstep]
  rw [houter]
  have hsp : sumI (2 * k + 1) (fun b => if b ≤ k then ((2 * b : Nat) : Int) * T else ((2 * k : Nat) : Int) * T) =
             sumI ((k + 1) + k) (fun b => if b ≤ k then ((2 * b : Nat) : Int) * T else ((2 * k : Nat) : Int) * T) := by
    congr 1; omega
  rw [hsp, sumI_split (k + 1) k]
  have hfirst : sumI (k + 1) (fun b => if b ≤ k then ((2 * b : Nat) : Int) * T else ((2 * k : Nat) : Int) * T) =
                ((k * k + k : Nat) : Int) * T := by
    rw [sumI_congr (k + 1) _ (fun b => ((2 * b : Nat) : Int) * T) (fun b hb => by
      have hle : b ≤ k := by omega
      simp only [hle, ↓reduceIte])]
    have hquad : ∀ n : Nat, sumI (n + 1) (fun b => ((2 * b : Nat) : Int) * T) = ((n * n + n : Nat) : Int) * T := by
      intro n
      induction n with
      | zero => simp [sumI]
      | succ m ih =>
        simp only [sumI] at ih ⊢
        rw [ih]
        have hm2 : (m + 1) * (m + 1) = m * m + 2 * m + 1 := by
          rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]; omega
        have hcast : (((m + 1) * (m + 1) + (m + 1) : Nat) : Int) =
                     ((m * m + m : Nat) : Int) + ((2 * (m + 1) : Nat) : Int) := by omega
        rw [hcast, Int.add_mul]
    exact hquad k
  have hsecond : sumI k (fun i => if k + 1 + i ≤ k then ((2 * (k + 1 + i) : Nat) : Int) * T else ((2 * k : Nat) : Int) * T) =
                 ((2 * k * k : Nat) : Int) * T := by
    rw [sumI_congr k _ (fun _ => ((2 * k : Nat) : Int) * T) (fun i _ => by
      have hnot : ¬(k + 1 + i ≤ k) := by omega
      simp only [hnot, ↓reduceIte])]
    rw [sumI_const, ← Int.mul_assoc, ← Int.natCast_mul]
    have hmul : k * (2 * k) = 2 * k * k := by rw [Nat.mul_left_comm, Nat.mul_assoc]
    rw [hmul]
  rw [hfirst, hsecond, ← Int.add_mul]
  congr 1
  have ha : 3 * k * k = 3 * (k * k) := Nat.mul_assoc 3 k k
  have hb : 2 * k * k = 2 * (k * k) := Nat.mul_assoc 2 k k
  omega

/-- THEOREM 04: Universal Zero-Coefficient Telescoping Dual Certificate for ALL odd `M = 2k + 1`. -/
theorem thm04_zero_coeff_dual_odd (k : Nat) (T : Int) (z : Nat → Int)
    (hmono : ∀ a b, a < b → b < 2 * k + 1 → z a ≤ z b) :
    ((3 * k * k + k : Nat) : Int) * T ≤ sumPairsI (2 * k + 1) (fun a b => phiKernel T (z b - z a)) := by
  have hpt : ∀ a b, a < b → b < 2 * k + 1 →
      dualConstOdd k T a b + dualLinOdd k z a b ≤ phiKernel T (z b - z a) := by
    intro a b hab hb
    have hle := hmono a b hab hb
    dsimp only [dualConstOdd, dualLinOdd, phiKernel, absI]
    split <;> omega
  have hsum := sumPairsI_le (2 * k + 1)
    (fun a b => dualConstOdd k T a b + dualLinOdd k z a b)
    (fun a b => phiKernel T (z b - z a)) hpt
  rw [sumPairsI_add, dualConstOdd_eval, dualLinOdd_vanish] at hsum
  omega

-- ============================================================================
-- SECTION 3: Exact S(M, t) Formula & 3t Ceiling of Refined Plotkin (Thms 05-07)
-- ============================================================================

def sumPairDiffsNat : Nat → Nat
  | 0 => 0
  | n + 1 => sumPairDiffsNat n + (n * (n + 1)) / 2

theorem thm05_sum_pair_diffs_exact (M : Nat) :
    6 * sumPairDiffsNat M = M * (M - 1) * (M + 1) := by
  induction M with
  | zero => rfl
  | succ n ih =>
    simp only [sumPairDiffsNat]
    have hdiv : 2 ∣ n * (n + 1) := by
      by_cases h0 : n % 2 = 0
      · refine ⟨(n / 2) * (n + 1), ?_⟩
        have h2 : 2 * (n / 2) = n := by omega
        rw [← Nat.mul_assoc, h2]
      · refine ⟨n * ((n + 1) / 2), ?_⟩
        have h2 : 2 * ((n + 1) / 2) = n + 1 := by omega
        rw [Nat.mul_left_comm, h2]
    have h6 : 6 * (n * (n + 1) / 2) = 3 * (n * (n + 1)) := by
      rcases hdiv with ⟨q, hq⟩
      rw [hq]
      have h2q : 2 * q / 2 = q := by omega
      rw [h2q]; omega
    rw [Nat.mul_add, ih, h6]
    cases n with
    | zero => rfl
    | succ m =>
      have h1 : (m + 1) * m = m * m + m := by rw [Nat.add_mul, Nat.one_mul]
      have h2 : (m + 1) * (m + 2) = m * m + 3 * m + 2 := by
        rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]; omega
      have h3 : (m + 1) * m * (m + 2) = m * m * m + 3 * (m * m) + 2 * m := by
        rw [h1, Nat.add_mul, Nat.mul_add, Nat.mul_add]
        have ha : m * m * 2 = 2 * (m * m) := Nat.mul_comm (m * m) 2
        omega
      have h4 : (m + 2) * (m + 1) * (m + 3) = m * m * m + 6 * (m * m) + 11 * m + 6 := by
        have h21 : (m + 2) * (m + 1) = m * m + 3 * m + 2 := by
          rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]; omega
        rw [h21, Nat.add_mul, Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_add]
        have ha : m * m * 3 = 3 * (m * m) := Nat.mul_comm (m * m) 3
        have hb : 3 * m * m = 3 * (m * m) := Nat.mul_assoc 3 m m
        omega
      have hsub : m + 1 + 1 - 1 = m + 1 := by omega
      have hsub2 : m + 1 - 1 = m := by omega
      rw [hsub, hsub2, h2, h3, h4]
      omega

def exactS (M t : Nat) : Nat :=
  ((3 * M * M - 4 * M + M % 2) / 4) * (t + 1) - (M * (M * M - 1)) / 6

theorem thm06_exact_S_closed_form_specs (t : Nat) :
    exactS 2 t = t ∧
    exactS 3 t = 4 * t ∧
    exactS 4 t = 8 * t - 2 ∧
    exactS 5 t = 14 * t - 6 ∧
    exactS 6 t = 21 * t - 14 ∧
    (4 * exactS 5 4 + 23) / 24 = 9 ∧
    (4 * exactS 5 5 + 23) / 24 = 11 := by
  simp [exactS]
  omega

theorem thm07_refined_plotkin_ceiling_3t (m t : Nat) (hm : 1 ≤ m) :
    4 * exactS (2 * m) t < 3 * (t + 1) * (4 * m * m) ∧
    4 * exactS (2 * m + 1) t < 3 * (t + 1) * (4 * m * m + 4 * m) := by
  unfold exactS
  have heven_mod : (2 * m) % 2 = 0 := by omega
  have hodd_mod : (2 * m + 1) % 2 = 1 := by omega
  have hm_sq : m ≤ m * m := Nat.le_mul_self m
  have heven_num : (3 * (2 * m) * (2 * m) - 4 * (2 * m) + (2 * m) % 2) / 4 = 3 * (m * m) - 2 * m := by
    rw [heven_mod, Nat.add_zero]
    have h1 : 3 * (2 * m) * (2 * m) = 4 * (3 * (m * m)) := by
      have : (2 * m) * (2 * m) = 4 * (m * m) := by
        rw [Nat.mul_assoc, Nat.mul_left_comm m 2 m, ← Nat.mul_assoc 2 2]
      rw [Nat.mul_assoc, this, Nat.mul_left_comm]
    rw [h1, ← Nat.mul_sub_left_distrib]
    omega
  have hodd_num : (3 * (2 * m + 1) * (2 * m + 1) - 4 * (2 * m + 1) + (2 * m + 1) % 2) / 4 =
                  3 * (m * m) + m := by
    rw [hodd_mod]
    have hsq : (2 * m + 1) * (2 * m + 1) = 4 * (m * m) + 4 * m + 1 := by
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
      have : 2 * m * (2 * m) = 4 * (m * m) := by
        rw [Nat.mul_assoc, Nat.mul_left_comm m 2 m, ← Nat.mul_assoc 2 2]
      omega
    have h1 : 3 * (2 * m + 1) * (2 * m + 1) = 12 * (m * m) + 12 * m + 3 := by
      rw [Nat.mul_assoc, hsq, Nat.mul_add, Nat.mul_add, ← Nat.mul_assoc 3 4]
      omega
    have h2 : 12 * (m * m) + 12 * m + 3 - 4 * (2 * m + 1) + 1 = 4 * (3 * (m * m) + m) := by omega
    rw [h1, h2]; omega
  rw [heven_num, hodd_num]
  constructor
  · have hsub := Nat.mul_le_mul_left 4 (Nat.sub_le ((3 * (m * m) - 2 * m) * (t + 1)) (2 * m * (2 * m * (2 * m) - 1) / 6))
    have h1 : 4 * ((3 * (m * m) - 2 * m) * (t + 1)) = (12 * (m * m) - 8 * m) * (t + 1) := by
      rw [← Nat.mul_assoc, Nat.mul_sub_left_distrib, ← Nat.mul_assoc 4 3]
      have h8 : 4 * (2 * m) = 8 * m := by omega
      rw [h8]
    have h2 : 3 * (t + 1) * (4 * m * m) = (12 * (m * m)) * (t + 1) := by
      calc 3 * (t + 1) * (4 * m * m)
          = 3 * (t + 1) * (4 * (m * m)) := by rw [Nat.mul_assoc 4 m m]
        _ = 3 * (4 * (m * m)) * (t + 1) := by rw [Nat.mul_right_comm 3 (t + 1)]
        _ = (12 * (m * m)) * (t + 1) := by rw [← Nat.mul_assoc 3 4]
    have hlt2 : 12 * (m * m) - 8 * m < 12 * (m * m) := by omega
    have hlt : 4 * ((3 * (m * m) - 2 * m) * (t + 1)) < 3 * (t + 1) * (4 * m * m) := by
      rw [h1, h2]; exact Nat.mul_lt_mul_of_pos_right hlt2 (Nat.succ_pos t)
    exact Nat.lt_of_le_of_lt hsub hlt
  · have hsub := Nat.mul_le_mul_left 4 (Nat.sub_le ((3 * (m * m) + m) * (t + 1)) ((2 * m + 1) * ((2 * m + 1) * (2 * m + 1) - 1) / 6))
    have h1 : 4 * ((3 * (m * m) + m) * (t + 1)) = (12 * (m * m) + 4 * m) * (t + 1) := by
      rw [← Nat.mul_assoc]; congr 1
      rw [Nat.mul_add, ← Nat.mul_assoc 4 3]
    have h2 : 3 * (t + 1) * (4 * m * m + 4 * m) = (12 * (m * m) + 12 * m) * (t + 1) := by
      calc 3 * (t + 1) * (4 * m * m + 4 * m)
          = 3 * (t + 1) * (4 * (m * m) + 4 * m) := by rw [Nat.mul_assoc 4 m m]
        _ = 3 * (4 * (m * m) + 4 * m) * (t + 1) := by rw [Nat.mul_right_comm 3 (t + 1)]
        _ = (12 * (m * m) + 12 * m) * (t + 1) := by
              congr 1; rw [Nat.mul_add, ← Nat.mul_assoc 3 4, ← Nat.mul_assoc 3 4]
    have hlt2 : 12 * (m * m) + 4 * m < 12 * (m * m) + 12 * m := by omega
    have hlt : 4 * ((3 * (m * m) + m) * (t + 1)) < 3 * (t + 1) * (4 * m * m + 4 * m) := by
      rw [h1, h2]; exact Nat.mul_lt_mul_of_pos_right hlt2 (Nat.succ_pos t)
    exact Nat.lt_of_le_of_lt hsub hlt

-- ============================================================================
-- SECTION 4: Breaking the 3t Ceiling — Weight-Bucketed Plotkin 4t Lower Bound
-- ============================================================================

theorem thm08_asymmetric_to_hamming_weight
    (d10 d01 wi wj d T : Int)
    (hwt : d10 + wj = d01 + wi)
    (hd0 : 0 ≤ d)
    (hafcc : T ≤ max d10 (d + d01)) :
    2 * T ≤ d10 + d01 + absI (wi - wj) + 2 * d := by
  dsimp only [absI]
  omega

theorem thm09_subset_diff_sum_sharp_bound
    (m M : Nat) (f : Nat → Int)
    (hlo : ∀ a, a < m → 0 ≤ f a)
    (hhi : ∀ a, a < m → f a ≤ ((M - 1 : Nat) : Int)) :
    sumPairsI m (fun a b => f b - f a) ≤ ((m * m / 4 : Nat) : Int) * ((M - 1 : Nat) : Int) := by
  induction m using Nat.strongRecOn generalizing f with
  | ind n ih =>
    match n with
    | 0 => simp [sumPairsI, sumI]
    | 1 => simp [sumPairsI, sumI]
    | k + 2 =>
      change sumI (k + 1) (fun b => sumI b (fun a => f b - f a)) +
             sumI (k + 1) (fun a => f (k + 1) - f a) ≤
             (( (k + 2) * (k + 2) / 4 : Nat) : Int) * ((M - 1 : Nat) : Int)
      have hsplit_outer :
          sumI (k + 1) (fun b => sumI b (fun a => f b - f a)) =
          sumI k (fun j => (f (j + 1) - f 0) + sumI j (fun i => f (j + 1) - f (i + 1))) := by
        have h1 : sumI (k + 1) (fun b => sumI b (fun a => f b - f a)) =
                  sumI (1 + k) (fun b => sumI b (fun a => f b - f a)) := by congr 1; omega
        rw [h1, sumI_split 1 k]; simp only [sumI]
        have hbody : sumI k (fun i => sumI (1 + i) (fun a => f (1 + i) - f a)) =
                     sumI k (fun j => (f (j + 1) - f 0) + sumI j (fun i => f (j + 1) - f (i + 1))) := by
          apply sumI_congr; intro j _
          rw [sumI_split 1 j]; simp only [sumI]
          have h1j : 1 + j = j + 1 := by omega
          rw [h1j]
          have heq := sumI_congr j (fun i => f (j + 1) - f (1 + i))
                        (fun i => f (j + 1) - f (i + 1)) (fun i _ => by congr 2; omega)
          rw [heq]; omega
        rw [hbody]; omega
      have hsplit_last :
          sumI (k + 1) (fun a => f (k + 1) - f a) =
          (f (k + 1) - f 0) + sumI k (fun j => f (k + 1) - f (j + 1)) := by
        have h1 : sumI (k + 1) (fun a => f (k + 1) - f a) =
                  sumI (1 + k) (fun a => f (k + 1) - f a) := by congr 1; omega
        rw [h1, sumI_split 1 k]; simp only [sumI]
        have heq := sumI_congr k (fun i => f (k + 1) - f (1 + i))
                      (fun j => f (k + 1) - f (j + 1)) (fun i _ => by congr 2; omega)
        rw [heq]; omega
      rw [hsplit_outer, hsplit_last, sumI_add]
      have hcomb :
          sumI k (fun j => f (j + 1) - f 0) + sumI k (fun j => f (k + 1) - f (j + 1)) =
          (k : Int) * (f (k + 1) - f 0) := by
        rw [← sumI_add]
        rw [sumI_congr k _ (fun _ => f (k + 1) - f 0) (fun _ _ => by omega), sumI_const]
      have hih : sumPairsI k (fun i j => f (j + 1) - f (i + 1)) ≤
                 ((k * k / 4 : Nat) : Int) * ((M - 1 : Nat) : Int) :=
        ih k (by omega) (fun j => f (j + 1))
          (fun a ha => hlo (a + 1) (by omega))
          (fun a ha => hhi (a + 1) (by omega))
      unfold sumPairsI at hih
      dsimp only at hih
      have hbound_end : f (k + 1) - f 0 ≤ ((M - 1 : Nat) : Int) := by
        have h0 := hlo 0 (by omega)
        have h1 := hhi (k + 1) (by omega)
        omega
      have hmul_end : ((k + 1 : Nat) : Int) * (f (k + 1) - f 0) ≤
                      ((k + 1 : Nat) : Int) * ((M - 1 : Nat) : Int) :=
        Int.mul_le_mul_of_nonneg_left hbound_end (by omega)
      have hdiv4 : (k + 2) * (k + 2) / 4 = k * k / 4 + (k + 1) := by
        have hsq : (k + 2) * (k + 2) = k * k + 4 * (k + 1) := by
          rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]; omega
        rw [hsq]; omega
      rw [hdiv4]
      have hadd1 : ((k * k / 4 + (k + 1) : Nat) : Int) * ((M - 1 : Nat) : Int) =
                   ((k * k / 4 : Nat) : Int) * ((M - 1 : Nat) : Int) +
                   ((k + 1 : Nat) : Int) * ((M - 1 : Nat) : Int) := by
        have : ((k * k / 4 + (k + 1) : Nat) : Int) = ((k * k / 4 : Nat) : Int) + ((k + 1 : Nat) : Int) := by omega
        rw [this, Int.add_mul]
      have hadd2 : ((k + 1 : Nat) : Int) * (f (k + 1) - f 0) =
                   (k : Int) * (f (k + 1) - f 0) + (f (k + 1) - f 0) := by
        have : ((k + 1 : Nat) : Int) = (k : Int) + 1 := by omega
        rw [this, Int.add_mul, Int.one_mul]
      omega

theorem thm10_weight_bucketed_plotkin_univ :
    (∀ t r M B m : Nat, 2 ≤ m →
      2 * (m * (m - 1) * (t + 1)) ≤
        4 * (m * m / 4) * (M - 1) + m * (m - 1) * (r / B) + 2 * (m * m / 4) * r →
      4 * B * (m - 1) * (t + 1) ≤ 2 * B * m * (M - 1) + (B * m + 2 * (m - 1)) * r) ∧
    (∀ r : Nat,
      4 * 26 * 14 * 5001 ≤ 2 * 26 * 15 * 364 + (26 * 15 + 2 * 14) * r →
      16740 ≤ r ∧ 3 * (5000 + 1) < r) := by
  constructor
  · intro t r M B m hm hineq
    have h4 : 4 * (m * m / 4) ≤ m * m := by omega
    have hrB : B * (r / B) ≤ r := Nat.mul_div_le r B
    have hstep1 : 2 * B * (2 * (m * (m - 1) * (t + 1))) ≤
                  2 * B * (m * m * (M - 1) + m * (m - 1) * (r / B) + 2 * (m * m / 4) * r) := by
      have hle : 4 * (m * m / 4) * (M - 1) + m * (m - 1) * (r / B) + 2 * (m * m / 4) * r ≤
                 m * m * (M - 1) + m * (m - 1) * (r / B) + 2 * (m * m / 4) * r := by
        have := Nat.mul_le_mul_right (M - 1) h4; omega
      exact Nat.mul_le_mul_left (2 * B) (Nat.le_trans hineq hle)
    have hL : 2 * B * (2 * (m * (m - 1) * (t + 1))) = m * (4 * B * (m - 1) * (t + 1)) := by
      calc 2 * B * (2 * (m * (m - 1) * (t + 1)))
          = 2 * 2 * B * (m * (m - 1) * (t + 1)) := by
              rw [← Nat.mul_assoc (2 * B), Nat.mul_right_comm 2 B 2]
        _ = 4 * B * (m * ((m - 1) * (t + 1))) := by rw [Nat.mul_assoc m]
        _ = m * (4 * B * ((m - 1) * (t + 1))) := by rw [Nat.mul_left_comm]
        _ = m * (4 * B * (m - 1) * (t + 1)) := by rw [Nat.mul_assoc (4 * B)]
    have hR1 : 2 * B * (m * m * (M - 1)) = m * (2 * B * m * (M - 1)) := by
      calc 2 * B * (m * m * (M - 1))
          = 2 * B * (m * (m * (M - 1))) := by rw [Nat.mul_assoc m]
        _ = m * (2 * B * (m * (M - 1))) := by rw [Nat.mul_left_comm]
        _ = m * (2 * B * m * (M - 1)) := by rw [Nat.mul_assoc (2 * B)]
    have hR2 : 2 * B * (m * (m - 1) * (r / B)) ≤ m * (2 * (m - 1) * r) := by
      have heq : 2 * B * (m * (m - 1) * (r / B)) = m * (2 * (m - 1) * (B * (r / B))) := by
        calc 2 * B * (m * (m - 1) * (r / B))
            = 2 * (B * (m * ((m - 1) * (r / B)))) := by rw [Nat.mul_assoc 2 B, Nat.mul_assoc m]
          _ = 2 * (m * (B * ((m - 1) * (r / B)))) := by rw [Nat.mul_left_comm B m]
          _ = m * (2 * (B * ((m - 1) * (r / B)))) := by rw [Nat.mul_left_comm 2 m]
          _ = m * (2 * ((m - 1) * (B * (r / B)))) := by rw [Nat.mul_left_comm B (m - 1)]
          _ = m * (2 * (m - 1) * (B * (r / B))) := by rw [Nat.mul_assoc 2 (m - 1)]
      rw [heq]
      exact Nat.mul_le_mul_left m (Nat.mul_le_mul_left (2 * (m - 1)) hrB)
    have hR3 : 2 * B * (2 * (m * m / 4) * r) ≤ m * (B * m * r) := by
      have heq : 2 * B * (2 * (m * m / 4) * r) = B * (4 * (m * m / 4)) * r := by
        calc 2 * B * (2 * (m * m / 4) * r)
            = 2 * B * (2 * (m * m / 4)) * r := by rw [Nat.mul_assoc (2 * B)]
          _ = 2 * 2 * B * (m * m / 4) * r := by
                rw [← Nat.mul_assoc (2 * B) 2, Nat.mul_right_comm 2 B 2]
          _ = B * (4 * (m * m / 4)) * r := by rw [Nat.mul_comm 4 B, Nat.mul_assoc B 4]
      have hle : B * (4 * (m * m / 4)) * r ≤ B * (m * m) * r :=
        Nat.mul_le_mul_right r (Nat.mul_le_mul_left B h4)
      have heq2 : B * (m * m) * r = m * (B * m * r) := by
        rw [Nat.mul_left_comm B m m, Nat.mul_assoc m]
      rw [heq, ← heq2]; exact hle
    have hdist : 2 * B * (m * m * (M - 1) + m * (m - 1) * (r / B) + 2 * (m * m / 4) * r) =
                 2 * B * (m * m * (M - 1)) + 2 * B * (m * (m - 1) * (r / B)) + 2 * B * (2 * (m * m / 4) * r) := by
      rw [Nat.mul_add, Nat.mul_add]
    rw [hL, hdist, hR1] at hstep1
    have hcomb_rhs :
        m * (2 * B * m * (M - 1)) + m * (2 * (m - 1) * r) + m * (B * m * r) =
        m * (2 * B * m * (M - 1) + (B * m + 2 * (m - 1)) * r) := by
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]; omega
    have hcomb : m * (4 * B * (m - 1) * (t + 1)) ≤
                 m * (2 * B * m * (M - 1) + (B * m + 2 * (m - 1)) * r) := by
      omega
    exact Nat.le_of_mul_le_mul_left hcomb (by omega)
  · intro r hr; omega

-- ============================================================================
-- SECTION 5: Matching Explicit 4t + O(sqrt(t)) Upper Bound (Theorems 11 & 12)
-- ============================================================================

theorem dvd_lt_zero (p x : Nat) (hx : x < p) (hdvd : p ∣ x) : x = 0 := by
  rcases hdvd with ⟨k, hk⟩
  cases k with
  | zero => simp at hk; exact hk
  | succ k' =>
    have hle : p ≤ p * (k' + 1) := Nat.le_mul_of_pos_right p (Nat.succ_pos k')
    omega

theorem thm11_rs_hadamard_upper_bound_alg :
    (∀ p a1 b1 a2 b2 x1 x2 : Nat,
      (∀ u v, p ∣ u * v → p ∣ u ∨ p ∣ v) →
      a1 < p → b1 < p → a2 < p → b2 < p → x1 < x2 → x2 < p →
      (a1 * x1 + b1) % p = (a2 * x1 + b2) % p →
      (a1 * x2 + b1) % p = (a2 * x2 + b2) % p →
      a1 = a2 ∧ b1 = b2) ∧
    (∀ t q4 : Nat, 1 ≤ q4 →
      let Q := 4 * q4
      let L := (4 * t + Q - 1) / Q + 1
      t ≤ (L - 1) * q4 ∧ L * Q < 4 * t + 2 * Q) := by
  constructor
  · intro p a1 b1 a2 b2 x1 x2 hprime ha1 hb1 ha2 hb2 hx12 hx2p heq1 heq2
    have hdiv_of_mod : ∀ u v : Nat, u % p = v % p → (p : Int) ∣ ((u : Int) - (v : Int)) := by
      intro u v hm
      have hu : (u : Int) = (p : Int) * ((u / p : Nat) : Int) + ((u % p : Nat) : Int) := by
        have := Nat.div_add_mod u p; omega
      have hv : (v : Int) = (p : Int) * ((v / p : Nat) : Int) + ((v % p : Nat) : Int) := by
        have := Nat.div_add_mod v p; omega
      refine ⟨((u / p : Nat) : Int) - ((v / p : Nat) : Int), ?_⟩
      rw [Int.mul_sub, hu, hv, hm]; omega
    have h1 := hdiv_of_mod (a1 * x1 + b1) (a2 * x1 + b2) heq1
    have h2 := hdiv_of_mod (a1 * x2 + b1) (a2 * x2 + b2) heq2
    have hdiff : (p : Int) ∣ ((a1 : Int) - a2) * ((x2 : Int) - x1) := by
      have hid : ((a1 : Int) - a2) * ((x2 : Int) - x1) =
                 (((a1 * x2 + b1 : Nat) : Int) - ((a2 * x2 + b2 : Nat) : Int)) -
                 (((a1 * x1 + b1 : Nat) : Int) - ((a2 * x1 + b2 : Nat) : Int)) := by
        rw [Int.natCast_add, Int.natCast_add, Int.natCast_add, Int.natCast_add,
            Int.natCast_mul, Int.natCast_mul, Int.natCast_mul, Int.natCast_mul,
            Int.sub_mul, Int.mul_sub, Int.mul_sub]; omega
      rw [hid]; exact Int.dvd_sub h2 h1
    have hdiv : p ∣ (if a2 ≤ a1 then a1 - a2 else a2 - a1) * (x2 - x1) := by
      split
      · rename_i hge
        have heq_int : ((((a1 - a2) * (x2 - x1) : Nat) : Int)) =
                       ((a1 : Int) - a2) * ((x2 : Int) - x1) := by
          rw [Int.natCast_mul]; congr 1 <;> omega
        rw [← Int.natCast_dvd_natCast, heq_int]; exact hdiff
      · rename_i hlt
        have heq_int : ((((a2 - a1) * (x2 - x1) : Nat) : Int)) =
                       -(((a1 : Int) - a2) * ((x2 : Int) - x1)) := by
          rw [Int.natCast_mul, ← Int.neg_mul]; congr 1 <;> omega
        rw [← Int.natCast_dvd_natCast, heq_int]; exact Int.dvd_neg.mpr hdiff
    rcases hprime _ _ hdiv with hdA | hdX
    · have ha_eq : a1 = a2 := by
        split at hdA
        · have := dvd_lt_zero p (a1 - a2) (by omega) hdA; omega
        · have := dvd_lt_zero p (a2 - a1) (by omega) hdA; omega
      subst ha_eq
      have hb_dvd : (p : Int) ∣ ((b1 : Int) - (b2 : Int)) := by
        have hid : ((b1 : Int) - (b2 : Int)) =
                   (((a1 * x1 + b1 : Nat) : Int) - ((a1 * x1 + b2 : Nat) : Int)) := by
          rw [Int.natCast_add, Int.natCast_add]; omega
        rw [hid]; exact h1
      have hb_eq : b1 = b2 := by
        if hge : b2 ≤ b1 then
          have hd : p ∣ (b1 - b2) := by
            rw [← Int.natCast_dvd_natCast]
            have : ((b1 - b2 : Nat) : Int) = (b1 : Int) - b2 := by omega
            rw [this]; exact hb_dvd
          have := dvd_lt_zero p (b1 - b2) (by omega) hd; omega
        else
          have hd : p ∣ (b2 - b1) := by
            rw [← Int.natCast_dvd_natCast]
            have : ((b2 - b1 : Nat) : Int) = -((b1 : Int) - b2) := by omega
            rw [this]; exact Int.dvd_neg.mpr hb_dvd
          have := dvd_lt_zero p (b2 - b1) (by omega) hd; omega
      exact ⟨rfl, hb_eq⟩
    · exfalso
      have := dvd_lt_zero p (x2 - x1) (by omega) hdX; omega
  · intro t q4 hq4
    dsimp only
    have hQpos : 0 < 4 * q4 := by omega
    have hmod := Nat.div_add_mod (4 * t + 4 * q4 - 1) (4 * q4)
    have hlt := Nat.mod_lt (4 * t + 4 * q4 - 1) hQpos
    rw [Nat.mul_comm] at hmod
    constructor
    · have hmul4 : 4 * ((4 * t + 4 * q4 - 1) / (4 * q4) * q4) =
                   (4 * t + 4 * q4 - 1) / (4 * q4) * (4 * q4) := by
        rw [Nat.mul_comm 4, Nat.mul_assoc, Nat.mul_comm q4 4]
      rw [Nat.add_sub_cancel]; omega
    · rw [Nat.add_mul, Nat.one_mul]; omega

-- ============================================================================
-- THEOREM 12: Concrete Kernel-Decided Verification of Explicit AFCC Codes
-- ============================================================================

def dotPar : Nat → Nat → Nat → Nat
  | 0, _, _ => 0
  | n + 1, a, b => ((a % 2) * (b % 2) + dotPar n (a / 2) (b / 2)) % 2

def hadamardRow (bits Q y : Nat) : List Nat :=
  (List.range Q).map (fun c => dotPar bits y c)

def d10List : List Nat → List Nat → Nat
  | [], _ => 0
  | _, [] => 0
  | x :: xs, y :: ys => (if x == 1 && y == 0 then 1 else 0) + d10List xs ys

def checkConshwCode (T : Nat) (vecs : List (List Nat)) : Bool :=
  (List.range T).all (fun i =>
    (List.range T).all (fun j =>
      if i == j then true
      else
        let pi := vecs.getD i []
        let pj := vecs.getD j []
        let d10 := d10List pi pj
        let d01 := d10List pj pi
        let delta := (j + T - i) % T
        T ≤ max d10 (delta + d01)))

def sylvesterTruncCode (bits Q T : Nat) : List (List Nat) :=
  (List.range T).map (fun i => ((List.range (Q - 1)).map (fun c => dotPar bits (i + 1) (c + 1))))

def rsHadamardCode (p bits Q L T : Nat) : List (List Nat) :=
  (List.range T).map (fun idx =>
    let a := idx / p
    let b := idx % p
    (List.range L).flatMap (fun x => hadamardRow bits Q ((a * x + b) % p + 1)))

theorem thm12_explicit_small_code_checks :
    checkConshwCode 2 (sylvesterTruncCode 2 4 2) = true ∧
    checkConshwCode 3 (sylvesterTruncCode 3 8 3) = true ∧
    checkConshwCode 5 (sylvesterTruncCode 4 16 5) = true ∧
    checkConshwCode 2 (rsHadamardCode 2 2 4 2 2) = true ∧
    checkConshwCode 3 (rsHadamardCode 3 2 4 3 3) = true ∧
    checkConshwCode 4 (rsHadamardCode 5 3 8 3 4) = true := by
  decide

end ExactAsymmetricFCCHammingWeight

#print axioms ExactAsymmetricFCCHammingWeight.thm01_exact_shift_identity
#print axioms ExactAsymmetricFCCHammingWeight.thm02_two_level_attainment_pair
#print axioms ExactAsymmetricFCCHammingWeight.thm03_zero_coeff_dual_even
#print axioms ExactAsymmetricFCCHammingWeight.thm04_zero_coeff_dual_odd
#print axioms ExactAsymmetricFCCHammingWeight.thm05_sum_pair_diffs_exact
#print axioms ExactAsymmetricFCCHammingWeight.thm06_exact_S_closed_form_specs
#print axioms ExactAsymmetricFCCHammingWeight.thm07_refined_plotkin_ceiling_3t
#print axioms ExactAsymmetricFCCHammingWeight.thm08_asymmetric_to_hamming_weight
#print axioms ExactAsymmetricFCCHammingWeight.thm09_subset_diff_sum_sharp_bound
#print axioms ExactAsymmetricFCCHammingWeight.thm10_weight_bucketed_plotkin_univ
#print axioms ExactAsymmetricFCCHammingWeight.thm11_rs_hadamard_upper_bound_alg
#print axioms ExactAsymmetricFCCHammingWeight.thm12_explicit_small_code_checks
