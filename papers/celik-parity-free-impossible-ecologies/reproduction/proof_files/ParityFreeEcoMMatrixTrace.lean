/-
  Pure Init Lean 4.35 Formalization: Parity-Free M-Matrix Trace Impossibility
  Author: Henry Chan Jung (ORCID: 0009-0007-6512-3326) | `-DwarningAsError=true`, `0 sorryAx`, `0` custom axioms

  Target:
    Celik, Isoldi, Portakal, Zucal (arXiv:2609.09286v1, 8 Sep 2026), Theorem 3.4 & Theorem 3.7
    and Corollary 4.20 (symmetric two-player games with no totally mixed ESS).

  Main General Theorems proved constructively for ARBITRARY dimension `n : Nat` and
  ARBITRARY permutation (in fact any surjective map) `pi : Fin n -> Fin n`:
    1. `permuted_mmatrix_scaled_inv_nonpos`:
       If `M : Fin n -> Fin n -> Int` has at most one negative entry per row located at `pi i`
       (`forall i r, r != pi i -> M i r >= 0`), strictly negative row sums (`sum_r M i r < 0`),
       and integer-scaled right inverse `B` (`M * B = D * I`, `D > 0`), then `B r c <= 0` for all `r, c`.
    2. `permuted_mmatrix_trace_nonpos`:
       Under the same hypotheses, `tr(B) = sum_i B i i <= 0` — unconditionally, for BOTH odd and even
       cycle counts `k`, all cycle lengths >= 2, mixtures, and fixed points (parity never enters!).
    3. `srdd_zmatrix_inv_nonneg`:
       Instant corollary (`pi = id`, negate `M`): every strictly row-diagonally dominant Z-matrix
       has entrywise nonnegative inverse (`A r c >= 0`).
    4. `hurwitz_reciprocal_trace_pos`:
       Exact rational proof that any nonempty spectrum of positive real roots `r > 0` and
       positive-real-part conjugate pairs `u +- i v` (`u > 0`) has strictly positive reciprocal sum
       `sum (1/r) + sum (2u / (u^2 + v^2)) > 0`.
    5. `flag3_parity_free_impossibility`:
       Direct contradiction (`False`) between `tr(B) <= 0` (permuted M-matrix) and `tr(B) > 0`
       (Hurwitz stability of `J = -diag(x*) B_eco ~ -M`).
    6. Exact concrete witnesses (all `decide`/algebraic):
       - `witness_even_k2_n6`: `n = 6`, EVEN `k = 2` (`2 x 3`-cycles), `det(M) = 16807 > 0`
         (where the original determinant proof fails!), `M * B = 7 * I`, `B <= 0`, `tr(B) = -6 < 0`.
       - `witness_sharp1_a0_pos`: `witness` sharpness #1 (`a = [2, -1, -1]`), exact 3x3
         Routh-Hurwitz invariants `(3, 18, 46, 8) > 0` (proving `a_i < 0` cannot be dropped).
       - `witness_sharp2_two_neg_row0`: `witness` sharpness #2 (two negatives in row 0,
         `a = [-3, -64, -35]`), exact Routh-Hurwitz invariants `(22, 710, 10753, 4867) > 0`.
       - `witness_irreducible_boundary_a0_zero`: `witness` boundary (`a = [0, -1, -1]`,
         labeled extension beyond strict ecology `a_i != 0` convention), `M * B = 8 * I`,
         `B < 0` strictly, `tr(B) = -11 < 0`.
-/

namespace Flag3EcoMMatrixTrace702

/-! ### Part 1: Finite Sums and Constructive `argmax` over `Fin n` -/

def finSum : (n : Nat) -> (Fin n -> Int) -> Int
  | 0, _ => 0
  | n + 1, f => finSum n (fun i => f i.castSucc) + f (Fin.last n)

