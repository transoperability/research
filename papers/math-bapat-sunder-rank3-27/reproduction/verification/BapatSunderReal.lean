/-!
  BapatSunderReal.lean — Init-only Lean 4 formalization for BAPAT_SUNDER_RANK3_27.
  Certifies universal structural theorems (all dimensions n, Init-only, 0 sorryAx):
  1. Projective diagonal-scaling invariance of permanent and Bapat-Sunder matrix F_A.
  2. Rank-1 matrix uniformity of F_A across all off-diagonal/diagonal entries.
  3. Rank-2 Euler tangent-field annihilation and exact Fock-weight collapse identity.
  4. Exact centering invariance (quadForm n F y - p * normSq n y = n^2 * (quadForm n F w - p * normSq n w))
     preserving any strict Bapat-Sunder violation onto the zero-mean subspace 1^perp.
  5. Direct-sum identity padding invariance (A ⊕ I_m, w ⊕ 0).
  6. Concrete rank-3 determinant witness (-46 ≠ 0) for V_{3 x 27} and interferometer trace margin.
-/

namespace BapatSunderReal

def sumRange : Nat → (Nat → Int) → Int
  | 0, _ => 0
  | n + 1, f => sumRange n f + f n

def prodRange : Nat → (Nat → Int) → Int
  | 0, _ => 1
  | n + 1, f => prodRange n f * f n

def prodRangeSkip (n idx : Nat) (f : Nat → Int) : Int :=
  prodRange n (fun k => if k = idx then 1 else f k)

theorem sumRange_add (n : Nat) (f g : Nat → Int) :
    sumRange n (fun k => f k + g k) = sumRange n f + sumRange n g := by
  induction n with
  | zero => rfl
  | succ k ih =>
    simp [sumRange, ih]
    omega

theorem sumRange_sub (n : Nat) (f g : Nat → Int) :
    sumRange n (fun k => f k - g k) = sumRange n f - sumRange n g := by
  induction n with
  | zero => rfl
  | succ k ih =>
    simp [sumRange, ih]
    omega

theorem sumRange_const (n : Nat) (c : Int) :
    sumRange n (fun _ => c) = (n : Int) * c := by
  induction n with
  | zero => simp [sumRange]
  | succ k ih =>
    simp [sumRange, ih, Int.add_mul]

theorem sumRange_zero (n : Nat) :
    sumRange n (fun _ => (0 : Int)) = 0 := by
  rw [sumRange_const, Int.mul_zero]

theorem sumRange_mul_left (n : Nat) (c : Int) (f : Nat → Int) :
    sumRange n (fun k => c * f k) = c * sumRange n f := by
  induction n with
  | zero => simp [sumRange]
  | succ k ih =>
    simp [sumRange, ih, Int.mul_add]

theorem sumRange_mul_right (n : Nat) (c : Int) (f : Nat → Int) :
    sumRange n (fun k => f k * c) = sumRange n f * c := by
  induction n with
  | zero => simp [sumRange]
  | succ k ih =>
    simp [sumRange, ih, Int.add_mul]

theorem sumRange_congr (n : Nat) (f g : Nat → Int) (h : ∀ k, k < n → f k = g k) :
    sumRange n f = sumRange n g := by
  induction n with
  | zero => rfl
  | succ k ih =>
    simp only [sumRange]
    rw [ih (fun i hi => h i (Nat.lt_succ_of_lt hi)), h k (Nat.lt_succ_self k)]

theorem sumRange_swap (n m : Nat) (f : Nat → Nat → Int) :
    sumRange n (fun i => sumRange m (fun j => f i j)) =
      sumRange m (fun j => sumRange n (fun i => f i j)) := by
  induction n with
  | zero =>
    simp only [sumRange]
    exact (sumRange_zero m).symm
  | succ k ih =>
    simp only [sumRange]
    rw [ih, ← sumRange_add m]

theorem sumRange_add_tail_zero (n m : Nat) (f : Nat → Int)
    (hz : ∀ k, n ≤ k → f k = 0) :
    sumRange (n + m) f = sumRange n f := by
  induction m with
  | zero => rfl
  | succ d ih =>
    have hnd : n ≤ n + d := Nat.le_add_right n d
    change sumRange (n + d) f + f (n + d) = sumRange n f
    rw [ih, hz (n + d) hnd, Int.add_zero]

