/-
  Pure `Init` Lean 4 Formalization for
  Quantum Information /
  Holographic Multi-Entropy `hep-th` / `quant-ph`):
  Abstract Gaussian-Integer Matrix Lemmas Underlying Rényi-2 Multi-Entropy Monotonicity,
  Positivity, Exact Rank-1 Equality Characterization, and Sharp Cauchy-Schwarz Gap.

  Intended zero Mathlib, zero `sorryAx`, zero `native_decide`, zero custom axioms (source provided for independent compilation; no axiom output bundled).
  Provided as source; Lean 4 was not installed in the packaging environment.

  Intended to prove (not compiled in the packaging environment) for ALL finite dimensions `m, n : Nat` and ALL Gaussian-integer
  matrices `M : Nat → Nat → Zi` (scaling clears any Gaussian-rational Q[i] denominator):
    1. Exact Lagrange 2x2-minor identity:
         2 * ((Tr B)^2 - Tr(B^2)) = ∑_{a,b < m} ∑_{j,k < n} |M_{a,j} M_{b,k} - M_{a,k} M_{b,j}|^2
    2. Unconditional All-Dimension Monotonicity: (Tr B)^2 >= Tr(B^2)
    3. Exact Equality IFF: (Tr B)^2 = Tr(B^2) ↔ all 2x2 minors of M vanish (rank(M) <= 1)
    4. Unconditional Positivity (positivity question of Gadde et al., JHEP 2024, Sec. 7, at n=2):
         M ≠ 0 → Tr(B) > 0 ∧ Tr(B^2) > 0
    5. Sharp Cauchy-Schwarz Upper Bound:
         n * Tr(B^2) >= (Tr B)^2  AND  m * Tr(B^2) >= (Tr B)^2
    6. Exact Involution-Transpose Identity (from Hermiticity of block operator K):
         (∀ u < m, ∀ v < n, M (tauC u) (tauD v) = conj (M u v)) →
         B (tauD j) (tauD k) = B k j  (replica-contraction bridge proved in text, not in Lean)
    7. Involution marker at n=2 (concrete checks for T_2, T_3):
         T_2^T = T_2 vs T_3^T ≠ T_3, and Jansma display following Eq. (28) trace h_{0,1}(n) = 2 - 2^(2n-3)
         satisfies h_{0,1}(2) = 0 and h_{0,1}(n) <= -6 < 0 for ALL n >= 3.
-/

namespace Renyi2MultiEntropy

/-- Gaussian integers Z[i]. -/
structure Zi where
  re : Int
  im : Int
deriving DecidableEq, Repr

def z0 : Zi := ⟨0, 0⟩
def zAdd (a b : Zi) : Zi := ⟨a.re + b.re, a.im + b.im⟩
def zSub (a b : Zi) : Zi := ⟨a.re - b.re, a.im - b.im⟩
def zMul (a b : Zi) : Zi := ⟨a.re * b.re - a.im * b.im, a.re * b.im + a.im * b.re⟩
def zConj (a : Zi) : Zi := ⟨a.re, -a.im⟩
def zAbsSq (a : Zi) : Int := a.re * a.re + a.im * a.im

theorem int_sq_nonneg (x : Int) : x * x >= 0 := by
  by_cases hx : x >= 0
  · exact Int.mul_nonneg hx hx
  · have hneg : -x >= 0 := by omega
    have hmul : (-x) * (-x) >= 0 := Int.mul_nonneg hneg hneg
    have heq : (-x) * (-x) = x * x := by grind
    omega

theorem zAbsSq_nonneg (a : Zi) : zAbsSq a >= 0 := by
  unfold zAbsSq
  have h1 : a.re * a.re >= 0 := int_sq_nonneg a.re
  have h2 : a.im * a.im >= 0 := int_sq_nonneg a.im
  omega

theorem zAbsSq_eq_zero_iff (a : Zi) : zAbsSq a = 0 ↔ a = z0 := by
  cases a with
  | mk r i =>
    unfold zAbsSq z0
    constructor
    · intro h
      dsimp only at h
      have hr : r * r >= 0 := int_sq_nonneg r
      have hi : i * i >= 0 := int_sq_nonneg i
      have hr0 : r * r = 0 := by omega
      have hi0 : i * i = 0 := by omega
      have hre : r = 0 := by
        rcases Int.mul_eq_zero.mp hr0 with h1 | h1 <;> exact h1
      have him : i = 0 := by
        rcases Int.mul_eq_zero.mp hi0 with h1 | h1 <;> exact h1
      subst hre; subst him; rfl
    · intro h; cases h; simp

theorem zAbsSq_pos_of_ne_zero (a : Zi) (ha : a ≠ z0) : zAbsSq a > 0 := by
  have hnn := zAbsSq_nonneg a
  have hnz : zAbsSq a ≠ 0 := fun h => ha ((zAbsSq_eq_zero_iff a).mp h)
  omega

/-- Finite integer sum ∑_{i=0}^{n-1} f i. -/
def natSum : Nat → (Nat → Int) → Int
  | 0, _ => 0
  | n + 1, f => natSum n f + f n

/-- Finite Gaussian-integer sum ∑_{i=0}^{n-1} f i. -/
def zSum : Nat → (Nat → Zi) → Zi
  | 0, _ => z0
  | n + 1, f => zAdd (zSum n f) (f n)