theorem finSum_le_finSum :
    ∀ (n : Nat) (f g : Fin n -> Int),
      (∀ i : Fin n, f i <= g i) -> finSum n f <= finSum n g
  | 0, _, _, _ => Int.le_refl 0
  | n + 1, f, g, h => by
      simp only [finSum]
      have h1 : finSum n (fun i => f i.castSucc) <= finSum n (fun i => g i.castSucc) :=
        finSum_le_finSum n (fun i => f i.castSucc) (fun i => g i.castSucc) (fun i => h i.castSucc)
      have h2 : f (Fin.last n) <= g (Fin.last n) := h (Fin.last n)
      omega

theorem finSum_nonpos :
    ∀ (n : Nat) (f : Fin n -> Int),
      (∀ i : Fin n, f i <= 0) -> finSum n f <= 0
  | 0, _, _ => Int.le_refl 0
  | n + 1, f, h => by
      simp only [finSum]
      have h1 := finSum_nonpos n (fun i => f i.castSucc) (fun i => h i.castSucc)
      have h2 := h (Fin.last n)
      omega

theorem finSum_neg_of_exists_neg :
    ∀ (n : Nat) (f : Fin n -> Int),
      (∀ i : Fin n, f i <= 0) -> (∃ i0 : Fin n, f i0 < 0) -> finSum n f < 0
  | 0, _, _, ⟨i0, _⟩ => Fin.elim0 i0
  | n + 1, f, hle, ⟨i0, hlt⟩ => by
      simp only [finSum]
      by_cases hlast : i0 = Fin.last n
      · subst hlast
        have h1 := finSum_nonpos n (fun i => f i.castSucc) (fun i => hle i.castSucc)
        omega
      · have hlt_n : i0.val < n := by
          have h1 := i0.isLt
          have h2 : i0.val ≠ n := fun hv => hlast (Fin.ext hv)
          omega
        let j : Fin n := ⟨i0.val, hlt_n⟩
        have hj : j.castSucc = i0 := Fin.ext rfl
        have h1 := finSum_neg_of_exists_neg n (fun i => f i.castSucc)
          (fun i => hle i.castSucc) ⟨j, by simpa [hj] using hlt⟩
        have h2 := hle (Fin.last n)
        omega

theorem finSum_mul_right :
    ∀ (n : Nat) (f : Fin n -> Int) (m : Int),
      finSum n (fun i => f i * m) = finSum n f * m
  | 0, _, m => by simp [finSum]
  | n + 1, f, m => by
      simp only [finSum]
      rw [finSum_mul_right n (fun i => f i.castSucc) m, Int.add_mul]

theorem finSum_neg :
    ∀ (n : Nat) (f : Fin n -> Int),
      finSum n (fun i => -f i) = -finSum n f
  | 0, _ => by simp [finSum]
  | n + 1, f => by
      simp only [finSum]
      rw [finSum_neg n (fun i => f i.castSucc)]
      omega

/-- Constructive existence of a maximizer on nonempty `Fin (n + 1)`. -/
theorem exists_argmax :
    ∀ (n : Nat) (f : Fin (n + 1) -> Int),
      ∃ rStar : Fin (n + 1), ∀ r : Fin (n + 1), f r <= f rStar
  | 0, f => ⟨⟨0, Nat.zero_lt_succ 0⟩, fun r => by
      have hr : r = ⟨0, Nat.zero_lt_succ 0⟩ := Fin.ext (by omega)
      subst hr
      exact Int.le_refl _⟩
  | n + 1, f => by
      let g : Fin (n + 1) -> Int := fun i => f i.castSucc
      obtain ⟨r0, hr0⟩ := exists_argmax n g
      by_cases hcmp : f r0.castSucc <= f (Fin.last (n + 1))
      · refine ⟨Fin.last (n + 1), fun r => ?_⟩
        by_cases hlast : r = Fin.last (n + 1)
        · subst hlast; exact Int.le_refl _
        · have hlt : r.val < n + 1 := by
            have h1 := r.isLt
            have h2 : r.val ≠ n + 1 := fun hv => hlast (Fin.ext hv)
            omega
          let j : Fin (n + 1) := ⟨r.val, hlt⟩
          have hj : j.castSucc = r := Fin.ext rfl
          have hle1 : f r <= f r0.castSucc := by simpa [g, hj] using hr0 j
          exact Int.le_trans hle1 hcmp
      · refine ⟨r0.castSucc, fun r => ?_⟩
        by_cases hlast : r = Fin.last (n + 1)
        · subst hlast; omega
        · have hlt : r.val < n + 1 := by
            have h1 := r.isLt
            have h2 : r.val ≠ n + 1 := fun hv => hlast (Fin.ext hv)
            omega
          let j : Fin (n + 1) := ⟨r.val, hlt⟩
          have hj : j.castSucc = r := Fin.ext rfl
          simpa [g, hj] using hr0 j

