/-!
Pure Lean 4 (Init-only, 0 sorryAx) All-`n ≥ 7` Separation of Stage from Stable and Preferred
in Compact Argumentation Frameworks:
  $$\forall n \ge 7,\quad \Sigma^{\mathrm{stg}}_{\mathrm{CAF}}(n) \not\subseteq \Sigma^{\mathrm{stb}}_{\mathrm{CAF}}(n) \cup \Sigma^{\mathrm{prf}}_{\mathrm{CAF}}(n).$$

Construction (`vertex-0` twin lift of `F_stg7_b` from `the seven-argument example`):
  For any `n ≥ 7`, collapse arguments `x ≥ 7` via `norm0 x := if 7 ≤ x then 0 else x`:
  - `hStgInf u v := fStg7b (norm0 u) (norm0 v)` (loopless, `stg`-compact for all `n ≥ 7`)
  - `stg(hStgInf, n) = { sigExt m | m ∈ s7bTarget }` where `s7bTarget = [17, 33, 42, 44, 84, 98]`
    and `sigExt m x := decide (x < n) && m.testBit (norm0 x)`.
  - Universal `{2, 5, 6}` admissibility obstruction (`s7bInf_not_prf_realizable`):
    For ANY `n ≥ 7` and ANY `n`-argument AF `G` whose `prf` extensions equal `S7b^(n)`,
    `M = {2, 5, 6}` is pairwise co-occurring in `{44={2,3,5}, 84={2,4,6}, 98={1,5,6}}`,
    and every potential attacker `b < n` of `M` is forced to be counter-attacked by `M`
    via admissibility of the extensions in `S7b^(n)`. Hence `M` is admissible in `G`,
    so `M` extends to some `E ∈ prf(G) = S7b^(n)`, impossible since no `m ∈ s7bTarget`
    contains `{2, 5, 6}`.
  - Likewise `s7bInf_not_stb_realizable`: `M = {2, 5, 6}` is `stb` in any `G` with `stb(G) = S7b^(n)`.
-/

namespace CompactAFStg7Inf

def norm0 (x : Nat) : Nat :=
  if 7 ≤ x then 0 else x

theorem norm0_lt7 (x : Nat) : norm0 x < 7 := by
  unfold norm0
  split <;> omega

theorem norm0_of_lt7 {x : Nat} (hx : x < 7) : norm0 x = x := by
  unfold norm0
  have h : ¬ (7 ≤ x) := by omega
  simp [h]

theorem norm0_of_ge7 {x : Nat} (hx : 7 ≤ x) : norm0 x = 0 := by
  unfold norm0
  simp [hx]

def fStg7bList : List Nat := [10, 20, 1, 64, 40, 16, 1]

def fStg7b (u v : Nat) : Bool :=
  (fStg7bList.getD u 0).testBit v

def hStgInf (u v : Nat) : Bool :=
  fStg7b (norm0 u) (norm0 v)

def s7bTarget : List Nat := [17, 33, 42, 44, 84, 98]

def sigExt (n m x : Nat) : Bool :=
  decide (x < n) && m.testBit (norm0 x)

def isCF (n : Nat) (G : Nat → Nat → Bool) (E : Nat → Bool) : Prop :=
  ∀ u < n, E u = true → ∀ v < n, E v = true → G u v = false

def inRange (n : Nat) (G : Nat → Nat → Bool) (E : Nat → Bool) (w : Nat) : Prop :=
  E w = true ∨ ∃ u < n, E u = true ∧ G u w = true

def isRangeFull (n : Nat) (G : Nat → Nat → Bool) (E : Nat → Bool) : Prop :=
  ∀ w < n, inRange n G E w

def isStb (n : Nat) (G : Nat → Nat → Bool) (E : Nat → Bool) : Prop :=
  isCF n G E ∧ isRangeFull n G E

def rangeSubset (n : Nat) (G : Nat → Nat → Bool) (E F : Nat → Bool) : Prop :=
  ∀ w < n, inRange n G E w → inRange n G F w

def isStg (n : Nat) (G : Nat → Nat → Bool) (E : Nat → Bool) : Prop :=
  isCF n G E ∧ ∀ F : Nat → Bool, isCF n G F → rangeSubset n G E F → rangeSubset n G F E

def isAdm (n : Nat) (G : Nat → Nat → Bool) (E : Nat → Bool) : Prop :=
  isCF n G E ∧
    ∀ b < n, (∃ u < n, E u = true ∧ G b u = true) → (∃ u < n, E u = true ∧ G u b = true)

def subSet (n : Nat) (A B : Nat → Bool) : Prop :=
  ∀ u < n, A u = true → B u = true

def isPrf (n : Nat) (G : Nat → Nat → Bool) (E : Nat → Bool) : Prop :=
  isAdm n G E ∧ ∀ F : Nat → Bool, isAdm n G F → subSet n E F → subSet n F E

def sameSet (n : Nat) (A B : Nat → Bool) : Prop :=
  ∀ x < n, A x = B x

-- Finite Bool-decidable versions on 7 vertices
def isCF7 (m : Nat) : Bool :=
  (List.range 7).all fun u =>
    if m.testBit u then
      (List.range 7).all fun v => if m.testBit v then !(fStg7b u v) else true
    else true

def inRange7 (m w : Nat) : Bool :=
  m.testBit w || (List.range 7).any fun u => m.testBit u && fStg7b u w

def rangeSub7 (m1 m2 : Nat) : Bool :=
  (List.range 7).all fun w => !inRange7 m1 w || inRange7 m2 w

def isStg7 (m : Nat) : Bool :=
  isCF7 m &&
    (List.range 128).all fun t =>
      if isCF7 t && rangeSub7 m t then rangeSub7 t m else true

theorem fStg7b_stg_list :
    (List.range 128).filter isStg7 = s7bTarget := by
  decide

theorem isStg7_iff_mem (m : Nat) (hm : m < 128) :
    isStg7 m = true ↔ m ∈ s7bTarget := by
  rw [← fStg7b_stg_list, List.mem_filter, List.mem_range]
  simp [hm]

theorem hStgInf_loopless (u : Nat) : hStgInf u u = false := by
  unfold hStgInf
  have h := norm0_lt7 u
  match norm0 u, h with
  | 0, _ => decide
  | 1, _ => decide
  | 2, _ => decide
  | 3, _ => decide
  | 4, _ => decide
  | 5, _ => decide
  | 6, _ => decide
  | _ + 7, h => omega

-- Collapse any E : Nat → Bool on [0..n-1] to a 7-bit mask, putting bit 0 = true iff E hits {0} ∪ {7..n-1}
def collapseMask (n : Nat) (E : Nat → Bool) : Nat :=
  (if (List.range n).any (fun u => decide (norm0 u = 0) && E u) then 1 else 0) +
  (if E 1 then 2 else 0) +
  (if E 2 then 4 else 0) +
  (if E 3 then 8 else 0) +
  (if E 4 then 16 else 0) +
  (if E 5 then 32 else 0) +
  (if E 6 then 64 else 0)