theorem zSum_re (n : Nat) (f : Nat → Zi) :
    (zSum n f).re = natSum n (fun i => (f i).re) := by
  induction n with
  | zero => rfl
  | succ k ih => simp only [zSum, zAdd, natSum, ih]

theorem zSum_im (n : Nat) (f : Nat → Zi) :
    (zSum n f).im = natSum n (fun i => (f i).im) := by
  induction n with
  | zero => rfl
  | succ k ih => simp only [zSum, zAdd, natSum, ih]

theorem natSum_congr (n : Nat) (f g : Nat → Int) (h : ∀ i, i < n → f i = g i) :
    natSum n f = natSum n g := by
  induction n with
  | zero => rfl
  | succ k ih =>
    simp only [natSum]
    rw [ih (fun i hi => h i (by omega)), h k (by omega)]

theorem natSum_zero (n : Nat) : natSum n (fun _ => 0) = 0 := by
  induction n with
  | zero => rfl
  | succ k ih => simp only [natSum, ih]; omega

theorem natSum_add (n : Nat) (f g : Nat → Int) :
    natSum n (fun i => f i + g i) = natSum n f + natSum n g := by
  induction n with
  | zero => simp [natSum]
  | succ k ih => simp only [natSum, ih]; omega

theorem natSum_sub (n : Nat) (f g : Nat → Int) :
    natSum n (fun i => f i - g i) = natSum n f - natSum n g := by
  induction n with
  | zero => simp [natSum]
  | succ k ih => simp only [natSum, ih]; omega

theorem natSum_mul_left (n : Nat) (c : Int) (f : Nat → Int) :
    natSum n (fun i => c * f i) = c * natSum n f := by
  induction n with
  | zero => simp [natSum]
  | succ k ih => simp only [natSum, ih, Int.mul_add]

theorem natSum_mul_right (n : Nat) (f : Nat → Int) (c : Int) :
    natSum n (fun i => f i * c) = natSum n f * c := by
  induction n with
  | zero => simp [natSum]
  | succ k ih => simp only [natSum, ih, Int.add_mul]

theorem natSum_mul_natSum (m n : Nat) (f g : Nat → Int) :
    natSum m f * natSum n g = natSum m (fun a => natSum n (fun b => f a * g b)) := by
  rw [← natSum_mul_right]
  apply natSum_congr
  intro a _
  rw [← natSum_mul_left]

theorem natSum_swap (m n : Nat) (f : Nat → Nat → Int) :
    natSum m (fun a => natSum n (fun b => f a b)) =
    natSum n (fun b => natSum m (fun a => f a b)) := by
  induction m with
  | zero =>
    simp only [natSum]
    symm
    exact natSum_zero n
  | succ k ih =>
    simp only [natSum, ih, ← natSum_add]

theorem natSum_nonneg (n : Nat) (f : Nat → Int) (h : ∀ i, i < n → f i >= 0) :
    natSum n f >= 0 := by
  induction n with
  | zero => simp [natSum]
  | succ k ih =>
    simp only [natSum]
    have h1 := ih (fun i hi => h i (by omega))
    have h2 := h k (by omega)
    omega

theorem natSum_le_natSum (n : Nat) (f g : Nat → Int) (h : ∀ i, i < n → f i <= g i) :
    natSum n f <= natSum n g := by
  induction n with
  | zero => simp [natSum]
  | succ k ih =>
    simp only [natSum]
    have h1 := ih (fun i hi => h i (by omega))
    have h2 := h k (by omega)
    omega

theorem natSum_eq_zero_iff (n : Nat) (f : Nat → Int) (hnn : ∀ i, i < n → f i >= 0) :
    natSum n f = 0 ↔ ∀ i, i < n → f i = 0 := by
  induction n with
  | zero =>
    simp only [natSum]
    exact ⟨fun _ _ hi => absurd hi (Nat.not_lt_zero _), fun _ => trivial⟩
  | succ k ih =>
    simp only [natSum]
    have hnn_k : ∀ i, i < k → f i >= 0 := fun i hi => hnn i (by omega)
    have hsum_nn := natSum_nonneg k f hnn_k
    have hfk_nn := hnn k (by omega)
    constructor
    · intro h0 i hi
      have hs0 : natSum k f = 0 := by omega
      have hfk0 : f k = 0 := by omega
      by_cases hik : i < k
      · exact (ih hnn_k).mp hs0 i hik
      · have : i = k := by omega
        subst this; exact hfk0
    · intro hall
      have hs0 : natSum k f = 0 := (ih hnn_k).mpr (fun i hi => hall i (by omega))
      have hfk0 : f k = 0 := hall k (by omega)
      omega

theorem natSum_pos_of_exists_pos (n : Nat) (f : Nat → Int)
    (hnn : ∀ i, i < n → f i >= 0) (j : Nat) (hj : j < n) (hpos : f j > 0) :
    natSum n f > 0 := by
  have hge := natSum_nonneg n f hnn
  have hnz : natSum n f ≠ 0 := by
    intro h0
    have := (natSum_eq_zero_iff n f hnn).mp h0 j hj
    omega
  omega

/-- Single-point evaluation helper for involution reindexing. -/
theorem natSum_single (m idx : Nat) (hidx : idx < m) (v : Int) :
    natSum m (fun u => if u = idx then v else 0) = v := by
  induction m with
  | zero => omega
  | succ k ih =>
    simp only [natSum]
    by_cases heq : k = idx
    · subst heq
      have h0 : natSum k (fun u => if u = k then v else 0) = 0 := by
        rw [natSum_congr k _ (fun _ => 0) (fun u hu => by
          have : u ≠ k := by omega
          simp [this])]
        exact natSum_zero k
      simp [h0]
    · have hlt : idx < k := by omega
      have hne : (if k = idx then v else 0) = 0 := by simp [heq]
      rw [ih hlt, hne]; omega

