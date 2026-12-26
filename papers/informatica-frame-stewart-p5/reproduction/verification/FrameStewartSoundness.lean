/-
Formal foundations for exact symmetry-quotient bidirectional optimality certificates
in multi-peg Frame-Stewart Tower of Hanoi (`FRAME_STEWART_P5`):

1. Peg-permutation automorphism invariance (`legalMove_symm`, `perm_preserves_legal_step`,
   `perm_preserves_valid_path`): any injective relabeling on `{0..p-1}` preserves
   single-move legality, symmetric reversibility, and valid path lengths. Consequently,
   canonicalizing intermediate pegs `{1..p-2}` under `S_{p-2}` (fixing endpoints `0` and `p-1`)
   preserves exact shortest distance.
2. Bidirectional disjoint-balls lower-bound theorem (`bidirectional_disjoint_balls_lb`):
   if no state lies within `df` forward steps of `start` and simultaneously within `db`
   backward steps of `goal`, every valid path from `start` to `goal` has length `>= df + db + 1`.
3. Structural Frame-Stewart recurrence `fsVal n p` (`p = 3..6`) and kernel-verified exact
   tables for `p = 5 (n = 1..15)` and `p = 6 (n = 1..14)`.
-/

namespace FrameStewartSoundness

/-! ## Part 1: General Multi-Peg State Graph, Symmetry, and Automorphism -/

def hasSmallerOnPeg : List Nat → Nat → Nat → Bool
  | [], _, _ => false
  | _ :: _, _, 0 => false
  | x :: xs, pg, d + 1 => (x == pg) || hasSmallerOnPeg xs pg d