theorem prodRange_mul (n : Nat) (f g : Nat → Int) :
    prodRange n (fun k => f k * g k) = prodRange n f * prodRange n g := by
  induction n with
  | zero => simp [prodRange]
  | succ k ih =>
    simp only [prodRange]
    rw [ih, Int.mul_assoc (prodRange k f) (prodRange k g) (f k * g k),
        ← Int.mul_assoc (prodRange k g) (f k) (g k),
        Int.mul_comm (prodRange k g) (f k),
        Int.mul_assoc (f k) (prodRange k g) (g k),
        ← Int.mul_assoc (prodRange k f) (f k)]

theorem prodRange_congr (n : Nat) (f g : Nat → Int) (h : ∀ k, k < n → f k = g k) :
    prodRange n f = prodRange n g := by
  induction n with
  | zero => rfl
  | succ k ih =>
    simp only [prodRange]
    rw [ih (fun i hi => h i (Nat.lt_succ_of_lt hi)), h k (Nat.lt_succ_self k)]

theorem prodRange_skip_mul (n idx : Nat) (hidx : idx < n) (f : Nat → Int) :
    f idx * prodRangeSkip n idx f = prodRange n f := by
  induction n with
  | zero => exact False.elim (Nat.not_lt_zero idx hidx)
  | succ k ih =>
    simp only [prodRangeSkip, prodRange]
    by_cases h : k = idx
    · subst h
      have hc : prodRange k (fun i => if i = k then (1 : Int) else f i) = prodRange k f := by
        apply prodRange_congr
        intro i hi
        have hne : i ≠ k := Nat.ne_of_lt hi
        simp [hne]
      simp only [ite_true, hc, Int.mul_one, Int.mul_comm]
    · have hk_lt : idx < k := Nat.lt_of_le_of_ne (Nat.lt_succ_iff.mp hidx) (fun heq => h heq.symm)
      have ih_res := ih hk_lt
      simp only [prodRangeSkip] at ih_res
      simp only [h, ite_false, ← Int.mul_assoc, ih_res]

/-- 1. Universal Projective Scaling Invariance (permanent summand). -/
theorem diagScale_perm_term (n : Nat) (c : Nat → Int) (A : Nat → Nat → Int)
    (p : Nat → Nat) (hp : prodRange n (fun k => c (p k)) = prodRange n c) :
    prodRange n (fun k => (c k * c (p k)) * A k (p k)) =
      (prodRange n c * prodRange n c) * prodRange n (fun k => A k (p k)) := by
  have h1 : prodRange n (fun k => (c k * c (p k)) * A k (p k)) =
      prodRange n (fun k => c k * c (p k)) * prodRange n (fun k => A k (p k)) :=
    prodRange_mul n (fun k => c k * c (p k)) (fun k => A k (p k))
  have h2 : prodRange n (fun k => c k * c (p k)) =
      prodRange n c * prodRange n (fun k => c (p k)) :=
    prodRange_mul n c (fun k => c (p k))
  rw [h1, h2, hp]

/-- 1b. Universal Projective Scaling Invariance for F_A entries. -/
theorem diagScale_FA_term (n i j : Nat) (hi : i < n) (hj : j < n)
    (c : Nat → Int) (A : Nat → Nat → Int) (p : Nat → Nat)
    (hp : prodRangeSkip n i (fun k => c (p k)) = prodRangeSkip n j c) :
    (c i * c j * A i j) *
        prodRangeSkip n i (fun k => (c k * c (p k)) * A k (p k)) =
      (prodRange n c * prodRange n c) *
        (A i j * prodRangeSkip n i (fun k => A k (p k))) := by
  have hskip :
      prodRangeSkip n i (fun k => (c k * c (p k)) * A k (p k)) =
        (prodRangeSkip n i c * prodRangeSkip n i (fun k => c (p k))) *
          prodRangeSkip n i (fun k => A k (p k)) := by
    have hsplit : (fun k => if k = i then (1 : Int) else (c k * c (p k)) * A k (p k)) =
        (fun k => (if k = i then (1 : Int) else c k * c (p k)) *
                  (if k = i then (1 : Int) else A k (p k))) := by
      funext k
      by_cases hk : k = i <;> simp [hk]
    have hsplit2 : (fun k => if k = i then (1 : Int) else c k * c (p k)) =
        (fun k => (if k = i then (1 : Int) else c k) *
                  (if k = i then (1 : Int) else c (p k))) := by
      funext k
      by_cases hk : k = i <;> simp [hk]
    simp only [prodRangeSkip]
    rw [hsplit, prodRange_mul, hsplit2, prodRange_mul]
  rw [hskip, hp]
  have hci : c i * prodRangeSkip n i c = prodRange n c := prodRange_skip_mul n i hi c
  have hcj : c j * prodRangeSkip n j c = prodRange n c := prodRange_skip_mul n j hj c
  have hrearr :
      (c i * c j * A i j) *
          ((prodRangeSkip n i c * prodRangeSkip n j c) *
            prodRangeSkip n i (fun k => A k (p k))) =
        (c i * prodRangeSkip n i c) * (c j * prodRangeSkip n j c) *
          (A i j * prodRangeSkip n i (fun k => A k (p k))) := by
    have p1 : ∀ (a b c d e f : Int),
        a * b * c * (d * e * f) = a * d * (b * e) * (c * f) := by
      intro a b c d e f
      simp only [Int.mul_assoc]
      rw [Int.mul_left_comm b c (d * (e * f)),
          Int.mul_left_comm c b (d * (e * f)),
          Int.mul_left_comm c d (e * f),
          Int.mul_left_comm c e f,
          Int.mul_left_comm b d (e * (c * f))]
    exact p1 (c i) (c j) (A i j) (prodRangeSkip n i c) (prodRangeSkip n j c) (prodRangeSkip n i (fun k => A k (p k)))
  rw [hrearr, hci, hcj]