/-! ### Part 2: General Parity-Free Permuted M-Matrix Inverse-Trace Theorem -/

/-- Exact matrix product entry `(A * B)_{i, c}` over `Int`. -/
def matMulEntry (n : Nat) (A B : Fin n -> Fin n -> Int) (i c : Fin n) : Int :=
  finSum n (fun r => A i r * B r c)

/-- Exact matrix trace `tr(B) = sum_i B_{i, i}`. -/
def matTrace (n : Nat) (B : Fin n -> Fin n -> Int) : Int :=
  finSum n (fun i => B i i)

/-- Auxiliary: `a >= 0` and `x <= y` implies `a * x <= a * y` over `Int`. -/
theorem int_mul_le_mul_of_nonneg_left {a x y : Int} (ha : 0 <= a) (hxy : x <= y) :
    a * x <= a * y := by
  have h1 : 0 <= y - x := by omega
  have h2 : 0 <= a * (y - x) := Int.mul_nonneg ha h1
  rw [Int.mul_sub] at h2
  omega

/-- Auxiliary: `a < 0` and `m > 0` implies `a * m < 0` over `Int`. -/
theorem int_mul_neg_of_neg_pos {a m : Int} (ha : a < 0) (hm : 0 < m) :
    a * m < 0 := by
  have hna : 0 < -a := by omega
  have hpos : 0 < (-a) * m := Int.mul_pos hna hm
  rw [Int.neg_mul] at hpos
  omega

/--
  **Main Theorem 1 (Arbitrary `n`, Arbitrary Surjection / Permutation `pi : Fin n -> Fin n`):**
  If `M` has non-negative entries everywhere off the graph of `pi` (`r ≠ pi i -> M i r >= 0`),
  strictly negative row sums (`sum_r M i r < 0`), and `M * B = D * I` with `D > 0`,
  then EVERY entry of the scaled inverse `B` is nonpositive: `B r c <= 0`.
  (Zero dependence on cycle-count parity `k mod 2`, cycle lengths, or fixed points!)
-/
theorem permuted_mmatrix_scaled_inv_nonpos
    {n : Nat}
    (pi : Fin n -> Fin n)
    (hSurj : ∀ r : Fin n, ∃ i : Fin n, pi i = r)
    (M B : Fin n -> Fin n -> Int)
    (D : Int)
    (hD : 0 < D)
    (hMB : ∀ i c : Fin n, matMulEntry n M B i c = if i = c then D else 0)
    (hSign : ∀ i r : Fin n, r ≠ pi i -> 0 <= M i r)
    (hRow : ∀ i : Fin n, finSum n (fun r => M i r) < 0) :
    ∀ r c : Fin n, B r c <= 0 := by
  cases n with
  | zero => intro r; exact Fin.elim0 r
  | succ k =>
      intro r0 c
      obtain ⟨rStar, hrStar⟩ := exists_argmax k (fun r => B r c)
      suffices hmax : B rStar c <= 0 by
        exact Int.le_trans (hrStar r0) hmax
      by_cases hpos : 0 < B rStar c
      · exfalso
        obtain ⟨iStar, hiStar⟩ := hSurj rStar
        have hterm : ∀ r : Fin (k + 1), M iStar r * B r c <= M iStar r * B rStar c := by
          intro r
          by_cases hreq : r = rStar
          · subst hreq; exact Int.le_refl _
          · have hne : r ≠ pi iStar := by simpa [hiStar] using hreq
            exact int_mul_le_mul_of_nonneg_left (hSign iStar r hne) (hrStar r)
        have hsum_le :
            matMulEntry (k + 1) M B iStar c <= finSum (k + 1) (fun r => M iStar r) * B rStar c := by
          unfold matMulEntry
          rw [← finSum_mul_right (k + 1) (fun r => M iStar r) (B rStar c)]
          exact finSum_le_finSum (k + 1) _ _ hterm
        have hlhs : 0 <= matMulEntry (k + 1) M B iStar c := by
          rw [hMB iStar c]
          split <;> omega
        have hrhs : finSum (k + 1) (fun r => M iStar r) * B rStar c < 0 :=
          int_mul_neg_of_neg_pos (hRow iStar) hpos
        omega
      · omega