/-- Involution reindexing on {0, ..., m-1}: if τ maps {0..m-1} to itself with τ(τ u) = u,
    then ∑_{u < m} f(τ u) = ∑_{u < m} f u. -/
theorem natSum_involution (m : Nat) (τ : Nat → Nat) (f : Nat → Int)
    (hbound : ∀ u, u < m → τ u < m)
    (hinvol : ∀ u, u < m → τ (τ u) = u) :
    natSum m (fun u => f (τ u)) = natSum m f := by
  have h1 : natSum m (fun u => f (τ u)) =
      natSum m (fun u => natSum m (fun w => if w = τ u then f w else 0)) := by
    apply natSum_congr
    intro u hu
    have hc : natSum m (fun w => if w = τ u then f w else 0) =
        natSum m (fun w => if w = τ u then f (τ u) else 0) := by
      apply natSum_congr
      intro w _
      by_cases hw : w = τ u
      · simp only [hw, ↓reduceIte]
      · simp only [hw, ↓reduceIte]
    rw [hc, natSum_single m (τ u) (hbound u hu) (f (τ u))]
  rw [h1, natSum_swap]
  apply natSum_congr
  intro w hw
  have h2 : natSum m (fun u => if w = τ u then f w else 0) =
      natSum m (fun u => if u = τ w then f w else 0) := by
    apply natSum_congr
    intro u hu
    by_cases heq : w = τ u
    · have huw : u = τ w := by rw [heq, hinvol u hu]
      rw [ite_eq_left_iff.mpr (fun hn => absurd heq hn), ite_eq_left_iff.mpr (fun hn => absurd huw hn)]
    · have huw : u ≠ τ w := by
        intro h
        apply heq
        rw [h, hinvol w hw]
      rw [ite_eq_right_iff.mpr (fun hp => absurd hp heq), ite_eq_right_iff.mpr (fun hp => absurd hp huw)]
  rw [h2]
  exact natSum_single m (τ w) (hbound w hw) (f w)

/-- Matrix definitions over Z[i] for arbitrary dimensions m x n. -/
def innerRow (n : Nat) (u v : Nat → Zi) : Zi :=
  zSum n (fun j => zMul (zConj (u j)) (v j))

def gramEntry (m : Nat) (M : Nat → Nat → Zi) (j k : Nat) : Zi :=
  zSum m (fun a => zMul (zConj (M a j)) (M a k))

def trB (m n : Nat) (M : Nat → Nat → Zi) : Int :=
  natSum m (fun a => natSum n (fun j => zAbsSq (M a j)))

def trB2 (m n : Nat) (M : Nat → Nat → Zi) : Int :=
  natSum n (fun j => natSum n (fun k => zAbsSq (gramEntry m M j k)))

/-- Pointwise identity for |zSum|^2 as double sum of Re(conj(z_a) * z_b). -/
theorem zAbsSq_zSum (m : Nat) (f : Nat → Zi) :
    zAbsSq (zSum m f) =
    natSum m (fun a => natSum m (fun b =>
      (f a).re * (f b).re + (f a).im * (f b).im)) := by
  unfold zAbsSq
  rw [zSum_re, zSum_im, natSum_mul_natSum, natSum_mul_natSum, ← natSum_add]
  apply natSum_congr
  intro a _
  rw [← natSum_add]

/-- Core Frobenius-Gram trace identity:
    Tr(B^2) = ∑_{j,k < n} |B_{j,k}|^2 = ∑_{a,b < m} |<row_a, row_b>|^2. -/
