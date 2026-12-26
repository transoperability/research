/-
  Lean 4.35.0 (core only) formalization of the four-copy map Psi on the
  triple representation (e, k, S) of Q^{eu,(A)}_{od}(2m)
  (Alanazi-Kalita-Mahanta-Saikia, arXiv:2611.38934v1, Conjecture 10.3 first part,
  Remark 10.4).
  Proved here, for all valid (e, k, S) and all four copies, as statements about
  lists: weight preservation, length >= 2, decode (encode e k S c) = some (e, k, S, c),
  and injectivity of encode. Not formalized here: the bijection between
  Q^{eu,(A)}_{od}(2m) and valid triples, the fact that encode outputs are weakly
  decreasing (needed to pass from lists to partitions), the counting step
  p(m) > 4 q(2m), and Remark 10.4. The DP checks cover m = 1..14 only.
  Axioms used: propext, Quot.sound, Classical.choice (see #print axioms).
-/

namespace ParityFourCopy

/-- Copy tag in {1, 2, 3, 4} for the 4-copy injection into P(m) \ {(m)}. -/
inductive CopyTag where
  | c1 | c2 | c3 | c4
  deriving DecidableEq, Repr

/-- Structured non-empty odd-length strictly decreasing list S = (a_2 > a_3 > ... > a_{2r} >= 1). -/
inductive OddDesc where
  | single : Nat → OddDesc
  | cons2  : Nat → Nat → OddDesc → OddDesc
  deriving DecidableEq, Repr

def OddDesc.head : OddDesc → Nat
  | .single a => a
  | .cons2 x _ _ => x

def OddDesc.last : OddDesc → Nat
  | .single a => a
  | .cons2 _ _ rest => rest.last

/-- Half-weight contribution sum_{i=2}^{2r} a_i + r of S (excluding k = a_1). -/
def OddDesc.weight : OddDesc → Nat
  | .single a => a + 1
  | .cons2 x y rest => x + y + 1 + rest.weight

/-- Structural validity of S: strictly decreasing in [1, hi]. -/
def OddDesc.Valid (hi : Nat) : OddDesc → Prop
  | .single a => 1 ≤ a ∧ a ≤ hi
  | .cons2 x y rest => x ≤ hi ∧ y < x ∧ 2 ≤ y ∧ rest.Valid (y - 1)

theorem OddDesc.valid_head_le {hi : Nat} {S : OddDesc} (h : S.Valid hi) : S.head ≤ hi := by
  cases S with
  | single a => exact h.2
  | cons2 x y rest => exact h.1

theorem OddDesc.valid_last_ge_one {hi : Nat} {S : OddDesc} (h : S.Valid hi) : 1 ≤ S.last := by
  induction S generalizing hi with
  | single a => exact h.1
  | cons2 x y rest ih => exact ih h.2.2.2

theorem OddDesc.valid_head_ge_last {hi : Nat} {S : OddDesc} (h : S.Valid hi) : S.last ≤ S.head := by
  induction S generalizing hi with
  | single a => exact Nat.le_refl a
  | cons2 x y rest ih =>
    have h1 := ih h.2.2.2
    have h2 := valid_head_le h.2.2.2
    have h3 := h.2.1
    change rest.last ≤ x
    omega

/-- List utilities (pure Init, constructive decidable checks only). -/
def listSum : List Nat → Nat
  | [] => 0
  | x :: xs => x + listSum xs

theorem listSum_append (xs ys : List Nat) :
    listSum (xs ++ ys) = listSum xs + listSum ys := by
  induction xs with
  | nil => simp [listSum]
  | cons x xs ih => simp [listSum, ih, Nat.add_assoc]

def repOnes : Nat → List Nat
  | 0 => []
  | n + 1 => 1 :: repOnes n

theorem listSum_repOnes (n : Nat) : listSum (repOnes n) = n := by
  induction n with
  | zero => rfl
  | succ n ih => simp [repOnes, listSum, ih, Nat.add_comm]

theorem length_repOnes (n : Nat) : (repOnes n).length = n := by
  induction n with
  | zero => rfl
  | succ n ih => simp [repOnes, ih]

def AllGe (lo : Nat) : List Nat → Prop
  | [] => True
  | x :: xs => lo ≤ x ∧ AllGe lo xs

def AllLe (hi : Nat) : List Nat → Prop
  | [] => True
  | x :: xs => x ≤ hi ∧ AllLe hi xs

theorem allGe_append {lo : Nat} {xs ys : List Nat} (hx : AllGe lo xs) (hy : AllGe lo ys) :
    AllGe lo (xs ++ ys) := by
  induction xs with
  | nil => exact hy
  | cons x xs ih => exact ⟨hx.1, ih hx.2⟩

theorem allGe_mono {lo1 lo2 : Nat} {xs : List Nat} (h : lo1 ≤ lo2) (hx : AllGe lo2 xs) :
    AllGe lo1 xs := by
  induction xs with
  | nil => trivial
  | cons x xs ih => exact ⟨Nat.le_trans h hx.1, ih hx.2⟩

theorem allLe_append {hi : Nat} {xs ys : List Nat} (hx : AllLe hi xs) (hy : AllLe hi ys) :
    AllLe hi (xs ++ ys) := by
  induction xs with
  | nil => exact hy
  | cons x xs ih => exact ⟨hx.1, ih hx.2⟩

theorem allLe_mono {hi1 hi2 : Nat} {xs : List Nat} (h : hi1 ≤ hi2) (hx : AllLe hi1 xs) :
    AllLe hi2 xs := by
  induction xs with
  | nil => trivial
  | cons x xs ih => exact ⟨Nat.le_trans hx.1 h, ih hx.2⟩

theorem allGe_getLast {lo : Nat} {xs : List Nat} (h : AllGe lo xs) {a : Nat}
    (hl : xs.getLast? = some a) : lo ≤ a := by
  induction xs with
  | nil => cases hl
  | cons x xs ih =>
    cases xs with
    | nil =>
      simp at hl
      subst hl
      exact h.1
    | cons y ys =>
      exact ih h.2 hl

/-- Count of 1's and partition splits (purely decidable). -/
def countOnes : List Nat → Nat
  | [] => 0
  | x :: xs => if x == 1 then 1 + countOnes xs else countOnes xs

def filterGe2 : List Nat → List Nat
  | [] => []
  | x :: xs => if x == 1 then filterGe2 xs else x :: filterGe2 xs

def filterGt (k : Nat) : List Nat → List Nat
  | [] => []
  | x :: xs => if k < x then x :: filterGt k xs else filterGt k xs

def filterLe (k : Nat) : List Nat → List Nat
  | [] => []
  | x :: xs => if k < x then filterLe k xs else x :: filterLe k xs

theorem countOnes_append (xs ys : List Nat) :
    countOnes (xs ++ ys) = countOnes xs + countOnes ys := by
  induction xs with
  | nil => simp [countOnes]
  | cons x xs ih =>
    simp only [List.cons_append, countOnes]
    cases (x == 1) <;> simp [ih, Nat.add_assoc]

theorem countOnes_allGe2 {xs : List Nat} (h : AllGe 2 xs) : countOnes xs = 0 := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    have hx : (x == 1) = false := beq_false_of_ne (by have := h.1; omega)
    simp [countOnes, hx, ih h.2]

theorem countOnes_repOnes (n : Nat) : countOnes (repOnes n) = n := by
  induction n with
  | zero => rfl
  | succ n ih => simp [repOnes, countOnes, ih, Nat.add_comm]

theorem filterGe2_append (xs ys : List Nat) :
    filterGe2 (xs ++ ys) = filterGe2 xs ++ filterGe2 ys := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    simp only [List.cons_append, filterGe2]
    cases (x == 1) <;> simp [ih]

theorem filterGe2_allGe2 {xs : List Nat} (h : AllGe 2 xs) : filterGe2 xs = xs := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    have hx : (x == 1) = false := beq_false_of_ne (by have := h.1; omega)
    simp [filterGe2, hx, ih h.2]

theorem filterGe2_repOnes (n : Nat) : filterGe2 (repOnes n) = [] := by
  induction n with
  | zero => rfl
  | succ n ih => simp [repOnes, filterGe2, ih]

theorem filterGt_append (k : Nat) (xs ys : List Nat) :
    filterGt k (xs ++ ys) = filterGt k xs ++ filterGt k ys := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    simp only [List.cons_append, filterGt]
    cases Nat.decLt k x with
    | isTrue h => simp [h, ih]
    | isFalse h => simp [h, ih]

theorem filterLe_append (k : Nat) (xs ys : List Nat) :
    filterLe k (xs ++ ys) = filterLe k xs ++ filterLe k ys := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    simp only [List.cons_append, filterLe]
    cases Nat.decLt k x with
    | isTrue h => simp [h, ih]
    | isFalse h => simp [h, ih]

theorem filterGt_allGt {k : Nat} {xs : List Nat} (h : AllGe (k + 1) xs) :
    filterGt k xs = xs := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    have hx : k < x := by have := h.1; omega
    simp [filterGt, hx, ih h.2]

theorem filterLe_allGt {k : Nat} {xs : List Nat} (h : AllGe (k + 1) xs) :
    filterLe k xs = [] := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    have hx : k < x := by have := h.1; omega
    simp [filterLe, hx, ih h.2]

theorem filterGt_allLe {k : Nat} {xs : List Nat} (h : AllLe k xs) :
    filterGt k xs = [] := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    have hx : ¬ (k < x) := by have := h.1; omega
    simp [filterGt, hx, ih h.2]

theorem filterLe_allLe {k : Nat} {xs : List Nat} (h : AllLe k xs) :
    filterLe k xs = xs := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    have hx : ¬ (k < x) := by have := h.1; omega
    simp [filterLe, hx, ih h.2]

/-- Standard tail encoding and decoding for OddDesc. -/
def tailEncode : OddDesc → List Nat
  | .single a => [a + 1]
  | .cons2 x y rest => (x + 1) :: y :: tailEncode rest

def tailDecode : List Nat → Option OddDesc
  | [a] => some (.single (a - 1))
  | x :: y :: xs =>
    match tailDecode xs with
    | some rest => some (.cons2 (x - 1) y rest)
    | none => none
  | [] => none

theorem tailDecode_tailEncode (S : OddDesc) : tailDecode (tailEncode S) = some S := by
  induction S with
  | single a => simp [tailEncode, tailDecode]
  | cons2 x y rest ih => simp [tailEncode, tailDecode, ih]

theorem tailEncode_sum (S : OddDesc) : listSum (tailEncode S) = S.weight := by
  induction S with
  | single a => simp [tailEncode, listSum, OddDesc.weight]
  | cons2 x y rest ih =>
    simp [tailEncode, listSum, OddDesc.weight, ih]
    omega

theorem tailEncode_len_odd (S : OddDesc) : (tailEncode S).length % 2 = 1 := by
  induction S with
  | single a => rfl
  | cons2 x y rest ih =>
    simp [tailEncode]
    omega

theorem tailEncode_len_ge1 (S : OddDesc) : 1 ≤ (tailEncode S).length := by
  cases S <;> simp [tailEncode]

theorem tailEncode_allGe2 {hi : Nat} {S : OddDesc} (h : S.Valid hi) :
    AllGe 2 (tailEncode S) := by
  induction S generalizing hi with
  | single a => exact ⟨by have := h.1; omega, trivial⟩
  | cons2 x y rest ih =>
    exact ⟨by have := h.2.1; have := h.2.2.1; omega, ⟨h.2.2.1, ih h.2.2.2⟩⟩

theorem tailEncode_allLe {hi : Nat} {S : OddDesc} (h : S.Valid hi) :
    AllLe (hi + 1) (tailEncode S) := by
  induction S generalizing hi with
  | single a => exact ⟨by have := h.2; omega, trivial⟩
  | cons2 x y rest ih =>
    have hrest := ih h.2.2.2
    have hle : AllLe (hi + 1) (tailEncode rest) :=
      allLe_mono (by have := h.1; have := h.2.1; have := h.2.2.1; omega) hrest
    exact ⟨by have := h.1; omega, ⟨by have := h.1; have := h.2.1; omega, hle⟩⟩

/-- Drop last 1, 2, or 3 elements. -/
def dropLast1 : List Nat → List Nat
  | [] => []
  | [_] => []
  | x :: xs => x :: dropLast1 xs

def dropLast2 (xs : List Nat) : List Nat := dropLast1 (dropLast1 xs)
def dropLast3 (xs : List Nat) : List Nat := dropLast1 (dropLast1 (dropLast1 xs))

theorem dropLast1_append_one (xs : List Nat) (a : Nat) :
    dropLast1 (xs ++ [a]) = xs := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    cases xs with
    | nil => rfl
    | cons y ys =>
      simp only [List.cons_append, dropLast1]
      exact congrArg (List.cons x) ih

theorem dropLast2_append_two (xs : List Nat) (a b : Nat) :
    dropLast2 (xs ++ [a, b]) = xs := by
  have h1 : xs ++ [a, b] = (xs ++ [a]) ++ [b] := by simp [List.append_assoc]
  rw [dropLast2, h1, dropLast1_append_one, dropLast1_append_one]

theorem dropLast3_append_three (xs : List Nat) (a b c : Nat) :
    dropLast3 (xs ++ [a, b, c]) = xs := by
  have h1 : xs ++ [a, b, c] = ((xs ++ [a]) ++ [b]) ++ [c] := by simp [List.append_assoc]
  rw [dropLast3, h1, dropLast1_append_one, dropLast1_append_one, dropLast1_append_one]

/-- Constructive suffix predicates. -/
def endsWith (v : Nat) (xs : List Nat) : Bool :=
  match xs.reverse with
  | w :: _ => w == v
  | [] => false

def endsWith22Le3 (xs : List Nat) : Bool :=
  match xs.reverse with
  | 2 :: 2 :: z :: _ => z ≤ 3
  | _ => false

def endsWith222Le3 (xs : List Nat) : Bool :=
  match xs.reverse with
  | 2 :: 2 :: 2 :: z :: _ => z ≤ 3
  | _ => false

theorem endsWith_append_one (v a : Nat) (xs : List Nat) :
    endsWith v (xs ++ [a]) = (a == v) := by
  simp [endsWith, List.reverse_append]

theorem endsWith_append_three (v a b c : Nat) (xs : List Nat) :
    endsWith v (xs ++ [a, b, c]) = (c == v) := by
  simp [endsWith, List.reverse_append]

theorem tailEncode_reverse_head (S : OddDesc) :
    ∃ rs, (tailEncode S).reverse = (S.last + 1) :: rs := by
  induction S with
  | single a => exact ⟨[], rfl⟩
  | cons2 x y rest ih =>
    rcases ih with ⟨rs, hrs⟩
    refine ⟨rs ++ [y, x + 1], ?_⟩
    simp [tailEncode, OddDesc.last, hrs, List.append_assoc]

/-- Helper: appending suffix to a reversed list of length >= 3 preserves endsWith22Le3. -/
theorem endsWith22Le3_rev_append {r1 r2 r3 : Nat} {rs suf : List Nat} :
    (match r1 :: r2 :: r3 :: (rs ++ suf) with | 2 :: 2 :: z :: _ => decide (z ≤ 3) | _ => false) =
    (match r1 :: r2 :: r3 :: rs with | 2 :: 2 :: z :: _ => decide (z ≤ 3) | _ => false) := by
  cases r1 with
  | zero => rfl
  | succ a1 =>
    cases a1 with
    | zero => rfl
    | succ a2 =>
      cases a2 with
      | zero =>
        cases r2 with
        | zero => rfl
        | succ b1 =>
          cases b1 with
          | zero => rfl
          | succ b2 =>
            cases b2 <;> rfl
      | succ _ => rfl

/-- Helper: prepending 2 to a reversed list of length >= 3 turns endsWith222Le3 into endsWith22Le3. -/
theorem endsWith222Le3_cons2 {r1 r2 r3 : Nat} {rs suf : List Nat} :
    (match 2 :: r1 :: r2 :: r3 :: (rs ++ suf) with | 2 :: 2 :: 2 :: z :: _ => decide (z ≤ 3) | _ => false) =
    (match r1 :: r2 :: r3 :: rs with | 2 :: 2 :: z :: _ => decide (z ≤ 3) | _ => false) := by
  cases r1 with
  | zero => rfl
  | succ a1 =>
    cases a1 with
    | zero => rfl
    | succ a2 =>
      cases a2 with
      | zero =>
        cases r2 with
        | zero => rfl
        | succ b1 =>
          cases b1 with
          | zero => rfl
          | succ b2 =>
            cases b2 <;> rfl
      | succ _ => rfl

/-- Structural invariant 1: tailEncode S NEVER ends in (z, 2, 2) with z <= 3. -/
theorem tailEncode_not_endsWith22Le3 {hi : Nat} {S : OddDesc} (h : S.Valid hi) :
    endsWith22Le3 (tailEncode S) = false := by
  induction S generalizing hi with
  | single a => simp [tailEncode, endsWith22Le3]
  | cons2 x y rest ih =>
    cases rest with
    | single a =>
      have hx : 4 ≤ x + 1 := by have := h.2.1; have := h.2.2.1; omega
      unfold endsWith22Le3
      simp only [tailEncode, List.reverse_cons, List.reverse_nil, List.nil_append, List.cons_append]
      cases a with
      | zero => rfl
      | succ a1 =>
        cases a1 with
        | zero =>
          cases y with
          | zero => rfl
          | succ y1 =>
            cases y1 with
            | zero => rfl
            | succ y2 =>
              cases y2 with
              | zero =>
                have hf : ¬ (x + 1 ≤ 3) := by omega
                simp [hf]
              | succ _ => rfl
        | succ _ => rfl
    | cons2 u v r' =>
      have hih := ih h.2.2.2
      have hr' := tailEncode_len_ge1 r'
      have hlen : 3 ≤ (tailEncode (.cons2 u v r')).reverse.length := by
        simp [tailEncode]; omega
      generalize hrev : (tailEncode (.cons2 u v r')).reverse = revL at hih hlen
      cases revL with
      | nil => simp at hlen
      | cons r1 rs1 =>
        cases rs1 with
        | nil => simp at hlen
        | cons r2 rs2 =>
          cases rs2 with
          | nil => simp at hlen
          | cons r3 rs3 =>
            have hrev2 : (tailEncode (.cons2 x y (.cons2 u v r'))).reverse =
                r1 :: r2 :: r3 :: (rs3 ++ [y, x + 1]) := by
              change ((x + 1) :: y :: tailEncode (.cons2 u v r')).reverse = _
              rw [List.reverse_cons, List.reverse_cons, hrev]
              simp [List.append_assoc]
            unfold endsWith22Le3 at hih ⊢
            rw [hrev] at hih
            rw [hrev2, endsWith22Le3_rev_append]
            exact hih

/-- Structural invariant 2: p1 :: p2 :: tailEncode (cons2 a4 a5 rest) ++ [2] NEVER satisfies endsWith222Le3. -/
theorem mid2_cons2_not_endsWith222Le3 {hi a4 a5 : Nat} {rest : OddDesc}
    (h : (OddDesc.cons2 a4 a5 rest).Valid hi) (p1 p2 : Nat) :
    endsWith222Le3 ((p1 :: p2 :: tailEncode (.cons2 a4 a5 rest)) ++ [2]) = false := by
  have h1 := tailEncode_not_endsWith22Le3 h
  have hr := tailEncode_len_ge1 rest
  have hlen : 3 ≤ (tailEncode (.cons2 a4 a5 rest)).reverse.length := by
    simp [tailEncode]; omega
  generalize hrev : (tailEncode (.cons2 a4 a5 rest)).reverse = revL at h1 hlen
  cases revL with
  | nil => simp at hlen
  | cons r1 rs1 =>
    cases rs1 with
    | nil => simp at hlen
    | cons r2 rs2 =>
      cases rs2 with
      | nil => simp at hlen
      | cons r3 rs3 =>
        have hrev2 : ((p1 :: p2 :: tailEncode (.cons2 a4 a5 rest)) ++ [2]).reverse =
            2 :: r1 :: r2 :: r3 :: (rs3 ++ [p2, p1]) := by
          simp [List.reverse_append, List.reverse_cons, hrev, List.append_assoc]
        unfold endsWith22Le3 at h1
        rw [hrev] at h1
        unfold endsWith222Le3
        rw [hrev2, endsWith222Le3_cons2]
        exact h1

/-- Structural invariant 3: 4a (r >= 3) NEVER satisfies endsWith222Le3. -/
theorem fourA_not_endsWith222Le3 {hi a4 a5 : Nat} {rest : OddDesc}
    (h : (OddDesc.cons2 a4 a5 rest).Valid hi) (p1 p2 : Nat) :
    endsWith222Le3 ((p1 :: p2 :: a4 :: (a5 + 1) :: tailEncode rest) ++ [2]) = false := by
  cases rest with
  | single a6 =>
    have ha5 : 3 ≤ a5 + 1 := by have := h.2.2.1; omega
    unfold endsWith222Le3
    simp only [tailEncode, List.cons_append, List.nil_append, List.reverse_cons, List.reverse_nil]
    cases a6 with
    | zero => rfl
    | succ x1 =>
      cases x1 with
      | zero =>
        cases a5 with
        | zero => omega
        | succ y1 =>
          cases y1 with
          | zero => omega
          | succ _ => rfl
      | succ _ => rfl
  | cons2 a6 a7 r' =>
    have h1 := tailEncode_not_endsWith22Le3 h.2.2.2
    have hr' := tailEncode_len_ge1 r'
    have hlen : 3 ≤ (tailEncode (.cons2 a6 a7 r')).reverse.length := by
      simp [tailEncode]; omega
    generalize hrev : (tailEncode (.cons2 a6 a7 r')).reverse = revL at h1 hlen
    cases revL with
    | nil => simp at hlen
    | cons r1 rs1 =>
      cases rs1 with
      | nil => simp at hlen
      | cons r2 rs2 =>
        cases rs2 with
        | nil => simp at hlen
        | cons r3 rs3 =>
          have hrev2 : ((p1 :: p2 :: a4 :: (a5 + 1) :: tailEncode (.cons2 a6 a7 r')) ++ [2]).reverse =
              2 :: r1 :: r2 :: r3 :: (rs3 ++ [a5 + 1, a4, p2, p1]) := by
            simp [List.reverse_append, List.reverse_cons, hrev, List.append_assoc]
          unfold endsWith22Le3 at h1
          rw [hrev] at h1
          unfold endsWith222Le3
          rw [hrev2, endsWith222Le3_cons2]
          exact h1

/-- Explicit mid-block encodings mid_1..mid_4 for r >= 2 (S = cons2 a2 a3 rest). -/
def mid1 (a2 a3 : Nat) (rest : OddDesc) : List Nat :=
  (a2 + 1) :: a3 :: tailEncode rest

def mid2 (a2 a3 : Nat) (rest : OddDesc) : List Nat :=
  ((a2 - 1) :: a3 :: tailEncode rest) ++ [2]

def mid3 (a2 a3 : Nat) (rest : OddDesc) : List Nat :=
  if a2 - a3 ≤ 2 then
    a2 :: (a3 + 1) :: tailEncode rest
  else if rest.last ≤ 2 then
    ((a2 - 3) :: a3 :: tailEncode rest) ++ [2, 2]
  else
    ((a2 - 2) :: a3 :: tailEncode rest) ++ [3]

def mid4 (k a2 a3 : Nat) (rest : OddDesc) : Option (List Nat) :=
  match rest with
  | .cons2 a4 a5 r2 =>
    if a4 - a5 ≤ 2 then
      some (((a2 - 1) :: a3 :: a4 :: (a5 + 1) :: tailEncode r2) ++ [2])
    else if r2.last ≤ 2 then
      some (((a2 - 1) :: a3 :: (a4 - 3) :: a5 :: tailEncode r2) ++ [2, 2, 2])
    else
      some (((a2 - 1) :: a3 :: (a4 - 1) :: a5 :: tailEncode r2) ++ [4])
  | .single a4 =>
    if a4 = 1 then
      some [a2 + 1, a3 + 2]
    else if a4 = 2 then
      if 2 ≤ a2 - a3 then
        some [a2 - 2, a3, 3, 3]
      else if a3 = 3 then
        if k = 5 then some [5, 4, 2]
        else if k = 6 then some [5, 2, 2, 2]
        else if k = 7 then none
        else some [8, 3]
      else if a3 = 4 then
        some [5, 4, 4]
      else
        some [a3 - 2, a3 - 2, 3, 2, 2, 2]
    else if 3 ≤ a2 - a3 then
      some [a2 - 3, a3, a4 + 1, 4]
    else if a2 - a3 = 2 then
      if 5 ≤ a4 then some [a3, a3 - 1, a4, 5]
      else if a4 = 4 then some [a3, a3 - 1, 3, 2, 2, 2]
      else some [a3, a3 - 1, 2, 2, 2, 2]
    else
      if 4 ≤ a4 then some [a3, a3, a4, 3]
      else some [a3 - 1, a3 - 1, 2, 2, 2, 2]

/-- Valid input representing lambda in Q_od^{eu,(A)}(2m) via (e, k, S). -/
structure ValidInput (e : List Nat) (k : Nat) (S : OddDesc) : Prop where
  hk     : 2 ≤ k
  he_ge  : AllGe (k + 1) e
  hS     : S.Valid (k - 1)

def inputWeight (e : List Nat) (k : Nat) (S : OddDesc) : Nat :=
  listSum e + k + S.weight

/-- Full 4-copy encoder Psi : Q_od^{eu,(A)}(2m) x {1,2,3,4} -> P(m) \ {(m)}. -/
def encode (e : List Nat) (k : Nat) (S : OddDesc) (c : CopyTag) : List Nat :=
  match S with
  | .single a =>
    match c with
    | .c1 => e ++ [a + 1] ++ repOnes k
    | .c2 => e ++ [k, a + 1]
    | .c3 => e ++ [k + 1] ++ repOnes a
    | .c4 =>
      if 2 ≤ a then
        e ++ [a, 2] ++ repOnes (k - 1)
      else if 3 ≤ k then
        e ++ [k - 1, 2, 1]
      else
        match e.reverse with
        | [] => [1, 1, 1, 1]
        | 3 :: er => er.reverse ++ [2, 2, 2, 1]
        | lastE :: er => er.reverse ++ [lastE - 2, 2, 2, 2]
  | .cons2 a2 a3 rest =>
    match c with
    | .c1 => e ++ mid1 a2 a3 rest ++ repOnes k
    | .c2 => e ++ mid2 a2 a3 rest ++ repOnes k
    | .c3 => e ++ mid3 a2 a3 rest ++ repOnes k
    | .c4 =>
      match mid4 k a2 a3 rest with
      | some o => e ++ o ++ repOnes k
      | none => e ++ [7, 7, 4]

/-- Modular sub-decoders for mid (length >= 3, r >= 2). -/
def decodeMidOdd (k : Nat) (mid : List Nat) : Option (OddDesc × CopyTag) :=
  if mid = [5, 4, 4] then
    some (.cons2 5 4 (.single 2), .c4)
  else if k = 5 ∧ mid = [5, 4, 2] then
    some (.cons2 4 3 (.single 2), .c4)
  else if 5 ≤ mid.length ∧ endsWith22Le3 mid then
    match mid with
    | b0 :: b1 :: tail =>
      match tailDecode (dropLast2 tail) with
      | some r => some (.cons2 (b0 + 3) b1 r, .c3)
      | none => none
    | _ => none
  else
    match mid with
    | b0 :: b1 :: tail =>
      if b0 - b1 ≤ 1 then
        match tailDecode tail with
        | some r => some (.cons2 b0 (b1 - 1) r, .c3)
        | none => none
      else
        match tailDecode mid with
        | some S => some (S, .c1)
        | none => none
    | _ => none

def decodeMidEven2 (k : Nat) (mid : List Nat) : Option (OddDesc × CopyTag) :=
  if k = 6 ∧ mid = [5, 2, 2, 2] then
    some (.cons2 4 3 (.single 2), .c4)
  else
    match mid with
    | [m0, m1, m2, 2, 2, 2] =>
      if m2 ≤ 3 then
        if m0 = m1 then
          if m2 = 3 then some (.cons2 (m0 + 3) (m0 + 2) (.single 2), .c4)
          else some (.cons2 (m0 + 2) (m0 + 1) (.single 3), .c4)
        else
          if m2 = 3 then some (.cons2 (m0 + 2) m0 (.single 4), .c4)
          else some (.cons2 (m0 + 2) m0 (.single 3), .c4)
      else
        match tailDecode [m2, 2, 2] with
        | some r => some (.cons2 (m0 + 1) m1 r, .c2)
        | none => none
    | _ =>
      if 8 ≤ mid.length ∧ endsWith222Le3 mid then
        match mid with
        | m0 :: m1 :: m2 :: m3 :: tail =>
          match tailDecode (dropLast3 tail) with
          | some r => some (.cons2 (m0 + 1) m1 (.cons2 (m2 + 3) m3 r), .c4)
          | none => none
        | _ => none
      else
        match mid with
        | m0 :: m1 :: m2 :: m3 :: tail =>
          if 6 ≤ mid.length ∧ m2 - m3 ≤ 1 then
            match tailDecode (dropLast1 tail) with
            | some r => some (.cons2 (m0 + 1) m1 (.cons2 m2 (m3 - 1) r), .c4)
            | none => none
          else
            match tailDecode (dropLast1 (m2 :: m3 :: tail)) with
            | some r => some (.cons2 (m0 + 1) m1 r, .c2)
            | none => none
        | _ => none

def decodeMidEven3 (mid : List Nat) : Option (OddDesc × CopyTag) :=
  match mid with
  | [m0, m1, 3, 3] => some (.cons2 (m0 + 2) m1 (.single 2), .c4)
  | [m0, m1, m2, 3] =>
    if m0 = m1 then some (.cons2 (m0 + 1) m1 (.single m2), .c4)
    else some (.cons2 (m0 + 2) m1 (.single (m2 - 1)), .c3)
  | m0 :: m1 :: tail =>
    match tailDecode (dropLast1 tail) with
    | some r => some (.cons2 (m0 + 2) m1 r, .c3)
    | none => none
  | _ => none

def decodeMidEven4 (mid : List Nat) : Option (OddDesc × CopyTag) :=
  match mid with
  | [m0, m1, m2, 4] => some (.cons2 (m0 + 3) m1 (.single (m2 - 1)), .c4)
  | m0 :: m1 :: m2 :: m3 :: tail =>
    match tailDecode (dropLast1 tail) with
    | some r => some (.cons2 (m0 + 1) m1 (.cons2 (m2 + 1) m3 r), .c4)
    | none => none
  | _ => none

def decodeMidEven5 (mid : List Nat) : Option (OddDesc × CopyTag) :=
  match mid with
  | [m0, _, m2, 5] => some (.cons2 (m0 + 2) m0 (.single m2), .c4)
  | _ => none

def decodeMid (k : Nat) (mid : List Nat) : Option (OddDesc × CopyTag) :=
  if mid.length % 2 = 1 then
    decodeMidOdd k mid
  else if endsWith 2 mid then
    decodeMidEven2 k mid
  else if endsWith 3 mid then
    decodeMidEven3 mid
  else if endsWith 4 mid then
    decodeMidEven4 mid
  else if endsWith 5 mid then
    decodeMidEven5 mid
  else none

/-- Full deterministic left-inverse decoder. -/
def decode (pi : List Nat) : Option (List Nat × Nat × OddDesc × CopyTag) :=
  let c1 := countOnes pi
  let gt1 := filterGe2 pi
  if c1 = 0 then
    match gt1.reverse with
    | 2 :: 2 :: 2 :: lastE :: er => some (er.reverse ++ [lastE + 2], 2, .single 1, .c4)
    | 4 :: 7 :: 7 :: er => some (er.reverse, 7, .cons2 4 3 (.single 2), .c4)
    | s1 :: s2 :: er => some (er.reverse, s2, .single (s1 - 1), .c2)
    | _ => none
  else if c1 = 1 then
    match gt1.reverse with
    | 2 :: 2 :: 2 :: er => some (er.reverse ++ [3], 2, .single 1, .c4)
    | 2 :: s2 :: er => some (er.reverse, s2 + 1, .single 1, .c4)
    | s1 :: er => some (er.reverse, s1 - 1, .single 1, .c3)
    | _ => none
  else
    match gt1 with
    | [] => if c1 = 4 then some ([], 2, .single 1, .c4) else none
    | _ =>
      let hi := filterGt c1 gt1
      let mid := filterLe c1 gt1
      match mid with
      | [] =>
        match hi.reverse with
        | s1 :: er => some (er.reverse, s1 - 1, .single c1, .c3)
        | [] => none
      | [m0] => some (hi, c1, .single (m0 - 1), .c1)
      | [m0, 2] => some (hi, c1 + 1, .single m0, .c4)
      | [_, 3] => some (hi, c1, .cons2 4 3 (.single 2), .c4)
      | [m0, m1] => some (hi, c1, .cons2 (m0 - 1) (m1 - 2) (.single 1), .c4)
      | _ =>
        match decodeMid c1 mid with
        | some (S, c) => some (hi, c1, S, c)
        | none => none

/-- Helper: constructive split of (e ++ mid ++ repOnes k) when AllGe (k+1) e, AllGe 2 mid, AllLe k mid, len mid >= 3. -/
theorem decode_append_mid {e mid : List Nat} {k : Nat} {S : OddDesc} {c : CopyTag}
    (hk : 2 ≤ k) (he : AllGe (k + 1) e) (hge : AllGe 2 mid) (hle : AllLe k mid)
    (hlen : 3 ≤ mid.length) (hdm : decodeMid k mid = some (S, c)) :
    decode (e ++ mid ++ repOnes k) = some (e, k, S, c) := by
  have he2 : AllGe 2 e := allGe_mono (by omega) he
  have hcnt : countOnes (e ++ mid ++ repOnes k) = k := by
    rw [countOnes_append, countOnes_append, countOnes_allGe2 he2, countOnes_allGe2 hge, countOnes_repOnes]
    simp
  have hgt1 : filterGe2 (e ++ mid ++ repOnes k) = e ++ mid := by
    rw [filterGe2_append, filterGe2_append, filterGe2_allGe2 he2, filterGe2_allGe2 hge,
        filterGe2_repOnes, List.append_nil]
  have hhi : filterGt k (e ++ mid) = e := by
    rw [filterGt_append, filterGt_allGt he, filterGt_allLe hle, List.append_nil]
  have hmid : filterLe k (e ++ mid) = mid := by
    rw [filterLe_append, filterLe_allGt he, filterLe_allLe hle, List.nil_append]
  have hk0 : k ≠ 0 := by omega
  have hk1 : k ≠ 1 := by omega
  have hne : e ++ mid ≠ [] := by
    intro h0; have := congrArg List.length h0; rw [List.length_append] at this; simp only [List.length_nil] at this; omega
  unfold decode
  simp only [hcnt, hgt1, hk0, hk1, ↓reduceIte]
  cases hgt : e ++ mid with
  | nil => exact absurd hgt hne
  | cons x xs =>
    rw [← hgt, hhi, hmid]
    cases mid with
    | nil => simp at hlen
    | cons m0 ms1 =>
      cases ms1 with
      | nil => simp at hlen
      | cons m1 ms2 =>
        cases ms2 with
        | nil => simp at hlen
        | cons m2 ms3 =>
          simp only [hdm]

/-- Bounds for mid1, mid2, mid3. -/
theorem mid1_bounds {k a2 a3 : Nat} {rest : OddDesc}
    (h : (OddDesc.cons2 a2 a3 rest).Valid (k - 1)) :
    AllGe 2 (mid1 a2 a3 rest) ∧ AllLe k (mid1 a2 a3 rest) ∧ 3 ≤ (mid1 a2 a3 rest).length := by
  have hge := tailEncode_allGe2 h.2.2.2
  have hle := allLe_mono (hi1 := a3 - 1 + 1) (hi2 := k) (by have := h.1; have := h.2.1; have := h.2.2.1; omega) (tailEncode_allLe h.2.2.2)
  have hl := tailEncode_len_ge1 rest
  exact ⟨⟨by have := h.2.1; have := h.2.2.1; omega, ⟨h.2.2.1, hge⟩⟩,
         ⟨by have := h.1; have := h.2.1; have := h.2.2.1; omega, ⟨by have := h.1; have := h.2.1; omega, hle⟩⟩,
         by simp [mid1]; exact hl⟩

theorem mid2_bounds {k a2 a3 : Nat} {rest : OddDesc}
    (h : (OddDesc.cons2 a2 a3 rest).Valid (k - 1)) (hk : 2 ≤ k) :
    AllGe 2 (mid2 a2 a3 rest) ∧ AllLe k (mid2 a2 a3 rest) ∧ 3 ≤ (mid2 a2 a3 rest).length := by
  have hge := tailEncode_allGe2 h.2.2.2
  have hle := allLe_mono (hi1 := a3 - 1 + 1) (hi2 := k) (by have := h.1; have := h.2.1; have := h.2.2.1; omega) (tailEncode_allLe h.2.2.2)
  exact ⟨⟨by have := h.2.1; have := h.2.2.1; omega, ⟨h.2.2.1, allGe_append hge ⟨Nat.le_refl 2, trivial⟩⟩⟩,
         ⟨by have := h.1; omega, ⟨by have := h.1; have := h.2.1; omega, allLe_append hle ⟨hk, trivial⟩⟩⟩,
         by simp [mid2]⟩

theorem mid3_bounds {k a2 a3 : Nat} {rest : OddDesc}
    (h : (OddDesc.cons2 a2 a3 rest).Valid (k - 1)) (hk : 2 ≤ k) :
    AllGe 2 (mid3 a2 a3 rest) ∧ AllLe k (mid3 a2 a3 rest) ∧ 3 ≤ (mid3 a2 a3 rest).length := by
  have hge := tailEncode_allGe2 h.2.2.2
  have hle := allLe_mono (hi1 := a3 - 1 + 1) (hi2 := k) (by have := h.1; have := h.2.1; have := h.2.2.1; omega) (tailEncode_allLe h.2.2.2)
  have hl := tailEncode_len_ge1 rest
  have ha1 := h.1; have ha23 := h.2.1; have ha3 := h.2.2.1
  unfold mid3
  cases Nat.decLe (a2 - a3) 2 with
  | isTrue hg =>
    simp only [hg, ↓reduceIte]
    exact ⟨⟨by omega, ⟨by omega, hge⟩⟩, ⟨by omega, ⟨by omega, hle⟩⟩, by simp; exact hl⟩
  | isFalse hg =>
    cases Nat.decLe rest.last 2 with
    | isTrue hrl =>
      simp only [hg, hrl, ↓reduceIte]
      exact ⟨⟨by omega, ⟨ha3, allGe_append hge ⟨Nat.le_refl 2, ⟨Nat.le_refl 2, trivial⟩⟩⟩⟩,
             ⟨by omega, ⟨by omega, allLe_append hle ⟨hk, ⟨hk, trivial⟩⟩⟩⟩,
             by simp⟩
    | isFalse hrl =>
      simp only [hg, hrl, ↓reduceIte]
      have hk3 : 3 ≤ k := by omega
      exact ⟨⟨by omega, ⟨ha3, allGe_append hge ⟨by omega, trivial⟩⟩⟩,
             ⟨by omega, ⟨by omega, allLe_append hle ⟨hk3, trivial⟩⟩⟩,
             by simp⟩

/-- Theorem 1: Weight preservation for ALL valid inputs (e, k, S) and ALL copies c in {1..4}. -/
theorem encode_weight_preserved (e : List Nat) (k : Nat) (S : OddDesc) (c : CopyTag)
    (h : ValidInput e k S) :
    listSum (encode e k S c) = inputWeight e k S := by
  have hk := h.hk
  cases S with
  | single a =>
    have ha1 := h.hS.1; have ha2 := h.hS.2
    cases c with
    | c1 => simp [encode, inputWeight, OddDesc.weight, listSum_append, listSum, listSum_repOnes]; omega
    | c2 => simp [encode, inputWeight, OddDesc.weight, listSum_append, listSum]; omega
    | c3 => simp [encode, inputWeight, OddDesc.weight, listSum_append, listSum, listSum_repOnes]; omega
    | c4 =>
      simp only [encode, inputWeight, OddDesc.weight]
      cases Nat.decLe 2 a with
      | isTrue ha => simp [ha, listSum_append, listSum, listSum_repOnes]; omega
      | isFalse ha =>
        cases Nat.decLe 3 k with
        | isTrue hk3 => simp [ha, hk3, listSum_append, listSum]; omega
        | isFalse hk3 =>
          simp only [ha, hk3, ↓reduceIte]
          cases hrev : e.reverse with
          | nil =>
            have he : e = [] := List.reverse_eq_nil_iff.mp hrev
            subst he; simp [listSum]; omega
          | cons lastE er =>
            have he : e = er.reverse ++ [lastE] := by
              have := congrArg List.reverse hrev; simpa using this
            have hge_last : k + 1 ≤ lastE := allGe_getLast h.he_ge (by simp [he])
            cases lastE with
            | zero => omega
            | succ l1 =>
              cases l1 with | zero => omega | succ l2 =>
              cases l2 with | zero => omega | succ l3 =>
              cases l3 with
              | zero => rw [he]; simp [listSum_append, listSum]; omega
              | succ l4 => rw [he]; simp [listSum_append, listSum]; omega
  | cons2 a2 a3 rest =>
    have hV := h.hS
    have hsum := tailEncode_sum rest
    have ha1 := hV.1; have ha23 := hV.2.1; have ha3 := hV.2.2.1
    cases c with
    | c1 =>
      simp [encode, mid1, inputWeight, OddDesc.weight, listSum_append, listSum, listSum_repOnes, hsum]; omega
    | c2 =>
      simp [encode, mid2, inputWeight, OddDesc.weight, listSum_append, listSum, listSum_repOnes, hsum]; omega
    | c3 =>
      simp only [encode, mid3, inputWeight, OddDesc.weight]
      cases Nat.decLe (a2 - a3) 2 with
      | isTrue hg => simp [hg, listSum_append, listSum, listSum_repOnes, hsum]; omega
      | isFalse hg =>
        cases Nat.decLe rest.last 2 with
        | isTrue hrl => simp [hg, hrl, listSum_append, listSum, listSum_repOnes, hsum]; omega
        | isFalse hrl => simp [hg, hrl, listSum_append, listSum, listSum_repOnes, hsum]; omega
    | c4 =>
      simp only [encode, mid4, inputWeight, OddDesc.weight]
      cases rest with
      | cons2 a4 a5 r2 =>
        have hsum2 := tailEncode_sum r2
        have hV2 := hV.2.2.2
        have ha45 := hV2.2.1; have ha5 := hV2.2.2.1
        cases Nat.decLe (a4 - a5) 2 with
        | isTrue hg2 => simp [hg2, OddDesc.weight, listSum_append, listSum, listSum_repOnes, hsum2]; omega
        | isFalse hg2 =>
          cases Nat.decLe r2.last 2 with
          | isTrue hl2 => simp [hg2, hl2, OddDesc.weight, listSum_append, listSum, listSum_repOnes, hsum2]; omega
          | isFalse hl2 => simp [hg2, hl2, OddDesc.weight, listSum_append, listSum, listSum_repOnes, hsum2]; omega
      | single a4 =>
        have ha4_1 := hV.2.2.2.1; have ha4_2 := hV.2.2.2.2
        cases Nat.decEq a4 1 with
        | isTrue h1 =>
          subst h1; simp only [↓reduceIte, OddDesc.weight, listSum_append, listSum, listSum_repOnes]; omega
        | isFalse h1 =>
          cases Nat.decEq a4 2 with
          | isTrue h2 =>
            subst h2
            cases Nat.decLe 2 (a2 - a3) with
            | isTrue hd =>
              simp only [h1, hd, ↓reduceIte, OddDesc.weight, listSum_append, listSum, listSum_repOnes]; omega
            | isFalse hd =>
              cases Nat.decEq a3 3 with
              | isTrue ha33 =>
                subst ha33
                have ha24 : a2 = 4 := by omega
                subst ha24
                cases Nat.decEq k 5 with
                | isTrue hk5 =>
                  subst hk5; simp only [h1, hd, ↓reduceIte, OddDesc.weight, listSum_append, listSum, listSum_repOnes]
                | isFalse hk5 =>
                  cases Nat.decEq k 6 with
                  | isTrue hk6 =>
                    subst hk6; simp only [h1, hd, hk5, ↓reduceIte, OddDesc.weight, listSum_append, listSum, listSum_repOnes]
                  | isFalse hk6 =>
                    cases Nat.decEq k 7 with
                    | isTrue hk7 =>
                      subst hk7; simp only [h1, hd, hk5, hk6, ↓reduceIte, OddDesc.weight, listSum_append, listSum]
                    | isFalse hk7 =>
                      simp only [h1, hd, hk5, hk6, hk7, ↓reduceIte, OddDesc.weight, listSum_append, listSum, listSum_repOnes]; omega
              | isFalse ha33 =>
                cases Nat.decEq a3 4 with
                | isTrue ha34 =>
                  subst ha34
                  have ha25 : a2 = 5 := by omega
                  subst ha25
                  simp only [h1, hd, ha33, ↓reduceIte, OddDesc.weight, listSum_append, listSum, listSum_repOnes]; omega
                | isFalse ha34 =>
                  simp only [h1, hd, ha33, ha34, ↓reduceIte, OddDesc.weight, listSum_append, listSum, listSum_repOnes]; omega
          | isFalse h2 =>
            cases Nat.decLe 3 (a2 - a3) with
            | isTrue hd3 =>
              simp only [h1, h2, hd3, ↓reduceIte, OddDesc.weight, listSum_append, listSum, listSum_repOnes]; omega
            | isFalse hd3 =>
              cases Nat.decEq (a2 - a3) 2 with
              | isTrue hd2 =>
                simp only [h1, h2, hd3, ↓reduceIte]
                cases Nat.decLe 5 a4 with
                | isTrue ha45 =>
                  simp only [hd2, ha45, ↓reduceIte, OddDesc.weight, listSum_append, listSum, listSum_repOnes]; omega
                | isFalse ha45 =>
                  cases Nat.decEq a4 4 with
                  | isTrue ha44 =>
                    subst ha44
                    simp only [hd2, ha45, ↓reduceIte, OddDesc.weight, listSum_append, listSum, listSum_repOnes]; omega
                  | isFalse ha44 =>
                    simp only [hd2, ha45, ha44, ↓reduceIte, OddDesc.weight, listSum_append, listSum, listSum_repOnes]; omega
              | isFalse hd2 =>
                cases Nat.decLe 4 a4 with
                | isTrue ha44 =>
                  simp only [h1, h2, hd3, hd2, ha44, ↓reduceIte, OddDesc.weight, listSum_append, listSum, listSum_repOnes]; omega
                | isFalse ha44 =>
                  simp only [h1, h2, hd3, hd2, ha44, ↓reduceIte, OddDesc.weight, listSum_append, listSum, listSum_repOnes]; omega

/-- Theorem 2: Every encoded partition has length >= 2 (never hits the singleton (m)). -/
theorem encode_length_ge_two (e : List Nat) (k : Nat) (S : OddDesc) (c : CopyTag)
    (h : ValidInput e k S) :
    2 ≤ (encode e k S c).length := by
  have hk := h.hk
  cases S with
  | single a =>
    have ha1 := h.hS.1
    cases c with
    | c1 => simp [encode, length_repOnes]; omega
    | c2 => simp [encode]
    | c3 => simp [encode, length_repOnes]; omega
    | c4 =>
      simp only [encode]
      cases Nat.decLe 2 a with
      | isTrue ha => simp [ha, length_repOnes]; omega
      | isFalse ha =>
        cases Nat.decLe 3 k with
        | isTrue hk3 => simp [ha, hk3]
        | isFalse hk3 =>
          simp only [ha, hk3, ↓reduceIte]
          cases e.reverse with
          | nil => simp
          | cons l er =>
            cases l with
            | zero => simp | succ l1 =>
            cases l1 with | zero => simp | succ l2 =>
            cases l2 with | zero => simp | succ l3 =>
            cases l3 <;> simp
  | cons2 a2 a3 rest =>
    cases c with
    | c1 => simp [encode, mid1, length_repOnes]; omega
    | c2 => simp [encode, mid2, length_repOnes]; omega
    | c3 =>
      simp only [encode, mid3]
      cases Nat.decLe (a2 - a3) 2 with
      | isTrue hg => simp [hg, length_repOnes]; omega
      | isFalse hg =>
        cases Nat.decLe rest.last 2 with
        | isTrue hl => simp [hg, hl, length_repOnes]; omega
        | isFalse hl => simp [hg, hl, length_repOnes]; omega
    | c4 =>
      simp only [encode]
      cases mid4 k a2 a3 rest with
      | none => simp
      | some o => simp [length_repOnes]; omega

/-- Mid-block left-inverse theorems for mid1, mid2, mid3, mid4 (r >= 2). -/
theorem decodeMid_mid1 {k a2 a3 : Nat} {rest : OddDesc}
    (h : (OddDesc.cons2 a2 a3 rest).Valid (k - 1)) :
    decodeMid k (mid1 a2 a3 rest) = some (.cons2 a2 a3 rest, .c1) := by
  have hlen_odd : (mid1 a2 a3 rest).length % 2 = 1 := by
    have ho := tailEncode_len_odd rest; simp [mid1]; omega
  have hne544 : mid1 a2 a3 rest ≠ [5, 4, 4] := by
    intro heq; simp [mid1] at heq; have := h.2.1; omega
  have hne542 : ¬ (k = 5 ∧ mid1 a2 a3 rest = [5, 4, 2]) := by
    rintro ⟨_, heq⟩; simp [mid1] at heq; have := h.2.1; omega
  have hnot22 : endsWith22Le3 (mid1 a2 a3 rest) = false := by
    simpa [mid1, tailEncode] using tailEncode_not_endsWith22Le3 h
  have hgap : ¬ ((a2 + 1) - a3 ≤ 1) := by have := h.2.1; omega
  have hcond : ¬ (5 ≤ (mid1 a2 a3 rest).length ∧ endsWith22Le3 (mid1 a2 a3 rest) = true) := by
    rw [hnot22]; intro hc; exact Bool.noConfusion hc.2
  simp only [decodeMid, hlen_odd, ↓reduceIte, decodeMidOdd, hne544, hne542, hcond]
  simp only [mid1, hgap, ↓reduceIte]
  have htd : tailDecode ((a2 + 1) :: a3 :: tailEncode rest) = some (.cons2 a2 a3 rest) := by
    simp [tailDecode, tailDecode_tailEncode]
  rw [htd]

theorem decodeMid_mid2 {k a2 a3 : Nat} {rest : OddDesc}
    (h : (OddDesc.cons2 a2 a3 rest).Valid (k - 1)) :
    decodeMid k (mid2 a2 a3 rest) = some (.cons2 a2 a3 rest, .c2) := by
  have hlen_even : ¬ ((mid2 a2 a3 rest).length % 2 = 1) := by
    have ho := tailEncode_len_odd rest; simp [mid2]; omega
  have he2 : endsWith 2 (mid2 a2 a3 rest) = true := by
    simpa [mid2] using endsWith_append_one 2 2 ((a2 - 1) :: a3 :: tailEncode rest)
  have hne5222 : ¬ (k = 6 ∧ mid2 a2 a3 rest = [5, 2, 2, 2]) := by
    rintro ⟨hk6, heq⟩
    cases rest with
    | single a4 => simp [mid2, tailEncode] at heq; have := h.1; omega
    | cons2 u v r' => have := congrArg List.length heq; simp [mid2, tailEncode] at this
  simp only [decodeMid, hlen_even, ↓reduceIte, he2, decodeMidEven2, hne5222]
  cases rest with
  | single a4 =>
    have ha41 := h.2.2.2.1; have ha23 := h.2.1; have ha32 := h.2.2.1
    simp [mid2, tailEncode, dropLast1, tailDecode]; omega
  | cons2 a4 a5 r2 =>
    have hV2 := h.2.2.2
    have hnot222 := mid2_cons2_not_endsWith222Le3 hV2 (a2 - 1) a3
    have hgap34 : ¬ ((a4 + 1) - a5 ≤ 1) := by have := hV2.2.1; omega
    cases r2 with
    | single a6 =>
      have ha6 := hV2.2.2.2.1; have ha5 := hV2.2.2.1; have ha4 := hV2.2.1
      have hne4 : ¬ (a4 + 1 ≤ 3) := by omega
      cases Nat.decEq a5 2 with
      | isTrue h52 =>
        cases Nat.decEq (a6 + 1) 2 with
        | isTrue h61 =>
          simp [mid2, tailEncode, h52, h61, hne4, tailDecode]
          have := h.2.1; have := h.2.2.1; omega
        | isFalse h61 =>
          cases a6 with
          | zero => omega
          | succ x1 =>
            cases x1 with
            | zero => exact absurd rfl h61
            | succ x2 =>
              have hnot222' : endsWith222Le3 [a2 - 1, a3, a4 + 1, 2, x2 + 3, 2] = false := by
                simpa [tailEncode, h52] using hnot222
              have hgap' : ¬ (a4 - 1 ≤ 1) := by omega
              simp [mid2, tailEncode, h52, hnot222', hgap', dropLast1, tailDecode]
              have := h.2.1; have := h.2.2.1; omega
      | isFalse h52 =>
        cases a5 with
        | zero => omega
        | succ y1 =>
          cases y1 with | zero => omega | succ y2 =>
          cases y2 with
          | zero => exact absurd rfl h52
          | succ y3 =>
            have hnot222' : endsWith222Le3 [a2 - 1, a3, a4 + 1, y3 + 3, a6 + 1, 2] = false := by
              simpa [tailEncode] using hnot222
            have hgap' : ¬ (a4 - (y3 + 2) ≤ 1) := by omega
            simp [mid2, tailEncode, hnot222', hgap', dropLast1, tailDecode]
            have := h.2.1; have := h.2.2.1; omega
    | cons2 a6 a7 r3 =>
      have hdrop : dropLast1 (((a4 + 1) :: a5 :: (a6 + 1) :: a7 :: tailEncode r3) ++ [2]) =
          (a4 + 1) :: a5 :: (a6 + 1) :: a7 :: tailEncode r3 :=
        dropLast1_append_one ((a4 + 1) :: a5 :: (a6 + 1) :: a7 :: tailEncode r3) 2
      cases hr3 : tailEncode r3 with
      | nil => cases r3 <;> simp [tailEncode] at hr3
      | cons z zs =>
        have hnot222' : endsWith222Le3 ((a2 - 1) :: a3 :: (a4 + 1) :: a5 :: (a6 + 1) :: a7 :: z :: (zs ++ [2])) = false := by
          simpa [tailEncode, hr3, List.cons_append] using hnot222
        have hdrop' : dropLast1 ((a4 + 1) :: a5 :: (a6 + 1) :: a7 :: z :: (zs ++ [2])) =
            (a4 + 1) :: a5 :: (a6 + 1) :: a7 :: z :: zs := by
          simpa [hr3, List.cons_append] using hdrop
        have htd : tailDecode ((a4 + 1) :: a5 :: (a6 + 1) :: a7 :: z :: zs) =
            some (.cons2 a4 a5 (.cons2 a6 a7 r3)) := by
          rw [← hr3]; simpa [tailEncode] using tailDecode_tailEncode (.cons2 a4 a5 (.cons2 a6 a7 r3))
        have hval : mid2 a2 a3 (.cons2 a4 a5 (.cons2 a6 a7 r3)) =
            (a2 - 1) :: a3 :: (a4 + 1) :: a5 :: (a6 + 1) :: a7 :: z :: (zs ++ [2]) := by
          simp [mid2, tailEncode, hr3]
        rw [hval]
        simp only [hnot222', Bool.false_eq_true, and_false, ↓reduceIte, hgap34]
        rw [hdrop', htd]
        have := h.2.1; have := h.2.2.1; simp; omega

theorem decodeMid_mid3 {k a2 a3 : Nat} {rest : OddDesc}
    (h : (OddDesc.cons2 a2 a3 rest).Valid (k - 1)) :
    decodeMid k (mid3 a2 a3 rest) = some (.cons2 a2 a3 rest, .c3) := by
  have ha1 := h.1; have ha23 := h.2.1; have ha3 := h.2.2.1
  have ho := tailEncode_len_odd rest
  unfold mid3
  cases Nat.decLe (a2 - a3) 2 with
  | isTrue hg =>
    simp only [hg, ↓reduceIte]
    have hlen_odd : (a2 :: (a3 + 1) :: tailEncode rest).length % 2 = 1 := by simp; omega
    have hne544 : a2 :: (a3 + 1) :: tailEncode rest ≠ [5, 4, 4] := by
      intro heq
      cases rest with
      | single a4 => simp [tailEncode] at heq; have := h.2.2.2.2; omega
      | cons2 u v r' => have := congrArg List.length heq; simp [tailEncode] at this
    have hne542 : ¬ (k = 5 ∧ a2 :: (a3 + 1) :: tailEncode rest = [5, 4, 2]) := by
      rintro ⟨hk5, heq⟩; simp at heq; omega
    have hnot22 : endsWith22Le3 (a2 :: (a3 + 1) :: tailEncode rest) = false := by
      cases rest with
      | single a4 =>
        unfold endsWith22Le3
        simp only [tailEncode, List.reverse_cons, List.reverse_nil, List.nil_append, List.cons_append]
        cases a4 with
        | zero => rfl
        | succ x1 =>
          cases x1 with
          | zero =>
            cases a3 with
            | zero => omega
            | succ y1 => cases y1 with | zero => omega | succ _ => rfl
          | succ _ => rfl
      | cons2 u v r' =>
        have h1 := tailEncode_not_endsWith22Le3 h.2.2.2
        have hr' := tailEncode_len_ge1 r'
        have hlen : 3 ≤ (tailEncode (.cons2 u v r')).reverse.length := by simp [tailEncode]; omega
        generalize hrev : (tailEncode (.cons2 u v r')).reverse = revL at h1 hlen
        cases revL with
        | nil => simp at hlen
        | cons r1 rs1 =>
          cases rs1 with
          | nil => simp at hlen
          | cons r2 rs2 =>
            cases rs2 with
            | nil => simp at hlen
            | cons r3 rs3 =>
              have hrev2 : (a2 :: (a3 + 1) :: tailEncode (.cons2 u v r')).reverse =
                  r1 :: r2 :: r3 :: (rs3 ++ [a3 + 1, a2]) := by
                rw [List.reverse_cons, List.reverse_cons, hrev]; simp [List.append_assoc]
              unfold endsWith22Le3 at h1 ⊢
              rw [hrev] at h1
              rw [hrev2, endsWith22Le3_rev_append]
              exact h1
    have hcond : ¬ (5 ≤ (a2 :: (a3 + 1) :: tailEncode rest).length ∧
                    endsWith22Le3 (a2 :: (a3 + 1) :: tailEncode rest) = true) := by
      rw [hnot22]; intro hc; exact Bool.noConfusion hc.2
    have hgap : a2 - (a3 + 1) ≤ 1 := by omega
    simp only [decodeMid, hlen_odd, ↓reduceIte, decodeMidOdd, hne544, hne542, hcond, hgap, tailDecode_tailEncode]
    simp
  | isFalse hg =>
    cases Nat.decLe rest.last 2 with
    | isTrue hrl =>
      simp only [hg, hrl, ↓reduceIte]
      have hlen_odd : (((a2 - 3) :: a3 :: tailEncode rest) ++ [2, 2]).length % 2 = 1 := by simp; omega
      have hlen_ge5 : 5 ≤ (((a2 - 3) :: a3 :: tailEncode rest) ++ [2, 2]).length := by
        have := tailEncode_len_ge1 rest; simp; omega
      have hne544 : ((a2 - 3) :: a3 :: tailEncode rest) ++ [2, 2] ≠ [5, 4, 4] := by
        intro heq; have := congrArg List.length heq; simp at this
      have hne542 : ¬ (k = 5 ∧ ((a2 - 3) :: a3 :: tailEncode rest) ++ [2, 2] = [5, 4, 2]) := by
        rintro ⟨_, heq⟩; have := congrArg List.length heq; simp at this
      have he22 : endsWith22Le3 (((a2 - 3) :: a3 :: tailEncode rest) ++ [2, 2]) = true := by
        rcases tailEncode_reverse_head rest with ⟨rs, hrs⟩
        have hrev : (((a2 - 3) :: a3 :: tailEncode rest) ++ [2, 2]).reverse =
            2 :: 2 :: (rest.last + 1) :: (rs ++ [a3, a2 - 3]) := by
          simp [List.reverse_append, List.reverse_cons, hrs, List.append_assoc]
        unfold endsWith22Le3; rw [hrev]; simp; omega
      simp only [decodeMid, hlen_odd, ↓reduceIte, decodeMidOdd, hne544, hne542, hlen_ge5, he22, and_self]
      simp only [List.cons_append, dropLast2_append_two, tailDecode_tailEncode]; simp; omega
    | isFalse hrl =>
      simp only [hg, hrl, ↓reduceIte]
      have hlen_even : ¬ ((((a2 - 2) :: a3 :: tailEncode rest) ++ [3]).length % 2 = 1) := by simp; omega
      have hne2 : endsWith 2 (((a2 - 2) :: a3 :: tailEncode rest) ++ [3]) = false := by
        simpa using endsWith_append_one 2 3 ((a2 - 2) :: a3 :: tailEncode rest)
      have he3 : endsWith 3 (((a2 - 2) :: a3 :: tailEncode rest) ++ [3]) = true := by
        simpa using endsWith_append_one 3 3 ((a2 - 2) :: a3 :: tailEncode rest)
      simp only [decodeMid, hlen_even, hne2, he3, Bool.false_eq_true, ↓reduceIte]
      cases rest with
      | single a4 =>
        have ha4_ge3 : 3 ≤ a4 := by change ¬ (a4 ≤ 2) at hrl; omega
        have hne_eq : a2 - 2 ≠ a3 := by omega
        have hval : ((a2 - 2) :: a3 :: tailEncode (.single a4)) ++ [3] = [a2 - 2, a3, a4 + 1, 3] := rfl
        rw [hval]
        cases a4 with
        | zero => omega | succ x1 =>
        cases x1 with | zero => omega | succ x2 =>
        cases x2 with | zero => omega | succ _ =>
        unfold decodeMidEven3
        simp [hne_eq]; omega
      | cons2 a4 a5 r2 =>
        have hdrop := dropLast1_append_one (tailEncode (.cons2 a4 a5 r2)) 3
        cases hr2 : tailEncode r2 with
        | nil => cases r2 <;> simp [tailEncode] at hr2
        | cons z zs =>
          have hdrop' : dropLast1 ((a4 + 1) :: a5 :: z :: (zs ++ [3])) =
              (a4 + 1) :: a5 :: z :: zs := by simpa [tailEncode, hr2] using hdrop
          have htd : tailDecode ((a4 + 1) :: a5 :: z :: zs) = some (.cons2 a4 a5 r2) := by
            rw [← hr2]; simpa [tailEncode] using tailDecode_tailEncode (.cons2 a4 a5 r2)
          have hval : ((a2 - 2) :: a3 :: tailEncode (.cons2 a4 a5 r2)) ++ [3] =
              (a2 - 2) :: a3 :: (a4 + 1) :: a5 :: z :: (zs ++ [3]) := by
            simp [tailEncode, hr2]
          rw [hval]
          unfold decodeMidEven3
          simp only [hdrop', htd]; simp; omega

theorem decodeMid_mid4_rge3 {k a2 a3 a4 a5 : Nat} {r2 : OddDesc}
    (h : (OddDesc.cons2 a2 a3 (.cons2 a4 a5 r2)).Valid (k - 1)) :
    ∀ o, mid4 k a2 a3 (.cons2 a4 a5 r2) = some o →
    AllGe 2 o ∧ AllLe k o ∧ 3 ≤ o.length ∧
    decodeMid k o = some (.cons2 a2 a3 (.cons2 a4 a5 r2), .c4) := by
  intro o ho
  have hk2 : 2 ≤ k := by have := h.1; have := h.2.1; have := h.2.2.1; omega
  have ha1 := h.1; have ha23 := h.2.1; have ha3 := h.2.2.1
  have hV2 := h.2.2.2
  have ha4_le := hV2.1; have ha45 := hV2.2.1; have ha5 := hV2.2.2.1
  have hge2 := tailEncode_allGe2 hV2.2.2.2
  have hle2 := allLe_mono (hi1 := a5 - 1 + 1) (hi2 := k) (by omega) (tailEncode_allLe hV2.2.2.2)
  have hlen1 := tailEncode_len_ge1 r2
  have hodd := tailEncode_len_odd r2
  unfold mid4 at ho
  cases Nat.decLe (a4 - a5) 2 with
  | isTrue hg2 =>
    simp only [hg2, ↓reduceIte, Option.some.injEq] at ho
    subst ho
    refine ⟨⟨by omega, ⟨ha3, ⟨by omega, ⟨by omega, allGe_append hge2 ⟨Nat.le_refl 2, trivial⟩⟩⟩⟩⟩,
            ⟨by omega, ⟨by omega, ⟨by omega, ⟨by omega, allLe_append hle2 ⟨hk2, trivial⟩⟩⟩⟩⟩,
            by simp, ?_⟩
    have hlen_even : ¬ ((((a2 - 1) :: a3 :: a4 :: (a5 + 1) :: tailEncode r2) ++ [2]).length % 2 = 1) := by simp; omega
    have he2 : endsWith 2 (((a2 - 1) :: a3 :: a4 :: (a5 + 1) :: tailEncode r2) ++ [2]) = true := by
      simpa using endsWith_append_one 2 2 ((a2 - 1) :: a3 :: a4 :: (a5 + 1) :: tailEncode r2)
    have hne5222 : ¬ (k = 6 ∧ ((a2 - 1) :: a3 :: a4 :: (a5 + 1) :: tailEncode r2) ++ [2] = [5, 2, 2, 2]) := by
      rintro ⟨_, heq⟩; have := congrArg List.length heq; simp at this
    have hnot222 := fourA_not_endsWith222Le3 hV2 (a2 - 1) a3
    have hgap34 : a4 - (a5 + 1) ≤ 1 := by omega
    simp only [decodeMid, hlen_even, ↓reduceIte, he2, decodeMidEven2, hne5222]
    cases r2 with
    | single a6 =>
      have ha6 := hV2.2.2.2.1
      cases a5 with
      | zero => omega
      | succ y1 =>
        cases y1 with | zero => omega | succ y2 =>
        have hnot222' : endsWith222Le3 [a2 - 1, a3, a4, y2 + 3, a6 + 1, 2] = false := by
          simpa [tailEncode] using hnot222
        simp [tailEncode, hnot222', hgap34, dropLast1, tailDecode]; omega
    | cons2 a6 a7 r3 =>
      have hdrop := dropLast1_append_one (tailEncode (.cons2 a6 a7 r3)) 2
      cases hr3 : tailEncode r3 with
      | nil => cases r3 <;> simp [tailEncode] at hr3
      | cons z zs =>
        have hnot222' : endsWith222Le3 ((a2 - 1) :: a3 :: a4 :: (a5 + 1) :: (a6 + 1) :: a7 :: z :: (zs ++ [2])) = false := by
          simpa [tailEncode, hr3, List.cons_append] using hnot222
        have hdrop' : dropLast1 ((a6 + 1) :: a7 :: z :: (zs ++ [2])) = (a6 + 1) :: a7 :: z :: zs := by
          simpa [tailEncode, hr3, List.cons_append] using hdrop
        have htd : tailDecode ((a6 + 1) :: a7 :: z :: zs) = some (.cons2 a6 a7 r3) := by
          rw [← hr3]; simpa [tailEncode] using tailDecode_tailEncode (.cons2 a6 a7 r3)
        have hval : ((a2 - 1) :: a3 :: a4 :: (a5 + 1) :: tailEncode (.cons2 a6 a7 r3)) ++ [2] =
            (a2 - 1) :: a3 :: a4 :: (a5 + 1) :: (a6 + 1) :: a7 :: z :: (zs ++ [2]) := by
          simp [tailEncode, hr3]
        rw [hval]
        have hlen6 : 6 ≤ ((a2 - 1) :: a3 :: a4 :: (a5 + 1) :: (a6 + 1) :: a7 :: z :: (zs ++ [2])).length := by simp
        simp only [hnot222', Bool.false_eq_true, and_false, ↓reduceIte, hlen6, hgap34, and_self, hdrop', htd]
        simp; omega
  | isFalse hg2 =>
    cases Nat.decLe r2.last 2 with
    | isTrue hl2 =>
      simp only [hg2, hl2, ↓reduceIte, Option.some.injEq] at ho
      subst ho
      refine ⟨⟨by omega, ⟨ha3, ⟨by omega, ⟨ha5, allGe_append hge2 ⟨Nat.le_refl 2, ⟨Nat.le_refl 2, ⟨Nat.le_refl 2, trivial⟩⟩⟩⟩⟩⟩⟩,
              ⟨by omega, ⟨by omega, ⟨by omega, ⟨by omega, allLe_append hle2 ⟨hk2, ⟨hk2, ⟨hk2, trivial⟩⟩⟩⟩⟩⟩⟩,
              by simp, ?_⟩
      have hlen_even : ¬ ((((a2 - 1) :: a3 :: (a4 - 3) :: a5 :: tailEncode r2) ++ [2, 2, 2]).length % 2 = 1) := by simp; omega
      have he2 : endsWith 2 (((a2 - 1) :: a3 :: (a4 - 3) :: a5 :: tailEncode r2) ++ [2, 2, 2]) = true := by
        simpa using endsWith_append_three 2 2 2 2 ((a2 - 1) :: a3 :: (a4 - 3) :: a5 :: tailEncode r2)
      have hne5222 : ¬ (k = 6 ∧ ((a2 - 1) :: a3 :: (a4 - 3) :: a5 :: tailEncode r2) ++ [2, 2, 2] = [5, 2, 2, 2]) := by
        rintro ⟨_, heq⟩; have := congrArg List.length heq; simp at this
      have hlen8 : 8 ≤ (((a2 - 1) :: a3 :: (a4 - 3) :: a5 :: tailEncode r2) ++ [2, 2, 2]).length := by simp; omega
      have he222 : endsWith222Le3 (((a2 - 1) :: a3 :: (a4 - 3) :: a5 :: tailEncode r2) ++ [2, 2, 2]) = true := by
        rcases tailEncode_reverse_head r2 with ⟨rs, hrs⟩
        have hrev : (((a2 - 1) :: a3 :: (a4 - 3) :: a5 :: tailEncode r2) ++ [2, 2, 2]).reverse =
            2 :: 2 :: 2 :: (r2.last + 1) :: (rs ++ [a5, a4 - 3, a3, a2 - 1]) := by
          simp [List.reverse_append, List.reverse_cons, hrs, List.append_assoc]
        unfold endsWith222Le3; rw [hrev]; simp; omega
      cases hr2 : tailEncode r2 with
      | nil => cases r2 <;> simp [tailEncode] at hr2
      | cons z zs =>
        have hval : ((a2 - 1) :: a3 :: (a4 - 3) :: a5 :: tailEncode r2) ++ [2, 2, 2] =
            (a2 - 1) :: a3 :: (a4 - 3) :: a5 :: z :: (zs ++ [2, 2, 2]) := by simp [hr2]
        rw [hval] at hlen_even he2 hne5222 hlen8 he222
        simp only [List.cons_append]
        have hdrop3 : dropLast3 (z :: (zs ++ [2, 2, 2])) = z :: zs := by
          simpa using dropLast3_append_three (z :: zs) 2 2 2
        have htd : tailDecode (z :: zs) = some r2 := by rw [← hr2]; exact tailDecode_tailEncode r2
        simp only [decodeMid, hlen_even, ↓reduceIte, he2, decodeMidEven2, hne5222]
        cases zs with
        | nil =>
          simp only [List.nil_append] at hlen8 he222 hdrop3 ⊢
          simp only [hlen8, he222, and_self, ↓reduceIte, hdrop3, htd]
          simp; omega
        | cons z2 zs2 =>
          simp only [List.cons_append] at hlen8 he222 hdrop3 ⊢
          simp only [hlen8, he222, and_self, ↓reduceIte, hdrop3, htd]
          simp; omega
    | isFalse hl2 =>
      simp only [hg2, hl2, ↓reduceIte, Option.some.injEq] at ho
      subst ho
      have hk4 : 4 ≤ k := by omega
      refine ⟨⟨by omega, ⟨ha3, ⟨by omega, ⟨ha5, allGe_append hge2 ⟨by omega, trivial⟩⟩⟩⟩⟩,
              ⟨by omega, ⟨by omega, ⟨by omega, ⟨by omega, allLe_append hle2 ⟨hk4, trivial⟩⟩⟩⟩⟩,
              by simp, ?_⟩
      have hlen_even : ¬ ((((a2 - 1) :: a3 :: (a4 - 1) :: a5 :: tailEncode r2) ++ [4]).length % 2 = 1) := by simp; omega
      have hne2 : endsWith 2 (((a2 - 1) :: a3 :: (a4 - 1) :: a5 :: tailEncode r2) ++ [4]) = false := by
        simpa using endsWith_append_one 2 4 ((a2 - 1) :: a3 :: (a4 - 1) :: a5 :: tailEncode r2)
      have hne3 : endsWith 3 (((a2 - 1) :: a3 :: (a4 - 1) :: a5 :: tailEncode r2) ++ [4]) = false := by
        simpa using endsWith_append_one 3 4 ((a2 - 1) :: a3 :: (a4 - 1) :: a5 :: tailEncode r2)
      have he4 : endsWith 4 (((a2 - 1) :: a3 :: (a4 - 1) :: a5 :: tailEncode r2) ++ [4]) = true := by
        simpa using endsWith_append_one 4 4 ((a2 - 1) :: a3 :: (a4 - 1) :: a5 :: tailEncode r2)
      cases hr2 : tailEncode r2 with
      | nil => cases r2 <;> simp [tailEncode] at hr2
      | cons z zs =>
        have hval : ((a2 - 1) :: a3 :: (a4 - 1) :: a5 :: tailEncode r2) ++ [4] =
            (a2 - 1) :: a3 :: (a4 - 1) :: a5 :: z :: (zs ++ [4]) := by simp [hr2]
        rw [hval] at hlen_even hne2 hne3 he4
        simp only [List.cons_append]
        have hdrop1 : dropLast1 (z :: (zs ++ [4])) = z :: zs := by
          simpa using dropLast1_append_one (z :: zs) 4
        have htd : tailDecode (z :: zs) = some r2 := by rw [← hr2]; exact tailDecode_tailEncode r2
        simp only [decodeMid, hlen_even, hne2, hne3, Bool.false_eq_true, he4, ↓reduceIte, decodeMidEven4]
        simp only [hdrop1, htd]; simp; omega

/-- Helper for r = 1, c = 2 (c1 = 0, no 1's). -/
theorem decode_encode_c2_r1 (e : List Nat) (k a : Nat)
    (h : ValidInput e k (.single a)) :
    decode (encode e k (.single a) .c2) = some (e, k, .single a, .c2) := by
  have hk := h.hk; have ha1 := h.hS.1; have ha2 := h.hS.2
  have he2 : AllGe 2 e := allGe_mono (by omega) h.he_ge
  have hka2 : AllGe 2 [k, a + 1] := ⟨hk, ⟨by omega, trivial⟩⟩
  have hcnt : countOnes (e ++ [k, a + 1]) = 0 := by
    rw [countOnes_append, countOnes_allGe2 he2, countOnes_allGe2 hka2]
  have hgt1 : filterGe2 (e ++ [k, a + 1]) = e ++ [k, a + 1] := by
    rw [filterGe2_append, filterGe2_allGe2 he2, filterGe2_allGe2 hka2]
  have hrev : (e ++ [k, a + 1]).reverse = (a + 1) :: k :: e.reverse := by
    simp [List.reverse_append]
  unfold decode
  simp only [encode, hcnt, hgt1, ↓reduceIte, hrev]
  cases her : e.reverse with
  | nil =>
    have he : e = [] := List.reverse_eq_nil_iff.mp her
    subst he
    cases a with
    | zero => omega
    | succ a1 =>
      cases a1 with | zero => simp | succ a2 =>
      cases a2 with | zero => simp | succ a3 =>
      cases a3 with | zero => simp | succ _ => simp
  | cons lastE er =>
    have he : e = er.reverse ++ [lastE] := by
      have := congrArg List.reverse her; simpa using this
    have hlge : k + 1 ≤ lastE := allGe_getLast h.he_ge (by simp [he])
    have hrev_eq : er.reverse ++ [lastE] = e := he.symm
    cases a with
    | zero => omega
    | succ a1 =>
      cases a1 with
      | zero =>
        cases k with
        | zero => omega | succ k1 =>
        cases k1 with | zero => omega | succ k2 =>
        cases k2 with
        | zero =>
          cases lastE with
          | zero => omega | succ z1 =>
          cases z1 with | zero => omega | succ z2 =>
          cases z2 with | zero => omega | succ _ => simp [hrev_eq]
        | succ _ => simp [hrev_eq]
      | succ a2 =>
        cases a2 with
        | zero => simp [hrev_eq]
        | succ a3 =>
          cases a3 with
          | zero =>
            cases k with
            | zero => omega | succ k1 =>
            cases k1 with | zero => omega | succ k2 =>
            cases k2 with | zero => simp [hrev_eq] | succ k3 =>
            cases k3 with | zero => simp [hrev_eq] | succ k4 =>
            cases k4 with | zero => simp [hrev_eq] | succ k5 =>
            cases k5 with | zero => simp [hrev_eq] | succ k6 =>
            cases k6 with | zero => simp [hrev_eq] | succ k7 =>
            cases k7 with
            | zero =>
              cases lastE with
              | zero => omega | succ z1 =>
              cases z1 with | zero => omega | succ z2 =>
              cases z2 with | zero => omega | succ z3 =>
              cases z3 with | zero => omega | succ z4 =>
              cases z4 with | zero => omega | succ z5 =>
              cases z5 with | zero => omega | succ z6 =>
              cases z6 with | zero => omega | succ z7 =>
              cases z7 with | zero => omega | succ _ => simp [hrev_eq]
            | succ _ => simp [hrev_eq]
          | succ _ => simp [hrev_eq]

/-- Helper for r = 1, c = 4. -/
theorem decode_encode_c4_r1 (e : List Nat) (k a : Nat)
    (h : ValidInput e k (.single a)) :
    decode (encode e k (.single a) .c4) = some (e, k, .single a, .c4) := by
  have hk := h.hk; have ha1 := h.hS.1; have ha2 := h.hS.2
  have he2 : AllGe 2 e := allGe_mono (by omega) h.he_ge
  unfold encode
  cases Nat.decLe 2 a with
  | isTrue ha =>
    simp only [ha, ↓reduceIte]
    have hge_mid : AllGe 2 [a, 2] := ⟨ha, ⟨Nat.le_refl 2, trivial⟩⟩
    have hle_mid : AllLe (k - 1) [a, 2] := ⟨ha2, ⟨by omega, trivial⟩⟩
    have he_gt : AllGe ((k - 1) + 1) e := allGe_mono (by omega) h.he_ge
    have hcnt : countOnes (e ++ [a, 2] ++ repOnes (k - 1)) = k - 1 := by
      rw [countOnes_append, countOnes_append, countOnes_allGe2 he2, countOnes_allGe2 hge_mid, countOnes_repOnes]
      exact Nat.zero_add (k - 1)
    have hgt1 : filterGe2 (e ++ [a, 2] ++ repOnes (k - 1)) = e ++ [a, 2] := by
      rw [filterGe2_append, filterGe2_append, filterGe2_allGe2 he2, filterGe2_allGe2 hge_mid,
          filterGe2_repOnes, List.append_nil]
    have hhi : filterGt (k - 1) (e ++ [a, 2]) = e := by
      rw [filterGt_append, filterGt_allGt he_gt, filterGt_allLe hle_mid, List.append_nil]
    have hmid : filterLe (k - 1) (e ++ [a, 2]) = [a, 2] := by
      rw [filterLe_append, filterLe_allGt he_gt, filterLe_allLe hle_mid, List.nil_append]
    have hkm0 : k - 1 ≠ 0 := by omega
    have hkm1 : k - 1 ≠ 1 := by omega
    have hne : e ++ [a, 2] ≠ [] := by simp
    unfold decode
    simp only [hcnt, hgt1, hkm0, hkm1, ↓reduceIte]
    cases hgt : e ++ [a, 2] with
    | nil => exact absurd hgt hne
    | cons x xs => rw [← hgt, hhi, hmid]; simp; omega
  | isFalse ha =>
    have ha_eq : a = 1 := by omega
    subst ha_eq
    cases Nat.decLe 3 k with
    | isTrue hk3 =>
      simp only [ha, hk3, ↓reduceIte]
      have hcnt : countOnes (e ++ [k - 1, 2, 1]) = 1 := by
        have h2 : AllGe 2 [k - 1, 2] := ⟨by omega, ⟨Nat.le_refl 2, trivial⟩⟩
        have hsp : e ++ [k - 1, 2, 1] = (e ++ [k - 1, 2]) ++ [1] := by simp [List.append_assoc]
        rw [hsp, countOnes_append, countOnes_allGe2 (allGe_append he2 h2)]; rfl
      have hgt1 : filterGe2 (e ++ [k - 1, 2, 1]) = e ++ [k - 1, 2] := by
        have h2 : AllGe 2 [k - 1, 2] := ⟨by omega, ⟨Nat.le_refl 2, trivial⟩⟩
        have hsp : e ++ [k - 1, 2, 1] = (e ++ [k - 1, 2]) ++ [1] := by simp [List.append_assoc]
        rw [hsp, filterGe2_append, filterGe2_allGe2 (allGe_append he2 h2)]; simp [filterGe2]
      have hrev : (e ++ [k - 1, 2]).reverse = 2 :: (k - 1) :: e.reverse := by
        simp [List.reverse_append]
      unfold decode
      simp only [hcnt, hgt1, ↓reduceIte, hrev]
      cases her : e.reverse with
      | nil =>
        have he : e = [] := List.reverse_eq_nil_iff.mp her
        subst he
        cases k with
        | zero => omega | succ k1 =>
        cases k1 with | zero => omega | succ k2 =>
        cases k2 with | zero => omega | succ k3 =>
        cases k3 <;> simp
      | cons lastE er =>
        have he : e = er.reverse ++ [lastE] := by
          have := congrArg List.reverse her; simpa using this
        have hlge : k + 1 ≤ lastE := allGe_getLast h.he_ge (by simp [he])
        have hrev_eq : er.reverse ++ [lastE] = e := he.symm
        cases lastE with
        | zero => omega | succ z1 =>
        cases z1 with | zero => omega | succ z2 =>
        cases z2 with | zero => omega | succ z3 =>
        cases k with
        | zero => omega | succ k1 =>
        cases k1 with | zero => omega | succ k2 =>
        cases k2 with | zero => omega | succ k3 =>
        cases k3 <;> simp [hrev_eq]
    | isFalse hk3 =>
      have hk_eq : k = 2 := by omega
      subst hk_eq
      simp only [ha, hk3, ↓reduceIte]
      cases hrev : e.reverse with
      | nil =>
        have he : e = [] := List.reverse_eq_nil_iff.mp hrev
        subst he; rfl
      | cons lastE er =>
        have he : e = er.reverse ++ [lastE] := by
          have := congrArg List.reverse hrev; simpa using this
        have hlge : 3 ≤ lastE := allGe_getLast h.he_ge (by simp [he])
        have her2 : AllGe 2 er.reverse := by
          have h3 : AllGe 3 (er.reverse ++ [lastE]) := by simpa [← he] using h.he_ge
          have aux : ∀ {xs ys : List Nat}, AllGe 3 (xs ++ ys) → AllGe 3 xs := by
            intro xs ys hxy
            induction xs with
            | nil => trivial
            | cons u us ihu => exact ⟨hxy.1, ihu hxy.2⟩
          exact allGe_mono (by omega) (aux h3)
        cases lastE with
        | zero => omega | succ l1 =>
        cases l1 with | zero => omega | succ l2 =>
        cases l2 with | zero => omega | succ l3 =>
        cases l3 with
        | zero =>
          have h222 : AllGe 2 [2, 2, 2] := ⟨Nat.le_refl 2, ⟨Nat.le_refl 2, ⟨Nat.le_refl 2, trivial⟩⟩⟩
          have hcnt : countOnes (er.reverse ++ [2, 2, 2, 1]) = 1 := by
            have hsp : er.reverse ++ [2, 2, 2, 1] = (er.reverse ++ [2, 2, 2]) ++ [1] := by simp [List.append_assoc]
            rw [hsp, countOnes_append, countOnes_allGe2 (allGe_append her2 h222)]
            rfl
          have hgt1 : filterGe2 (er.reverse ++ [2, 2, 2, 1]) = er.reverse ++ [2, 2, 2] := by
            have hsp : er.reverse ++ [2, 2, 2, 1] = (er.reverse ++ [2, 2, 2]) ++ [1] := by simp [List.append_assoc]
            rw [hsp, filterGe2_append, filterGe2_allGe2 (allGe_append her2 h222)]
            simp [filterGe2]
          unfold decode
          simp [hcnt, hgt1, List.reverse_append, ← he]
        | succ l4 =>
          have hge4 : AllGe 2 [l4 + 2, 2, 2, 2] :=
            ⟨by omega, ⟨Nat.le_refl 2, ⟨Nat.le_refl 2, ⟨Nat.le_refl 2, trivial⟩⟩⟩⟩
          have hcnt : countOnes (er.reverse ++ [l4 + 2, 2, 2, 2]) = 0 := by
            rw [countOnes_append, countOnes_allGe2 her2, countOnes_allGe2 hge4]
          have hgt1 : filterGe2 (er.reverse ++ [l4 + 2, 2, 2, 2]) = er.reverse ++ [l4 + 2, 2, 2, 2] := by
            rw [filterGe2_append, filterGe2_allGe2 her2, filterGe2_allGe2 hge4]
          unfold decode
          simp [hcnt, hgt1, List.reverse_append, ← he]

/-- Helper for r = 2, c = 4 (all subcases of single a4, including k=7 escape (e, 7, 7, 4)). -/
theorem decode_encode_c4_r2 (e : List Nat) (k a2 a3 a4 : Nat)
    (h : ValidInput e k (.cons2 a2 a3 (.single a4))) :
    decode (encode e k (.cons2 a2 a3 (.single a4)) .c4) =
      some (e, k, .cons2 a2 a3 (.single a4), .c4) := by
  have hk := h.hk; have he := h.he_ge; have he2 : AllGe 2 e := allGe_mono (by omega) he
  have hV := h.hS
  have ha2_le := hV.1; have ha23 := hV.2.1; have ha3 := hV.2.2.1
  have ha4_1 := hV.2.2.2.1; have ha4_le := hV.2.2.2.2
  have runLen2 : ∀ (m0 m1 : Nat), 2 ≤ m0 → 2 ≤ m1 → m0 ≤ k → m1 ≤ k →
      m1 ≠ 2 →
      decode (e ++ [m0, m1] ++ repOnes k) =
        some (e, k, if m1 = 3 then .cons2 4 3 (.single 2) else .cons2 (m0 - 1) (m1 - 2) (.single 1), .c4) := by
    intro m0 m1 hm0 hm1 hm0k hm1k hm1ne2
    have hge : AllGe 2 [m0, m1] := ⟨hm0, ⟨hm1, trivial⟩⟩
    have hle : AllLe k [m0, m1] := ⟨hm0k, ⟨hm1k, trivial⟩⟩
    have hcnt : countOnes (e ++ [m0, m1] ++ repOnes k) = k := by
      rw [countOnes_append, countOnes_append, countOnes_allGe2 he2, countOnes_allGe2 hge, countOnes_repOnes]
      exact Nat.zero_add k
    have hgt1 : filterGe2 (e ++ [m0, m1] ++ repOnes k) = e ++ [m0, m1] := by
      rw [filterGe2_append, filterGe2_append, filterGe2_allGe2 he2, filterGe2_allGe2 hge,
          filterGe2_repOnes, List.append_nil]
    have hhi : filterGt k (e ++ [m0, m1]) = e := by
      rw [filterGt_append, filterGt_allGt he, filterGt_allLe hle, List.append_nil]
    have hmid : filterLe k (e ++ [m0, m1]) = [m0, m1] := by
      rw [filterLe_append, filterLe_allGt he, filterLe_allLe hle, List.nil_append]
    have hk0 : k ≠ 0 := by omega
    have hk1 : k ≠ 1 := by omega
    have hne : e ++ [m0, m1] ≠ [] := by simp
    unfold decode
    simp only [hcnt, hgt1, hk0, hk1, ↓reduceIte]
    cases hgt : e ++ [m0, m1] with
    | nil => exact absurd hgt hne
    | cons x xs =>
      rw [← hgt, hhi, hmid]
      cases m1 with
      | zero => omega | succ y1 =>
      cases y1 with | zero => omega | succ y2 =>
      cases y2 with
      | zero => exact absurd rfl hm1ne2
      | succ y3 =>
        cases y3 with | zero => simp | succ _ => simp
  unfold encode mid4
  cases Nat.decEq a4 1 with
  | isTrue h1 =>
    subst h1; simp only [↓reduceIte]
    have hr := runLen2 (a2 + 1) (a3 + 2) (by omega) (by omega) (by omega) (by omega) (by omega)
    have hne3 : a3 + 2 ≠ 3 := by omega
    simpa [hne3] using hr
  | isFalse h1 =>
    cases Nat.decEq a4 2 with
    | isTrue h2 =>
      subst h2
      cases Nat.decLe 2 (a2 - a3) with
      | isTrue hd =>
        simp only [h1, ↓reduceIte, hd]
        exact decode_append_mid hk he
          ⟨by omega, ⟨ha3, ⟨by omega, ⟨by omega, trivial⟩⟩⟩⟩
          ⟨by omega, ⟨by omega, ⟨by omega, ⟨by omega, trivial⟩⟩⟩⟩
          (by simp) (by simp [decodeMid, decodeMidEven3, endsWith]; omega)
      | isFalse hd =>
        cases Nat.decEq a3 3 with
        | isTrue ha33 =>
          subst ha33
          have ha2_eq : a2 = 4 := by omega
          subst ha2_eq
          cases Nat.decEq k 5 with
          | isTrue hk5 =>
            subst hk5; simp only [h1, hd, ↓reduceIte]
            exact decode_append_mid hk he
              ⟨by omega, ⟨by omega, ⟨by omega, trivial⟩⟩⟩
              ⟨by omega, ⟨by omega, ⟨by omega, trivial⟩⟩⟩ (by simp) rfl
          | isFalse hk5 =>
            cases Nat.decEq k 6 with
            | isTrue hk6 =>
              subst hk6; simp only [h1, hd, hk5, ↓reduceIte]
              exact decode_append_mid hk he
                ⟨by omega, ⟨by omega, ⟨by omega, ⟨by omega, trivial⟩⟩⟩⟩
                ⟨by omega, ⟨by omega, ⟨by omega, ⟨by omega, trivial⟩⟩⟩⟩ (by simp) rfl
            | isFalse hk6 =>
              cases Nat.decEq k 7 with
              | isTrue hk7 =>
                subst hk7; simp only [h1, hd, hk5, hk6, ↓reduceIte]
                have hge7 : AllGe 2 [7, 7, 4] := ⟨by omega, ⟨by omega, ⟨by omega, trivial⟩⟩⟩
                have hcnt : countOnes (e ++ [7, 7, 4]) = 0 := by
                  rw [countOnes_append, countOnes_allGe2 he2, countOnes_allGe2 hge7]
                have hgt1 : filterGe2 (e ++ [7, 7, 4]) = e ++ [7, 7, 4] := by
                  rw [filterGe2_append, filterGe2_allGe2 he2, filterGe2_allGe2 hge7]
                unfold decode; simp [hcnt, hgt1, List.reverse_append]
              | isFalse hk7 =>
                simp only [h1, hd, hk5, hk6, hk7, ↓reduceIte]
                have hk8 : 8 ≤ k := by omega
                simpa using runLen2 8 3 (by omega) (by omega) hk8 (by omega) (by omega)
        | isFalse ha33 =>
          cases Nat.decEq a3 4 with
          | isTrue ha34 =>
            subst ha34
            have ha2_eq : a2 = 5 := by omega
            subst ha2_eq
            simp only [h1, hd, ha33, ↓reduceIte]
            exact decode_append_mid hk he
              ⟨by omega, ⟨by omega, ⟨by omega, trivial⟩⟩⟩
              ⟨by omega, ⟨by omega, ⟨by omega, trivial⟩⟩⟩ (by simp) rfl
          | isFalse ha34 =>
            simp only [h1, hd, ha33, ha34, ↓reduceIte]
            exact decode_append_mid hk he
              ⟨by omega, ⟨by omega, ⟨by omega, ⟨by omega, ⟨by omega, ⟨by omega, trivial⟩⟩⟩⟩⟩⟩
              ⟨by omega, ⟨by omega, ⟨by omega, ⟨by omega, ⟨by omega, ⟨by omega, trivial⟩⟩⟩⟩⟩⟩
              (by simp) (by simp [decodeMid, decodeMidEven2, endsWith]; omega)
    | isFalse h2 =>
      cases Nat.decLe 3 (a2 - a3) with
      | isTrue hd3 =>
        simp only [h1, h2, hd3, ↓reduceIte]
        exact decode_append_mid hk he
          ⟨by omega, ⟨ha3, ⟨by omega, ⟨by omega, trivial⟩⟩⟩⟩
          ⟨by omega, ⟨by omega, ⟨by omega, ⟨by omega, trivial⟩⟩⟩⟩
          (by simp) (by simp [decodeMid, decodeMidEven4, endsWith]; omega)
      | isFalse hd3 =>
        cases Nat.decEq (a2 - a3) 2 with
        | isTrue hd2 =>
          cases Nat.decLe 5 a4 with
          | isTrue ha45 =>
            simp only [h1, h2, hd2, ha45, ↓reduceIte]
            exact decode_append_mid hk he
              ⟨by omega, ⟨by omega, ⟨by omega, ⟨by omega, trivial⟩⟩⟩⟩
              ⟨by omega, ⟨by omega, ⟨by omega, ⟨by omega, trivial⟩⟩⟩⟩
              (by simp) (by simp [decodeMid, decodeMidEven5, endsWith]; omega)
          | isFalse ha45 =>
            cases Nat.decEq a4 4 with
            | isTrue ha44 =>
              subst ha44; simp only [h1, h2, hd2, ha45, ↓reduceIte]
              have hne : a3 ≠ a3 - 1 := by omega
              exact decode_append_mid hk he
                ⟨by omega, ⟨by omega, ⟨by omega, ⟨by omega, ⟨by omega, ⟨by omega, trivial⟩⟩⟩⟩⟩⟩
                ⟨by omega, ⟨by omega, ⟨by omega, ⟨by omega, ⟨by omega, ⟨by omega, trivial⟩⟩⟩⟩⟩⟩
                (by simp) (by simp [decodeMid, decodeMidEven2, endsWith, hne]; omega)
            | isFalse ha44 =>
              simp only [h1, h2, hd2, ha45, ha44, ↓reduceIte]
              have hne : a3 ≠ a3 - 1 := by omega
              exact decode_append_mid hk he
                ⟨by omega, ⟨by omega, ⟨by omega, ⟨by omega, ⟨by omega, ⟨by omega, trivial⟩⟩⟩⟩⟩⟩
                ⟨by omega, ⟨by omega, ⟨by omega, ⟨by omega, ⟨by omega, ⟨by omega, trivial⟩⟩⟩⟩⟩⟩
                (by simp) (by simp [decodeMid, decodeMidEven2, endsWith, hne]; omega)
        | isFalse hd2 =>
          cases Nat.decLe 4 a4 with
          | isTrue ha44 =>
            simp only [h1, h2, hd3, hd2, ha44, ↓reduceIte]
            exact decode_append_mid hk he
              ⟨by omega, ⟨by omega, ⟨by omega, ⟨by omega, trivial⟩⟩⟩⟩
              ⟨by omega, ⟨by omega, ⟨by omega, ⟨by omega, trivial⟩⟩⟩⟩
              (by simp) (by
                cases a4 with
                | zero => omega | succ x1 =>
                cases x1 with | zero => omega | succ x2 =>
                cases x2 with | zero => omega | succ x3 =>
                cases x3 with | zero => omega | succ _ =>
                simp [decodeMid, decodeMidEven3, endsWith]; omega)
          | isFalse ha44 =>
            simp only [h1, h2, hd3, hd2, ha44, ↓reduceIte]
            exact decode_append_mid hk he
              ⟨by omega, ⟨by omega, ⟨by omega, ⟨by omega, ⟨by omega, ⟨by omega, trivial⟩⟩⟩⟩⟩⟩
              ⟨by omega, ⟨by omega, ⟨by omega, ⟨by omega, ⟨by omega, ⟨by omega, trivial⟩⟩⟩⟩⟩⟩
              (by simp) (by simp [decodeMid, decodeMidEven2, endsWith]; omega)

/-- For every list e, every k and every S with ValidInput e k S, and every copy tag c:
    decode (encode e k S c) = some (e, k, S, c)  (a statement about lists). -/
theorem decode_encode_all (e : List Nat) (k : Nat) (S : OddDesc) (c : CopyTag)
    (h : ValidInput e k S) :
    decode (encode e k S c) = some (e, k, S, c) := by
  have hk := h.hk
  have he := h.he_ge
  have he2 : AllGe 2 e := allGe_mono (by omega) he
  cases S with
  | single a =>
    have ha1 := h.hS.1; have ha2 := h.hS.2
    cases c with
    | c1 =>
      have hge : AllGe 2 [a + 1] := ⟨by omega, trivial⟩
      have hle : AllLe k [a + 1] := ⟨by omega, trivial⟩
      have hcnt : countOnes (e ++ [a + 1] ++ repOnes k) = k := by
        rw [countOnes_append, countOnes_append, countOnes_allGe2 he2, countOnes_allGe2 hge, countOnes_repOnes]
        exact Nat.zero_add k
      have hgt1 : filterGe2 (e ++ [a + 1] ++ repOnes k) = e ++ [a + 1] := by
        rw [filterGe2_append, filterGe2_append, filterGe2_allGe2 he2, filterGe2_allGe2 hge,
            filterGe2_repOnes, List.append_nil]
      have hhi : filterGt k (e ++ [a + 1]) = e := by
        rw [filterGt_append, filterGt_allGt he, filterGt_allLe hle, List.append_nil]
      have hmid : filterLe k (e ++ [a + 1]) = [a + 1] := by
        rw [filterLe_append, filterLe_allGt he, filterLe_allLe hle, List.nil_append]
      have hk0 : k ≠ 0 := by omega
      have hk1 : k ≠ 1 := by omega
      have hne : e ++ [a + 1] ≠ [] := by simp
      unfold decode
      simp only [encode, hcnt, hgt1, hk0, hk1, ↓reduceIte]
      cases hgt : e ++ [a + 1] with
      | nil => exact absurd hgt hne
      | cons x xs => rw [← hgt, hhi, hmid]; simp
    | c2 => exact decode_encode_c2_r1 e k a h
    | c3 =>
      have hge : AllGe 2 [k + 1] := ⟨by omega, trivial⟩
      have hcnt : countOnes (e ++ [k + 1] ++ repOnes a) = a := by
        rw [countOnes_append, countOnes_append, countOnes_allGe2 he2, countOnes_allGe2 hge, countOnes_repOnes]
        exact Nat.zero_add a
      have hgt1 : filterGe2 (e ++ [k + 1] ++ repOnes a) = e ++ [k + 1] := by
        rw [filterGe2_append, filterGe2_append, filterGe2_allGe2 he2, filterGe2_allGe2 hge,
            filterGe2_repOnes, List.append_nil]
      have ha0 : a ≠ 0 := by omega
      unfold decode
      simp only [encode, hcnt, hgt1, ha0, ↓reduceIte]
      cases Nat.decEq a 1 with
      | isTrue ha1eq =>
        subst ha1eq
        simp only [↓reduceIte, List.reverse_append, List.reverse_cons, List.reverse_nil,
                   List.nil_append, List.singleton_append]
        cases k with
        | zero => omega | succ k1 =>
        cases k1 with | zero => omega | succ _ => simp
      | isFalse ha1eq =>
        simp only [ha1eq, ↓reduceIte]
        have hne : e ++ [k + 1] ≠ [] := by simp
        have hge_a : AllGe (a + 1) (e ++ [k + 1]) :=
          allGe_append (allGe_mono (by omega) he) ⟨by omega, trivial⟩
        have hhi : filterGt a (e ++ [k + 1]) = e ++ [k + 1] := filterGt_allGt hge_a
        have hmid : filterLe a (e ++ [k + 1]) = [] := filterLe_allGt hge_a
        cases hgt : e ++ [k + 1] with
        | nil => exact absurd hgt hne
        | cons x xs => rw [← hgt, hhi, hmid]; simp
    | c4 => exact decode_encode_c4_r1 e k a h
  | cons2 a2 a3 rest =>
    cases c with
    | c1 =>
      have ⟨hge, hle, hlen⟩ := mid1_bounds h.hS
      exact decode_append_mid hk he hge hle hlen (decodeMid_mid1 h.hS)
    | c2 =>
      have ⟨hge, hle, hlen⟩ := mid2_bounds h.hS hk
      exact decode_append_mid hk he hge hle hlen (decodeMid_mid2 h.hS)
    | c3 =>
      have ⟨hge, hle, hlen⟩ := mid3_bounds h.hS hk
      exact decode_append_mid hk he hge hle hlen (decodeMid_mid3 h.hS)
    | c4 =>
      cases rest with
      | single a4 => exact decode_encode_c4_r2 e k a2 a3 a4 h
      | cons2 a4 a5 r2 =>
        cases ho : mid4 k a2 a3 (.cons2 a4 a5 r2) with
        | none =>
          unfold mid4 at ho
          cases Nat.decLe (a4 - a5) 2 with
          | isTrue hg => simp [hg] at ho
          | isFalse hg =>
            cases Nat.decLe r2.last 2 with
            | isTrue hl => simp [hg, hl] at ho
            | isFalse hl => simp [hg, hl] at ho
        | some o =>
          have ⟨hge, hle, hlen, hdm⟩ := decodeMid_mid4_rge3 h.hS o ho
          simp only [encode, ho]
          exact decode_append_mid hk he hge hle hlen hdm

/-- Injectivity of encode on valid inputs, as lists. Passing to partitions (multisets)
    also needs that encode outputs are weakly decreasing, which is not stated here. -/
theorem four_copy_injective
    {e1 e2 : List Nat} {k1 k2 : Nat} {S1 S2 : OddDesc} {t1 t2 : CopyTag}
    (h1 : ValidInput e1 k1 S1) (h2 : ValidInput e2 k2 S2)
    (heq : encode e1 k1 S1 t1 = encode e2 k2 S2 t2) :
    e1 = e2 ∧ k1 = k2 ∧ S1 = S2 ∧ t1 = t2 := by
  have hd := congrArg decode heq
  rw [decode_encode_all e1 k1 S1 t1 h1, decode_encode_all e2 k2 S2 t2 h2] at hd
  cases hd
  exact ⟨rfl, rfl, rfl, rfl⟩

/-- Pure kernel DP verification (m = 1..14, 2m = 2..28) with top-level structural recursion. -/
def listGet0 : List Nat → Nat → Nat
  | [], _ => 0
  | x :: _, 0 => x
  | _ :: xs, i + 1 => listGet0 xs i

def dpStepUnresGo (j : Nat) (idx : Nat) (pref : List Nat) : List Nat → List Nat
  | [] => pref.reverse
  | v :: vs =>
    let add := if j ≤ idx then listGet0 pref (j - 1) else 0
    dpStepUnresGo j (idx + 1) ((v + add) :: pref) vs

def dpStepUnres (j : Nat) (arr : List Nat) : List Nat :=
  dpStepUnresGo j 0 [] arr

def dpPartitionLoop : Nat → Nat → List Nat → List Nat
  | 0, _, arr => arr
  | fuel + 1, j, arr => dpPartitionLoop fuel (j + 1) (dpStepUnres j arr)

def dpPartition (M : Nat) : List Nat :=
  dpPartitionLoop M 1 (1 :: List.replicate M 0)

def dpOddStep (odd : Nat) (d0 d1 : List Nat) : Nat → Nat → List Nat → List Nat → List Nat × List Nat
  | 0, _, a0, a1 => (a0.reverse, a1.reverse)
  | fuel + 1, idx, a0, a1 =>
    let v0 := listGet0 d0 idx
    let v1 := listGet0 d1 idx
    let add0 := if odd ≤ idx then listGet0 d1 (idx - odd) else 0
    let add1 := if odd ≤ idx then listGet0 d0 (idx - odd) else 0
    dpOddStep odd d0 d1 fuel (idx + 1) ((v0 + add0) :: a0) ((v1 + add1) :: a1)

def dpOddLoop (M : Nat) : Nat → Nat → List Nat → List Nat → List Nat × List Nat
  | 0, _, d0, d1 => (d0, d1)
  | fuel + 1, odd, d0, d1 =>
    let (nd0, nd1) := dpOddStep odd d0 d1 (2 * M + 1) 0 [] []
    dpOddLoop M fuel (odd + 2) nd0 nd1

def dpQOdEuAK (M k : Nat) : List Nat :=
  let (_, d1) := dpOddLoop M (k - 1) 3 (1 :: List.replicate (2 * M) 0) (List.replicate (2 * M + 1) 0)
  let low := (List.range (M + 1)).map (fun m =>
    if 2 * k + 1 ≤ 2 * m then listGet0 d1 (2 * m - (2 * k + 1)) else 0)
  dpPartitionLoop (M - k) (k + 1) low

def dpQOdEuALoop (M : Nat) : Nat → Nat → List Nat → List Nat
  | 0, _, acc => acc
  | fuel + 1, k, acc =>
    let cur := dpQOdEuAK M k
    dpQOdEuALoop M fuel (k + 1) (List.zipWith (· + ·) acc cur)

def dpQOdEuAEven (M : Nat) : List Nat :=
  dpQOdEuALoop M (M - 1) 2 (List.replicate (M + 1) 0)

def checkMarginUpTo (M : Nat) : Bool :=
  let pArr := dpPartition M
  let qArr := dpQOdEuAEven M
  (List.range M).all (fun i =>
    let m := i + 1
    4 * listGet0 qArr m < listGet0 pArr m)

theorem dp_margin_verified_m1_to_14 : checkMarginUpTo 14 = true := by rfl
theorem dp_p_14_eq_135 : listGet0 (dpPartition 14) 14 = 135 := by rfl
theorem dp_q_od_eu_A_28_eq_22 : listGet0 (dpQOdEuAEven 14) 14 = 22 := by rfl

end ParityFourCopy

#print axioms ParityFourCopy.tailDecode_tailEncode
#print axioms ParityFourCopy.tailEncode_sum
#print axioms ParityFourCopy.tailEncode_not_endsWith22Le3
#print axioms ParityFourCopy.encode_weight_preserved
#print axioms ParityFourCopy.encode_length_ge_two
#print axioms ParityFourCopy.decodeMid_mid1
#print axioms ParityFourCopy.decodeMid_mid2
#print axioms ParityFourCopy.decodeMid_mid3
#print axioms ParityFourCopy.decodeMid_mid4_rge3
#print axioms ParityFourCopy.decode_encode_all
#print axioms ParityFourCopy.four_copy_injective
#print axioms ParityFourCopy.dp_margin_verified_m1_to_14
#print axioms ParityFourCopy.dp_p_14_eq_135
#print axioms ParityFourCopy.dp_q_od_eu_A_28_eq_22