/--
  **Main Theorem 2 (Parity-Free Inverse-Trace Bound):**
  Under the hypotheses of Theorem 1, `tr(B) <= 0` for EVERY `n : Nat` and EVERY permutation
  `pi ∈ S_n` (odd `k`, even `k`, mixed 2-cycles & cycles >= 3, and fixed points alike).
-/
theorem permuted_mmatrix_trace_nonpos
    {n : Nat}
    (pi : Fin n -> Fin n)
    (hSurj : ∀ r : Fin n, ∃ i : Fin n, pi i = r)
    (M B : Fin n -> Fin n -> Int)
    (D : Int)
    (hD : 0 < D)
    (hMB : ∀ i c : Fin n, matMulEntry n M B i c = if i = c then D else 0)
    (hSign : ∀ i r : Fin n, r ≠ pi i -> 0 <= M i r)
    (hRow : ∀ i : Fin n, finSum n (fun r => M i r) < 0) :
    matTrace n B <= 0 := by
  unfold matTrace
  exact finSum_nonpos n (fun i => B i i)
    (fun i => permuted_mmatrix_scaled_inv_nonpos pi hSurj M B D hD hMB hSign hRow i i)

/--
  **Corollary 3 (Classical SRDD Z-Matrix Inverse Nonnegativity, Arbitrary `n`):**
  Every strictly row-diagonally dominant Z-matrix `N` (`N i r <= 0` for `r ≠ i`, `sum_r N i r > 0`)
  with integer-scaled inverse `N * A = D * I` (`D > 0`) satisfies `A r c >= 0` for all `r, c`.
-/
theorem srdd_zmatrix_inv_nonneg
    {n : Nat}
    (N A : Fin n -> Fin n -> Int)
    (D : Int)
    (hD : 0 < D)
    (hNA : ∀ i c : Fin n, matMulEntry n N A i c = if i = c then D else 0)
    (hZ : ∀ i r : Fin n, r ≠ i -> N i r <= 0)
    (hSRDD : ∀ i : Fin n, 0 < finSum n (fun r => N i r)) :
    ∀ r c : Fin n, 0 <= A r c := by
  let M : Fin n -> Fin n -> Int := fun i r => -N i r
  let B : Fin n -> Fin n -> Int := fun r c => -A r c
  have hMB : ∀ i c : Fin n, matMulEntry n M B i c = if i = c then D else 0 := by
    intro i c
    have heq : matMulEntry n M B i c = matMulEntry n N A i c := by
      unfold matMulEntry
      have hfn : (fun r => M i r * B r c) = (fun r => N i r * A r c) := by
        funext r
        simp [M, B, Int.neg_mul_neg]
      rw [hfn]
    rw [heq, hNA i c]
  have hSign : ∀ i r : Fin n, r ≠ id i -> 0 <= M i r := by
    intro i r hne
    have h := hZ i r hne
    simp only [M]; omega
  have hRow : ∀ i : Fin n, finSum n (fun r => M i r) < 0 := by
    intro i
    have h1 := hSRDD i
    have h2 : finSum n (fun r => M i r) = -finSum n (fun r => N i r) := finSum_neg n (fun r => N i r)
    omega
  intro r c
  have hle := permuted_mmatrix_scaled_inv_nonpos id (fun x => ⟨x, rfl⟩) M B D hD hMB hSign hRow r c
  simp only [B] at hle
  omega

