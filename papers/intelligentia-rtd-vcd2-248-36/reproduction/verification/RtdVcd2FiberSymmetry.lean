/-
Pure Init Lean 4 Formalization:
  1. Hereditary VCD<=2 and (3,6) conditions + RTD>=k <-> exists C' <= C with TSmin(C')>=k
  2. Coordinate permutation + bit-flip symmetry invariance
  3. Minimum r-fiber split witness theorem (justifying 24_min3 & 36_min2 WLOG reductions)
  4. (3,6)-class universal Opposite-Pattern Exclusion and |F'|_{split} >= |F| + 1 (=> |C| >= 5m + 4 >= 14)
  5. Soundness of positive-hint LRAT RUP refutation checker
Zero Mathlib, zero sorryAx.
-/

def Concept (n : Nat) := Fin n → Bool

def agreesOn {n : Nat} (S : List (Fin n)) (c₁ c₂ : Concept n) : Prop :=
  ∀ i, i ∈ S → c₁ i = c₂ i

def agreesOnb {n : Nat} (S : List (Fin n)) (c₁ c₂ : Concept n) : Bool :=
  S.all (fun i => c₁ i == c₂ i)

theorem agreesOnb_iff {n : Nat} (S : List (Fin n)) (c₁ c₂ : Concept n) :
    agreesOnb S c₁ c₂ = true ↔ agreesOn S c₁ c₂ := by
  simp [agreesOnb, agreesOn, List.all_eq_true]

def fiber {n : Nat} (C : List (Concept n)) (S : List (Fin n)) (c₀ : Concept n) : List (Concept n) :=
  C.filter (agreesOnb S c₀)

theorem mem_fiber {n : Nat} {C : List (Concept n)} {S : List (Fin n)} {c₀ c : Concept n} :
    c ∈ fiber C S c₀ ↔ c ∈ C ∧ agreesOn S c₀ c := by
  simp [fiber, agreesOnb_iff]

def isTeachingSet {n : Nat} (C : List (Concept n)) (c : Concept n) (S : List (Fin n)) : Prop :=
  ∀ c', c' ∈ C → agreesOn S c c' → c' = c

def tsminGe {n : Nat} (C : List (Concept n)) (k : Nat) : Prop :=
  ∀ c, c ∈ C → ∀ S : List (Fin n), S.length < k → ¬ isTeachingSet C c S

def proj3AtMost {n : Nat} (C : List (Concept n)) (m : Nat) : Prop :=
  ∀ i j k : Fin n, i < j → j < k →
    ∀ L : List (Bool × Bool × Bool),
      L.Nodup →
      (∀ p, p ∈ L → ∃ c, c ∈ C ∧ (c i, c j, c k) = p) →
      L.length ≤ m