theorem trB2_eq_row_inner_sum (m n : Nat) (M : Nat → Nat → Zi) :
    trB2 m n M =
    natSum m (fun a => natSum m (fun b => zAbsSq (innerRow n (M a) (M b)))) := by
  unfold trB2 gramEntry innerRow
  -- Expand LHS: ∑_j ∑_k ∑_a ∑_b [(conj M a j * M a k).re * (conj M b j * M b k).re + im*im]
  have hL :
      natSum n (fun j => natSum n (fun k =>
        zAbsSq (zSum m (fun a => zMul (zConj (M a j)) (M a k))))) =
      natSum n (fun j => natSum n (fun k =>
        natSum m (fun a => natSum m (fun b =>
          let x := zMul (zConj (M a j)) (M a k)
          let y := zMul (zConj (M b j)) (M b k)
          x.re * y.re + x.im * y.im)))) := by
    apply natSum_congr; intro j _
    apply natSum_congr; intro k _
    exact zAbsSq_zSum m (fun a => zMul (zConj (M a j)) (M a k))
  have hR :
      natSum m (fun a => natSum m (fun b =>
        zAbsSq (zSum n (fun j => zMul (zConj (M a j)) (M b j))))) =
      natSum m (fun a => natSum m (fun b =>
        natSum n (fun j => natSum n (fun k =>
          let p := zMul (zConj (M a j)) (M b j)
          let q := zMul (zConj (M a k)) (M b k)
          p.re * q.re + p.im * q.im)))) := by
    apply natSum_congr; intro a _
    apply natSum_congr; intro b _
    exact zAbsSq_zSum n (fun j => zMul (zConj (M a j)) (M b j))
  rw [hL, hR]
  -- Swap sums on LHS: (j, k, a, b) -> (a, b, j, k)
  let term : Nat → Nat → Nat → Nat → Int := fun a b j k =>
    let x := zMul (zConj (M a j)) (M a k)
    let y := zMul (zConj (M b j)) (M b k)
    x.re * y.re + x.im * y.im
  have hswap :
      natSum n (fun j => natSum n (fun k => natSum m (fun a => natSum m (fun b => term a b j k)))) =
      natSum m (fun a => natSum m (fun b => natSum n (fun j => natSum n (fun k => term a b j k)))) := by
    have step1 : natSum n (fun j => natSum n (fun k => natSum m (fun a => natSum m (fun b => term a b j k)))) =
        natSum n (fun j => natSum m (fun a => natSum n (fun k => natSum m (fun b => term a b j k)))) :=
      natSum_congr n _ _ (fun j _ => natSum_swap n m (fun k a => natSum m (fun b => term a b j k)))
    have step2 : natSum n (fun j => natSum m (fun a => natSum n (fun k => natSum m (fun b => term a b j k)))) =
        natSum m (fun a => natSum n (fun j => natSum n (fun k => natSum m (fun b => term a b j k)))) :=
      natSum_swap n m _
    have step3 : natSum m (fun a => natSum n (fun j => natSum n (fun k => natSum m (fun b => term a b j k)))) =
        natSum m (fun a => natSum n (fun j => natSum m (fun b => natSum n (fun k => term a b j k)))) :=
      natSum_congr m _ _ (fun a _ => natSum_congr n _ _ (fun j _ => natSum_swap n m (fun k b => term a b j k)))
    have step4 : natSum m (fun a => natSum n (fun j => natSum m (fun b => natSum n (fun k => term a b j k)))) =
        natSum m (fun a => natSum m (fun b => natSum n (fun j => natSum n (fun k => term a b j k)))) :=
      natSum_congr m _ _ (fun a _ => natSum_swap n m _)
    rw [step1, step2, step3, step4]
  rw [hswap]
  -- Now compare pointwise terms for fixed (a, b, j, k)!
  apply natSum_congr; intro a _
  apply natSum_congr; intro b _
  apply natSum_congr; intro j _
  apply natSum_congr; intro k _
  dsimp only [term]
  cases M a j; cases M a k; cases M b j; cases M b k
  simp only [zMul, zConj]
  grind

/-- Pointwise 4-number Gaussian-integer Lagrange identity! -/
theorem zi_lagrange_pointwise (uj uk vj vk : Zi) :
    (zAbsSq uj * zAbsSq vk -
      ((zMul (zConj uj) vj).re * (zMul (zConj uk) vk).re +
       (zMul (zConj uj) vj).im * (zMul (zConj uk) vk).im)) +
    (zAbsSq uk * zAbsSq vj -
      ((zMul (zConj uk) vk).re * (zMul (zConj uj) vj).re +
       (zMul (zConj uk) vk).im * (zMul (zConj uj) vj).im)) =
    zAbsSq (zSub (zMul uj vk) (zMul uk vj)) := by
  cases uj; cases uk; cases vj; cases vk
  simp only [zAbsSq, zMul, zSub, zConj]
  grind

/--
  THEOREM 1 (Unconditional All-Dimension Complex Lagrange Identity):
  For ANY dimension n : Nat and ANY two vectors u, v : Nat → Zi,
    2 * (||u||^2 * ||v||^2 - |<u, v>|^2) = ∑_{j < n} ∑_{k < n} |u_j v_k - u_k v_j|^2.
-/
theorem thm1_complex_lagrange_identity (n : Nat) (u v : Nat → Zi) :
    2 * (natSum n (fun j => zAbsSq (u j)) * natSum n (fun k => zAbsSq (v k)) -
         zAbsSq (innerRow n u v)) =
    natSum n (fun j => natSum n (fun k => zAbsSq (zSub (zMul (u j) (v k)) (zMul (u k) (v j))))) := by
  unfold innerRow
  rw [natSum_mul_natSum, zAbsSq_zSum]
  rw [← natSum_sub, ← natSum_mul_left]
  -- Write 2 * ∑_j ∑_k D(j, k) = ∑_j ∑_k (D(j, k) + D(k, j))
  have hsym :
      natSum n (fun j => 2 * (natSum n (fun k => zAbsSq (u j) * zAbsSq (v k)) -
        natSum n (fun k =>
          (zMul (zConj (u j)) (v j)).re * (zMul (zConj (u k)) (v k)).re +
          (zMul (zConj (u j)) (v j)).im * (zMul (zConj (u k)) (v k)).im))) =
      natSum n (fun j => natSum n (fun k =>
        let djk := zAbsSq (u j) * zAbsSq (v k) -
          ((zMul (zConj (u j)) (v j)).re * (zMul (zConj (u k)) (v k)).re +
           (zMul (zConj (u j)) (v j)).im * (zMul (zConj (u k)) (v k)).im)
        let dkj := zAbsSq (u k) * zAbsSq (v j) -
          ((zMul (zConj (u k)) (v k)).re * (zMul (zConj (u j)) (v j)).re +
           (zMul (zConj (u k)) (v k)).im * (zMul (zConj (u j)) (v j)).im)
        djk + dkj)) := by
    have hsplit : ∀ (g : Nat → Nat → Int),
        natSum n (fun j => 2 * natSum n (fun k => g j k)) =
        natSum n (fun j => natSum n (fun k => g j k + g k j)) := by
      intro g
      have h2 : natSum n (fun j => 2 * natSum n (fun k => g j k)) =
          natSum n (fun j => natSum n (fun k => g j k)) +
          natSum n (fun j => natSum n (fun k => g j k)) := by
        rw [natSum_mul_left]; omega
      rw [h2]
      conv => lhs; rhs; rw [natSum_swap]
      rw [← natSum_add]
      apply natSum_congr; intro j _
      rw [← natSum_add]
    have hsub_in : natSum n (fun j => 2 * (natSum n (fun k => zAbsSq (u j) * zAbsSq (v k)) -
        natSum n (fun k =>
          (zMul (zConj (u j)) (v j)).re * (zMul (zConj (u k)) (v k)).re +
          (zMul (zConj (u j)) (v j)).im * (zMul (zConj (u k)) (v k)).im))) =
      natSum n (fun j => 2 * natSum n (fun k =>
        zAbsSq (u j) * zAbsSq (v k) -
        ((zMul (zConj (u j)) (v j)).re * (zMul (zConj (u k)) (v k)).re +
         (zMul (zConj (u j)) (v j)).im * (zMul (zConj (u k)) (v k)).im))) := by
      apply natSum_congr; intro j _
      rw [← natSum_sub]
    rw [hsub_in]
    exact hsplit _
  rw [hsym]
  apply natSum_congr; intro j _
  apply natSum_congr; intro k _
  exact zi_lagrange_pointwise (u j) (u k) (v j) (v k)