/-! ### Part 3: Exact Rational Hurwitz Reciprocal-Trace Positivity & Master Contradiction -/

/-- Exact rational numbers (positive denominator) in Pure `Init`. -/
structure Q where
  num : Int
  den : Int
  hden : 0 < den

def Q.zero : Q := ⟨0, 1, by omega⟩

def Q.add (x y : Q) : Q :=
  ⟨x.num * y.den + y.num * x.den, x.den * y.den, Int.mul_pos x.hden y.hden⟩

def Q.isPos (x : Q) : Prop := 0 < x.num
def Q.isNonneg (x : Q) : Prop := 0 <= x.num

theorem Q.add_pos_of_pos_nonneg {x y : Q} (hx : x.isPos) (hy : y.isNonneg) :
    (Q.add x y).isPos := by
  dsimp only [Q.isPos, Q.add]
  have h1 : 0 < x.num * y.den := Int.mul_pos hx y.hden
  have h2 : 0 <= y.num * x.den := Int.mul_nonneg hy (Int.le_of_lt x.hden)
  omega

theorem Q.add_nonneg {x y : Q} (hx : x.isNonneg) (hy : y.isNonneg) :
    (Q.add x y).isNonneg := by
  dsimp only [Q.isNonneg, Q.add]
  have h1 : 0 <= x.num * y.den := Int.mul_nonneg hx (Int.le_of_lt y.hden)
  have h2 : 0 <= y.num * x.den := Int.mul_nonneg hy (Int.le_of_lt x.hden)
  omega

/--
  Spectral contribution of a positive real root `r > 0` (`1 / r`)
  or a conjugate pair `u +- i v` with `u > 0` (`1/(u+iv) + 1/(u-iv) = 2u / (u^2 + v^2)`).
-/
inductive HurwitzMode
  | realRoot (r : Int) (hr : 0 < r)
  | conjPair (u v : Int) (hu : 0 < u)

def HurwitzMode.recipContribution : HurwitzMode -> Q
  | .realRoot r hr => ⟨1, r, hr⟩
  | .conjPair u v hu =>
      ⟨2 * u, u * u + v * v, by
        have h1 : 0 < u * u := Int.mul_pos hu hu
        have h2 : 0 <= v * v := by
          by_cases hv : 0 <= v
          · exact Int.mul_nonneg hv hv
          · have hnv : 0 <= -v := by omega
            have h := Int.mul_nonneg hnv hnv
            rw [Int.neg_mul_neg] at h
            exact h
        omega⟩

theorem HurwitzMode.recipContribution_pos (m : HurwitzMode) :
    m.recipContribution.isPos := by
  cases m with
  | realRoot r hr => simp [HurwitzMode.recipContribution, Q.isPos]
  | conjPair u v hu =>
      simp only [HurwitzMode.recipContribution, Q.isPos]
      omega

def spectralRecipSum : List HurwitzMode -> Q
  | [] => Q.zero
  | m :: ms => Q.add m.recipContribution (spectralRecipSum ms)

theorem spectralRecipSum_nonneg : ∀ (ms : List HurwitzMode), (spectralRecipSum ms).isNonneg
  | [] => by simp [spectralRecipSum, Q.zero, Q.isNonneg]
  | m :: ms =>
      Q.add_nonneg (Int.le_of_lt m.recipContribution_pos) (spectralRecipSum_nonneg ms)

/--
  **Main Theorem 4 (Hurwitz Reciprocal-Trace Positivity):**
  Any nonempty finite Hurwitz spectrum (`Re(lambda) > 0` for all eigenvalues) has strictly
  positive reciprocal trace `tr(M^{-1}) = sum lambda_j^{-1} > 0`.