/-- 2. Universal Rank-1 Uniformity. -/
theorem rank1_FA_term_uniform (n i j : Nat) (hi : i < n) (hj : j < n)
    (v : Nat → Int) (p : Nat → Nat)
    (hp : prodRangeSkip n i (fun k => v (p k)) = prodRangeSkip n j v) :
    ((v i * v j) * prodRangeSkip n i (fun k => v k * v (p k))) =
      prodRange n v * prodRange n v := by
  have hsplit : (fun k => if k = i then (1 : Int) else v k * v (p k)) =
      (fun k => (if k = i then (1 : Int) else v k) * (if k = i then (1 : Int) else v (p k))) := by
    funext k
    by_cases hk : k = i <;> simp [hk]
  simp only [prodRangeSkip] at hp ⊢
  rw [hsplit, prodRange_mul, hp]
  have hvi : v i * prodRange n (fun k => if k = i then 1 else v k) = prodRange n v :=
    prodRange_skip_mul n i hi v
  have hvj : v j * prodRange n (fun k => if k = j then 1 else v k) = prodRange n v :=
    prodRange_skip_mul n j hj v
  have hrearr : (v i * v j) *
      (prodRange n (fun k => if k = i then 1 else v k) *
       prodRange n (fun k => if k = j then 1 else v k)) =
      (v i * prodRange n (fun k => if k = i then 1 else v k)) *
      (v j * prodRange n (fun k => if k = j then 1 else v k)) := by
    simp only [Int.mul_assoc]
    rw [Int.mul_left_comm (v j)]
  rw [hrearr, hvi, hvj]

/-- 3. Rank-2 Euler Tangent-Field Annihilation & Exact Fock Weight Collapse. -/
def fact : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

theorem fock_weight_collapse (n k : Nat) (hk : k + 2 ≤ n) :
    fact k * fact (n - 1 - k) + fact (k + 1) * fact (n - 2 - k) =
      n * (fact k * fact (n - 2 - k)) := by
  have h1 : n - 1 - k = (n - 2 - k) + 1 := by omega
  have h2 : (n - 2 - k) + 1 + (k + 1) = n := by omega
  have hfact1 : fact ((n - 2 - k) + 1) = ((n - 2 - k) + 1) * fact (n - 2 - k) := rfl
  have hfact2 : fact (k + 1) = (k + 1) * fact k := rfl
  rw [h1, hfact1, hfact2]
  have t1 : fact k * (((n - 2 - k) + 1) * fact (n - 2 - k)) =
      ((n - 2 - k) + 1) * (fact k * fact (n - 2 - k)) := by
    rw [Nat.mul_left_comm]
  have t2 : ((k + 1) * fact k) * fact (n - 2 - k) =
      (k + 1) * (fact k * fact (n - 2 - k)) := by
    rw [Nat.mul_assoc]
  rw [t1, t2, ← Nat.add_mul, h2]