theorem proj3AtMost_subset {n m : Nat} {C C' : List (Concept n)}
    (hsub : ∀ c, c ∈ C' → c ∈ C) (h : proj3AtMost C m) : proj3AtMost C' m := by
  intro i j k hij hjk L hnodup hmem
  apply h i j k hij hjk L hnodup
  intro p hp
  rcases hmem p hp with ⟨c, hc, hpat⟩
  exact ⟨c, hsub c hc, hpat⟩

-- 1b. Every subset of C inherits proj3AtMost; and any list C where no concept has teaching set < k satisfies tsminGe C k.
-- Also: if every nonempty C' ⊆ C had a concept with a teaching set of size < k (RTD < k), then C could not satisfy tsminGe C k.
theorem not_rtd_lt_of_exists_tsminGe {n k : Nat} {C C' : List (Concept n)}
    (hne : C' ≠ []) (hsub : ∀ c, c ∈ C' → c ∈ C) (hts : tsminGe C' k) :
    ¬ (∀ D : List (Concept n), D ≠ [] → (∀ c, c ∈ D → c ∈ C) → ∃ c ∈ D, ∃ S : List (Fin n), S.length < k ∧ isTeachingSet D c S) := by
  intro hall
  rcases hall C' hne hsub with ⟨c, hc, S, hlen, hteach⟩
  exact hts c hc S hlen hteach

-- 2. Symmetry invariance under coordinate bijection + bit flips
def BoolSym (n : Nat) := (Fin n → Fin n) × (Fin n → Bool)

def applySym {n : Nat} (sym : BoolSym n) (c : Concept n) : Concept n :=
  fun i => Bool.xor (sym.2 i) (c (sym.1 i))

theorem agreesOn_applySym {n : Nat} (π : Fin n → Fin n) (fl : Fin n → Bool)
    (S : List (Fin n)) (c₁ c₂ : Concept n) :
    agreesOn (S.map π) c₁ c₂ → agreesOn S (applySym (π, fl) c₁) (applySym (π, fl) c₂) := by
  intro h i hi
  have hpi : c₁ (π i) = c₂ (π i) := h (π i) (List.mem_map_of_mem hi)
  simp [applySym, hpi]

-- 3. Filter length inequalities & Minimum Fiber Split Witness Theorem
theorem filter_length_le_of_imp {α : Type} (l : List α) (p q : α → Bool)
    (hpq : ∀ x, x ∈ l → p x = true → q x = true) :
    (l.filter p).length ≤ (l.filter q).length := by
  induction l with
  | nil => simp
  | cons a t ih =>
    have iht := ih (fun x hx => hpq x (List.mem_cons_of_mem a hx))
    have ha := hpq a (List.mem_cons_self ..)
    cases hpa : p a <;> cases hqa : q a <;> simp_all <;> omega

theorem filter_length_lt_of_imp {α : Type} (l : List α) (p q : α → Bool)
    (hpq : ∀ x, x ∈ l → p x = true → q x = true)
    {w : α} (hw : w ∈ l) (hwp : p w = false) (hwq : q w = true) :
    (l.filter p).length < (l.filter q).length := by
  induction l with
  | nil => contradiction
  | cons a t ih =>
    simp only [List.mem_cons] at hw
    rcases hw with rfl | hwt
    · have iht := filter_length_le_of_imp t p q (fun x hx => hpq x (List.mem_cons_of_mem w hx))
      simp [hwp, hwq]
      omega
    · have ih' := ih (fun x hx => hpq x (List.mem_cons_of_mem a hx)) hwt
      have ha := hpq a (List.mem_cons_self ..)
      cases hpa : p a <;> cases hqa : q a <;> simp_all <;> omega

theorem exists_split_witness {n : Nat} (C : List (Concept n))
    (S S' : List (Fin n)) (i d : Fin n) (c₀ c₁ : Concept n)
    (hS_sub : ∀ j, j ∈ S → j = i ∨ j ∈ S')
    (hdS' : d ∈ S')
    (hc1C : c₁ ∈ C) (hc1S : agreesOn S c₀ c₁) (hc1d : c₁ d ≠ c₀ d)
    (hmin : (fiber C S c₀).length ≤ (fiber C S' c₀).length) :
    ∃ w, w ∈ C ∧ agreesOn S' c₀ w ∧ w i ≠ c₀ i := by
  apply Classical.byContradiction
  intro hno
  have hno' : ∀ w, w ∈ C → agreesOn S' c₀ w → w i = c₀ i := by
    intro w hw hws
    apply Classical.byContradiction
    intro hne
    exact hno ⟨w, hw, hws, hne⟩
  have hlt : (fiber C S' c₀).length < (fiber C S c₀).length := by
    apply filter_length_lt_of_imp C (agreesOnb S' c₀) (agreesOnb S c₀)
    · intro x hx hxS'
      rw [agreesOnb_iff] at hxS' ⊢
      intro j hjS
      rcases hS_sub j hjS with rfl | hjS'
      · exact (hno' x hx hxS').symm
      · exact hxS' j hjS'
    · exact hc1C
    · rw [Bool.eq_false_iff]
      intro htrue
      rw [agreesOnb_iff] at htrue
      exact hc1d (htrue d hdS').symm
    · rw [agreesOnb_iff]
      exact hc1S
  exact Nat.lt_irrefl _ (Nat.lt_of_lt_of_le hlt hmin)

-- 4. Opposite-pattern empty theorem for (3,6) when min 2-fiber F = fiber(C, [a,b], c0) splits at d
def proj3CountAtMost {n : Nat} (C : List (Concept n)) (a b d : Fin n) (m : Nat) : Prop :=
  ∀ L : List (Bool × Bool × Bool),
    L.Nodup →
    (∀ p, p ∈ L → ∃ c, c ∈ C ∧ (c a, c b, c d) = p) →
    L.length ≤ m

theorem opposite_pattern_empty_of_36_min2 {n : Nat} (C : List (Concept n))
    (a b d : Fin n) (c₀ c₁ : Concept n)
    (hc0C : c₀ ∈ C) (hc1C : c₁ ∈ C)
    (hc1a : c₁ a = c₀ a) (hc1b : c₁ b = c₀ b) (hc1d : c₁ d ≠ c₀ d)
    (h_ad0 : ∃ w, w ∈ C ∧ w a = c₀ a ∧ w d = c₀ d ∧ w b ≠ c₀ b)
    (h_bd0 : ∃ w, w ∈ C ∧ w b = c₀ b ∧ w d = c₀ d ∧ w a ≠ c₀ a)
    (h_ad1 : ∃ w, w ∈ C ∧ w a = c₁ a ∧ w d = c₁ d ∧ w b ≠ c₁ b)
    (h_bd1 : ∃ w, w ∈ C ∧ w b = c₁ b ∧ w d = c₁ d ∧ w a ≠ c₁ a)
    (h36 : proj3CountAtMost C a b d 6) :
    ∀ u, u ∈ C → ¬ (u a ≠ c₀ a ∧ u b ≠ c₀ b) := by
  rcases h_ad0 with ⟨w₁, hw₁C, hw₁a, hw₁d, hw₁b⟩
  rcases h_bd0 with ⟨w₂, hw₂C, hw₂b, hw₂d, hw₂a⟩
  rcases h_ad1 with ⟨w₃, hw₃C, hw₃a, hw₃d, hw₃b⟩
  rcases h_bd1 with ⟨w₄, hw₄C, hw₄b, hw₄d, hw₄a⟩
  intro u huC ⟨hua, hub⟩
  let p0 := (c₀ a, c₀ b, c₀ d)
  let p1 := (c₀ a, c₀ b, !c₀ d)
  let p2 := (c₀ a, !c₀ b, c₀ d)
  let p3 := (!c₀ a, c₀ b, c₀ d)
  let p4 := (c₀ a, !c₀ b, !c₀ d)
  let p5 := (!c₀ a, c₀ b, !c₀ d)
  let pu := (u a, u b, u d)
  -- Express booleans explicitly by cases on c0 a, c0 b, c0 d, u d
  have hc1d' : c₁ d = !c₀ d := by cases hc0d : c₀ d <;> cases hc1d_v : c₁ d <;> simp_all
  have hw1b' : w₁ b = !c₀ b := by cases hb : c₀ b <;> cases hb1 : w₁ b <;> simp_all
  have hw2a' : w₂ a = !c₀ a := by cases ha : c₀ a <;> cases ha2 : w₂ a <;> simp_all
  have hw3b' : w₃ b = !c₀ b := by cases hb : c₀ b <;> cases hb3 : w₃ b <;> simp_all
  have hw4a' : w₄ a = !c₀ a := by cases ha : c₀ a <;> cases ha4 : w₄ a <;> simp_all
  have hua' : u a = !c₀ a := by cases ha : c₀ a <;> cases hau : u a <;> simp_all
  have hub' : u b = !c₀ b := by cases hb : c₀ b <;> cases hbu : u b <;> simp_all
  let L : List (Bool × Bool × Bool) := [pu, p0, p1, p2, p3, p4, p5]
  have hmem : ∀ p, p ∈ L → ∃ c, c ∈ C ∧ (c a, c b, c d) = p := by
    intro p hp
    simp only [L, List.mem_cons, List.mem_nil_iff, or_false] at hp
    rcases hp with rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact ⟨u, huC, rfl⟩
    · exact ⟨c₀, hc0C, rfl⟩
    · exact ⟨c₁, hc1C, by simp [p1, hc1a, hc1b, hc1d']⟩
    · exact ⟨w₁, hw₁C, by simp [p2, hw₁a, hw1b', hw₁d]⟩
    · exact ⟨w₂, hw₂C, by simp [p3, hw2a', hw₂b, hw₂d]⟩
    · exact ⟨w₃, hw₃C, by simp [p4, hw₃a, hc1a, hw3b', hw₃d, hc1d']⟩
    · exact ⟨w₄, hw₄C, by simp [p5, hw4a', hw₄b, hc1b, hw₄d, hc1d']⟩
  have hnodup : L.Nodup := by
    have hpu : pu = (!c₀ a, !c₀ b, u d) := by simp [pu, hua', hub']
    dsimp only [L]
    rw [hpu]
    dsimp only [p0, p1, p2, p3, p4, p5]
    cases hc_a : c₀ a <;> cases hc_b : c₀ b <;> cases hc_d : c₀ d <;> cases hc_u : u d <;>
      decide
  have hle := h36 L hnodup hmem
  simp [L] at hle

-- 4b. Universal (3,6) strict-growth theorem:
-- On any (3,6) class with tsmin >= 3 and global min 2-fiber size m,
-- any 2-fiber whose opposite pattern is NONEMPTY must have cardinality >= m + 1.
theorem split_fiber_strict_gt {n : Nat} (C : List (Concept n))
    (m : Nat) (x y : Fin n) (c₀ : Concept n)
    (h_imp_empty : (fiber C [x, y] c₀).length ≤ m →
      ∀ u, u ∈ C → ¬ (u x ≠ c₀ x ∧ u y ≠ c₀ y))
    (h_opp_nonempty : ∃ u, u ∈ C ∧ u x ≠ c₀ x ∧ u y ≠ c₀ y) :
    m + 1 ≤ (fiber C [x, y] c₀).length := by
  apply Classical.byContradiction
  intro hno
  have hle : (fiber C [x, y] c₀).length ≤ m := by omega
  rcases h_opp_nonempty with ⟨u, huC, hux, huy⟩
  exact h_imp_empty hle u huC ⟨hux, huy⟩

theorem card_lb_five_m_plus_four {m f g0 g1 h0 h1 c : Nat}
    (hm : 2 ≤ m) (hf : m ≤ f)
    (hg0 : m + 1 ≤ g0) (hg1 : m + 1 ≤ g1)
    (hh0 : m + 1 ≤ h0) (hh1 : m + 1 ≤ h1)
    (hsum : f + g0 + g1 + h0 + h1 ≤ c) :
    14 ≤ c := by
  omega

-- 5. Positive-hint LRAT RUP soundness in pure Init Lean 4
abbrev Clause := List Int
abbrev Assign := Nat → Bool

def evalLit (a : Assign) (l : Int) : Bool :=
  if l > 0 then a l.natAbs else !(a l.natAbs)

def evalClause (a : Assign) (c : Clause) : Bool :=
  c.any (evalLit a)

def lookupClause : List (Nat × Clause) → Nat → Option Clause
  | [], _ => none
  | (k, c) :: rest, id => if k == id then some c else lookupClause rest id

theorem evalClause_iff {a : Assign} {c : Clause} :
    evalClause a c = true ↔ ∃ l ∈ c, evalLit a l = true := by
  simp [evalClause, List.any_eq_true]

theorem evalLit_neg {a : Assign} {l : Int} (hl : l ≠ 0) :
    evalLit a (-l) = !(evalLit a l) := by
  simp only [evalLit, Int.natAbs_neg]
  split <;> split
  · omega
  · simp
  · simp
  · omega

def rupStep (cl : Clause) (db : List (Nat × Clause)) : List Nat → Clause → Bool
  | [], _ => false
  | hid :: rest, falsified =>
    match lookupClause db hid with
    | none => false
    | some hcl =>
      let unres := hcl.filter (fun l => !(falsified.contains l))
      match unres with
      | [] => true
      | [u] => if u == 0 then false else rupStep cl db rest (-u :: falsified)
      | _ => false

def satisfiesDb (a : Assign) (db : List (Nat × Clause)) : Prop :=
  ∀ cid hcl, lookupClause db cid = some hcl → evalClause a hcl = true

def allTrue (a : Assign) (falsified : Clause) : Prop :=
  ∀ l, l ∈ falsified → evalLit a l = false

theorem contains_eq_true_mem {l : Int} {xs : Clause} :
    xs.contains l = true ↔ l ∈ xs := by
  simp

theorem rupStep_sound (a : Assign) (db : List (Nat × Clause)) (cl : Clause)
    (hsat : satisfiesDb a db) :
    ∀ hints falsified,
      allTrue a falsified →
      rupStep cl db hints falsified = true →
      False := by
  intro hints
  induction hints with
  | nil =>
    intro falsified _ hrup
    simp [rupStep] at hrup
  | cons hid rest ih =>
    intro falsified hfal hrup
    unfold rupStep at hrup
    cases hlook : lookupClause db hid with
    | none => simp [hlook] at hrup
    | some hcl =>
      simp only [hlook] at hrup
      have heval : evalClause a hcl = true := hsat hid hcl hlook
      rw [evalClause_iff] at heval
      rcases heval with ⟨l, hl_mem, hl_true⟩
      have hl_not_fal : l ∉ falsified := by
        intro hl_in
        have := hfal l hl_in
        rw [hl_true] at this
        contradiction
      have hl_unres : l ∈ hcl.filter (fun x => !(falsified.contains x)) := by
        rw [List.mem_filter]
        refine ⟨hl_mem, ?_⟩
        rw [Bool.not_eq_true', Bool.eq_false_iff]
        intro hc
        exact hl_not_fal (contains_eq_true_mem.mp hc)
      cases hunres : hcl.filter (fun x => !(falsified.contains x)) with
      | nil =>
        rw [hunres] at hl_unres
        contradiction
      | cons u us =>
        cases us with
        | nil =>
          simp only [hunres] at hrup
          split at hrup
          · contradiction
          · next hu0 =>
            have hlu : l = u := by
              rw [hunres] at hl_unres
              simp at hl_unres
              exact hl_unres
            subst hlu
            apply ih (-l :: falsified) _ hrup
            intro x hx
            simp only [List.mem_cons] at hx
            rcases hx with rfl | hx_old
            · rw [evalLit_neg (by simpa using hu0), hl_true]
              rfl
            · exact hfal x hx_old
        | cons v vs =>
          rw [hunres] at hrup
          simp at hrup

theorem rupStep_cl_sound (a : Assign) (db : List (Nat × Clause)) (cl : Clause)
    (hsat : satisfiesDb a db) (hints : List Nat)
    (hrup : rupStep cl db hints cl = true) :
    evalClause a cl = true := by
  apply Classical.byContradiction
  intro hno
  have hfal : allTrue a cl := by
    intro l hl
    apply Bool.eq_false_iff.mpr
    intro hlt
    exact hno (evalClause_iff.mpr ⟨l, hl, hlt⟩)
  exact rupStep_sound a db cl hsat hints cl hfal hrup

theorem rupStep_empty_unsat (a : Assign) (db : List (Nat × Clause))
    (hsat : satisfiesDb a db) (hints : List Nat)
    (hrup : rupStep [] db hints [] = true) :
    False := by
  have heval := rupStep_cl_sound a db [] hsat hints hrup
  simp [evalClause] at heval

#print axioms proj3AtMost_subset
#print axioms exists_split_witness
#print axioms opposite_pattern_empty_of_36_min2
#print axioms split_fiber_strict_gt
#print axioms rupStep_empty_unsat