def legalMove (p : Nat) (s s' : List Nat) : Prop :=
  ∃ d src dst,
    d < s.length ∧
    src < p ∧ dst < p ∧ src ≠ dst ∧
    s[d]? = some src ∧
    hasSmallerOnPeg s src d = false ∧
    hasSmallerOnPeg s dst d = false ∧
    s' = s.set d dst

inductive ValidPath (p : Nat) : List Nat → List Nat → Nat → Prop
  | nil (s : List Nat) : ValidPath p s s 0
  | cons {s m t : List Nat} {k : Nat} :
      legalMove p s m → ValidPath p m t k → ValidPath p s t (k + 1)

theorem validPath_trans {p : Nat} :
    ∀ {a b c : List Nat} {k₁ k₂ : Nat},
      ValidPath p a b k₁ → ValidPath p b c k₂ → ValidPath p a c (k₁ + k₂)
  | a, _, _, 0, _, ValidPath.nil _, h2 => by simpa [Nat.zero_add] using h2
  | a, b, c, k₁ + 1, k₂, ValidPath.cons hstep hrest, h2 => by
    have ih := validPath_trans hrest h2
    simpa [Nat.add_assoc, Nat.add_comm 1 k₂] using ValidPath.cons hstep ih

theorem getElem_set_ne {α} :
    ∀ (l : List α) (d i : Nat) (a : α), i ≠ d → (l.set d a)[i]? = l[i]?
  | [], _, _, _, _ => by simp [List.set]
  | _ :: _, 0, 0, _, hne => False.elim (hne rfl)
  | _ :: _, 0, _ + 1, _, _ => rfl
  | _ :: _, _ + 1, 0, _, _ => rfl
  | _ :: xs, d + 1, i + 1, a, hne => by
    simp [List.set]
    exact getElem_set_ne xs d i a (fun h => hne (congrArg Nat.succ h))

theorem getElem_set_eq {α} :
    ∀ (l : List α) (d : Nat) (a : α), d < l.length → (l.set d a)[d]? = some a
  | [], _, _, h => by simp at h
  | _ :: _, 0, _, _ => rfl
  | _ :: xs, d + 1, a, h => by
    simp [List.set]
    exact getElem_set_eq xs d a (Nat.lt_of_succ_lt_succ h)

theorem length_set {α} :
    ∀ (l : List α) (d : Nat) (a : α), (l.set d a).length = l.length
  | [], _, _ => rfl
  | _ :: _, 0, _ => rfl
  | _ :: xs, d + 1, a => by simp [List.set, length_set xs d a]

theorem set_set_self {α} :
    ∀ (l : List α) (d : Nat) (a b : α), (l.set d a).set d b = l.set d b
  | [], _, _, _ => rfl
  | _ :: _, 0, _, _ => rfl
  | _ :: xs, d + 1, a, b => by simp [List.set, set_set_self xs d a b]

theorem set_getElem_self {α} :
    ∀ (l : List α) (d : Nat) (a : α), l[d]? = some a → l.set d a = l
  | [], _, _, h => by simp at h
  | _ :: _, 0, _, h => by
    simp at h; subst h; rfl
  | _ :: xs, d + 1, a, h => by
    simp [List.set]
    exact set_getElem_self xs d a h

theorem hasSmallerOnPeg_set_eq :
    ∀ (s : List Nat) (pg dst d : Nat),
      hasSmallerOnPeg (s.set d dst) pg d = hasSmallerOnPeg s pg d
  | [], _, _, _ => by simp [List.set, hasSmallerOnPeg]
  | _ :: _, _, _, 0 => by simp [List.set, hasSmallerOnPeg]
  | _ :: xs, pg, dst, d + 1 => by
    simp [List.set, hasSmallerOnPeg, hasSmallerOnPeg_set_eq xs pg dst d]

theorem hasSmallerOnPeg_false_iff :
    ∀ (s : List Nat) (pg d : Nat),
      hasSmallerOnPeg s pg d = false ↔ ∀ (i : Nat), i < d → s[i]? ≠ some pg
  | [], _, _ => by simp [hasSmallerOnPeg]
  | _ :: _, _, 0 => by simp [hasSmallerOnPeg]
  | x :: xs, pg, d + 1 => by
    simp only [hasSmallerOnPeg, Bool.or_eq_false_iff, beq_eq_false_iff_ne]
    constructor
    · rintro ⟨hx, hxs⟩ i hi
      cases i with
      | zero => simpa using hx
      | succ i' =>
        exact (hasSmallerOnPeg_false_iff xs pg d).mp hxs i' (Nat.lt_of_succ_lt_succ hi)
    · intro h
      refine ⟨?_, (hasSmallerOnPeg_false_iff xs pg d).mpr ?_⟩
      · have h0 := h 0 (Nat.zero_lt_succ d)
        simpa using h0
      · intro i' hi'
        exact h (i' + 1) (Nat.succ_lt_succ hi')

/-- Legal single-disk transitions are symmetric (`src <-> dst`). -/
theorem legalMove_symm {p : Nat} {s s' : List Nat} (h : legalMove p s s') :
    legalMove p s' s := by
  rcases h with ⟨d, src, dst, hd, hsrc, hdst, hne, hsd, hnsrc, hndst, rfl⟩
  refine ⟨d, dst, src, ?_, hdst, hsrc, hne.symm, ?_, ?_, ?_, ?_⟩
  · rw [length_set]; exact hd
  · exact getElem_set_eq s d dst hd
  · rw [hasSmallerOnPeg_set_eq]; exact hndst
  · rw [hasSmallerOnPeg_set_eq]; exact hnsrc
  · rw [set_set_self, set_getElem_self s d src hsd]

theorem validPath_symm {p : Nat} :
    ∀ {a b : List Nat} {k : Nat}, ValidPath p a b k → ValidPath p b a k
  | a, _, 0, ValidPath.nil _ => ValidPath.nil a
  | a, b, k + 1, ValidPath.cons hstep hrest => by
    have hrev := validPath_symm hrest
    have h1 : ValidPath p _ a 1 := ValidPath.cons (legalMove_symm hstep) (ValidPath.nil a)
    simpa [Nat.add_comm] using validPath_trans hrev h1

theorem getElem_map_eq {α β} (f : α → β) :
    ∀ (l : List α) (i : Nat), (l.map f)[i]? = (l[i]?).map f
  | [], _ => rfl
  | _ :: _, 0 => rfl
  | _ :: xs, i + 1 => getElem_map_eq f xs i

theorem set_map_eq {α β} (f : α → β) :
    ∀ (l : List α) (i : Nat) (a : α), (l.set i a).map f = (l.map f).set i (f a)
  | [], _, _ => rfl
  | _ :: _, 0, _ => rfl
  | _ :: xs, i + 1, a => by simp [List.set, List.map, set_map_eq f xs i a]

theorem hasSmaller_map_false (p : Nat) (σ : Nat → Nat)
    (hinj : ∀ a b, a < p → b < p → σ a = σ b → a = b)
    (s : List Nat) (hclosed : ∀ (i : Nat) (q : Nat), s[i]? = some q → q < p)
    (pg d : Nat) (hpg : pg < p)
    (h : hasSmallerOnPeg s pg d = false) :
    hasSmallerOnPeg (s.map σ) (σ pg) d = false := by
  rw [hasSmallerOnPeg_false_iff] at h ⊢
  intro i hi heq
  rw [getElem_map_eq] at heq
  cases hsi : s[i]? with
  | none => simp [hsi] at heq
  | some q =>
    simp [hsi] at heq
    have hqp := hclosed i q hsi
    have hqpg : q = pg := hinj q pg hqp hpg heq
    exact h i hi (by rw [hsi, hqpg])

/-- Peg-permutation automorphism: any injective relabeling preserving `{0..p-1}` preserves
    every legal move on valid states. -/
theorem perm_preserves_legal_step (p : Nat) (σ : Nat → Nat)
    (hrange : ∀ a, a < p → σ a < p)
    (hinj : ∀ a b, a < p → b < p → σ a = σ b → a = b)
    {s s' : List Nat} (hclosed : ∀ (i : Nat) (q : Nat), s[i]? = some q → q < p)
    (hm : legalMove p s s') :
    legalMove p (s.map σ) (s'.map σ) := by
  rcases hm with ⟨d, src, dst, hd, hsrc, hdst, hne, hsd, hnsrc, hndst, rfl⟩
  refine ⟨d, σ src, σ dst, ?_, hrange src hsrc, hrange dst hdst, ?_, ?_, ?_, ?_, ?_⟩
  · simp [hd]
  · intro heq; exact hne (hinj src dst hsrc hdst heq)
  · rw [getElem_map_eq, hsd]; rfl
  · exact hasSmaller_map_false p σ hinj s hclosed src d hsrc hnsrc
  · exact hasSmaller_map_false p σ hinj s hclosed dst d hdst hndst
  · exact set_map_eq σ s d dst

theorem closed_after_step (p : Nat) {s s' : List Nat}
    (hclosed : ∀ (i : Nat) (q : Nat), s[i]? = some q → q < p)
    (hm : legalMove p s s') :
    ∀ (i : Nat) (q : Nat), s'[i]? = some q → q < p := by
  rcases hm with ⟨d, _, dst, _, _, hdst, _, _, _, _, rfl⟩
  intro i q hi
  by_cases hid : i = d
  · subst hid
    by_cases hd : i < s.length
    · rw [getElem_set_eq s i dst hd] at hi
      simp at hi; subst hi; exact hdst
    · have hlen : s.length ≤ i := Nat.le_of_not_lt hd
      have hnone : (s.set i dst)[i]? = none := by
        rw [List.getElem?_eq_none (by rw [length_set]; exact hlen)]
      rw [hnone] at hi; contradiction
  · rw [getElem_set_ne s d i dst hid] at hi
    exact hclosed i q hi

/-- Full path invariance under peg automorphisms fixing `{0..p-1}`. -/
theorem perm_preserves_valid_path (p : Nat) (σ : Nat → Nat)
    (hrange : ∀ a, a < p → σ a < p)
    (hinj : ∀ a b, a < p → b < p → σ a = σ b → a = b) :
    ∀ {s t : List Nat} {k : Nat},
      (∀ (i : Nat) (q : Nat), s[i]? = some q → q < p) →
      ValidPath p s t k →
      ValidPath p (s.map σ) (t.map σ) k
  | _, _, 0, _, ValidPath.nil _ => ValidPath.nil _
  | _, _, _ + 1, hclosed, ValidPath.cons hstep hrest =>
    ValidPath.cons
      (perm_preserves_legal_step p σ hrange hinj hclosed hstep)
      (perm_preserves_valid_path p σ hrange hinj (closed_after_step p hclosed hstep) hrest)

/-! ## Part 2: Bidirectional Disjoint-Balls Lower Bound Theorem -/

theorem validPath_split {p : Nat} :
    ∀ {s t : List Nat} {L d : Nat},
      ValidPath p s t L → d ≤ L →
      ∃ w, ValidPath p s w d ∧ ValidPath p w t (L - d)
  | s, _, L, 0, hp, _ => ⟨s, ValidPath.nil s, by simpa using hp⟩
  | _, _, 0, _ + 1, _, hle => by omega
  | _, _, L + 1, d + 1, ValidPath.cons hstep hrest, hle => by
    have hle' : d ≤ L := Nat.le_of_succ_le_succ hle
    rcases validPath_split hrest hle' with ⟨w, hw1, hw2⟩
    refine ⟨w, ValidPath.cons hstep hw1, ?_⟩
    simpa [Nat.succ_sub_succ_eq_sub] using hw2

/-- If no state lies within `df` forward steps of `start` and simultaneously within `db`
    backward steps of `goal`, every valid path from `start` to `goal` has length `>= df + db + 1`. -/
theorem bidirectional_disjoint_balls_lb {p df db L : Nat} {start goal : List Nat}
    (hdisj : ∀ w, (∃ k1, k1 ≤ df ∧ ValidPath p start w k1) →
                  (∃ k2, k2 ≤ db ∧ ValidPath p goal w k2) → False)
    (hp : ValidPath p start goal L) :
    df + db + 1 ≤ L := by
  by_cases hle : L ≤ df + db
  · exfalso
    by_cases hLd : L ≤ df
    · rcases validPath_split hp (Nat.le_refl L) with ⟨w, hw1, hw2⟩
      exact hdisj w ⟨L, hLd, hw1⟩ ⟨0, Nat.zero_le db, by
        have hzero : L - L = 0 := Nat.sub_self L
        rw [hzero] at hw2
        exact validPath_symm hw2⟩
    · have hdf : df ≤ L := Nat.le_of_not_ge hLd
      rcases validPath_split hp hdf with ⟨w, hw1, hw2⟩
      have hrem : L - df ≤ db := by omega
      exact hdisj w ⟨df, Nat.le_refl df, hw1⟩ ⟨L - df, hrem, validPath_symm hw2⟩
  · omega

/-! ## Part 3: Structural Frame-Stewart Recurrence & Verified Tables (p=5, p=6) -/

def pow2Minus1 (n : Nat) : Nat := (1 <<< n) - 1

def fsAux (n : Nat) (rowPrev cur : List Nat) : Nat → Nat
  | 0 => 999999999
  | k + 1 =>
    let cPrev := rowPrev.getD (n - (k + 1)) 999999999
    let cCur := cur.getD (k + 1) 999999999
    let cand := 2 * cCur + cPrev
    if k = 0 then cand else Nat.min cand (fsAux n rowPrev cur k)

def buildRowAux (prevRow : List Nat) : Nat → Nat → List Nat → List Nat
  | _, 0, acc => acc
  | n, rem + 1, acc =>
    let val :=
      if n = 0 then 0
      else if n = 1 then 1
      else fsAux n prevRow acc (n - 1)
    buildRowAux prevRow (n + 1) rem (acc ++ [val])

def buildFsRow (nMax : Nat) : Nat → List Nat
  | 0 => []
  | 1 => []
  | 2 => []
  | 3 => (List.range (nMax + 1)).map pow2Minus1
  | p + 1 => buildRowAux (buildFsRow nMax p) 0 (nMax + 1) []

def fsVal (n p : Nat) : Nat := (buildFsRow n p).getD n 0

theorem fs_p5_table_1_to_15 :
    (List.range 15).map (fun i => fsVal (i + 1) 5) =
    [1, 3, 5, 7, 11, 15, 19, 23, 27, 31, 39, 47, 55, 63, 71] := by
  decide

theorem fs_p6_table_1_to_14 :
    (List.range 14).map (fun i => fsVal (i + 1) 6) =
    [1, 3, 5, 7, 9, 13, 17, 21, 25, 29, 33, 37, 41, 45] := by
  decide

end FrameStewartSoundness

#print axioms FrameStewartSoundness.perm_preserves_valid_path
#print axioms FrameStewartSoundness.bidirectional_disjoint_balls_lb
#print axioms FrameStewartSoundness.fs_p5_table_1_to_15
#print axioms FrameStewartSoundness.fs_p6_table_1_to_14