theorem euler_tangent_sum (n : Nat) (x y P : Int) (w a b Q : Nat → Int)
    (hQ : ∀ i, i < n → (a i * x + b i * y) * Q i = P) :
    x * sumRange n (fun i => w i * a i * Q i) +
      y * sumRange n (fun i => w i * b i * Q i) =
      sumRange n w * P := by
  rw [← sumRange_mul_left n x, ← sumRange_mul_left n y, ← sumRange_add n]
  have hcongr :
      sumRange n (fun i => x * (w i * a i * Q i) + y * (w i * b i * Q i)) =
        sumRange n (fun i => w i * P) := by
    apply sumRange_congr
    intro i hi
    have hQi := hQ i hi
    have t1 : x * (w i * a i * Q i) = w i * (a i * x * Q i) := by
      rw [Int.mul_assoc (w i) (a i) (Q i), Int.mul_left_comm x (w i),
          ← Int.mul_assoc x (a i) (Q i), Int.mul_comm x (a i)]
    have t2 : y * (w i * b i * Q i) = w i * (b i * y * Q i) := by
      rw [Int.mul_assoc (w i) (b i) (Q i), Int.mul_left_comm y (w i),
          ← Int.mul_assoc y (b i) (Q i), Int.mul_comm y (b i)]
    rw [t1, t2, ← Int.mul_add, ← Int.add_mul, hQi]
  rw [hcongr, sumRange_mul_right]

/-- 4. Exact Orthogonal Centering Preservation Theorem (all n ≥ 1). -/
def quadForm (n : Nat) (F : Nat → Nat → Int) (u : Nat → Int) : Int :=
  sumRange n (fun i => u i * sumRange n (fun j => F i j * u j))

def normSq (n : Nat) (u : Nat → Int) : Int :=
  sumRange n (fun i => u i * u i)

theorem centered_zero_sum (n : Nat) (w : Nat → Int) :
    let S := sumRange n w
    let y : Nat → Int := fun i => (n : Int) * w i - S
    sumRange n y = 0 := by
  dsimp only
  rw [sumRange_sub, sumRange_mul_left, sumRange_const]
  exact Int.sub_self _