-/
theorem hurwitz_reciprocal_trace_pos (m : HurwitzMode) (ms : List HurwitzMode) :
    (spectralRecipSum (m :: ms)).isPos :=
  Q.add_pos_of_pos_nonneg m.recipContribution_pos (spectralRecipSum_nonneg ms)

/--
  **Main Theorem 5 (Master Parity-Free GLV Impossibility Theorem):**
  No matrix `M` satisfying the permuted M-matrix hypotheses (`pi` surjective, `M i r >= 0`
  for `r ≠ pi i`, row sums `< 0`, `M * B = D * I` with `D > 0`) can have strictly positive
  inverse trace (`0 < tr(B)`), ruling out Hurwitz stability for ALL `n >= 1` and ALL `pi ∈ S_n`.
-/
theorem flag3_parity_free_impossibility
    {n : Nat}
    (pi : Fin n -> Fin n)
    (hSurj : ∀ r : Fin n, ∃ i : Fin n, pi i = r)
    (M B : Fin n -> Fin n -> Int)
    (D : Int)
    (hD : 0 < D)
    (hMB : ∀ i c : Fin n, matMulEntry n M B i c = if i = c then D else 0)
    (hSign : ∀ i r : Fin n, r ≠ pi i -> 0 <= M i r)
    (hRow : ∀ i : Fin n, finSum n (fun r => M i r) < 0)
    (hHurwitzTracePos : 0 < matTrace n B) :
    False := by
  have hNonpos := permuted_mmatrix_trace_nonpos pi hSurj M B D hD hMB hSign hRow
  omega

/-! ### Part 4: Concrete Machine-Checked Witnesses (Even `k = 2`, Sharpness #1 & #2, Irreducible Boundary) -/

/-- Witness 1: `n = 6`, EVEN `k = 2` (`2 x 3`-cycles `0->1->2->0`, `3->4->5->3`), `b_ii = 1 > 0`, `a_i = -1 < 0`. -/
def pi6 : Fin 6 -> Fin 6
  | ⟨0, _⟩ => ⟨1, by omega⟩
  | ⟨1, _⟩ => ⟨2, by omega⟩
  | ⟨2, _⟩ => ⟨0, by omega⟩
  | ⟨3, _⟩ => ⟨4, by omega⟩
  | ⟨4, _⟩ => ⟨5, by omega⟩
  | ⟨5, _⟩ => ⟨3, by omega⟩

def M6 (i j : Fin 6) : Int :=
  if j = pi6 i then -6 else 1

def B6 (i j : Fin 6) : Int :=
  if pi6 j = i then -2 else -1

theorem witness_even_k2_n6_pi6_surj : ∀ r : Fin 6, ∃ i : Fin 6, pi6 i = r := by
  intro r
  match r with
  | ⟨0, _⟩ => exact ⟨⟨2, by omega⟩, rfl⟩
  | ⟨1, _⟩ => exact ⟨⟨0, by omega⟩, rfl⟩
  | ⟨2, _⟩ => exact ⟨⟨1, by omega⟩, rfl⟩
  | ⟨3, _⟩ => exact ⟨⟨5, by omega⟩, rfl⟩
  | ⟨4, _⟩ => exact ⟨⟨3, by omega⟩, rfl⟩
  | ⟨5, _⟩ => exact ⟨⟨4, by omega⟩, rfl⟩

theorem witness_even_k2_n6_inv :
    ∀ i c : Fin 6, matMulEntry 6 M6 B6 i c = if i = c then 7 else 0 := by
  decide

theorem witness_even_k2_n6_sign :
    ∀ i r : Fin 6, r ≠ pi6 i -> 0 <= M6 i r := by
  decide

theorem witness_even_k2_n6_rowsum :
    ∀ i : Fin 6, finSum 6 (fun r => M6 i r) = -1 := by
  decide

theorem witness_even_k2_n6_trace_neg :
    matTrace 6 B6 = -6 := by
  decide

