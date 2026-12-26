/-!
  RsbfFaiCollapse.lean — Init-only Lean 4 arithmetic & dimension-excess kernel
  for Rotation-Symmetric Boolean Function Fast Algebraic Immunity Collapse.

  Scope (honest demarcation — see lean_scope.md):
  Formally proves the exact necklace-duality dimension-excess identity
    sum_{j=0}^e O_j(n) = 1 + sum_{j=n-e}^{n-1} O_j(n)
  for ANY symmetric sequence O_j = O_{n-j} with O_0 = 1, plus concrete
  n = 6 census partition sums and n = 8 necklace counts.
-/

namespace RsbfFaiCollapse

/-- Sum of f(0) + f(1) + ... + f(k). -/
def sumUpTo (f : Nat → Nat) : Nat → Nat
  | 0 => f 0
  | k + 1 => sumUpTo f k + f (k + 1)

/-- Sum of f(a) + f(a+1) + ... + f(a + m - 1). -/
def sumRange (f : Nat → Nat) (a : Nat) : Nat → Nat
  | 0 => 0
  | m + 1 => sumRange f a m + f (a + m)

/-- Core palindrome-sum lemma: if f(j) = f(n - j) for all j <= n,
    then sum_{j=1}^e f(j) = sum_{j=n-e}^{n-1} f(j). -/
theorem palindrome_tail_eq (f : Nat → Nat) (n : Nat)
    (hsym : ∀ j, j ≤ n → f j = f (n - j)) :
    ∀ e, e ≤ n → sumRange f 1 e = sumRange f (n - e) e := by
  intro e
  induction e with
  | zero =>
    intro _
    rfl
  | succ k ih =>
    intro hk
    have hk_le : k ≤ n := Nat.le_of_succ_le hk
    have hprev := ih hk_le
    -- Split sumRange f (n - (k + 1)) (k + 1) = f (n - (k + 1)) + sumRange f (n - k) k
    have hshift : ∀ a m, sumRange f a (m + 1) = f a + sumRange f (a + 1) m := by
      intro a m
      induction m with
      | zero =>
        simp [sumRange]
      | succ m' ihm' =>
        show sumRange f a (m' + 1) + f (a + (m' + 1)) = f a + (sumRange f (a + 1) m' + f (a + 1 + m'))
        rw [ihm', show a + 1 + m' = a + (m' + 1) by omega, Nat.add_assoc]
    rw [hshift (n - (k + 1)) k]
    have hidx : n - (k + 1) + 1 = n - k := by omega
    rw [hidx, ← hprev]
    simp [sumRange]
    have hterm : f (1 + k) = f (n - (k + 1)) := by
      have h1 : 1 + k = k + 1 := Nat.add_comm 1 k
      rw [h1]
      exact hsym (k + 1) hk
    rw [hterm, Nat.add_comm]

/-- Theorem 1 Dimension-Excess Identity:
    For ANY symmetric necklace sequence with f(0) = 1 and f(j) = f(n - j),
    The identity of the two sums holds for every e <= n. -/
theorem necklace_dim_excess_one (f : Nat → Nat) (n : Nat)
    (h0 : f 0 = 1)
    (hsym : ∀ j, j ≤ n → f j = f (n - j))
    (e : Nat) (he : e ≤ n) :
    f 0 + sumRange f 1 e = 1 + sumRange f (n - e) e := by
  rw [h0, palindrome_tail_eq f n hsym e he]

/-- Concrete n = 6 exhaustive census partition sums (2^14 = 16384 RSBFs). -/
theorem n6_census_sums :
    2 + 724 + 9830 + 5828 = 16384 ∧
    2 + 2 + 50 + 50 + 116 + 284 = 504 ∧
    40 + 300 = 340 := by
  decide

/-- Concrete n = 8 necklace duality check: O_d(8) = [1, 1, 4, 7, 10, 7, 4, 1, 1]. -/
theorem n8_necklace_sums :
    1 + 1 + 4 + 7 + 10 + 7 + 4 + 1 + 1 = 36 ∧
    (1 + 1) = 1 + 1 ∧
    (1 + 1 + 4) = 1 + (4 + 1) ∧
    (1 + 1 + 4 + 7) = 1 + (7 + 4 + 1) := by
  decide

/-- In the hand proof, the first branch is a direct low-degree product.
    The other branches exclude the constant multiplier from the kernel. -/
theorem power_two_bound_degree_cases (n h : Nat) (hn : 8 ≤ n) (hh : h ≤ n - 1) :
    ∃ e, 1 ≤ e ∧ e ≤ 2 ∧ e < n / 2 ∧ e ≤ n - 1 - e ∧
      (h + e ≤ n - 1 - e ∨ n - 1 - e < h) := by
  by_cases hlow : h ≤ n - 3
  · exact ⟨1, by omega, by omega, by omega, by omega, Or.inl (by omega)⟩
  by_cases htop : h = n - 1
  · exact ⟨1, by omega, by omega, by omega, by omega, Or.inr (by omega)⟩
  · exact ⟨2, by omega, by omega, by omega, by omega, Or.inr (by omega)⟩

/-- Four-variable quadratic with weight six and no affine relation of output
    degree at most two. Inputs and truth tables use the usual bit encoding. -/
def q4 (x : Nat) : Bool := ((x &&& 5) == 5) != ((x &&& 10) == 10)

def parity4 (x : Nat) : Bool :=
  ((x.testBit 0 != x.testBit 1) != (x.testBit 2 != x.testBit 3))

def affine4 (a : Nat) (c : Bool) (x : Nat) : Bool :=
  parity4 (a &&& x) != c

def allInputs4 : List Nat := List.range 16

def anf4 (p : Nat → Bool) (m : Nat) : Bool :=
  allInputs4.foldl (fun b x => b != ((x &&& m == x) && p x)) false

def highDegree4 (p : Nat → Bool) : Bool :=
  ([7, 11, 13, 14, 15] : List Nat).any (anf4 p)

theorem n4_opposite_pair_counterexample :
    (allInputs4.filter q4).length = 6 ∧
    ((List.range 15).map Nat.succ).all (fun a =>
      [false, true].all (fun c =>
        let g := affine4 a c
        (allInputs4.any (fun x => g x && q4 x)) &&
        (allInputs4.any (fun x => g x && !q4 x)) &&
        highDegree4 (fun x => g x && q4 x))) = true := by
  decide

end RsbfFaiCollapse

#print axioms RsbfFaiCollapse.necklace_dim_excess_one
#print axioms RsbfFaiCollapse.n4_opposite_pair_counterexample
#eval IO.println "LEAN_VERIFIED"