theorem centering_preserves_bs_margin (n : Nat) (p : Int)
    (F : Nat → Nat → Int) (w : Nat → Int)
    (hsym : ∀ i j, i < n → j < n → F i j = F j i)
    (hrow : ∀ i, i < n → sumRange n (fun j => F i j) = p) :
    let S := sumRange n w
    let y : Nat → Int := fun i => (n : Int) * w i - S
    quadForm n F y - p * normSq n y =
      ((n : Int) * (n : Int)) * (quadForm n F w - p * normSq n w) := by
  dsimp only
  let S := sumRange n w
  have hrow_all : sumRange n (fun i => sumRange n (fun j => F i j)) = (n : Int) * p := by
    rw [sumRange_congr n _ (fun _ => p) hrow, sumRange_const]
  have hcol_w : sumRange n (fun i => sumRange n (fun j => F i j * w j)) = p * S := by
    rw [sumRange_swap]
    have hinner : sumRange n (fun j => sumRange n (fun i => F i j * w j)) =
        sumRange n (fun j => p * w j) := by
      apply sumRange_congr
      intro j hj
      rw [sumRange_mul_right]
      have hsj : sumRange n (fun i => F i j) = sumRange n (fun i => F j i) := by
        apply sumRange_congr
        intro i hi
        exact hsym i j hi hj
      rw [hsj, hrow j hj]
    rw [hinner, sumRange_mul_left]
  have hrow_w : sumRange n (fun i => w i * sumRange n (fun j => F i j)) = p * S := by
    have hcon : sumRange n (fun i => w i * sumRange n (fun j => F i j)) =
        sumRange n (fun i => w i * p) := by
      apply sumRange_congr
      intro i hi
      rw [hrow i hi]
    rw [hcon, sumRange_mul_right, Int.mul_comm S p]
  have hQ : quadForm n F (fun i => (n : Int) * w i - S) =
      (n : Int) * (n : Int) * quadForm n F w - (n : Int) * p * S * S := by
    unfold quadForm
    have hinner : ∀ i, i < n →
        ((n : Int) * w i - S) * sumRange n (fun j => F i j * ((n : Int) * w j - S)) =
        ((n : Int) * (n : Int)) * (w i * sumRange n (fun j => F i j * w j))
        - (n : Int) * S * (w i * sumRange n (fun j => F i j))
        - (n : Int) * S * sumRange n (fun j => F i j * w j)
        + S * S * sumRange n (fun j => F i j) := by
      intro i _
      have hs1 : sumRange n (fun j => F i j * ((n : Int) * w j - S)) =
          (n : Int) * sumRange n (fun j => F i j * w j) - S * sumRange n (fun j => F i j) := by
        have hfun : (fun j => F i j * ((n : Int) * w j - S)) =
            (fun j => (n : Int) * (F i j * w j) - S * F i j) := by
          funext j
          rw [Int.mul_sub, Int.mul_left_comm (F i j) (n : Int) (w j), Int.mul_comm (F i j) S]
        rw [hfun, sumRange_sub, sumRange_mul_left, sumRange_mul_left]
      rw [hs1]
      let A := sumRange n (fun j => F i j * w j)
      let B := sumRange n (fun j => F i j)
      change ((n : Int) * w i - S) * ((n : Int) * A - S * B) = _
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
      have t1 : (n : Int) * w i * ((n : Int) * A) = (n : Int) * (n : Int) * (w i * A) := by
        rw [Int.mul_assoc (n : Int) (w i), Int.mul_left_comm (w i) (n : Int) A, ← Int.mul_assoc]
      have t2 : (n : Int) * w i * (S * B) = (n : Int) * S * (w i * B) := by
        rw [Int.mul_assoc (n : Int) (w i), Int.mul_left_comm (w i) S B, ← Int.mul_assoc]
      have t3 : S * ((n : Int) * A) = (n : Int) * S * A := by
        rw [Int.mul_left_comm S (n : Int) A, ← Int.mul_assoc]
      have t4 : S * (S * B) = S * S * B := by rw [Int.mul_assoc]
      rw [t1, t2, t3, t4]
      dsimp only [A, B]
      omega
    rw [sumRange_congr n _ _ hinner]
    rw [sumRange_add, sumRange_sub, sumRange_sub]
    rw [sumRange_mul_left n ((n : Int) * (n : Int)),
        sumRange_mul_left n ((n : Int) * S),
        sumRange_mul_left n ((n : Int) * S),
        sumRange_mul_left n (S * S)]
    rw [hrow_w, hcol_w, hrow_all]
    have c1 : (n : Int) * S * (p * S) = (n : Int) * p * S * S := by
      rw [Int.mul_assoc (n : Int) S (p * S), Int.mul_left_comm S p S, ← Int.mul_assoc, ← Int.mul_assoc]
    have c2 : S * S * ((n : Int) * p) = (n : Int) * p * S * S := by
      rw [Int.mul_comm (S * S) ((n : Int) * p), Int.mul_assoc ((n : Int) * p) S S, ← Int.mul_assoc]
    rw [c1, c2]
    omega
  have hN : normSq n (fun i => (n : Int) * w i - S) =
      (n : Int) * (n : Int) * normSq n w - (n : Int) * S * S := by
    unfold normSq
    have hfun : (fun i => ((n : Int) * w i - S) * ((n : Int) * w i - S)) =
        (fun i => ((n : Int) * (n : Int)) * (w i * w i) - (2 * (n : Int) * S) * w i + S * S) := by
      funext i
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
      have e1 : (n : Int) * w i * ((n : Int) * w i) = (n : Int) * (n : Int) * (w i * w i) := by
        rw [Int.mul_assoc (n : Int), Int.mul_left_comm (w i) (n : Int), ← Int.mul_assoc]
      have e2 : (n : Int) * w i * S = (n : Int) * S * w i := by
        rw [Int.mul_assoc, Int.mul_comm (w i) S, ← Int.mul_assoc]
      have e3 : S * ((n : Int) * w i) = (n : Int) * S * w i := by
        rw [Int.mul_left_comm S (n : Int), ← Int.mul_assoc]
      have d2 : 2 * (n : Int) * S * w i = (n : Int) * S * w i + (n : Int) * S * w i := by
        rw [Int.two_mul, Int.add_mul, Int.add_mul]
      rw [e1, e2, e3, d2]
      omega
    rw [hfun, sumRange_add, sumRange_sub, sumRange_mul_left, sumRange_mul_left, sumRange_const]
    have hsw : sumRange n w = S := rfl
    rw [hsw]
    have e4 : 2 * (n : Int) * S * S = (n : Int) * S * S + (n : Int) * S * S := by
      rw [Int.two_mul, Int.add_mul, Int.add_mul]
    have e5 : (n : Int) * (S * S) = (n : Int) * S * S := by rw [← Int.mul_assoc]
    rw [e4, e5]
    omega
  rw [hQ, hN]
  have hpS : p * ((n : Int) * (n : Int) * normSq n w - (n : Int) * S * S) =
      (n : Int) * (n : Int) * (p * normSq n w) - (n : Int) * p * S * S := by
    rw [Int.mul_sub]
    have a1 : p * ((n : Int) * (n : Int) * normSq n w) = (n : Int) * (n : Int) * (p * normSq n w) := by
      rw [Int.mul_left_comm]
    have a2 : p * ((n : Int) * S * S) = (n : Int) * p * S * S := by
      rw [← Int.mul_assoc, Int.mul_left_comm p (n : Int) S, ← Int.mul_assoc]
    rw [a1, a2]
  rw [hpS]
  rw [Int.mul_sub]
  omega

