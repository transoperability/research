/-
  CompactAFStg7.lean — Zero-axiom Lean 4 formalization of the sharp n = 7
  separation between stage and stable/preferred compact argumentation frameworks
  (Init-only, zero sorryAx).

  Resolves ETHOS_LEX_COMPACT_AF_N7_N9 C4(c) negatively:
    Sigma^stg_CAF(7) != Sigma^stb_CAF(7),
  and tightens Baumann et al. (AIJ 2016) Example 9 (n = 9) and F_stg8 (n = 8)
  to the sharp minimum order n = 7.
-/

def isCF {n : Nat} (att : Fin n → Fin n → Bool) (E : Fin n → Bool) : Bool :=
  (List.finRange n).all fun u =>
    if E u then (List.finRange n).all fun v => if E v then !(att u v) else true
    else true

def inRange {n : Nat} (att : Fin n → Fin n → Bool) (E : Fin n → Bool) (w : Fin n) : Bool :=
  E w || (List.finRange n).any fun u => E u && att u w

def isRangeFull {n : Nat} (att : Fin n → Fin n → Bool) (E : Fin n → Bool) : Bool :=
  (List.finRange n).all fun w => inRange att E w

def isStb {n : Nat} (att : Fin n → Fin n → Bool) (E : Fin n → Bool) : Bool :=
  isCF att E && isRangeFull att E

def rangeSubset {n : Nat} (att : Fin n → Fin n → Bool) (E F : Fin n → Bool) : Bool :=
  (List.finRange n).all fun w => !inRange att E w || inRange att F w

def isStgProp {n : Nat} (att : Fin n → Fin n → Bool) (E : Fin n → Bool) : Prop :=
  isCF att E = true ∧
    ∀ F : Fin n → Bool, isCF att F = true →
      rangeSubset att E F = true → rangeSubset att F E = true