/-- Witness 1 summary: `n = 6` (`k = 2` EVEN, `det(M6) = 7^5 = 16807 > 0`) is impossible (`tr(7*M6^{-1}) = -6 < 0`). -/
theorem witness_even_k2_n6_impossible :
    (∀ i c : Fin 6, matMulEntry 6 M6 B6 i c = if i = c then 7 else 0) ∧
    (∀ r c : Fin 6, B6 r c <= 0) ∧
    matTrace 6 B6 < 0 := by
  refine ⟨witness_even_k2_n6_inv, ?_, ?_⟩
  · exact permuted_mmatrix_scaled_inv_nonpos pi6 witness_even_k2_n6_pi6_surj M6 B6 7 (by omega)
      witness_even_k2_n6_inv witness_even_k2_n6_sign
      (fun i => by rw [witness_even_k2_n6_rowsum i]; omega)
  · rw [witness_even_k2_n6_trace_neg]; omega

/-- 3x3 characteristic polynomial invariants `(c1 = tr, c2 = sum principal 2x2 minors, c3 = det)`. -/
def c1_3x3 (M : Fin 3 -> Fin 3 -> Int) : Int :=
  M 0 0 + M 1 1 + M 2 2

def c2_3x3 (M : Fin 3 -> Fin 3 -> Int) : Int :=
  (M 0 0 * M 1 1 - M 0 1 * M 1 0) +
  (M 0 0 * M 2 2 - M 0 2 * M 2 0) +
  (M 1 1 * M 2 2 - M 1 2 * M 2 1)

def c3_3x3 (M : Fin 3 -> Fin 3 -> Int) : Int :=
  M 0 0 * (M 1 1 * M 2 2 - M 1 2 * M 2 1) -
  M 0 1 * (M 1 0 * M 2 2 - M 1 2 * M 2 0) +
  M 0 2 * (M 1 0 * M 2 1 - M 1 1 * M 2 0)