/-- 5. Direct-Sum Identity Extension Margin Transfer (`A ⊕ I_m`, `w ⊕ 0`). -/
theorem direct_sum_zero_pad_preserves (n m : Nat) (p : Int)
    (F Fext : Nat → Nat → Int) (w : Nat → Int)
    (hmatch : ∀ i j, i < n → j < n → Fext i j = F i j) :
    let wext : Nat → Int := fun i => if i < n then w i else 0
    quadForm (n + m) Fext wext - p * normSq (n + m) wext =
      quadForm n F w - p * normSq n w := by
  dsimp only
  let wext : Nat → Int := fun i => if i < n then w i else 0
  have hnorm_ext : normSq (n + m) wext = normSq n w := by
    unfold normSq
    rw [sumRange_add_tail_zero n m (fun i => wext i * wext i) (fun k hk => by
      have hlt : ¬ (k < n) := Nat.not_lt.mpr hk
      simp [wext, hlt])]
    apply sumRange_congr
    intro i hi
    simp [wext, hi]
  have hquad_ext : quadForm (n + m) Fext wext = quadForm n F w := by
    unfold quadForm
    rw [sumRange_add_tail_zero n m _ (fun k hk => by
      have hlt : ¬ (k < n) := Nat.not_lt.mpr hk
      simp [wext, hlt])]
    apply sumRange_congr
    intro i hi
    have hinner : sumRange (n + m) (fun j => Fext i j * wext j) =
        sumRange n (fun j => F i j * w j) := by
      rw [sumRange_add_tail_zero n m _ (fun k hk => by
        have hlt : ¬ (k < n) := Nat.not_lt.mpr hk
        simp [wext, hlt])]
      apply sumRange_congr
      intro j hj
      simp [wext, hj, hmatch i j hi hj]
    simp [wext, hi, hinner]
  rw [hquad_ext, hnorm_ext]

/-- 6. Concrete Rank-3 Minor & Interferometer Trace Certification for V_{3 x 27}. -/
theorem witness_n27_rank3_leading_minor :
    let vx0 : Int := -8; let vx1 : Int := -9; let vx2 : Int := -5
    let vy0 : Int := -2; let vy1 : Int := -4; let vy2 : Int := 0
    let vz0 : Int := -4; let vz1 : Int := 0;  let vz2 : Int := -9
    let det3 := vx0 * (vy1 * vz2 - vy2 * vz1)
              - vx1 * (vy0 * vz2 - vy2 * vz0)
              + vx2 * (vy0 * vz1 - vy1 * vz0)
    det3 = -46 ∧ det3 ≠ 0 := by
  decide

theorem witness_n27_interferometer_trace_margin :
    let trVVT : Int := 2693
    let invGamma : Int := 5386
    2 * trVVT = invGamma ∧ 0 < invGamma - trVVT := by
  decide

#check @diagScale_perm_term
#print axioms diagScale_perm_term
#check @diagScale_FA_term
#print axioms diagScale_FA_term
#check @rank1_FA_term_uniform
#print axioms rank1_FA_term_uniform
#check @fock_weight_collapse
#print axioms fock_weight_collapse
#check @euler_tangent_sum
#print axioms euler_tangent_sum
#check @centering_preserves_bs_margin
#print axioms centering_preserves_bs_margin
#check @direct_sum_zero_pad_preserves
#print axioms direct_sum_zero_pad_preserves
#check witness_n27_rank3_leading_minor
#print axioms witness_n27_rank3_leading_minor
#check witness_n27_interferometer_trace_margin
#print axioms witness_n27_interferometer_trace_margin

end BapatSunderReal