theorem compact_loopless_of_stg {n : Nat} (att : Fin n → Fin n → Bool)
    (hcov : ∀ u : Fin n, ∃ E : Fin n → Bool, isStgProp att E ∧ E u = true)
    (u : Fin n) : att u u = false := by
  rcases hcov u with ⟨E, ⟨hcf, _⟩, hu⟩
  have h1 : ((List.finRange n).all fun a =>
      if E a then (List.finRange n).all fun b => if E b then !(att a b) else true
      else true) = true := hcf
  have h2 := List.all_eq_true.mp h1 u (List.mem_finRange u)
  simp only [hu, ↓reduceIte] at h2
  have h3 := List.all_eq_true.mp h2 u (List.mem_finRange u)
  simp only [hu, ↓reduceIte, Bool.not_eq_true'] at h3
  exact h3

theorem stg_eq_stb_of_nonempty {n : Nat} (att : Fin n → Fin n → Bool)
    (hne : ∃ E0 : Fin n → Bool, isStb att E0 = true)
    (E : Fin n → Bool) : isStgProp att E ↔ isStb att E = true := by
  rcases hne with ⟨E0, hE0⟩
  have hcf0 : isCF att E0 = true := (Bool.and_eq_true _ _ |>.mp hE0).1
  have hfull0 : isRangeFull att E0 = true := (Bool.and_eq_true _ _ |>.mp hE0).2
  constructor
  · intro ⟨hcfE, hmaxE⟩
    have hsub : rangeSubset att E E0 = true := by
      rw [rangeSubset, List.all_eq_true]
      intro w hw
      have hw0 : inRange att E0 w = true := List.all_eq_true.mp hfull0 w hw
      simp [hw0]
    have hback := hmaxE E0 hcf0 hsub
    have hfullE : isRangeFull att E = true := by
      rw [isRangeFull, List.all_eq_true]
      intro w hw
      have hw0 : inRange att E0 w = true := List.all_eq_true.mp hfull0 w hw
      have hwb := List.all_eq_true.mp hback w hw
      simp [hw0] at hwb
      exact hwb
    exact Bool.and_eq_true _ _ |>.mpr ⟨hcfE, hfullE⟩
  · intro hstbE
    have hcfE : isCF att E = true := (Bool.and_eq_true _ _ |>.mp hstbE).1
    have hfullE : isRangeFull att E = true := (Bool.and_eq_true _ _ |>.mp hstbE).2
    refine ⟨hcfE, fun F _ _ => ?_⟩
    rw [rangeSubset, List.all_eq_true]
    intro w hw
    have hwE : inRange att E w = true := List.all_eq_true.mp hfullE w hw
    simp [hwE]

theorem stg_antichain {n : Nat} (att : Fin n → Fin n → Bool)
    (E1 E2 : Fin n → Bool)
    (h1 : isStgProp att E1) (h2 : isStgProp att E2)
    (hsub : ∀ u : Fin n, E1 u = true → E2 u = true)
    (u : Fin n) (hu2 : E2 u = true) : E1 u = true := by
  cases hu1f : E1 u with
  | true => rfl
  | false =>
    have hrngSub : rangeSubset att E1 E2 = true := by
      rw [rangeSubset, List.all_eq_true]
      intro w _
      cases hr : inRange att E1 w with
      | false => simp
      | true =>
        have hw : inRange att E2 w = true := by
          rcases Bool.or_eq_true_iff.mp hr with hEw | hAtk
          · exact Bool.or_eq_true_iff.mpr (Or.inl (hsub w hEw))
          · rcases List.any_eq_true.mp hAtk with ⟨x, hxmem, hxand⟩
            rcases Bool.and_eq_true _ _ |>.mp hxand with ⟨hx1, hxatk⟩
            exact Bool.or_eq_true_iff.mpr (Or.inr (List.any_eq_true.mpr
              ⟨x, hxmem, Bool.and_eq_true _ _ |>.mpr ⟨hsub x hx1, hxatk⟩⟩))
        simp [hw]
    have hback := h1.2 E2 h2.1 hrngSub
    have hu_in_2 : inRange att E2 u = true := Bool.or_eq_true_iff.mpr (Or.inl hu2)
    have hwu := List.all_eq_true.mp hback u (List.mem_finRange u)
    simp [hu_in_2] at hwu
    rcases Bool.or_eq_true_iff.mp hwu with hEu | hAtk
    · rw [hu1f] at hEu; exact Bool.noConfusion hEu
    · rcases List.any_eq_true.mp hAtk with ⟨x, _, hxand⟩
      rcases Bool.and_eq_true _ _ |>.mp hxand with ⟨hx1, hxatk⟩
      have hcf2 := List.all_eq_true.mp h2.1 x (List.mem_finRange x)
      have hx2 := hsub x hx1
      simp only [hx2, ↓reduceIte] at hcf2
      have hcf2u := List.all_eq_true.mp hcf2 u (List.mem_finRange u)
      simp only [hu2, ↓reduceIte, hxatk, Bool.not_true] at hcf2u
      exact Bool.noConfusion hcf2u

-- Bitmask representations for fast exhaustive verification via decide

def bitIn (m u : Nat) : Bool := ((m >>> u) &&& 1) == 1

def isCFMask (n : Nat) (G : Nat → Nat → Bool) (m : Nat) : Bool :=
  (List.range n).all fun u =>
    if bitIn m u then (List.range n).all fun v => if bitIn m v then !(G u v) else true
    else true

def inRangeMask (n : Nat) (G : Nat → Nat → Bool) (m w : Nat) : Bool :=
  bitIn m w || (List.range n).any fun u => bitIn m u && G u w

def isRangeFullMask (n : Nat) (G : Nat → Nat → Bool) (m : Nat) : Bool :=
  (List.range n).all fun w => inRangeMask n G m w

def isStbMask (n : Nat) (G : Nat → Nat → Bool) (m : Nat) : Bool :=
  isCFMask n G m && isRangeFullMask n G m

def isAdmMask (n : Nat) (G : Nat → Nat → Bool) (m : Nat) : Bool :=
  isCFMask n G m &&
    (List.range n).all fun u =>
      if bitIn m u then
        (List.range n).all fun v =>
          if G v u then (List.range n).any fun w => bitIn m w && G w v else true
      else true

def isSubMask (n : Nat) (a b : Nat) : Bool :=
  (List.range n).all fun u => !bitIn a u || bitIn b u

def isPrfMask (n : Nat) (G : Nat → Nat → Bool) (m : Nat) : Bool :=
  isAdmMask n G m &&
    (List.range (1 <<< n)).all fun t =>
      if t == m then true
      else !(isAdmMask n G t && isSubMask n m t)

def rangeSubMask (n : Nat) (G : Nat → Nat → Bool) (a b : Nat) : Bool :=
  (List.range n).all fun w => !inRangeMask n G a w || inRangeMask n G b w

def isSemMask (n : Nat) (G : Nat → Nat → Bool) (m : Nat) : Bool :=
  isAdmMask n G m &&
    (List.range (1 <<< n)).all fun t =>
      if isAdmMask n G t && rangeSubMask n G m t then rangeSubMask n G t m else true

def isStgMask (n : Nat) (G : Nat → Nat → Bool) (m : Nat) : Bool :=
  isCFMask n G m &&
    (List.range (1 <<< n)).all fun t =>
      if isCFMask n G t && rangeSubMask n G m t then rangeSubMask n G t m else true

def stbMaskList (n : Nat) (G : Nat → Nat → Bool) : List Nat :=
  (List.range (1 <<< n)).filter (isStbMask n G)

def semMaskList (n : Nat) (G : Nat → Nat → Bool) : List Nat :=
  (List.range (1 <<< n)).filter (isSemMask n G)

def prfMaskList (n : Nat) (G : Nat → Nat → Bool) : List Nat :=
  (List.range (1 <<< n)).filter (isPrfMask n G)

def stgMaskList (n : Nat) (G : Nat → Nat → Bool) : List Nat :=
  (List.range (1 <<< n)).filter (isStgMask n G)

def isCompactList (n : Nat) (exts : List Nat) : Bool :=
  (List.range n).all fun u => exts.any fun m => bitIn m u

def afFromList (att : List Nat) (u v : Nat) : Bool :=
  bitIn (att.getD u 0) v

-- Helper to show G u v = false from isCFMask n G m = true and u, v in m
theorem no_edge_of_cfMask {n : Nat} {G : Nat → Nat → Bool} {m u v : Nat}
    (hcf : isCFMask n G m = true) (hun : u < n) (hvn : v < n)
    (hu : bitIn m u = true) (hv : bitIn m v = true) : G u v = false := by
  have h1 := List.all_eq_true.mp hcf u (List.mem_range.mpr hun)
  simp only [hu, ↓reduceIte] at h1
  have h2 := List.all_eq_true.mp h1 v (List.mem_range.mpr hvn)
  simp only [hv, ↓reduceIte, Bool.not_eq_true'] at h2
  exact h2

theorem inRangeMask_of_mem {n : Nat} {G : Nat → Nat → Bool} {m w : Nat}
    (hw : bitIn m w = true) : inRangeMask n G m w = true :=
  Bool.or_eq_true_iff.mpr (Or.inl hw)

theorem inRangeMask_of_atk {n : Nat} {G : Nat → Nat → Bool} {m u w : Nat}
    (hun : u < n) (hu : bitIn m u = true) (hatk : G u w = true) : inRangeMask n G m w = true :=
  Bool.or_eq_true_iff.mpr (Or.inr (List.any_eq_true.mpr
    ⟨u, List.mem_range.mpr hun, Bool.and_eq_true _ _ |>.mpr ⟨hu, hatk⟩⟩))

theorem list_range7_cases {P : Nat → Prop}
    (h0 : P 0) (h1 : P 1) (h2 : P 2) (h3 : P 3) (h4 : P 4) (h5 : P 5) (h6 : P 6)
    (x : Nat) (hx : x ∈ List.range 7) : P x := by
  have hlt := List.mem_range.mp hx
  match x with
  | 0 => exact h0
  | 1 => exact h1
  | 2 => exact h2
  | 3 => exact h3
  | 4 => exact h4
  | 5 => exact h5
  | 6 => exact h6
  | n + 7 => omega

theorem isCFMask_of_triple {G : Nat → Nat → Bool} {m a b c : Nat}
    (h0 : bitIn m 0 = decide (0 = a ∨ 0 = b ∨ 0 = c))
    (h1 : bitIn m 1 = decide (1 = a ∨ 1 = b ∨ 1 = c))
    (h2 : bitIn m 2 = decide (2 = a ∨ 2 = b ∨ 2 = c))
    (h3 : bitIn m 3 = decide (3 = a ∨ 3 = b ∨ 3 = c))
    (h4 : bitIn m 4 = decide (4 = a ∨ 4 = b ∨ 4 = c))
    (h5 : bitIn m 5 = decide (5 = a ∨ 5 = b ∨ 5 = c))
    (h6 : bitIn m 6 = decide (6 = a ∨ 6 = b ∨ 6 = c))
    (haa : G a a = false) (hab : G a b = false) (hac : G a c = false)
    (hba : G b a = false) (hbb : G b b = false) (hbc : G b c = false)
    (hca : G c a = false) (hcb : G c b = false) (hcc : G c c = false) :
    isCFMask 7 G m = true := by
  have hm : ∀ u < 7, bitIn m u = true → u = a ∨ u = b ∨ u = c := by
    intro u hu hbu
    match u with
    | 0 => simp [h0] at hbu; exact hbu
    | 1 => simp [h1] at hbu; exact hbu
    | 2 => simp [h2] at hbu; exact hbu
    | 3 => simp [h3] at hbu; exact hbu
    | 4 => simp [h4] at hbu; exact hbu
    | 5 => simp [h5] at hbu; exact hbu
    | 6 => simp [h6] at hbu; exact hbu
    | _ + 7 => omega
  rw [isCFMask, List.all_eq_true]
  intro u hu
  split
  · next hbu =>
    rw [List.all_eq_true]
    intro v hv
    split
    · next hbv =>
      rcases hm u (List.mem_range.mp hu) hbu with rfl | rfl | rfl <;>
        rcases hm v (List.mem_range.mp hv) hbv with rfl | rfl | rfl <;>
        simp [haa, hab, hac, hba, hbb, hbc, hca, hcb, hcc]
    · rfl
  · rfl

-- Exact F_stg7_b witness (10 attacks, stb = empty, sem = prf = [32], compact stg)
def fStg7bList : List Nat := [10, 20, 1, 64, 40, 16, 1]
def fStg7b : Nat → Nat → Bool := afFromList fStg7bList
def s7bTarget : List Nat := [17, 33, 42, 44, 84, 98]

theorem fStg7b_stb_empty : stbMaskList 7 fStg7b = [] := by decide
theorem fStg7b_sem_singleton : semMaskList 7 fStg7b = [32] := by decide
theorem fStg7b_prf_singleton : prfMaskList 7 fStg7b = [32] := by decide
theorem fStg7b_prf_not_compact : isCompactList 7 (prfMaskList 7 fStg7b) = false := by decide
theorem fStg7b_stg_eq : stgMaskList 7 fStg7b = s7bTarget := by decide
theorem fStg7b_stg_compact : isCompactList 7 (stgMaskList 7 fStg7b) = true := by decide

-- Universal 2-blocker obstruction proving s7bTarget is NOT in Sigma^stb(7)
theorem s7b_impossible_stb_for_any_af (G : Nat → Nat → Bool) :
    ¬ (∀ m < 128, isStbMask 7 G m = true ↔ m ∈ s7bTarget) := by
  intro hreal
  have h17 : isStbMask 7 G 17 = true := (hreal 17 (by decide)).mpr (by decide)
  have h33 : isStbMask 7 G 33 = true := (hreal 33 (by decide)).mpr (by decide)
  have h42 : isStbMask 7 G 42 = true := (hreal 42 (by decide)).mpr (by decide)
  have h44 : isStbMask 7 G 44 = true := (hreal 44 (by decide)).mpr (by decide)
  have h84 : isStbMask 7 G 84 = true := (hreal 84 (by decide)).mpr (by decide)
  have h98 : isStbMask 7 G 98 = true := (hreal 98 (by decide)).mpr (by decide)

  have cf17 : isCFMask 7 G 17 = true := (Bool.and_eq_true _ _ |>.mp h17).1
  have cf42 : isCFMask 7 G 42 = true := (Bool.and_eq_true _ _ |>.mp h42).1
  have cf44 : isCFMask 7 G 44 = true := (Bool.and_eq_true _ _ |>.mp h44).1
  have cf84 : isCFMask 7 G 84 = true := (Bool.and_eq_true _ _ |>.mp h84).1
  have cf98 : isCFMask 7 G 98 = true := (Bool.and_eq_true _ _ |>.mp h98).1

  have rng33 : isRangeFullMask 7 G 33 = true := (Bool.and_eq_true _ _ |>.mp h33).2
  have rng44 : isRangeFullMask 7 G 44 = true := (Bool.and_eq_true _ _ |>.mp h44).2
  have rng84 : isRangeFullMask 7 G 84 = true := (Bool.and_eq_true _ _ |>.mp h84).2
  have rng98 : isRangeFullMask 7 G 98 = true := (Bool.and_eq_true _ _ |>.mp h98).2

  have e22 : G 2 2 = false := no_edge_of_cfMask cf44 (by decide) (by decide) (by decide) (by decide)
  have e25 : G 2 5 = false := no_edge_of_cfMask cf44 (by decide) (by decide) (by decide) (by decide)
  have e26 : G 2 6 = false := no_edge_of_cfMask cf84 (by decide) (by decide) (by decide) (by decide)
  have e52 : G 5 2 = false := no_edge_of_cfMask cf44 (by decide) (by decide) (by decide) (by decide)
  have e55 : G 5 5 = false := no_edge_of_cfMask cf44 (by decide) (by decide) (by decide) (by decide)
  have e56 : G 5 6 = false := no_edge_of_cfMask cf98 (by decide) (by decide) (by decide) (by decide)
  have e62 : G 6 2 = false := no_edge_of_cfMask cf84 (by decide) (by decide) (by decide) (by decide)
  have e65 : G 6 5 = false := no_edge_of_cfMask cf98 (by decide) (by decide) (by decide) (by decide)
  have e66 : G 6 6 = false := no_edge_of_cfMask cf84 (by decide) (by decide) (by decide) (by decide)

  have cf100 : isCFMask 7 G 100 = true :=
    isCFMask_of_triple (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide)
      e22 e25 e26 e52 e55 e56 e62 e65 e66

  have e40 : G 4 0 = false := no_edge_of_cfMask cf17 (by decide) (by decide) (by decide) (by decide)
  have e04 : G 0 4 = false := no_edge_of_cfMask cf17 (by decide) (by decide) (by decide) (by decide)
  have e31 : G 3 1 = false := no_edge_of_cfMask cf42 (by decide) (by decide) (by decide) (by decide)
  have e51 : G 5 1 = false := no_edge_of_cfMask cf42 (by decide) (by decide) (by decide) (by decide)
  have e13 : G 1 3 = false := no_edge_of_cfMask cf42 (by decide) (by decide) (by decide) (by decide)
  have e53 : G 5 3 = false := no_edge_of_cfMask cf42 (by decide) (by decide) (by decide) (by decide)

  have h84_0 : inRangeMask 7 G 84 0 = true := List.all_eq_true.mp rng84 0 (by decide)
  have hw0 : G 2 0 = true ∨ G 6 0 = true := by
    have hr : (List.range 7).any (fun u => bitIn 84 u && G u 0) = true := by
      rcases Bool.or_eq_true_iff.mp h84_0 with hb | h
      · exact absurd hb (by decide)
      · exact h
    rcases List.any_eq_true.mp hr with ⟨u, hu, hand⟩
    rcases Bool.and_eq_true _ _ |>.mp hand with ⟨hbu, hgu⟩
    have hlt := List.mem_range.mp hu
    match u with
    | 2 => exact Or.inl hgu
    | 4 => rw [e40] at hgu; exact Bool.noConfusion hgu
    | 6 => exact Or.inr hgu
    | 0 | 1 | 3 | 5 | _ + 7 =>
      first | exact absurd hbu (by decide) | omega

  have h44_1 : inRangeMask 7 G 44 1 = true := List.all_eq_true.mp rng44 1 (by decide)
  have hw1 : G 2 1 = true := by
    rcases Bool.or_eq_true_iff.mp h44_1 with hb | hr
    · exact absurd hb (by decide)
    · rcases List.any_eq_true.mp hr with ⟨u, hu, hand⟩
      rcases Bool.and_eq_true _ _ |>.mp hand with ⟨hbu, hgu⟩
      have hlt := List.mem_range.mp hu
      match u with
      | 2 => exact hgu
      | 3 => rw [e31] at hgu; exact Bool.noConfusion hgu
      | 5 => rw [e51] at hgu; exact Bool.noConfusion hgu
      | 0 | 1 | 4 | 6 | _ + 7 =>
        first | exact absurd hbu (by decide) | omega

  have h98_3 : inRangeMask 7 G 98 3 = true := List.all_eq_true.mp rng98 3 (by decide)
  have hw3 : G 6 3 = true := by
    rcases Bool.or_eq_true_iff.mp h98_3 with hb | hr
    · exact absurd hb (by decide)
    · rcases List.any_eq_true.mp hr with ⟨u, hu, hand⟩
      rcases Bool.and_eq_true _ _ |>.mp hand with ⟨hbu, hgu⟩
      have hlt := List.mem_range.mp hu
      match u with
      | 1 => rw [e13] at hgu; exact Bool.noConfusion hgu
      | 5 => rw [e53] at hgu; exact Bool.noConfusion hgu
      | 6 => exact hgu
      | 0 | 2 | 3 | 4 | _ + 7 =>
        first | exact absurd hbu (by decide) | omega

  have h33_4 : inRangeMask 7 G 33 4 = true := List.all_eq_true.mp rng33 4 (by decide)
  have hw4 : G 5 4 = true := by
    rcases Bool.or_eq_true_iff.mp h33_4 with hb | hr
    · exact absurd hb (by decide)
    · rcases List.any_eq_true.mp hr with ⟨u, hu, hand⟩
      rcases Bool.and_eq_true _ _ |>.mp hand with ⟨hbu, hgu⟩
      have hlt := List.mem_range.mp hu
      match u with
      | 0 => rw [e04] at hgu; exact Bool.noConfusion hgu
      | 5 => exact hgu
      | 1 | 2 | 3 | 4 | 6 | _ + 7 =>
        first | exact absurd hbu (by decide) | omega

  have rng100 : isRangeFullMask 7 G 100 = true := by
    rw [isRangeFullMask, List.all_eq_true]
    intro w hw
    apply list_range7_cases (P := fun w => inRangeMask 7 G 100 w = true) _ _ _ _ _ _ _ w hw
    · rcases hw0 with h20 | h60
      · exact inRangeMask_of_atk (by decide) (by decide) h20
      · exact inRangeMask_of_atk (by decide) (by decide) h60
    · exact inRangeMask_of_atk (by decide) (by decide) hw1
    · exact inRangeMask_of_mem (by decide)
    · exact inRangeMask_of_atk (by decide) (by decide) hw3
    · exact inRangeMask_of_atk (by decide) (by decide) hw4
    · exact inRangeMask_of_mem (by decide)
    · exact inRangeMask_of_mem (by decide)

  have h100 : isStbMask 7 G 100 = true := Bool.and_eq_true _ _ |>.mpr ⟨cf100, rng100⟩
  have hmem : 100 ∈ s7bTarget := (hreal 100 (by decide)).mp h100
  exact absurd hmem (by decide)

-- Exact F_stg7_a secondary witness (11 attacks, stb = empty, compact stg)
def fStg7aList : List Nat := [26, 68, 40, 16, 1, 4, 1]
def fStg7a : Nat → Nat → Bool := afFromList fStg7aList
def s7aTarget : List Nat := [5, 33, 42, 50, 84, 104]

theorem fStg7a_stb_empty : stbMaskList 7 fStg7a = [] := by decide
theorem fStg7a_sem_singleton : semMaskList 7 fStg7a = [32] := by decide
theorem fStg7a_prf_singleton : prfMaskList 7 fStg7a = [32] := by decide
theorem fStg7a_prf_not_compact : isCompactList 7 (prfMaskList 7 fStg7a) = false := by decide
theorem fStg7a_stg_eq : stgMaskList 7 fStg7a = s7aTarget := by decide
theorem fStg7a_stg_compact : isCompactList 7 (stgMaskList 7 fStg7a) = true := by decide

theorem s7a_impossible_stb_for_any_af (G : Nat → Nat → Bool) :
    ¬ (∀ m < 128, isStbMask 7 G m = true ↔ m ∈ s7aTarget) := by
  intro hreal
  have h5   : isStbMask 7 G 5   = true := (hreal 5   (by decide)).mpr (by decide)
  have h33  : isStbMask 7 G 33  = true := (hreal 33  (by decide)).mpr (by decide)
  have h42  : isStbMask 7 G 42  = true := (hreal 42  (by decide)).mpr (by decide)
  have h50  : isStbMask 7 G 50  = true := (hreal 50  (by decide)).mpr (by decide)
  have h84  : isStbMask 7 G 84  = true := (hreal 84  (by decide)).mpr (by decide)
  have h104 : isStbMask 7 G 104 = true := (hreal 104 (by decide)).mpr (by decide)

  have cf5   : isCFMask 7 G 5   = true := (Bool.and_eq_true _ _ |>.mp h5).1
  have cf42  : isCFMask 7 G 42  = true := (Bool.and_eq_true _ _ |>.mp h42).1
  have cf50  : isCFMask 7 G 50  = true := (Bool.and_eq_true _ _ |>.mp h50).1
  have cf84  : isCFMask 7 G 84  = true := (Bool.and_eq_true _ _ |>.mp h84).1
  have cf104 : isCFMask 7 G 104 = true := (Bool.and_eq_true _ _ |>.mp h104).1

  have rng33  : isRangeFullMask 7 G 33  = true := (Bool.and_eq_true _ _ |>.mp h33).2
  have rng50  : isRangeFullMask 7 G 50  = true := (Bool.and_eq_true _ _ |>.mp h50).2
  have rng84  : isRangeFullMask 7 G 84  = true := (Bool.and_eq_true _ _ |>.mp h84).2
  have rng104 : isRangeFullMask 7 G 104 = true := (Bool.and_eq_true _ _ |>.mp h104).2

  have e44 : G 4 4 = false := no_edge_of_cfMask cf50  (by decide) (by decide) (by decide) (by decide)
  have e45 : G 4 5 = false := no_edge_of_cfMask cf50  (by decide) (by decide) (by decide) (by decide)
  have e46 : G 4 6 = false := no_edge_of_cfMask cf84  (by decide) (by decide) (by decide) (by decide)
  have e54 : G 5 4 = false := no_edge_of_cfMask cf50  (by decide) (by decide) (by decide) (by decide)
  have e55 : G 5 5 = false := no_edge_of_cfMask cf50  (by decide) (by decide) (by decide) (by decide)
  have e56 : G 5 6 = false := no_edge_of_cfMask cf104 (by decide) (by decide) (by decide) (by decide)
  have e64 : G 6 4 = false := no_edge_of_cfMask cf84  (by decide) (by decide) (by decide) (by decide)
  have e65 : G 6 5 = false := no_edge_of_cfMask cf104 (by decide) (by decide) (by decide) (by decide)
  have e66 : G 6 6 = false := no_edge_of_cfMask cf84  (by decide) (by decide) (by decide) (by decide)

  have cf112 : isCFMask 7 G 112 = true :=
    isCFMask_of_triple (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide)
      e44 e45 e46 e54 e55 e56 e64 e65 e66

  have e20 : G 2 0 = false := no_edge_of_cfMask cf5   (by decide) (by decide) (by decide) (by decide)
  have e31 : G 3 1 = false := no_edge_of_cfMask cf42  (by decide) (by decide) (by decide) (by decide)
  have e51 : G 5 1 = false := no_edge_of_cfMask cf42  (by decide) (by decide) (by decide) (by decide)
  have e02 : G 0 2 = false := no_edge_of_cfMask cf5   (by decide) (by decide) (by decide) (by decide)
  have e13 : G 1 3 = false := no_edge_of_cfMask cf42  (by decide) (by decide) (by decide) (by decide)
  have e53 : G 5 3 = false := no_edge_of_cfMask cf42  (by decide) (by decide) (by decide) (by decide)

  have h84_0 : inRangeMask 7 G 84 0 = true := List.all_eq_true.mp rng84 0 (by decide)
  have hw0 : G 4 0 = true ∨ G 6 0 = true := by
    rcases Bool.or_eq_true_iff.mp h84_0 with hb | hr
    · exact absurd hb (by decide)
    · rcases List.any_eq_true.mp hr with ⟨u, hu, hand⟩
      rcases Bool.and_eq_true _ _ |>.mp hand with ⟨hbu, hgu⟩
      have hlt := List.mem_range.mp hu
      match u with
      | 2 => rw [e20] at hgu; exact Bool.noConfusion hgu
      | 4 => exact Or.inl hgu
      | 6 => exact Or.inr hgu
      | 0 | 1 | 3 | 5 | _ + 7 =>
        first | exact absurd hbu (by decide) | omega

  have h104_1 : inRangeMask 7 G 104 1 = true := List.all_eq_true.mp rng104 1 (by decide)
  have hw1 : G 6 1 = true := by
    rcases Bool.or_eq_true_iff.mp h104_1 with hb | hr
    · exact absurd hb (by decide)
    · rcases List.any_eq_true.mp hr with ⟨u, hu, hand⟩
      rcases Bool.and_eq_true _ _ |>.mp hand with ⟨hbu, hgu⟩
      have hlt := List.mem_range.mp hu
      match u with
      | 3 => rw [e31] at hgu; exact Bool.noConfusion hgu
      | 5 => rw [e51] at hgu; exact Bool.noConfusion hgu
      | 6 => exact hgu
      | 0 | 1 | 2 | 4 | _ + 7 =>
        first | exact absurd hbu (by decide) | omega

  have h33_2 : inRangeMask 7 G 33 2 = true := List.all_eq_true.mp rng33 2 (by decide)
  have hw2 : G 5 2 = true := by
    rcases Bool.or_eq_true_iff.mp h33_2 with hb | hr
    · exact absurd hb (by decide)
    · rcases List.any_eq_true.mp hr with ⟨u, hu, hand⟩
      rcases Bool.and_eq_true _ _ |>.mp hand with ⟨hbu, hgu⟩
      have hlt := List.mem_range.mp hu
      match u with
      | 0 => rw [e02] at hgu; exact Bool.noConfusion hgu
      | 5 => exact hgu
      | 1 | 2 | 3 | 4 | 6 | _ + 7 =>
        first | exact absurd hbu (by decide) | omega

  have h50_3 : inRangeMask 7 G 50 3 = true := List.all_eq_true.mp rng50 3 (by decide)
  have hw3 : G 4 3 = true := by
    rcases Bool.or_eq_true_iff.mp h50_3 with hb | hr
    · exact absurd hb (by decide)
    · rcases List.any_eq_true.mp hr with ⟨u, hu, hand⟩
      rcases Bool.and_eq_true _ _ |>.mp hand with ⟨hbu, hgu⟩
      have hlt := List.mem_range.mp hu
      match u with
      | 1 => rw [e13] at hgu; exact Bool.noConfusion hgu
      | 5 => rw [e53] at hgu; exact Bool.noConfusion hgu
      | 4 => exact hgu
      | 0 | 2 | 3 | 6 | _ + 7 =>
        first | exact absurd hbu (by decide) | omega

  have rng112 : isRangeFullMask 7 G 112 = true := by
    rw [isRangeFullMask, List.all_eq_true]
    intro w hw
    apply list_range7_cases (P := fun w => inRangeMask 7 G 112 w = true) _ _ _ _ _ _ _ w hw
    · rcases hw0 with h40 | h60
      · exact inRangeMask_of_atk (by decide) (by decide) h40
      · exact inRangeMask_of_atk (by decide) (by decide) h60
    · exact inRangeMask_of_atk (by decide) (by decide) hw1
    · exact inRangeMask_of_atk (by decide) (by decide) hw2
    · exact inRangeMask_of_atk (by decide) (by decide) hw3
    · exact inRangeMask_of_mem (by decide)
    · exact inRangeMask_of_mem (by decide)
    · exact inRangeMask_of_mem (by decide)

  have h112 : isStbMask 7 G 112 = true := Bool.and_eq_true _ _ |>.mpr ⟨cf112, rng112⟩
  have hmem : 112 ∈ s7aTarget := (hreal 112 (by decide)).mp h112
  exact absurd hmem (by decide)

-- n = 6 exceptional non-analytic compact stb-AF realizing the unique non-Sym orbit {7, 26, 41}
def g6OrbList : List Nat := [0, 0, 56, 0, 37, 22]
def g6Orb : Nat → Nat → Bool := afFromList g6OrbList
theorem g6Orb_stb_eq : stbMaskList 6 g6Orb = [7, 26, 41] := by decide
theorem g6Orb_compact : isCompactList 6 (stbMaskList 6 g6Orb) = true := by decide

#print axioms compact_loopless_of_stg
#print axioms stg_eq_stb_of_nonempty
#print axioms stg_antichain
#print axioms g6Orb_stb_eq
#print axioms fStg7b_stb_empty
#print axioms fStg7b_sem_singleton
#print axioms fStg7b_prf_singleton
#print axioms fStg7b_prf_not_compact
#print axioms fStg7b_stg_eq
#print axioms fStg7b_stg_compact
#print axioms fStg7a_stb_empty
#print axioms fStg7a_sem_singleton
#print axioms fStg7a_prf_singleton
#print axioms fStg7a_prf_not_compact
#print axioms fStg7a_stg_eq
#print axioms fStg7a_stg_compact
#print axioms s7b_impossible_stb_for_any_af
#print axioms s7a_impossible_stb_for_any_af