theorem collapseMask_lt128 (n : Nat) (E : Nat → Bool) : collapseMask n E < 128 := by
  unfold collapseMask
  split <;> split <;> split <;> split <;> split <;> split <;> split <;> omega

private theorem bitmask7_testBit_0 (c0 c1 c2 c3 c4 c5 c6 : Bool) :
    ((if c0 then 1 else 0) + (if c1 then 2 else 0) + (if c2 then 4 else 0) +
     (if c3 then 8 else 0) + (if c4 then 16 else 0) + (if c5 then 32 else 0) +
     (if c6 then 64 else 0)).testBit 0 = c0 := by
  cases c0 <;> cases c1 <;> cases c2 <;> cases c3 <;> cases c4 <;> cases c5 <;> cases c6 <;> decide

private theorem bitmask7_testBit_1 (c0 c1 c2 c3 c4 c5 c6 : Bool) :
    ((if c0 then 1 else 0) + (if c1 then 2 else 0) + (if c2 then 4 else 0) +
     (if c3 then 8 else 0) + (if c4 then 16 else 0) + (if c5 then 32 else 0) +
     (if c6 then 64 else 0)).testBit 1 = c1 := by
  cases c0 <;> cases c1 <;> cases c2 <;> cases c3 <;> cases c4 <;> cases c5 <;> cases c6 <;> decide

private theorem bitmask7_testBit_2 (c0 c1 c2 c3 c4 c5 c6 : Bool) :
    ((if c0 then 1 else 0) + (if c1 then 2 else 0) + (if c2 then 4 else 0) +
     (if c3 then 8 else 0) + (if c4 then 16 else 0) + (if c5 then 32 else 0) +
     (if c6 then 64 else 0)).testBit 2 = c2 := by
  cases c0 <;> cases c1 <;> cases c2 <;> cases c3 <;> cases c4 <;> cases c5 <;> cases c6 <;> decide

private theorem bitmask7_testBit_3 (c0 c1 c2 c3 c4 c5 c6 : Bool) :
    ((if c0 then 1 else 0) + (if c1 then 2 else 0) + (if c2 then 4 else 0) +
     (if c3 then 8 else 0) + (if c4 then 16 else 0) + (if c5 then 32 else 0) +
     (if c6 then 64 else 0)).testBit 3 = c3 := by
  cases c0 <;> cases c1 <;> cases c2 <;> cases c3 <;> cases c4 <;> cases c5 <;> cases c6 <;> decide

private theorem bitmask7_testBit_4 (c0 c1 c2 c3 c4 c5 c6 : Bool) :
    ((if c0 then 1 else 0) + (if c1 then 2 else 0) + (if c2 then 4 else 0) +
     (if c3 then 8 else 0) + (if c4 then 16 else 0) + (if c5 then 32 else 0) +
     (if c6 then 64 else 0)).testBit 4 = c4 := by
  cases c0 <;> cases c1 <;> cases c2 <;> cases c3 <;> cases c4 <;> cases c5 <;> cases c6 <;> decide

private theorem bitmask7_testBit_5 (c0 c1 c2 c3 c4 c5 c6 : Bool) :
    ((if c0 then 1 else 0) + (if c1 then 2 else 0) + (if c2 then 4 else 0) +
     (if c3 then 8 else 0) + (if c4 then 16 else 0) + (if c5 then 32 else 0) +
     (if c6 then 64 else 0)).testBit 5 = c5 := by
  cases c0 <;> cases c1 <;> cases c2 <;> cases c3 <;> cases c4 <;> cases c5 <;> cases c6 <;> decide

private theorem bitmask7_testBit_6 (c0 c1 c2 c3 c4 c5 c6 : Bool) :
    ((if c0 then 1 else 0) + (if c1 then 2 else 0) + (if c2 then 4 else 0) +
     (if c3 then 8 else 0) + (if c4 then 16 else 0) + (if c5 then 32 else 0) +
     (if c6 then 64 else 0)).testBit 6 = c6 := by
  cases c0 <;> cases c1 <;> cases c2 <;> cases c3 <;> cases c4 <;> cases c5 <;> cases c6 <;> decide

theorem collapseMask_testBit_norm0 {n : Nat} (_hn : 7 ≤ n) (E : Nat → Bool)
    {u : Nat} (hu : u < n) (hEu : E u = true) :
    (collapseMask n E).testBit (norm0 u) = true := by
  have hlt := norm0_lt7 u
  unfold collapseMask
  match hnu : norm0 u with
  | 0 =>
    rw [bitmask7_testBit_0]
    exact List.any_eq_true.mpr ⟨u, List.mem_range.mpr hu, by simp [hnu, hEu]⟩
  | 1 =>
    rw [bitmask7_testBit_1]
    have h1 : u = 1 := by unfold norm0 at hnu; split at hnu <;> simp_all
    subst h1; exact hEu
  | 2 =>
    rw [bitmask7_testBit_2]
    have h2 : u = 2 := by unfold norm0 at hnu; split at hnu <;> simp_all
    subst h2; exact hEu
  | 3 =>
    rw [bitmask7_testBit_3]
    have h3 : u = 3 := by unfold norm0 at hnu; split at hnu <;> simp_all
    subst h3; exact hEu
  | 4 =>
    rw [bitmask7_testBit_4]
    have h4 : u = 4 := by unfold norm0 at hnu; split at hnu <;> simp_all
    subst h4; exact hEu
  | 5 =>
    rw [bitmask7_testBit_5]
    have h5 : u = 5 := by unfold norm0 at hnu; split at hnu <;> simp_all
    subst h5; exact hEu
  | 6 =>
    rw [bitmask7_testBit_6]
    have h6 : u = 6 := by unfold norm0 at hnu; split at hnu <;> simp_all
    subst h6; exact hEu
  | _ + 7 => omega

theorem collapseMask_bit_witness {n : Nat} (hn : 7 ≤ n) (E : Nat → Bool)
    {k : Nat} (hk : k < 7) (hbit : (collapseMask n E).testBit k = true) :
    ∃ u < n, norm0 u = k ∧ E u = true := by
  unfold collapseMask at hbit
  match k, hk with
  | 0, _ =>
    rw [bitmask7_testBit_0] at hbit
    rcases List.any_eq_true.mp hbit with ⟨u, hu, hand⟩
    rcases Bool.and_eq_true _ _ |>.mp hand with ⟨hnu, hEu⟩
    exact ⟨u, List.mem_range.mp hu, of_decide_eq_true hnu, hEu⟩
  | 1, _ =>
    rw [bitmask7_testBit_1] at hbit
    exact ⟨1, by omega, norm0_of_lt7 (by omega), hbit⟩
  | 2, _ =>
    rw [bitmask7_testBit_2] at hbit
    exact ⟨2, by omega, norm0_of_lt7 (by omega), hbit⟩
  | 3, _ =>
    rw [bitmask7_testBit_3] at hbit
    exact ⟨3, by omega, norm0_of_lt7 (by omega), hbit⟩
  | 4, _ =>
    rw [bitmask7_testBit_4] at hbit
    exact ⟨4, by omega, norm0_of_lt7 (by omega), hbit⟩
  | 5, _ =>
    rw [bitmask7_testBit_5] at hbit
    exact ⟨5, by omega, norm0_of_lt7 (by omega), hbit⟩
  | 6, _ =>
    rw [bitmask7_testBit_6] at hbit
    exact ⟨6, by omega, norm0_of_lt7 (by omega), hbit⟩
  | _ + 7, h => omega