/--
  THEOREM 2 (Unconditional All-Dimension Rényi-2 Monotonicity Gap & Exact Rank-1 IFF):
  For EVERY m, n : Nat and EVERY Gaussian-integer matrix M : Nat → Nat → Zi:
    (a) Exact 2x2-minor sum-of-squares formula:
          2 * ((Tr B)^2 - Tr(B^2)) = ∑_{a,b < m} ∑_{j,k < n} |M_{a,j} M_{b,k} - M_{a,k} M_{b,j}|^2
    (b) Unconditional Monotonicity: (Tr B)^2 >= Tr(B^2)
    (c) Exact Equality IFF: (Tr B)^2 = Tr(B^2) ↔ ∀ a < m, b < m, j < n, k < n, M a j * M b k = M a k * M b j.
-/
theorem thm2a_exact_minor_gap_formula (m n : Nat) (M : Nat → Nat → Zi) :
    2 * (trB m n M * trB m n M - trB2 m n M) =
    natSum m (fun a => natSum m (fun b =>
      natSum n (fun j => natSum n (fun k =>
        zAbsSq (zSub (zMul (M a j) (M b k)) (zMul (M a k) (M b j))))))) := by
  rw [trB2_eq_row_inner_sum]
  unfold trB
  rw [natSum_mul_natSum, ← natSum_sub, ← natSum_mul_left]
  apply natSum_congr; intro a _
  rw [← natSum_sub, ← natSum_mul_left]
  apply natSum_congr; intro b _
  exact thm1_complex_lagrange_identity n (M a) (M b)

theorem thm2b_unconditional_monotonicity_all_dim (m n : Nat) (M : Nat → Nat → Zi) :
    trB m n M * trB m n M >= trB2 m n M := by
  have hgap := thm2a_exact_minor_gap_formula m n M
  have hnn : natSum m (fun a => natSum m (fun b =>
      natSum n (fun j => natSum n (fun k =>
        zAbsSq (zSub (zMul (M a j) (M b k)) (zMul (M a k) (M b j))))))) >= 0 := by
    apply natSum_nonneg; intro a _
    apply natSum_nonneg; intro b _
    apply natSum_nonneg; intro j _
    apply natSum_nonneg; intro k _
    exact zAbsSq_nonneg _
  omega