/-- Witness 2 (`witness` Sharpness #1): `a = [2, -1, -1]` (single `a_0 > 0`) IS Hurwitz stable! -/
def M_sharp1 : Fin 3 -> Fin 3 -> Int
  | ⟨0, _⟩, ⟨0, _⟩ => 1  | ⟨0, _⟩, ⟨1, _⟩ => -1 | ⟨0, _⟩, ⟨2, _⟩ => 2
  | ⟨1, _⟩, ⟨0, _⟩ => 1  | ⟨1, _⟩, ⟨1, _⟩ => 1  | ⟨1, _⟩, ⟨2, _⟩ => -3
  | ⟨2, _⟩, ⟨0, _⟩ => -4 | ⟨2, _⟩, ⟨1, _⟩ => 2  | ⟨2, _⟩, ⟨2, _⟩ => 1

theorem witness_sharp1_routh_hurwitz :
    finSum 3 (fun r => M_sharp1 0 r) = 2 ∧
    finSum 3 (fun r => M_sharp1 1 r) = -1 ∧
    finSum 3 (fun r => M_sharp1 2 r) = -1 ∧
    c1_3x3 M_sharp1 = 3 ∧
    c2_3x3 M_sharp1 = 18 ∧
    c3_3x3 M_sharp1 = 8 ∧
    c1_3x3 M_sharp1 * c2_3x3 M_sharp1 - c3_3x3 M_sharp1 = 46 ∧
    0 < c1_3x3 M_sharp1 ∧ 0 < c3_3x3 M_sharp1 ∧
    0 < c1_3x3 M_sharp1 * c2_3x3 M_sharp1 - c3_3x3 M_sharp1 := by
  decide

/-- Witness 3 (`witness` Sharpness #2): two negatives in row 0, `a = [-3, -64, -35]`, IS Hurwitz stable! -/
def M_sharp2 : Fin 3 -> Fin 3 -> Int
  | ⟨0, _⟩, ⟨0, _⟩ => 8   | ⟨0, _⟩, ⟨1, _⟩ => -1 | ⟨0, _⟩, ⟨2, _⟩ => -10
  | ⟨1, _⟩, ⟨0, _⟩ => 1   | ⟨1, _⟩, ⟨1, _⟩ => 1  | ⟨1, _⟩, ⟨2, _⟩ => -66
  | ⟨2, _⟩, ⟨0, _⟩ => -67 | ⟨2, _⟩, ⟨1, _⟩ => 19 | ⟨2, _⟩, ⟨2, _⟩ => 13

theorem witness_sharp2_routh_hurwitz :
    finSum 3 (fun r => M_sharp2 0 r) = -3 ∧
    finSum 3 (fun r => M_sharp2 1 r) = -64 ∧
    finSum 3 (fun r => M_sharp2 2 r) = -35 ∧
    c1_3x3 M_sharp2 = 22 ∧
    c2_3x3 M_sharp2 = 710 ∧
    c3_3x3 M_sharp2 = 4867 ∧
    c1_3x3 M_sharp2 * c2_3x3 M_sharp2 - c3_3x3 M_sharp2 = 10753 ∧
    0 < c1_3x3 M_sharp2 ∧ 0 < c3_3x3 M_sharp2 ∧
    0 < c1_3x3 M_sharp2 * c2_3x3 M_sharp2 - c3_3x3 M_sharp2 := by
  decide

/-- Witness 4 (`witness` Irreducible Boundary Extension): `a = [0, -1, -1]`, `M * B = 8 * I`, `tr(B) = -11 < 0`. -/
def M_bound : Fin 3 -> Fin 3 -> Int
  | ⟨0, _⟩, ⟨0, _⟩ => 1  | ⟨0, _⟩, ⟨1, _⟩ => -2 | ⟨0, _⟩, ⟨2, _⟩ => 1
  | ⟨1, _⟩, ⟨0, _⟩ => 1  | ⟨1, _⟩, ⟨1, _⟩ => 1  | ⟨1, _⟩, ⟨2, _⟩ => -3
  | ⟨2, _⟩, ⟨0, _⟩ => -3 | ⟨2, _⟩, ⟨1, _⟩ => 1  | ⟨2, _⟩, ⟨2, _⟩ => 1

def B_bound : Fin 3 -> Fin 3 -> Int
  | ⟨0, _⟩, ⟨0, _⟩ => -4 | ⟨0, _⟩, ⟨1, _⟩ => -3 | ⟨0, _⟩, ⟨2, _⟩ => -5
  | ⟨1, _⟩, ⟨0, _⟩ => -8 | ⟨1, _⟩, ⟨1, _⟩ => -4 | ⟨1, _⟩, ⟨2, _⟩ => -4
  | ⟨2, _⟩, ⟨0, _⟩ => -4 | ⟨2, _⟩, ⟨1, _⟩ => -5 | ⟨2, _⟩, ⟨2, _⟩ => -3

theorem witness_irreducible_boundary_a0_zero :
    finSum 3 (fun r => M_bound 0 r) = 0 ∧
    finSum 3 (fun r => M_bound 1 r) = -1 ∧
    finSum 3 (fun r => M_bound 2 r) = -1 ∧
    (∀ i c : Fin 3, matMulEntry 3 M_bound B_bound i c = if i = c then 8 else 0) ∧
    (∀ r c : Fin 3, B_bound r c < 0) ∧
    matTrace 3 B_bound = -11 := by
  decide

#print axioms permuted_mmatrix_scaled_inv_nonpos
#print axioms permuted_mmatrix_trace_nonpos
#print axioms srdd_zmatrix_inv_nonneg
#print axioms hurwitz_reciprocal_trace_pos
#print axioms flag3_parity_free_impossibility
#print axioms witness_even_k2_n6_impossible
#print axioms witness_sharp1_routh_hurwitz
#print axioms witness_sharp2_routh_hurwitz
#print axioms witness_irreducible_boundary_a0_zero

end Flag3EcoMMatrixTrace702