theorem isCF_collapse {n : Nat} (hn : 7 ≤ n) (E : Nat → Bool)
    (hcf : isCF n hStgInf E) : isCF7 (collapseMask n E) = true := by
  rw [isCF7, List.all_eq_true]
  intro a ha
  have ha7 : a < 7 := List.mem_range.mp ha
  split
  · next hba =>
    rw [List.all_eq_true]
    intro b hb
    have hb7 : b < 7 := List.mem_range.mp hb
    split
    · next hbb =>
      rcases collapseMask_bit_witness hn E ha7 hba with ⟨u, hu, rfl, hEu⟩
      rcases collapseMask_bit_witness hn E hb7 hbb with ⟨v, hv, rfl, hEv⟩
      have hno := hcf u hu hEu v hv hEv
      simp [hStgInf] at hno
      simp [hno]
    · rfl
  · rfl

theorem isCF_sigExt {n : Nat} (_hn : 7 ≤ n) {m : Nat} (hcf : isCF7 m = true) :
    isCF n hStgInf (sigExt n m) := by
  intro u hu hEu v hv hEv
  simp only [sigExt, Bool.and_eq_true, decide_eq_true_eq] at hEu hEv
  have h1 := List.all_eq_true.mp hcf (norm0 u) (List.mem_range.mpr (norm0_lt7 u))
  simp only [hEu.2, ↓reduceIte] at h1
  have h2 := List.all_eq_true.mp h1 (norm0 v) (List.mem_range.mpr (norm0_lt7 v))
  simp only [hEv.2, ↓reduceIte, Bool.not_eq_true'] at h2
  exact h2

theorem inRange_sigExt_iff {n : Nat} (hn : 7 ≤ n) (m : Nat) {w : Nat} (hw : w < n) :
    inRange n hStgInf (sigExt n m) w ↔ inRange7 m (norm0 w) = true := by
  constructor
  · intro h
    rcases h with hEw | ⟨u, hu, hEu, hatk⟩
    · simp only [sigExt, Bool.and_eq_true, decide_eq_true_eq] at hEw
      exact Bool.or_eq_true_iff.mpr (Or.inl hEw.2)
    · simp only [sigExt, Bool.and_eq_true, decide_eq_true_eq] at hEu
      exact Bool.or_eq_true_iff.mpr (Or.inr (List.any_eq_true.mpr
        ⟨norm0 u, List.mem_range.mpr (norm0_lt7 u),
          Bool.and_eq_true _ _ |>.mpr ⟨hEu.2, hatk⟩⟩))
  · intro h
    rcases Bool.or_eq_true_iff.mp h with hmw | hany
    · exact Or.inl (by simp [sigExt, hw, hmw])
    · rcases List.any_eq_true.mp hany with ⟨k, hk, hand⟩
      rcases Bool.and_eq_true _ _ |>.mp hand with ⟨hmk, hatk⟩
      have hk7 : k < 7 := List.mem_range.mp hk
      refine Or.inr ⟨k, by omega, ?_, ?_⟩
      · simp [sigExt, show k < n by omega, norm0_of_lt7 hk7, hmk]
      · simp [hStgInf, norm0_of_lt7 hk7, hatk]

theorem inRange_to_collapse {n : Nat} (hn : 7 ≤ n) (E : Nat → Bool) {w : Nat} (hw : w < n)
    (hin : inRange n hStgInf E w) : inRange7 (collapseMask n E) (norm0 w) = true := by
  rcases hin with hEw | ⟨u, hu, hEu, hatk⟩
  · exact Bool.or_eq_true_iff.mpr (Or.inl (collapseMask_testBit_norm0 hn E hw hEw))
  · exact Bool.or_eq_true_iff.mpr (Or.inr (List.any_eq_true.mpr
      ⟨norm0 u, List.mem_range.mpr (norm0_lt7 u),
        Bool.and_eq_true _ _ |>.mpr ⟨collapseMask_testBit_norm0 hn E hu hEu, hatk⟩⟩))

theorem rangeSub_sigExt_iff {n : Nat} (hn : 7 ≤ n) (m1 m2 : Nat) :
    rangeSubset n hStgInf (sigExt n m1) (sigExt n m2) ↔ rangeSub7 m1 m2 = true := by
  constructor
  · intro hsub
    rw [rangeSub7, List.all_eq_true]
    intro k hk
    have hk7 : k < 7 := List.mem_range.mp hk
    cases h1 : inRange7 m1 k with
    | false => simp
    | true =>
      have hin1 : inRange n hStgInf (sigExt n m1) k :=
        (inRange_sigExt_iff hn m1 (by omega)).mpr (by rw [norm0_of_lt7 hk7]; exact h1)
      have hin2 : inRange n hStgInf (sigExt n m2) k := hsub k (by omega) hin1
      have h2 := (inRange_sigExt_iff hn m2 (by omega)).mp hin2
      rw [norm0_of_lt7 hk7] at h2
      simp [h2]
  · intro hsub w hw hin1
    have h1 := (inRange_sigExt_iff hn m1 hw).mp hin1
    have hline := List.all_eq_true.mp hsub (norm0 w) (List.mem_range.mpr (norm0_lt7 w))
    simp only [h1, Bool.not_true, Bool.false_or] at hline
    exact (inRange_sigExt_iff hn m2 hw).mpr hline

theorem fStg7b_attackers_of_zero {u : Nat} (hu : u < 7) (hatk : fStg7b u 0 = true) :
    u = 2 ∨ u = 6 := by
  match u with
  | 0 => simp [fStg7b, fStg7bList] at hatk
  | 1 => simp [fStg7b, fStg7bList] at hatk
  | 2 => exact Or.inl rfl
  | 3 => simp [fStg7b, fStg7bList] at hatk
  | 4 => simp [fStg7b, fStg7bList] at hatk
  | 5 => simp [fStg7b, fStg7bList] at hatk
  | 6 => exact Or.inr rfl
  | _ + 7 => omega

theorem hStgInf_stg_iff (n : Nat) (hn : 7 ≤ n) (E : Nat → Bool) :
    isStg n hStgInf E ↔ ∃ m ∈ s7bTarget, sameSet n E (sigExt n m) := by
  constructor
  · intro ⟨hcfE, hmaxE⟩
    let m := collapseMask n E
    have hm128 : m < 128 := collapseMask_lt128 n E
    have hcfm : isCF7 m = true := isCF_collapse hn E hcfE
    have hcfSig : isCF n hStgInf (sigExt n m) := isCF_sigExt hn hcfm
    have hsubESig : rangeSubset n hStgInf E (sigExt n m) := by
      intro w hw hinE
      exact (inRange_sigExt_iff hn m hw).mpr (inRange_to_collapse hn E hw hinE)
    have hsubSigE : rangeSubset n hStgInf (sigExt n m) E := hmaxE (sigExt n m) hcfSig hsubESig
    have hsame : sameSet n E (sigExt n m) := by
      intro x hx
      cases hEx : E x with
      | true =>
        have hbit : m.testBit (norm0 x) = true := collapseMask_testBit_norm0 hn E hx hEx
        simp [sigExt, hx, hbit]
      | false =>
        cases hmbit : m.testBit (norm0 x) with
        | false => simp [sigExt, hx, hmbit]
        | true =>
          -- sigExt n m x = true, so x is in range of E
          have hx_in_Sig : inRange n hStgInf (sigExt n m) x :=
            Or.inl (by simp [sigExt, hx, hmbit])
          have hx_in_E : inRange n hStgInf E x := hsubSigE x hx hx_in_Sig
          rcases hx_in_E with hEx' | ⟨u, hu, hEu, hatk⟩
          · rw [hEx] at hEx'; exact Bool.noConfusion hEx'
          · -- u in E attacks x. What can norm0 x be?
            -- Wait: if norm0 x != 0, then x = norm0 x < 7, so m.testBit x = true -> E x = true!
            -- If norm0 x = 0, then E hits {0} ∪ {7..n-1} (since m.testBit 0 = true), AND u ∈ E attacks 0,
            -- so norm0 u = 2 or 6, contradicting isCF of E with the witness in {0} ∪ {7..n-1}!
            by_cases hnx0 : norm0 x = 0
            · have hm0 : m.testBit 0 = true := by rw [← hnx0]; exact hmbit
              rcases collapseMask_bit_witness hn E (by omega) hm0 with ⟨z, hz, hnz, hEz⟩
              have hatk0 : fStg7b (norm0 u) 0 = true := by
                simpa [hStgInf, hnx0] using hatk
              rcases fStg7b_attackers_of_zero (norm0_lt7 u) hatk0 with hnu2 | hnu6
              · have hcf_uz : hStgInf u z = false := hcfE u hu hEu z hz hEz
                simp [hStgInf, hnu2, hnz, fStg7b, fStg7bList] at hcf_uz
              · have hcf_uz : hStgInf u z = false := hcfE u hu hEu z hz hEz
                simp [hStgInf, hnu6, hnz, fStg7b, fStg7bList] at hcf_uz
            · have hxk : x = norm0 x := by
                unfold norm0 at hnx0 ⊢
                split at hnx0
                · exact absurd rfl hnx0
                · split
                  · next h7 => exact absurd h7 (by assumption)
                  · rfl
              have hlt7 : norm0 x < 7 := norm0_lt7 x
              rcases collapseMask_bit_witness hn E hlt7 hmbit with ⟨z, _, hnz, hEz⟩
              have hzx : z = x := by
                unfold norm0 at hnz
                split at hnz
                · exact absurd hnz.symm hnx0
                · rw [hxk]; exact hnz
              subst hzx
              rw [hEx] at hEz; exact Bool.noConfusion hEz
    refine ⟨m, (isStg7_iff_mem m hm128).mp ?_, hsame⟩
    rw [isStg7, Bool.and_eq_true]
    refine ⟨hcfm, List.all_eq_true.mpr ?_⟩
    intro t ht
    have ht128 : t < 128 := List.mem_range.mp ht
    split
    · next hcond =>
      rcases Bool.and_eq_true _ _ |>.mp hcond with ⟨hcft, hsub7⟩
      have hsub_n : rangeSubset n hStgInf (sigExt n m) (sigExt n t) :=
        (rangeSub_sigExt_iff hn m t).mpr hsub7
      have hsub_nE : rangeSubset n hStgInf E (sigExt n t) := by
        intro w hw hinE
        exact hsub_n w hw (hsubESig w hw hinE)
      have hback := hmaxE (sigExt n t) (isCF_sigExt hn hcft) hsub_nE
      have hback_sig : rangeSubset n hStgInf (sigExt n t) (sigExt n m) := by
        intro w hw hinT
        exact hsubESig w hw (hback w hw hinT)
      exact (rangeSub_sigExt_iff hn t m).mp hback_sig
    · rfl
  · rintro ⟨m, hm, hsame⟩
    have hm128 : m < 128 := by
      rcases List.mem_cons.mp hm with rfl | h1
      · decide
      rcases List.mem_cons.mp h1 with rfl | h2
      · decide
      rcases List.mem_cons.mp h2 with rfl | h3
      · decide
      rcases List.mem_cons.mp h3 with rfl | h4
      · decide
      rcases List.mem_cons.mp h4 with rfl | h5
      · decide
      rcases List.mem_cons.mp h5 with rfl | h6
      · decide
      exact absurd h6 List.not_mem_nil
    have hstg7 : isStg7 m = true := (isStg7_iff_mem m hm128).mpr hm
    rcases Bool.and_eq_true _ _ |>.mp hstg7 with ⟨hcfm, hall⟩
    have hcfE : isCF n hStgInf E := by
      intro u hu hEu v hv hEv
      rw [hsame u hu] at hEu
      rw [hsame v hv] at hEv
      exact isCF_sigExt hn hcfm u hu hEu v hv hEv
    refine ⟨hcfE, fun F hcfF hsubEF => ?_⟩
    let t := collapseMask n F
    have ht128 : t < 128 := collapseMask_lt128 n F
    have hcft : isCF7 t = true := isCF_collapse hn F hcfF
    have hsub7 : rangeSub7 m t = true := by
      rw [rangeSub7, List.all_eq_true]
      intro k hk
      have hk7 : k < 7 := List.mem_range.mp hk
      cases h1 : inRange7 m k with
      | false => simp
      | true =>
        have hinSig : inRange n hStgInf (sigExt n m) k :=
          (inRange_sigExt_iff hn m (by omega)).mpr (by rw [norm0_of_lt7 hk7]; exact h1)
        have hinE : inRange n hStgInf E k := by
          rcases hinSig with h | ⟨u, hu, hEu, hatk⟩
          · exact Or.inl (by rw [hsame k (by omega)]; exact h)
          · exact Or.inr ⟨u, hu, by rw [hsame u hu]; exact hEu, hatk⟩
        have hinF : inRange n hStgInf F k := hsubEF k (by omega) hinE
        have h2 : inRange7 t k = true := by
          have h2' := inRange_to_collapse hn F (by omega) hinF
          rw [norm0_of_lt7 hk7] at h2'
          exact h2'
        simp [h2]
    have hline := List.all_eq_true.mp hall t (List.mem_range.mpr ht128)
    simp only [hcft, hsub7, Bool.and_self, ↓reduceIte] at hline
    intro w hw hinF
    have hinT7 : inRange7 t (norm0 w) = true := inRange_to_collapse hn F hw hinF
    have htline := List.all_eq_true.mp hline (norm0 w) (List.mem_range.mpr (norm0_lt7 w))
    simp only [hinT7, Bool.not_true, Bool.false_or] at htline
    have hinSig : inRange n hStgInf (sigExt n m) w :=
      (inRange_sigExt_iff hn m hw).mpr htline
    rcases hinSig with h | ⟨u, hu, hEu, hatk⟩
    · exact Or.inl (by rw [hsame w hw]; exact h)
    · exact Or.inr ⟨u, hu, by rw [hsame u hu]; exact hEu, hatk⟩

theorem hStgInf_stg_compact (n : Nat) (hn : 7 ≤ n) :
    ∀ u < n, ∃ E : Nat → Bool, isStg n hStgInf E ∧ E u = true := by
  intro u hu
  have hlt := norm0_lt7 u
  -- Pick m ∈ s7bTarget containing norm0 u
  have hex : ∃ m ∈ s7bTarget, m.testBit (norm0 u) = true := by
    match norm0 u, hlt with
    | 0, _ => exact ⟨17, by decide, by decide⟩
    | 1, _ => exact ⟨42, by decide, by decide⟩
    | 2, _ => exact ⟨44, by decide, by decide⟩
    | 3, _ => exact ⟨42, by decide, by decide⟩
    | 4, _ => exact ⟨17, by decide, by decide⟩
    | 5, _ => exact ⟨33, by decide, by decide⟩
    | 6, _ => exact ⟨84, by decide, by decide⟩
    | _ + 7, h => omega
  rcases hex with ⟨m, hm, hbit⟩
  refine ⟨sigExt n m, ?_, ?_⟩
  · exact (hStgInf_stg_iff n hn (sigExt n m)).mpr ⟨m, hm, fun _ _ => rfl⟩
  · simp [sigExt, hu, hbit]

-- Helper: every admissible set in a finite n-AF extends to a preferred extension
def countFalse (n : Nat) (E : Nat → Bool) : Nat :=
  (List.range n).countP (fun u => !E u)

theorem countFalse_strict_dec {n : Nat} {A B : Nat → Bool}
    (hsub : subSet n A B) (hnot : ¬ subSet n B A) :
    countFalse n B < countFalse n A := by
  have hnot_exists : ∃ w < n, B w = true ∧ A w = false := by
    by_cases h : ∀ w < n, B w = true → A w = true
    · exact absurd h hnot
    · have : ∃ w, ¬ (w < n → B w = true → A w = true) := by
        by_cases hex : ∃ w, ¬ (w < n → B w = true → A w = true)
        · exact hex
        · exfalso; apply h; intro w hw hBw
          by_cases hAw : A w = true
          · exact hAw
          · exfalso; apply hex; exact ⟨w, fun himp => hAw (himp hw hBw)⟩
      rcases this with ⟨w, hw⟩
      refine ⟨w, ?_, ?_, ?_⟩
      · by_cases hwn : w < n
        · exact hwn
        · exfalso; apply hw; intro h1; exact absurd h1 hwn
      · by_cases hBw : B w = true
        · exact hBw
        · exfalso; apply hw; intro _ h2; exact absurd h2 hBw
      · cases hAw : A w with
        | false => rfl
        | true => exfalso; apply hw; intro _ _; exact hAw
  -- Prove countP on any list L
  have hgen : ∀ (L : List Nat),
      (∀ u ∈ L, A u = true → B u = true) →
      L.countP (fun u => !B u) ≤ L.countP (fun u => !A u) := by
    intro L hL
    induction L with
    | nil => simp
    | cons x xs ih =>
      simp only [List.countP_cons]
      have hx := hL x (List.mem_cons_self)
      have hxs := ih (fun u hu => hL u (List.mem_cons_of_mem x hu))
      cases hAx : A x <;> cases hBx : B x <;> simp_all <;> omega
  have hstrict : ∀ (L : List Nat) (w : Nat),
      w ∈ L → (∀ u ∈ L, A u = true → B u = true) → B w = true → A w = false →
      L.countP (fun u => !B u) < L.countP (fun u => !A u) := by
    intro L w hw hL hBw hAw
    induction L with
    | nil => simp at hw
    | cons x xs ih =>
      simp only [List.countP_cons]
      have hxs_le := hgen xs (fun u hu => hL u (List.mem_cons_of_mem x hu))
      rcases List.mem_cons.mp hw with rfl | hmem
      · simp [hBw, hAw]; omega
      · have hxs_lt := ih hmem (fun u hu => hL u (List.mem_cons_of_mem x hu))
        have hx := hL x (List.mem_cons_self)
        cases hAx : A x <;> cases hBx : B x <;> simp_all <;> omega
  rcases hnot_exists with ⟨w, hw, hBw, hAw⟩
  exact hstrict (List.range n) w (List.mem_range.mpr hw)
    (fun u hu => hsub u (List.mem_range.mp hu)) hBw hAw

theorem exists_prf_superset (n : Nat) (G : Nat → Nat → Bool) (A : Nat → Bool)
    (hA : isAdm n G A) : ∃ E : Nat → Bool, isPrf n G E ∧ subSet n A E := by
  let P : Nat → Prop := fun k =>
    ∀ B : Nat → Bool, isAdm n G B → countFalse n B = k →
      ∃ E : Nat → Bool, isPrf n G E ∧ subSet n B E
  have hP : ∀ k, P k := by
    intro k
    induction k using Nat.strongRecOn with
    | ind k ih =>
      intro B hB hcnt
      by_cases hmax : ∀ F : Nat → Bool, isAdm n G F → subSet n B F → subSet n F B
      · exact ⟨B, ⟨hB, hmax⟩, fun _ _ h => h⟩
      · -- Obtain F with isAdm n G F, subSet n B F, ¬ subSet n F B
        have hexF : ∃ F : Nat → Bool, isAdm n G F ∧ subSet n B F ∧ ¬ subSet n F B := by
          by_cases h : ∃ F : Nat → Bool, isAdm n G F ∧ subSet n B F ∧ ¬ subSet n F B
          · exact h
          · exfalso; apply hmax; intro F hF hBF
            by_cases hFB : subSet n F B
            · exact hFB
            · exfalso; exact h ⟨F, hF, hBF, hFB⟩
        rcases hexF with ⟨F, hF, hBF, hnotFB⟩
        have hlt : countFalse n F < k := by
          rw [← hcnt]
          exact countFalse_strict_dec hBF hnotFB
        rcases ih (countFalse n F) hlt F hF rfl with ⟨E, hE, hFE⟩
        exact ⟨E, hE, fun u hu hBu => hFE u hu (hBF u hu hBu)⟩
  exact hP (countFalse n A) A hA rfl

-- Universal {2, 5, 6} obstruction for prf-realizability
def m256 (x : Nat) : Bool :=
  decide (x = 2 ∨ x = 5 ∨ x = 6)

private theorem sigExt_lt7 {n m x : Nat} (hn : 7 ≤ n) (hx : x < 7) (hb : m.testBit x = true) :
    sigExt n m x = true := by
  simp [sigExt, show x < n by omega, norm0_of_lt7 hx, hb]

theorem s7bInf_not_prf_realizable (n : Nat) (hn : 7 ≤ n) (G : Nat → Nat → Bool) :
    ¬ (∀ E : Nat → Bool, isPrf n G E ↔ ∃ m ∈ s7bTarget, sameSet n E (sigExt n m)) := by
  intro hreal
  have hadm : ∀ m ∈ s7bTarget, isAdm n G (sigExt n m) := fun m hm =>
    ((hreal (sigExt n m)).mpr ⟨m, hm, fun _ _ => rfl⟩).1
  have h17 := hadm 17 (by decide)
  have h33 := hadm 33 (by decide)
  have h42 := hadm 42 (by decide)
  have h44 := hadm 44 (by decide)
  have h84 := hadm 84 (by decide)
  have h98 := hadm 98 (by decide)

  have cf17 := h17.1
  have cf33 := h33.1
  have cf42 := h42.1
  have cf44 := h44.1
  have cf84 := h84.1
  have cf98 := h98.1

  have s44_2 : sigExt n 44 2 = true := sigExt_lt7 hn (by decide) (by decide)
  have s44_5 : sigExt n 44 5 = true := sigExt_lt7 hn (by decide) (by decide)
  have s84_2 : sigExt n 84 2 = true := sigExt_lt7 hn (by decide) (by decide)
  have s84_6 : sigExt n 84 6 = true := sigExt_lt7 hn (by decide) (by decide)
  have s98_1 : sigExt n 98 1 = true := sigExt_lt7 hn (by decide) (by decide)
  have s98_5 : sigExt n 98 5 = true := sigExt_lt7 hn (by decide) (by decide)
  have s98_6 : sigExt n 98 6 = true := sigExt_lt7 hn (by decide) (by decide)
  have s42_1 : sigExt n 42 1 = true := sigExt_lt7 hn (by decide) (by decide)
  have s42_3 : sigExt n 42 3 = true := sigExt_lt7 hn (by decide) (by decide)
  have s33_5 : sigExt n 33 5 = true := sigExt_lt7 hn (by decide) (by decide)
  have s17_4 : sigExt n 17 4 = true := sigExt_lt7 hn (by decide) (by decide)

  -- M = {2, 5, 6} is conflict-free in G
  have cfM : isCF n G m256 := by
    intro u hu hMu v hv hMv
    simp only [m256, decide_eq_true_eq] at hMu hMv
    rcases hMu with rfl | rfl | rfl <;> rcases hMv with rfl | rfl | rfl
    · exact cf44 2 (by omega) s44_2 2 (by omega) s44_2
    · exact cf44 2 (by omega) s44_2 5 (by omega) s44_5
    · exact cf84 2 (by omega) s84_2 6 (by omega) s84_6
    · exact cf44 5 (by omega) s44_5 2 (by omega) s44_2
    · exact cf44 5 (by omega) s44_5 5 (by omega) s44_5
    · exact cf98 5 (by omega) s98_5 6 (by omega) s98_6
    · exact cf84 6 (by omega) s84_6 2 (by omega) s84_2
    · exact cf98 6 (by omega) s98_6 5 (by omega) s98_5
    · exact cf84 6 (by omega) s84_6 6 (by omega) s84_6

  -- M = {2, 5, 6} is admissible in G
  have admM : isAdm n G m256 := by
    refine ⟨cfM, fun b hb ⟨x, hx, hMx, hGbx⟩ => ?_⟩
    simp only [m256, decide_eq_true_eq] at hMx
    by_cases hb1 : b = 1
    · subst hb1
      have h15 : G 1 5 = false := cf98 1 (by omega) s98_1 5 (by omega) s98_5
      have h16 : G 1 6 = false := cf98 1 (by omega) s98_1 6 (by omega) s98_6
      have h12 : G 1 2 = true := by
        rcases hMx with rfl | rfl | rfl
        · exact hGbx
        · rw [h15] at hGbx; exact Bool.noConfusion hGbx
        · rw [h16] at hGbx; exact Bool.noConfusion hGbx
      have hctr := h44.2 1 (by omega) ⟨2, by omega, s44_2, h12⟩
      rcases hctr with ⟨u, hu, h44u, hGu1⟩
      simp only [sigExt, Bool.and_eq_true, decide_eq_true_eq] at h44u
      have hu235 : u = 2 ∨ u = 3 ∨ u = 5 := by
        match u with
        | 2 => exact Or.inl rfl
        | 3 => exact Or.inr (Or.inl rfl)
        | 5 => exact Or.inr (Or.inr rfl)
        | 0 | 1 | 4 | 6 => exact absurd h44u.2 (by decide)
        | _ + 7 => simp [norm0] at h44u
      rcases hu235 with rfl | rfl | rfl
      · exact ⟨2, by omega, by decide, hGu1⟩
      · have h31 : G 3 1 = false := cf42 3 (by omega) s42_3 1 (by omega) s42_1
        rw [h31] at hGu1; exact Bool.noConfusion hGu1
      · exact ⟨5, by omega, by decide, hGu1⟩
    by_cases hb3 : b = 3
    · subst hb3
      have h32 : G 3 2 = false := cf44 3 (by omega) (sigExt_lt7 hn (by decide) (by decide)) 2 (by omega) s44_2
      have h35 : G 3 5 = false := cf44 3 (by omega) (sigExt_lt7 hn (by decide) (by decide)) 5 (by omega) s44_5
      have h36 : G 3 6 = true := by
        rcases hMx with rfl | rfl | rfl
        · rw [h32] at hGbx; exact Bool.noConfusion hGbx
        · rw [h35] at hGbx; exact Bool.noConfusion hGbx
        · exact hGbx
      have hctr := h98.2 3 (by omega) ⟨6, by omega, s98_6, h36⟩
      rcases hctr with ⟨u, hu, h98u, hGu3⟩
      simp only [sigExt, Bool.and_eq_true, decide_eq_true_eq] at h98u
      have hu156 : u = 1 ∨ u = 5 ∨ u = 6 := by
        match u with
        | 1 => exact Or.inl rfl
        | 5 => exact Or.inr (Or.inl rfl)
        | 6 => exact Or.inr (Or.inr rfl)
        | 0 | 2 | 3 | 4 => exact absurd h98u.2 (by decide)
        | _ + 7 => simp [norm0] at h98u
      rcases hu156 with rfl | rfl | rfl
      · have h13 : G 1 3 = false := cf42 1 (by omega) s42_1 3 (by omega) s42_3
        rw [h13] at hGu3; exact Bool.noConfusion hGu3
      · exact ⟨5, by omega, by decide, hGu3⟩
      · exact ⟨6, by omega, by decide, hGu3⟩
    by_cases hb4 : b = 4
    · subst hb4
      have h42 : G 4 2 = false := cf84 4 (by omega) (sigExt_lt7 hn (by decide) (by decide)) 2 (by omega) s84_2
      have h46 : G 4 6 = false := cf84 4 (by omega) (sigExt_lt7 hn (by decide) (by decide)) 6 (by omega) s84_6
      have h45 : G 4 5 = true := by
        rcases hMx with rfl | rfl | rfl
        · rw [h42] at hGbx; exact Bool.noConfusion hGbx
        · exact hGbx
        · rw [h46] at hGbx; exact Bool.noConfusion hGbx
      have hctr := h33.2 4 (by omega) ⟨5, by omega, s33_5, h45⟩
      rcases hctr with ⟨u, hu, h33u, hGu4⟩
      simp only [sigExt, Bool.and_eq_true, decide_eq_true_eq] at h33u
      by_cases hu5 : u = 5
      · subst hu5; exact ⟨5, by omega, by decide, hGu4⟩
      · have hnu0 : norm0 u = 0 := by
          match u with
          | 0 => rfl
          | 1 | 2 | 3 | 4 | 6 => exact absurd h33u.2 (by decide)
          | 5 => contradiction
          | _ + 7 => simp [norm0]
        have h17u : sigExt n 17 u = true := by simp [sigExt, hu, hnu0]
        have hu4 : G u 4 = false := cf17 u hu h17u 4 (by omega) s17_4
        rw [hu4] at hGu4; exact Bool.noConfusion hGu4
    by_cases hb2 : b = 2
    · subst hb2; have h := cfM 2 (by omega) (by decide) x hx (by simp [m256, hMx]); rw [h] at hGbx; exact Bool.noConfusion hGbx
    by_cases hb5 : b = 5
    · subst hb5; have h := cfM 5 (by omega) (by decide) x hx (by simp [m256, hMx]); rw [h] at hGbx; exact Bool.noConfusion hGbx
    by_cases hb6 : b = 6
    · subst hb6; have h := cfM 6 (by omega) (by decide) x hx (by simp [m256, hMx]); rw [h] at hGbx; exact Bool.noConfusion hGbx
    -- Remaining case: norm0 b = 0
    have hnb0 : norm0 b = 0 := by
      unfold norm0
      split
      · rfl
      · omega
    have h33b : sigExt n 33 b = true := by simp [sigExt, hb, hnb0]
    have hb5_false : G b 5 = false := cf33 b hb h33b 5 (by omega) s33_5
    have hatk26 : (x = 2 ∨ x = 6) ∧ G b x = true := by
      rcases hMx with rfl | rfl | rfl
      · exact ⟨Or.inl rfl, hGbx⟩
      · rw [hb5_false] at hGbx; exact Bool.noConfusion hGbx
      · exact ⟨Or.inr rfl, hGbx⟩
    have h84x : sigExt n 84 x = true := by
      rcases hatk26.1 with rfl | rfl
      · exact s84_2
      · exact s84_6
    have hctr := h84.2 b hb ⟨x, hx, h84x, hatk26.2⟩
    rcases hctr with ⟨u, hu, h84u, hGub⟩
    simp only [sigExt, Bool.and_eq_true, decide_eq_true_eq] at h84u
    have hu246 : u = 2 ∨ u = 4 ∨ u = 6 := by
      match u with
      | 2 => exact Or.inl rfl
      | 4 => exact Or.inr (Or.inl rfl)
      | 6 => exact Or.inr (Or.inr rfl)
      | 0 | 1 | 3 | 5 => exact absurd h84u.2 (by decide)
      | _ + 7 => simp [norm0] at h84u
    rcases hu246 with rfl | rfl | rfl
    · exact ⟨2, by omega, by decide, hGub⟩
    · have h17b : sigExt n 17 b = true := by simp [sigExt, hb, hnb0]
      have h4b : G 4 b = false := cf17 4 (by omega) s17_4 b hb h17b
      rw [h4b] at hGub; exact Bool.noConfusion hGub
    · exact ⟨6, by omega, by decide, hGub⟩

  -- Extend M to a preferred extension E ∈ s7bTarget
  rcases exists_prf_superset n G m256 admM with ⟨E, hEprf, hsubME⟩
  rcases (hreal E).mp hEprf with ⟨m, hm, hsame⟩
  have h2 : (sigExt n m) 2 = true := by rw [← hsame 2 (by omega)]; exact hsubME 2 (by omega) (by decide)
  have h5 : (sigExt n m) 5 = true := by rw [← hsame 5 (by omega)]; exact hsubME 5 (by omega) (by decide)
  have h6 : (sigExt n m) 6 = true := by rw [← hsame 6 (by omega)]; exact hsubME 6 (by omega) (by decide)
  simp only [sigExt, Bool.and_eq_true, decide_eq_true_eq, norm0] at h2 h5 h6
  rcases List.mem_cons.mp hm with rfl | h1
  · exact absurd h2.2 (by decide)
  rcases List.mem_cons.mp h1 with rfl | h1
  · exact absurd h2.2 (by decide)
  rcases List.mem_cons.mp h1 with rfl | h1
  · exact absurd h2.2 (by decide)
  rcases List.mem_cons.mp h1 with rfl | h1
  · exact absurd h6.2 (by decide)
  rcases List.mem_cons.mp h1 with rfl | h1
  · exact absurd h5.2 (by decide)
  rcases List.mem_cons.mp h1 with rfl | h1
  · exact absurd h2.2 (by decide)
  exact absurd h1 List.not_mem_nil

theorem s7bInf_not_stb_realizable (n : Nat) (hn : 7 ≤ n) (G : Nat → Nat → Bool) :
    ¬ (∀ E : Nat → Bool, isStb n G E ↔ ∃ m ∈ s7bTarget, sameSet n E (sigExt n m)) := by
  intro hreal
  have hstb : ∀ m ∈ s7bTarget, isStb n G (sigExt n m) := fun m hm =>
    (hreal (sigExt n m)).mpr ⟨m, hm, fun _ _ => rfl⟩
  have h17 := hstb 17 (by decide)
  have h33 := hstb 33 (by decide)
  have h42 := hstb 42 (by decide)
  have h44 := hstb 44 (by decide)
  have h84 := hstb 84 (by decide)
  have h98 := hstb 98 (by decide)

  have cf17 := h17.1
  have cf42 := h42.1
  have cf44 := h44.1
  have cf84 := h84.1
  have cf98 := h98.1

  have s44_2 : sigExt n 44 2 = true := sigExt_lt7 hn (by decide) (by decide)
  have s44_5 : sigExt n 44 5 = true := sigExt_lt7 hn (by decide) (by decide)
  have s84_2 : sigExt n 84 2 = true := sigExt_lt7 hn (by decide) (by decide)
  have s84_6 : sigExt n 84 6 = true := sigExt_lt7 hn (by decide) (by decide)
  have s98_5 : sigExt n 98 5 = true := sigExt_lt7 hn (by decide) (by decide)
  have s98_6 : sigExt n 98 6 = true := sigExt_lt7 hn (by decide) (by decide)
  have s42_1 : sigExt n 42 1 = true := sigExt_lt7 hn (by decide) (by decide)
  have s42_3 : sigExt n 42 3 = true := sigExt_lt7 hn (by decide) (by decide)
  have s17_4 : sigExt n 17 4 = true := sigExt_lt7 hn (by decide) (by decide)

  have cfM : isCF n G m256 := by
    intro u hu hMu v hv hMv
    simp only [m256, decide_eq_true_eq] at hMu hMv
    rcases hMu with rfl | rfl | rfl <;> rcases hMv with rfl | rfl | rfl
    · exact cf44 2 (by omega) s44_2 2 (by omega) s44_2
    · exact cf44 2 (by omega) s44_2 5 (by omega) s44_5
    · exact cf84 2 (by omega) s84_2 6 (by omega) s84_6
    · exact cf44 5 (by omega) s44_5 2 (by omega) s44_2
    · exact cf44 5 (by omega) s44_5 5 (by omega) s44_5
    · exact cf98 5 (by omega) s98_5 6 (by omega) s98_6
    · exact cf84 6 (by omega) s84_6 2 (by omega) s84_2
    · exact cf98 6 (by omega) s98_6 5 (by omega) s98_5
    · exact cf84 6 (by omega) s84_6 6 (by omega) s84_6

  have rngM : isRangeFull n G m256 := by
    intro w hw
    by_cases hw2 : w = 2
    · subst hw2; exact Or.inl (by decide)
    by_cases hw5 : w = 5
    · subst hw5; exact Or.inl (by decide)
    by_cases hw6 : w = 6
    · subst hw6; exact Or.inl (by decide)
    by_cases hw1 : w = 1
    · subst hw1
      rcases h44.2 1 (by omega) with hmem | ⟨u, hu, h44u, hGu1⟩
      · simp only [sigExt, Bool.and_eq_true, decide_eq_true_eq, norm0] at hmem
        exact absurd hmem.2 (by decide)
      · simp only [sigExt, Bool.and_eq_true, decide_eq_true_eq] at h44u
        have hu235 : u = 2 ∨ u = 3 ∨ u = 5 := by
          match u with
          | 2 => exact Or.inl rfl
          | 3 => exact Or.inr (Or.inl rfl)
          | 5 => exact Or.inr (Or.inr rfl)
          | 0 | 1 | 4 | 6 => exact absurd h44u.2 (by decide)
          | _ + 7 => simp [norm0] at h44u
        rcases hu235 with rfl | rfl | rfl
        · exact Or.inr ⟨2, by omega, by decide, hGu1⟩
        · have h31 : G 3 1 = false := cf42 3 (by omega) s42_3 1 (by omega) s42_1
          rw [h31] at hGu1; exact Bool.noConfusion hGu1
        · exact Or.inr ⟨5, by omega, by decide, hGu1⟩
    by_cases hw3 : w = 3
    · subst hw3
      rcases h98.2 3 (by omega) with hmem | ⟨u, hu, h98u, hGu3⟩
      · simp only [sigExt, Bool.and_eq_true, decide_eq_true_eq, norm0] at hmem
        exact absurd hmem.2 (by decide)
      · simp only [sigExt, Bool.and_eq_true, decide_eq_true_eq] at h98u
        have hu156 : u = 1 ∨ u = 5 ∨ u = 6 := by
          match u with
          | 1 => exact Or.inl rfl
          | 5 => exact Or.inr (Or.inl rfl)
          | 6 => exact Or.inr (Or.inr rfl)
          | 0 | 2 | 3 | 4 => exact absurd h98u.2 (by decide)
          | _ + 7 => simp [norm0] at h98u
        rcases hu156 with rfl | rfl | rfl
        · have h13 : G 1 3 = false := cf42 1 (by omega) s42_1 3 (by omega) s42_3
          rw [h13] at hGu3; exact Bool.noConfusion hGu3
        · exact Or.inr ⟨5, by omega, by decide, hGu3⟩
        · exact Or.inr ⟨6, by omega, by decide, hGu3⟩
    by_cases hw4 : w = 4
    · subst hw4
      rcases h33.2 4 (by omega) with hmem | ⟨u, hu, h33u, hGu4⟩
      · simp only [sigExt, Bool.and_eq_true, decide_eq_true_eq, norm0] at hmem
        exact absurd hmem.2 (by decide)
      · simp only [sigExt, Bool.and_eq_true, decide_eq_true_eq] at h33u
        by_cases hu5 : u = 5
        · subst hu5; exact Or.inr ⟨5, by omega, by decide, hGu4⟩
        · have hnu0 : norm0 u = 0 := by
            match u with
            | 0 => rfl
            | 1 | 2 | 3 | 4 | 6 => exact absurd h33u.2 (by decide)
            | 5 => contradiction
            | _ + 7 => simp [norm0]
          have h17u : sigExt n 17 u = true := by simp [sigExt, hu, hnu0]
          have hu4 : G u 4 = false := cf17 u hu h17u 4 (by omega) s17_4
          rw [hu4] at hGu4; exact Bool.noConfusion hGu4
    -- Remaining case: norm0 w = 0
    have hnw0 : norm0 w = 0 := by
      unfold norm0
      split
      · rfl
      · omega
    rcases h84.2 w hw with hmem | ⟨u, hu, h84u, hGuw⟩
    · simp only [sigExt, Bool.and_eq_true, decide_eq_true_eq, hnw0] at hmem
      simp at hmem
    · simp only [sigExt, Bool.and_eq_true, decide_eq_true_eq] at h84u
      have hu246 : u = 2 ∨ u = 4 ∨ u = 6 := by
        match u with
        | 2 => exact Or.inl rfl
        | 4 => exact Or.inr (Or.inl rfl)
        | 6 => exact Or.inr (Or.inr rfl)
        | 0 | 1 | 3 | 5 => exact absurd h84u.2 (by decide)
        | _ + 7 => simp [norm0] at h84u
      rcases hu246 with rfl | rfl | rfl
      · exact Or.inr ⟨2, by omega, by decide, hGuw⟩
      · have h17w : sigExt n 17 w = true := by simp [sigExt, hw, hnw0]
        have h4w : G 4 w = false := cf17 4 (by omega) s17_4 w hw h17w
        rw [h4w] at hGuw; exact Bool.noConfusion hGuw
      · exact Or.inr ⟨6, by omega, by decide, hGuw⟩

  rcases (hreal m256).mp ⟨cfM, rngM⟩ with ⟨m, hm, hsame⟩
  have h2 : (sigExt n m) 2 = true := by rw [← hsame 2 (by omega)]; decide
  have h5 : (sigExt n m) 5 = true := by rw [← hsame 5 (by omega)]; decide
  have h6 : (sigExt n m) 6 = true := by rw [← hsame 6 (by omega)]; decide
  simp only [sigExt, Bool.and_eq_true, decide_eq_true_eq, norm0] at h2 h5 h6
  rcases List.mem_cons.mp hm with rfl | h1
  · exact absurd h2.2 (by decide)
  rcases List.mem_cons.mp h1 with rfl | h1
  · exact absurd h2.2 (by decide)
  rcases List.mem_cons.mp h1 with rfl | h1
  · exact absurd h2.2 (by decide)
  rcases List.mem_cons.mp h1 with rfl | h1
  · exact absurd h6.2 (by decide)
  rcases List.mem_cons.mp h1 with rfl | h1
  · exact absurd h5.2 (by decide)
  rcases List.mem_cons.mp h1 with rfl | h1
  · exact absurd h2.2 (by decide)
  exact absurd h1 List.not_mem_nil

#print axioms hStgInf_loopless
#print axioms hStgInf_stg_iff
#print axioms hStgInf_stg_compact
#print axioms s7bInf_not_prf_realizable
#print axioms s7bInf_not_stb_realizable

end CompactAFStg7Inf