theorem thm2c_equality_iff_rank_le_one (m n : Nat) (M : Nat → Nat → Zi) :
    trB m n M * trB m n M = trB2 m n M ↔
    ∀ a, a < m → ∀ b, b < m → ∀ j, j < n → ∀ k, k < n →
      zMul (M a j) (M b k) = zMul (M a k) (M b j) := by
  have hgap := thm2a_exact_minor_gap_formula m n M
  have hiff1 : trB m n M * trB m n M = trB2 m n M ↔
      natSum m (fun a => natSum m (fun b =>
        natSum n (fun j => natSum n (fun k =>
          zAbsSq (zSub (zMul (M a j) (M b k)) (zMul (M a k) (M b j))))))) = 0 := by
    omega
  rw [hiff1]
  rw [natSum_eq_zero_iff m _ (fun a _ => natSum_nonneg m _ (fun b _ =>
        natSum_nonneg n _ (fun j _ => natSum_nonneg n _ (fun k _ => zAbsSq_nonneg _))))]
  constructor
  · intro h a ha b hb j hj k hk
    have hb0 := (natSum_eq_zero_iff m _ (fun b' _ =>
      natSum_nonneg n _ (fun j' _ => natSum_nonneg n _ (fun k' _ => zAbsSq_nonneg _)))).mp (h a ha) b hb
    have hj0 := (natSum_eq_zero_iff n _ (fun j' _ =>
      natSum_nonneg n _ (fun k' _ => zAbsSq_nonneg _))).mp hb0 j hj
    have hk0 := (natSum_eq_zero_iff n _ (fun k' _ => zAbsSq_nonneg _)).mp hj0 k hk
    have hsub0 := (zAbsSq_eq_zero_iff _).mp hk0
    unfold zSub z0 at hsub0
    cases h1 : zMul (M a j) (M b k)
    cases h2 : zMul (M a k) (M b j)
    rw [h1, h2] at hsub0
    simp only [Zi.mk.injEq] at hsub0 ⊢
    omega
  · intro hall a ha
    rw [natSum_eq_zero_iff m _ (fun b _ =>
      natSum_nonneg n _ (fun j _ => natSum_nonneg n _ (fun k _ => zAbsSq_nonneg _)))]
    intro b hb
    rw [natSum_eq_zero_iff n _ (fun j _ =>
      natSum_nonneg n _ (fun k _ => zAbsSq_nonneg _))]
    intro j hj
    rw [natSum_eq_zero_iff n _ (fun k _ => zAbsSq_nonneg _)]
    intro k hk
    rw [hall a ha b hb j hj k hk]
    unfold zSub zAbsSq
    grind

/--
  THEOREM 3 (Unconditional Positivity — Gadde et al. JHEP 2024 Sec. 7 at n=2):
  For ANY m, n : Nat and ANY nonzero matrix M (∃ a < m, j < n, M a j ≠ 0),
    Tr(B) > 0  AND  Tr(B^2) > 0.
-/
theorem thm3_unconditional_positivity_all_dim (m n : Nat) (M : Nat → Nat → Zi)
    (a0 j0 : Nat) (ha0 : a0 < m) (hj0 : j0 < n) (hnz : M a0 j0 ≠ z0) :
    trB m n M > 0 ∧ trB2 m n M > 0 := by
  have hrow_pos : natSum n (fun j => zAbsSq (M a0 j)) > 0 :=
    natSum_pos_of_exists_pos n (fun j => zAbsSq (M a0 j))
      (fun j _ => zAbsSq_nonneg _) j0 hj0 (zAbsSq_pos_of_ne_zero _ hnz)
  have htrB : trB m n M > 0 :=
    natSum_pos_of_exists_pos m (fun a => natSum n (fun j => zAbsSq (M a j)))
      (fun a _ => natSum_nonneg n _ (fun j _ => zAbsSq_nonneg _)) a0 ha0 hrow_pos
  have hdiag_inner : innerRow n (M a0) (M a0) = ⟨natSum n (fun j => zAbsSq (M a0 j)), 0⟩ := by
    unfold innerRow
    have hre : (zSum n (fun j => zMul (zConj (M a0 j)) (M a0 j))).re =
        natSum n (fun j => zAbsSq (M a0 j)) := by
      rw [zSum_re]
      apply natSum_congr; intro j _
      cases M a0 j; simp [zMul, zConj, zAbsSq]; grind
    have him : (zSum n (fun j => zMul (zConj (M a0 j)) (M a0 j))).im = 0 := by
      rw [zSum_im]
      rw [natSum_congr n _ (fun _ => 0) (fun j _ => by cases M a0 j; simp [zMul, zConj]; grind)]
      exact natSum_zero n
    cases h : zSum n (fun j => zMul (zConj (M a0 j)) (M a0 j))
    rw [h] at hre him
    simp only at hre him
    subst hre; subst him; rfl
  have hdiag_pos : zAbsSq (innerRow n (M a0) (M a0)) > 0 := by
    rw [hdiag_inner]
    change natSum n (fun j => zAbsSq (M a0 j)) * natSum n (fun j => zAbsSq (M a0 j)) + 0 * 0 > 0
    have : natSum n (fun j => zAbsSq (M a0 j)) * natSum n (fun j => zAbsSq (M a0 j)) > 0 :=
      Int.mul_pos hrow_pos hrow_pos
    omega
  have htrB2 : trB2 m n M > 0 := by
    rw [trB2_eq_row_inner_sum]
    apply natSum_pos_of_exists_pos m _ (fun a _ => natSum_nonneg m _ (fun b _ => zAbsSq_nonneg _)) a0 ha0
    exact natSum_pos_of_exists_pos m _ (fun b _ => zAbsSq_nonneg _) a0 ha0 hdiag_pos
  exact ⟨htrB, htrB2⟩

/-- Finite Cauchy-Schwarz for integer sequences: n * ∑ x_j^2 >= (∑ x_j)^2. -/
theorem natSum_cauchy_schwarz (n : Nat) (x : Nat → Int) :
    (n : Int) * natSum n (fun j => x j * x j) >= natSum n x * natSum n x := by
  have hdiff :
      2 * ((n : Int) * natSum n (fun j => x j * x j) - natSum n x * natSum n x) =
      natSum n (fun j => natSum n (fun k => (x j - x k) * (x j - x k))) := by
    have hn : natSum n (fun _ => (1 : Int)) = (n : Int) := by
      induction n with
      | zero => rfl
      | succ k ih => simp only [natSum, ih]; omega
    have h1 : natSum n (fun j => natSum n (fun k => (x j - x k) * (x j - x k))) =
        natSum n (fun j => natSum n (fun k => x j * x j + x k * x k - 2 * (x j * x k))) := by
      apply natSum_congr; intro j _
      apply natSum_congr; intro k _
      grind
    rw [h1]
    have h2 : natSum n (fun j => natSum n (fun k => x j * x j + x k * x k - 2 * (x j * x k))) =
        natSum n (fun j => natSum n (fun _ => x j * x j)) +
        natSum n (fun _ => natSum n (fun k => x k * x k)) -
        2 * natSum n (fun j => natSum n (fun k => x j * x k)) := by
      have hin : ∀ j, natSum n (fun k => x j * x j + x k * x k - 2 * (x j * x k)) =
          natSum n (fun _ => x j * x j) + natSum n (fun k => x k * x k) -
          2 * natSum n (fun k => x j * x k) := by
        intro j
        rw [natSum_sub, natSum_add, natSum_mul_left n 2]
      rw [natSum_congr n _ _ (fun j _ => hin j)]
      rw [natSum_sub, natSum_add, natSum_mul_left]
    rw [h2]
    have ha : natSum n (fun j => natSum n (fun _ => x j * x j)) =
        (n : Int) * natSum n (fun j => x j * x j) := by
      have hconst : ∀ j, natSum n (fun _ => x j * x j) = (n : Int) * (x j * x j) := by
        intro j
        rw [← hn, ← natSum_mul_right]
        apply natSum_congr; intro k _; omega
      rw [natSum_congr n _ _ (fun j _ => hconst j), natSum_mul_left]
    have hb : natSum n (fun _ => natSum n (fun k => x k * x k)) =
        (n : Int) * natSum n (fun k => x k * x k) := by
      rw [← hn, ← natSum_mul_right]
      apply natSum_congr; intro j _; omega
    rw [ha, hb, ← natSum_mul_natSum]
    omega
  have hnn : natSum n (fun j => natSum n (fun k => (x j - x k) * (x j - x k))) >= 0 := by
    apply natSum_nonneg; intro j _
    apply natSum_nonneg; intro k _
    exact int_sq_nonneg _
  omega

/--
  THEOREM 4 (Unconditional Sharp Cauchy-Schwarz Upper Bound on Gap):
  For ALL m, n : Nat and ALL M : Nat → Nat → Zi:
    (a) m * Tr(B^2) >= (Tr B)^2
    (b) n * Tr(B^2) >= (Tr B)^2
  Hence min(m, n) * Z_2^(q) >= (Z_2^(q-1))^2, i.e., 0 <= S_2^(q) - S_2^(q-1) <= log min(d_C, d_D).
-/
theorem thm4a_upper_bound_rows (m n : Nat) (M : Nat → Nat → Zi) :
    (m : Int) * trB2 m n M >= trB m n M * trB m n M := by
  let rNorm : Nat → Int := fun a => natSum n (fun j => zAbsSq (M a j))
  have htr : trB m n M = natSum m rNorm := rfl
  have hge : trB2 m n M >= natSum m (fun a => rNorm a * rNorm a) := by
    rw [trB2_eq_row_inner_sum]
    apply natSum_le_natSum; intro a ha
    have hdiag : zAbsSq (innerRow n (M a) (M a)) = rNorm a * rNorm a := by
      unfold innerRow rNorm
      have hre : (zSum n (fun j => zMul (zConj (M a j)) (M a j))).re =
          natSum n (fun j => zAbsSq (M a j)) := by
        rw [zSum_re]; apply natSum_congr; intro j _; cases M a j; simp [zMul, zConj, zAbsSq]; grind
      have him : (zSum n (fun j => zMul (zConj (M a j)) (M a j))).im = 0 := by
        rw [zSum_im]
        rw [natSum_congr n _ (fun _ => 0) (fun j _ => by cases M a j; simp [zMul, zConj]; grind)]
        exact natSum_zero n
      dsimp only [zAbsSq]; rw [hre, him]; dsimp only [zAbsSq]; omega
    have hsplit : natSum m (fun b => zAbsSq (innerRow n (M a) (M b))) >=
        natSum m (fun b => if b = a then zAbsSq (innerRow n (M a) (M a)) else 0) := by
      apply natSum_le_natSum; intro b _
      by_cases hba : b = a
      · subst hba; simp
      · simp [hba, zAbsSq_nonneg]
    rw [natSum_single m a ha, hdiag] at hsplit
    exact hsplit
  have hcs := natSum_cauchy_schwarz m rNorm
  have hmul : (m : Int) * trB2 m n M >= (m : Int) * natSum m (fun a => rNorm a * rNorm a) :=
    Int.mul_le_mul_of_nonneg_left hge (by omega)
  rw [htr]; omega

theorem thm4b_upper_bound_cols (m n : Nat) (M : Nat → Nat → Zi) :
    (n : Int) * trB2 m n M >= trB m n M * trB m n M := by
  let cNorm : Nat → Int := fun j => natSum m (fun a => zAbsSq (M a j))
  have htr : trB m n M = natSum n cNorm := natSum_swap m n (fun a j => zAbsSq (M a j))
  have hge : trB2 m n M >= natSum n (fun j => cNorm j * cNorm j) := by
    unfold trB2
    apply natSum_le_natSum; intro j hj
    have hdiag : zAbsSq (gramEntry m M j j) = cNorm j * cNorm j := by
      unfold gramEntry cNorm
      have hre : (zSum m (fun a => zMul (zConj (M a j)) (M a j))).re =
          natSum m (fun a => zAbsSq (M a j)) := by
        rw [zSum_re]; apply natSum_congr; intro a _; cases M a j; simp [zMul, zConj, zAbsSq]; grind
      have him : (zSum m (fun a => zMul (zConj (M a j)) (M a j))).im = 0 := by
        rw [zSum_im]
        rw [natSum_congr m _ (fun _ => 0) (fun a _ => by cases M a j; simp [zMul, zConj]; grind)]
        exact natSum_zero m
      dsimp only [zAbsSq]; rw [hre, him]; dsimp only [zAbsSq]; omega
    have hsplit : natSum n (fun k => zAbsSq (gramEntry m M j k)) >=
        natSum n (fun k => if k = j then zAbsSq (gramEntry m M j j) else 0) := by
      apply natSum_le_natSum; intro k _
      by_cases hkj : k = j
      · subst hkj; simp
      · simp [hkj, zAbsSq_nonneg]
    rw [natSum_single n j hj, hdiag] at hsplit
    exact hsplit
  have hcs := natSum_cauchy_schwarz n cNorm
  have hmul : (n : Int) * trB2 m n M >= (n : Int) * natSum n (fun j => cNorm j * cNorm j) :=
    Int.mul_le_mul_of_nonneg_left hge (by omega)
  rw [htr]; omega

/--
  THEOREM 5 (Unconditional Involution-Transpose Identity τ_D B τ_D = B^T):
  Whenever M satisfies the Hermiticity-induced involution law
    M (tauC u) (tauD v) = conj (M u v)
  for involutions tauC on {0..m-1} and tauD on {0..n-1},
    B (tauD j) (tauD k) = B k j
  for ALL j, k < n!
-/
theorem thm5_involution_transpose_all_dim
    (m n : Nat) (M : Nat → Nat → Zi)
    (tauC tauD : Nat → Nat)
    (hCb : ∀ u, u < m → tauC u < m)
    (hCi : ∀ u, u < m → tauC (tauC u) = u)
    (hHerm : ∀ u, u < m → ∀ v, v < n → M (tauC u) (tauD v) = zConj (M u v))
    (j k : Nat) (hj : j < n) (hk : k < n) :
    gramEntry m M (tauD j) (tauD k) = gramEntry m M k j := by
  unfold gramEntry
  have hre :
      (zSum m (fun a => zMul (zConj (M a (tauD j))) (M a (tauD k)))).re =
      (zSum m (fun a => zMul (zConj (M a k)) (M a j))).re := by
    rw [zSum_re, zSum_re]
    rw [← natSum_involution m tauC (fun a => (zMul (zConj (M a (tauD j))) (M a (tauD k))).re) hCb hCi]
    apply natSum_congr; intro a ha
    rw [hHerm a ha j hj, hHerm a ha k hk]
    cases M a j; cases M a k; simp [zMul, zConj]; grind
  have him :
      (zSum m (fun a => zMul (zConj (M a (tauD j))) (M a (tauD k)))).im =
      (zSum m (fun a => zMul (zConj (M a k)) (M a j))).im := by
    rw [zSum_im, zSum_im]
    rw [← natSum_involution m tauC (fun a => (zMul (zConj (M a (tauD j))) (M a (tauD k))).im) hCb hCi]
    apply natSum_congr; intro a ha
    rw [hHerm a ha j hj, hHerm a ha k hk]
    cases M a j; cases M a k; simp [zMul, zConj]; grind
  cases hL : zSum m (fun a => zMul (zConj (M a (tauD j))) (M a (tauD k)))
  cases hR : zSum m (fun a => zMul (zConj (M a k)) (M a j))
  rw [hL, hR] at hre him
  simp only at hre him
  subst hre; subst him; rfl

/--
  THEOREM 6 (Involution marker at n = 2 & Jansma display following Eq. (28) Trace):
  (a) 2-cycle shift T_2 is symmetric (T_2^T = T_2), whereas 3-cycle shift T_3 is NOT.
  (b) Jansma's trace h_{0,1}(n) = 2 - 2^(2n-3) (display following Eq. (28)) vanishes at n = 2 and satisfies
      h_{0,1}(n) <= -6 < 0 for ALL n >= 3.
-/
def jansmaH01 (n : Nat) : Int := 2 - ((2 ^ (2 * n - 3) : Nat) : Int)

theorem thm6a_shift_hermiticity_dichotomy :
    let T2 : Nat → Nat → Int := fun i j => if (i + 1) % 2 = j then 1 else 0
    let T3 : Nat → Nat → Int := fun i j => if (i + 1) % 3 = j then 1 else 0
    (T2 0 1 = T2 1 0 ∧ T2 0 0 = T2 0 0 ∧ T2 1 1 = T2 1 1) ∧
    (T3 0 1 ≠ T3 1 0) := by
  decide

theorem thm6b_jansma_h01_dichotomy :
    jansmaH01 2 = 0 ∧ (∀ n : Nat, n >= 3 → jansmaH01 n <= -6) := by
  constructor
  · decide
  · intro n hn
    unfold jansmaH01
    have hpow : 2 ^ (2 * n - 3) >= 8 := by
      have hexp : 2 * n - 3 >= 3 := by omega
      have hmono : 2 ^ 3 <= 2 ^ (2 * n - 3) := Nat.pow_le_pow_right (by omega) hexp
      omega
    omega

#print axioms thm1_complex_lagrange_identity
#print axioms thm2a_exact_minor_gap_formula
#print axioms thm2b_unconditional_monotonicity_all_dim
#print axioms thm2c_equality_iff_rank_le_one
#print axioms thm3_unconditional_positivity_all_dim
#print axioms thm4a_upper_bound_rows
#print axioms thm4b_upper_bound_cols
#print axioms thm5_involution_transpose_all_dim
#print axioms thm6a_shift_hermiticity_dichotomy
#print axioms thm6b_jansma_h01_dichotomy

end Renyi2MultiEntropy
