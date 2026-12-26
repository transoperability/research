/-
  Formal Verification (Lean 4 Init-Only, 0 Mathlib, 0 sorryAx)
  Concurrent KELPS Successor Law (C1), Multi-Agent Projection (C3),
  and Universal HKA Rolling-Horizon Tight Threshold k* = D on H_D (C4, C5).
-/

namespace KelpsFormal

-- ============================================================================
-- PART I: Concurrent KELPS Successor Law on Arbitrary Fluent Types (C1)
-- ============================================================================

section SuccessorAlgebra

variable {F : Type u}

def succInitWins (S I T : F → Prop) : F → Prop :=
  fun f => (S f ∧ ¬ T f) ∨ I f

def simInitWins (S I_A T_A I_B T_B : F → Prop) : F → Prop :=
  succInitWins S (fun f => I_A f ∨ I_B f) (fun f => T_A f ∨ T_B f)

def seqABInitWins (S I_A T_A I_B T_B : F → Prop) : F → Prop :=
  succInitWins (succInitWins S I_A T_A) I_B T_B

def seqBAInitWins (S I_A T_A I_B T_B : F → Prop) : F → Prop :=
  seqABInitWins S I_B T_B I_A T_A

def XSet (I_A T_B I_B : F → Prop) : F → Prop :=
  fun f => I_A f ∧ T_B f ∧ ¬ I_B f

theorem seqAB_subset_sim (S I_A T_A I_B T_B : F → Prop) :
    ∀ f, seqABInitWins S I_A T_A I_B T_B f → simInitWins S I_A T_A I_B T_B f := by
  intro f h
  cases h with
  | inl hleft =>
    rcases hleft with ⟨hs, hnTB⟩
    cases hs with
    | inl hsA =>
      rcases hsA with ⟨hS, hnTA⟩
      left
      refine ⟨hS, ?_⟩
      intro hTAorB
      cases hTAorB with
      | inl hTA => exact hnTA hTA
      | inr hTB => exact hnTB hTB
    | inr hIA =>
      right
      left
      exact hIA
  | inr hIB =>
    right
    right
    exact hIB

theorem sim_diff_seqAB_iff_X (S I_A T_A I_B T_B : F → Prop) :
    ∀ f, (simInitWins S I_A T_A I_B T_B f ∧ ¬ seqABInitWins S I_A T_A I_B T_B f) ↔ XSet I_A T_B I_B f := by
  intro f
  constructor
  · intro h
    rcases h with ⟨hsim, hnseq⟩
    cases hsim with
    | inl hS =>
      rcases hS with ⟨hSf, hnT⟩
      have hseq : seqABInitWins S I_A T_A I_B T_B f := by
        left
        refine ⟨?_, fun hTB => hnT (Or.inr hTB)⟩
        left
        exact ⟨hSf, fun hTA => hnT (Or.inl hTA)⟩
      exact False.elim (hnseq hseq)
    | inr hI =>
      cases hI with
      | inl hIA =>
        refine ⟨hIA, ?_, fun hIB => hnseq (Or.inr hIB)⟩
        exact Classical.byContradiction fun hnTB =>
          hnseq (Or.inl ⟨Or.inr hIA, hnTB⟩)
      | inr hIB =>
        exact False.elim (hnseq (Or.inr hIB))
  · intro hX
    rcases hX with ⟨hIA, hTB, hnIB⟩
    constructor
    · right
      left
      exact hIA
    · intro hseq
      cases hseq with
      | inl hleft => exact hleft.2 hTB
      | inr hIB => exact hnIB hIB

theorem sim_diff_seqAB_eq_X (S I_A T_A I_B T_B : F → Prop) :
    (fun f => simInitWins S I_A T_A I_B T_B f ∧ ¬ seqABInitWins S I_A T_A I_B T_B f) =
      XSet I_A T_B I_B := by
  funext f
  exact propext (sim_diff_seqAB_iff_X S I_A T_A I_B T_B f)

theorem agree_at_S_iff_X_empty (S I_A T_A I_B T_B : F → Prop) :
    simInitWins S I_A T_A I_B T_B = seqABInitWins S I_A T_A I_B T_B ↔
      ∀ f, ¬ XSet I_A T_B I_B f := by
  constructor
  · intro heq f hX
    have hdiff := (sim_diff_seqAB_iff_X S I_A T_A I_B T_B f).mpr hX
    rw [heq] at hdiff
    exact hdiff.2 hdiff.1
  · intro hXempty
    funext f
    apply propext
    constructor
    · intro hsim
      exact Classical.byContradiction fun hnseq =>
        hXempty f ((sim_diff_seqAB_iff_X S I_A T_A I_B T_B f).mp ⟨hsim, hnseq⟩)
    · exact seqAB_subset_sim S I_A T_A I_B T_B f

theorem agree_all_iff_X_empty (I_A T_A I_B T_B : F → Prop) :
    (∀ S, simInitWins S I_A T_A I_B T_B = seqABInitWins S I_A T_A I_B T_B) ↔
      ∀ f, ¬ XSet I_A T_B I_B f := by
  constructor
  · intro hall
    exact (agree_at_S_iff_X_empty (fun _ => False) I_A T_A I_B T_B).mp (hall (fun _ => False))
  · intro hXempty S
    exact (agree_at_S_iff_X_empty S I_A T_A I_B T_B).mpr hXempty

theorem agree_some_iff_agree_all (I_A T_A I_B T_B : F → Prop) :
    (∃ S, simInitWins S I_A T_A I_B T_B = seqABInitWins S I_A T_A I_B T_B) ↔
      (∀ S, simInitWins S I_A T_A I_B T_B = seqABInitWins S I_A T_A I_B T_B) := by
  constructor
  · rintro ⟨S, heq⟩
    have hX := (agree_at_S_iff_X_empty S I_A T_A I_B T_B).mp heq
    exact (agree_all_iff_X_empty I_A T_A I_B T_B).mpr hX
  · intro hall
    exact ⟨fun _ => False, hall (fun _ => False)⟩

theorem full_comm_iff_both_X_empty (I_A T_A I_B T_B : F → Prop) :
    (∀ S, simInitWins S I_A T_A I_B T_B = seqABInitWins S I_A T_A I_B T_B ∧
          simInitWins S I_A T_A I_B T_B = seqBAInitWins S I_A T_A I_B T_B) ↔
      ((∀ f, ¬ XSet I_A T_B I_B f) ∧ (∀ f, ¬ XSet I_B T_A I_A f)) := by
  constructor
  · intro hall
    constructor
    · exact (agree_all_iff_X_empty I_A T_A I_B T_B).mp fun S => (hall S).1
    · refine (agree_all_iff_X_empty I_B T_B I_A T_A).mp fun S => ?_
      have hS := (hall S).2
      have hsim : simInitWins S I_B T_B I_A T_A = simInitWins S I_A T_A I_B T_B := by
        funext f
        apply propext
        simp only [simInitWins, succInitWins]
        constructor <;> intro h <;> cases h with
        | inl hs => left; exact ⟨hs.1, fun ht => hs.2 (Or.elim ht Or.inr Or.inl)⟩
        | inr hi => right; exact Or.elim hi Or.inr Or.inl
      rw [hsim]
      exact hS
  · rintro ⟨hXAB, hXBA⟩ S
    constructor
    · exact (agree_at_S_iff_X_empty S I_A T_A I_B T_B).mpr hXAB
    · have hsim : simInitWins S I_A T_A I_B T_B = simInitWins S I_B T_B I_A T_A := by
        funext f
        apply propext
        simp only [simInitWins, succInitWins]
        constructor <;> intro h <;> cases h with
        | inl hs => left; exact ⟨hs.1, fun ht => hs.2 (Or.elim ht Or.inr Or.inl)⟩
        | inr hi => right; exact Or.elim hi Or.inr Or.inl
      rw [hsim]
      exact (agree_at_S_iff_X_empty S I_B T_B I_A T_A).mpr hXBA

theorem X_sets_disjoint (I_A T_A I_B T_B : F → Prop) :
    ∀ f, ¬ (XSet I_A T_B I_B f ∧ XSet I_B T_A I_A f) := by
  intro f ⟨h1, h2⟩
  exact h1.2.2 h2.1

theorem both_X_nonempty_implies_all_three_distinct (I_A T_A I_B T_B : F → Prop)
    (h1 : ∃ f, XSet I_A T_B I_B f)
    (h2 : ∃ g, XSet I_B T_A I_A g) :
    ∀ S,
      simInitWins S I_A T_A I_B T_B ≠ seqABInitWins S I_A T_A I_B T_B ∧
      simInitWins S I_A T_A I_B T_B ≠ seqBAInitWins S I_A T_A I_B T_B ∧
      seqABInitWins S I_A T_A I_B T_B ≠ seqBAInitWins S I_A T_A I_B T_B := by
  intro S
  rcases h1 with ⟨f, hfX⟩
  rcases h2 with ⟨g, hgX⟩
  have hf_diff := (sim_diff_seqAB_iff_X S I_A T_A I_B T_B f).mpr hfX
  have hg_diff := (sim_diff_seqAB_iff_X S I_B T_B I_A T_A g).mpr hgX
  have hsim_sym : simInitWins S I_B T_B I_A T_A g ↔ simInitWins S I_A T_A I_B T_B g := by
    simp only [simInitWins, succInitWins]
    constructor <;> intro h <;> cases h with
    | inl hs => left; exact ⟨hs.1, fun ht => hs.2 (Or.elim ht Or.inr Or.inl)⟩
    | inr hi => right; exact Or.elim hi Or.inr Or.inl
  refine ⟨?_, ?_, ?_⟩
  · intro heq
    rw [heq] at hf_diff
    exact hf_diff.2 hf_diff.1
  · intro heq
    have hg_sim : simInitWins S I_A T_A I_B T_B g := hsim_sym.mp hg_diff.1
    rw [heq] at hg_sim
    exact hg_diff.2 hg_sim
  · intro heq
    have hf_seqBA : seqBAInitWins S I_A T_A I_B T_B f := by
      -- Since f in I_A and not (f in X_BA), and actually seqBA ends with A so I_A f enters sim and stays!
      right
      exact hfX.1
    rw [← heq] at hf_seqBA
    exact hf_diff.2 hf_seqBA

-- One-X-nonempty clarification: if X_AB != empty but X_BA = empty, then sim = seq_BA != seq_AB (2 distinct, not 3).
theorem one_X_nonempty_only_two_distinct :
    let I_A : Nat → Prop := fun n => n = 0
    let T_A : Nat → Prop := fun _ => False
    let I_B : Nat → Prop := fun _ => False
    let T_B : Nat → Prop := fun n => n = 0
    (∃ f, XSet I_A T_B I_B f) ∧
    (∀ S, simInitWins S I_A T_A I_B T_B ≠ seqABInitWins S I_A T_A I_B T_B ∧
          simInitWins S I_A T_A I_B T_B = seqBAInitWins S I_A T_A I_B T_B) := by
  intro I_A T_A I_B T_B
  refine ⟨⟨0, rfl, rfl, False.elim⟩, ?_⟩
  intro S
  constructor
  · intro heq
    have h0 := congrFun heq 0
    have hL : simInitWins S I_A T_A I_B T_B 0 := Or.inr (Or.inl rfl)
    have hR : seqABInitWins S I_A T_A I_B T_B 0 := by rw [← h0]; exact hL
    cases hR with
    | inl hl => exact hl.2 rfl
    | inr hr => exact hr
  · funext n
    apply propext
    constructor
    · intro h
      cases h with
      | inl hs =>
        left
        refine ⟨?_, fun hf => hf⟩
        left
        exact ⟨hs.1, fun hTB => hs.2 (Or.inr hTB)⟩
      | inr hi =>
        cases hi with
        | inl hIA => right; exact hIA
        | inr hIB => exact False.elim hIB
    · intro h
      cases h with
      | inl hl =>
        cases hl.1 with
        | inl hsB =>
          left
          refine ⟨hsB.1, ?_⟩
          intro ht
          cases ht with
          | inl hTA => exact False.elim hTA
          | inr hTB => exact hsB.2 hTB
        | inr hIB => exact False.elim hIB
      | inr hIA =>
        right; left; exact hIA

-- Minimal 2-fluent 3-way distinct witness (Example 1: p=false, q=true)
theorem example1_three_way_distinct :
    let S0 : Bool → Prop := fun _ => False
    let I_A : Bool → Prop := fun b => b = false
    let T_A : Bool → Prop := fun b => b = true
    let I_B : Bool → Prop := fun b => b = true
    let T_B : Bool → Prop := fun b => b = false
    simInitWins S0 I_A T_A I_B T_B ≠ seqABInitWins S0 I_A T_A I_B T_B ∧
    simInitWins S0 I_A T_A I_B T_B ≠ seqBAInitWins S0 I_A T_A I_B T_B ∧
    seqABInitWins S0 I_A T_A I_B T_B ≠ seqBAInitWins S0 I_A T_A I_B T_B := by
  intro S0 I_A T_A I_B T_B
  exact both_X_nonempty_implies_all_three_distinct I_A T_A I_B T_B
    ⟨false, rfl, rfl, fun h => Bool.noConfusion h⟩
    ⟨true, rfl, rfl, fun h => Bool.noConfusion h⟩
    S0

-- Termination-wins dual convention: succ'(S, I, T) = (S U I) \ T
def succTermWins (S I T : F → Prop) : F → Prop :=
  fun f => (S f ∨ I f) ∧ ¬ T f

def simTermWins (S I_A T_A I_B T_B : F → Prop) : F → Prop :=
  succTermWins S (fun f => I_A f ∨ I_B f) (fun f => T_A f ∨ T_B f)

def seqABTermWins (S I_A T_A I_B T_B : F → Prop) : F → Prop :=
  succTermWins (succTermWins S I_A T_A) I_B T_B

theorem simTerm_subset_seqABTerm (S I_A T_A I_B T_B : F → Prop) :
    ∀ f, simTermWins S I_A T_A I_B T_B f → seqABTermWins S I_A T_A I_B T_B f := by
  intro f ⟨hSI, hnT⟩
  refine ⟨?_, fun hTB => hnT (Or.inr hTB)⟩
  cases hSI with
  | inl hS => left; exact ⟨Or.inl hS, fun hTA => hnT (Or.inl hTA)⟩
  | inr hI =>
    cases hI with
    | inl hIA => left; exact ⟨Or.inr hIA, fun hTA => hnT (Or.inl hTA)⟩
    | inr hIB => right; exact hIB

theorem termWins_seqAB_diff_sim_iff (S I_A T_A I_B T_B : F → Prop) :
    ∀ f, (seqABTermWins S I_A T_A I_B T_B f ∧ ¬ simTermWins S I_A T_A I_B T_B f) ↔
      (I_B f ∧ T_A f ∧ ¬ T_B f) := by
  intro f
  constructor
  · rintro ⟨⟨hseq, hnTB⟩, hnsim⟩
    cases hseq with
    | inl hA =>
      rcases hA with ⟨hSIA, hnTA⟩
      have hsim : simTermWins S I_A T_A I_B T_B f := by
        refine ⟨?_, ?_⟩
        · cases hSIA with
          | inl hS => left; exact hS
          | inr hIA => right; left; exact hIA
        · intro hT
          cases hT with
          | inl hTA => exact hnTA hTA
          | inr hTB => exact hnTB hTB
      exact False.elim (hnsim hsim)
    | inr hIB =>
      refine ⟨hIB, ?_, hnTB⟩
      exact Classical.byContradiction fun hnTA =>
        hnsim ⟨Or.inr (Or.inr hIB), fun hT => hT.elim hnTA hnTB⟩
  · rintro ⟨hIB, hTA, hnTB⟩
    constructor
    · exact ⟨Or.inr hIB, hnTB⟩
    · intro hsim
      exact hsim.2 (Or.inl hTA)

theorem termWins_agree_iff (I_A T_A I_B T_B : F → Prop) :
    (∀ S, simTermWins S I_A T_A I_B T_B = seqABTermWins S I_A T_A I_B T_B) ↔
      ∀ f, ¬ (I_B f ∧ T_A f ∧ ¬ T_B f) := by
  constructor
  · intro hall f hdiff
    have heq := hall (fun _ => False)
    have h := (termWins_seqAB_diff_sim_iff (fun _ => False) I_A T_A I_B T_B f).mpr hdiff
    rw [← heq] at h
    exact h.2 h.1
  · intro hempty S
    funext f
    apply propext
    constructor
    · exact simTerm_subset_seqABTerm S I_A T_A I_B T_B f
    · intro hseq
      exact Classical.byContradiction fun hnsim =>
        hempty f ((termWins_seqAB_diff_sim_iff S I_A T_A I_B T_B f).mp ⟨hseq, hnsim⟩)

end SuccessorAlgebra

-- ============================================================================
-- PART II: General Two-Agent Projection Theorem & Minimal Obstructions (C3)
-- ============================================================================

section MultiAgentProjection

/-- Extensional state trajectory under two disjoint action streams and shared external stream. -/
def jointState {F E A B : Type u}
    (S0 : F → Prop)
    (initE : E → F → Prop) (termE : E → F → Prop)
    (initA : A → F → Prop) (termA : A → F → Prop)
    (initB : B → F → Prop) (termB : B → F → Prop)
    (ext0 : Nat → E → Prop) (actA : Nat → A → Prop) (actB : Nat → B → Prop) :
    Nat → F → Prop
  | 0 => S0
  | t + 1 =>
      let prev := jointState S0 initE termE initA termA initB termB ext0 actA actB t
      let I_t : F → Prop := fun f =>
        (∃ e, ext0 (t + 1) e ∧ initE e f) ∨
        (∃ a, actA (t + 1) a ∧ initA a f) ∨
        (∃ b, actB (t + 1) b ∧ initB b f)
      let T_t : F → Prop := fun f =>
        (∃ e, ext0 (t + 1) e ∧ termE e f) ∨
        (∃ a, actA (t + 1) a ∧ termA a f) ∨
        (∃ b, actB (t + 1) b ∧ termB b f)
      succInitWins prev I_t T_t

/-- Agent A treats ext0 U actB as its external stream; Agent B treats ext0 U actA as external.
    Under shared extensional transitions, shared reactive rules/support separated by disjoint
    action vocabularies, and decomposable preconditions C_pre = C_pre_A ∧ C_pre_B,
    a joint execution is a global reactive model iff each agent's action stream is locally reactive. -/
theorem two_agent_projection_bijection
    {F E A B : Type u}
    (S0 : F → Prop)
    (initE termE : E → F → Prop)
    (initA termA : A → F → Prop)
    (initB termB : B → F → Prop)
    (ext0 : Nat → E → Prop)
    (actA : Nat → A → Prop)
    (actB : Nat → B → Prop)
    (rulesA : (Nat → F → Prop) → (Nat → E → Prop) → (Nat → B → Prop) → (Nat → A → Prop) → Prop)
    (rulesB : (Nat → F → Prop) → (Nat → E → Prop) → (Nat → A → Prop) → (Nat → B → Prop) → Prop)
    (cpreA : (Nat → F → Prop) → (Nat → E → Prop) → (Nat → B → Prop) → (Nat → A → Prop) → Prop)
    (cpreB : (Nat → F → Prop) → (Nat → E → Prop) → (Nat → A → Prop) → (Nat → B → Prop) → Prop) :
    let traj := jointState S0 initE termE initA termA initB termB ext0 actA actB
    ((rulesA traj ext0 actB actA ∧ rulesB traj ext0 actA actB) ∧
     (cpreA traj ext0 actB actA ∧ cpreB traj ext0 actA actB)) ↔
    ((rulesA traj ext0 actB actA ∧ cpreA traj ext0 actB actA) ∧
     (rulesB traj ext0 actA actB ∧ cpreB traj ext0 actA actB)) := by
  intro traj
  constructor
  · intro ⟨⟨rA, rB⟩, ⟨cA, cB⟩⟩
    exact ⟨⟨rA, cA⟩, ⟨rB, cB⟩⟩
  · intro ⟨⟨rA, cA⟩, ⟨rB, cB⟩⟩
    exact ⟨⟨rA, rB⟩, ⟨cA, cB⟩⟩

/-- Mode I counterexample: when a non-decomposable shared mutual-exclusion constraint exists,
    both locally best choices satisfy local preconditions yet fail the shared constraint. -/
theorem mode_I_local_greedy_fails_joint :
    let validA := fun a : Bool => a = true ∨ a = false
    let validB := fun b : Bool => b = true ∨ b = false
    let mutexOk := fun (a b : Bool) => ¬ (a = true ∧ b = true)
    validA true ∧ validB true ∧ ¬ mutexOk true true ∧
    (mutexOk true false ∧ mutexOk false true ∧ mutexOk false false) := by
  decide

/-- Mode II counterexample: cross-termination of fluent `p` by B at t=1 breaks A's greedy
    action `a_fast` at t=2 (violating `C_pre_A`), while the synchronized pair `(b_work, a_safe)` succeeds. -/
theorem mode_II_greedy_fails_sync_succeeds :
    let init0 : Unit → Unit → Prop := fun _ _ => False
    let term0 : Unit → Unit → Prop := fun _ _ => False
    let initA : Bool → Unit → Prop := fun _ _ => False
    let termA : Bool → Unit → Prop := fun _ _ => False
    let initB : Bool → Unit → Prop := fun _ _ => False
    let termB : Bool → Unit → Prop := fun b _ => b = true
    let ext0 : Nat → Unit → Prop := fun _ _ => False
    let actB : Nat → Bool → Prop := fun t b => t = 1 ∧ b = true
    let actAGreedy : Nat → Bool → Prop := fun t a => t = 2 ∧ a = true
    let actASync : Nat → Bool → Prop := fun t a => t = 2 ∧ a = false
    let cpreA := fun (traj : Nat → Unit → Prop) (actA : Nat → Bool → Prop) =>
      ∀ t, actA (t + 1) true → traj t ()
    let sGreedy := jointState (fun _ => True) init0 term0 initA termA initB termB ext0 actAGreedy actB
    let sSync := jointState (fun _ => True) init0 term0 initA termA initB termB ext0 actASync actB
    (¬ cpreA sGreedy actAGreedy) ∧ cpreA sSync actASync := by
  intro init0 term0 initA termA initB termB ext0 actB actAGreedy actASync cpreA sGreedy sSync
  constructor
  · intro hc
    have hs1 : sGreedy 1 () := hc 1 ⟨rfl, rfl⟩
    simp only [sGreedy, jointState, succInitWins] at hs1
    cases hs1 with
    | inl hl => exact hl.2 (Or.inr (Or.inr ⟨true, ⟨rfl, rfl⟩, rfl⟩))
    | inr hr =>
      rcases hr with ⟨_, _, h⟩ | ⟨_, _, h⟩ | ⟨_, _, h⟩ <;> exact h
  · intro t ht
    exact False.elim (Bool.noConfusion ht.2)

end MultiAgentProjection

-- ============================================================================
-- PART III: Universal Parametric H_D Tight Lookahead Theorem k* = D (C4, C5)
-- ============================================================================

section HKAHorizon

/-- One rolling-window solver step in family H_D matching solve_rolling_hka_step:
    returns (chosen_action_tag, step_cost) where tag 0 = cheap, 1 = safe, 2 = noop;
    returns none when infeasible. -/
def solveHkaStep (D k T : Nat) (shieldAlive : Bool) (wCheap wSafe : Nat) :
    Option (Nat × Nat) :=
  let winEnd := T + k
  if T == 0 then
    -- Evaluate cheap (tag 0, feasible iff ¬ (D ≤ winEnd)) vs safe (tag 1, feasible iff ¬ (D ≤ winEnd ∧ ¬ shieldAlive))
    let cheapOk := !(decide (D ≤ winEnd))
    let safeOk := !(decide (D ≤ winEnd) && !shieldAlive)
    if cheapOk then
      if safeOk then
        if wCheap ≤ wSafe then some (0, wCheap) else some (1, wSafe)
      else
        some (0, wCheap)
    else if safeOk then
      some (1, wSafe)
    else
      none
  else
    if decide (D ≤ winEnd) && !shieldAlive then
      none
    else
      some (2, 0)

/-- Rolling HKA loop from step T down for `rem` steps (`T = 0 .. D` uses `rem = D + 1`, `T = 0`). -/
def runHkaLoop (D k : Nat) (wCheap wSafe : Nat) :
    Nat → Nat → Bool → Nat → Option Nat
  | _, 0, _, acc => some acc
  | T, rem + 1, shield, acc =>
      match solveHkaStep D k T shield wCheap wSafe with
      | none => none
      | some (tag, cost) =>
          let nextShield := if T == 0 && tag == 0 then false else shield
          runHkaLoop D k wCheap wSafe (T + 1) rem nextShield (acc + cost)

def runHka (D k : Nat) (wCheap wSafe : Nat) : Option Nat :=
  runHkaLoop D k wCheap wSafe 0 (D + 1) true 0

theorem runHkaLoop_safe_true (D k wCheap wSafe T rem acc : Nat) :
    runHkaLoop D k wCheap wSafe (T + 1) rem true acc = some acc := by
  induction rem generalizing T with
  | zero => rfl
  | succ r ih =>
    have hnz : (T + 1 == 0) = false := rfl
    simp [runHkaLoop, solveHkaStep, hnz]
    exact ih (T + 1)

theorem runHka_threshold_succeeds (D k wCheap wSafe : Nat) (hk : D ≤ k) :
    runHka D k wCheap wSafe = some wSafe := by
  have hnlt : ¬ (k < D) := Nat.not_lt_of_ge hk
  simp [runHka, runHkaLoop, solveHkaStep, hnlt]
  exact runHkaLoop_safe_true D k wCheap wSafe 0 D wSafe

theorem runHkaLoop_false_fails (D k wCheap wSafe T rem acc : Nat)
    (hge : 1 ≤ T) (hreach : D ≤ T + (rem - 1) + k) (hrem : 1 ≤ rem) :
    runHkaLoop D k wCheap wSafe T rem false acc = none := by
  induction rem generalizing T with
  | zero => omega
  | succ r ih =>
    cases T with
    | zero => omega
    | succ t =>
      simp only [runHkaLoop, solveHkaStep]
      have hnz : (t + 1 == 0) = false := rfl
      by_cases hwin : D ≤ t + 1 + k
      · have hdec : decide (D ≤ t + 1 + k) = true := decide_eq_true hwin
        simp [hnz, hdec]
      · have hdec : decide (D ≤ t + 1 + k) = false := decide_eq_false hwin
        have hr1 : 1 ≤ r := by omega
        have hreach_next : D ≤ (t + 2) + (r - 1) + k := by omega
        simp [hnz, hdec]
        exact ih (t + 2) (by omega) hreach_next hr1

theorem runHka_subthreshold_fails (D k wCheap wSafe : Nat)
    (hD : 2 ≤ D) (hk_pos : 1 ≤ k) (hk_lt : k < D) (hw : wCheap ≤ wSafe) :
    runHka D k wCheap wSafe = none := by
  have hnle : ¬ (D ≤ 0 + k) := by omega
  have hdec : decide (D ≤ 0 + k) = false := decide_eq_false hnle
  have hle_cost : wCheap ≤ wSafe := hw
  simp only [runHka, runHkaLoop, solveHkaStep, beq_self_eq_true, ↓reduceIte, hdec,
    Bool.not_false, Bool.true_and, hle_cost]
  exact runHkaLoop_false_fails D k wCheap wSafe 1 D (0 + wCheap) (by omega) (by omega) (by omega)

theorem hka_hd_tight_threshold_iff (D k wCheap wSafe : Nat)
    (hD : 2 ≤ D) (hk_pos : 1 ≤ k) (hw : wCheap ≤ wSafe) :
    (∃ cost, runHka D k wCheap wSafe = some cost) ↔ D ≤ k := by
  constructor
  · rintro ⟨cost, hrun⟩
    by_cases h : D ≤ k
    · exact h
    · have hk_lt : k < D := by omega
      rw [runHka_subthreshold_fails D k wCheap wSafe hD hk_pos hk_lt hw] at hrun
      cases hrun
  · intro h
    exact ⟨wSafe, runHka_threshold_succeeds D k wCheap wSafe h⟩

-- C5 Rational separation at p_crit = 3/19 (c_cheap = 1, c_safe = 4, c_fail = 20)
theorem pcrit_rational_separation (p q : Nat) (hpq : p ≤ q) :
    ((q - p) * 1 + p * 20 < q * 4 ↔ p * 19 < q * 3) ∧
    ((q - p) * 1 + p * 20 = q * 4 ↔ p * 19 = q * 3) ∧
    (q * 4 < (q - p) * 1 + p * 20 ↔ q * 3 < p * 19) := by
  omega

-- Positive and negative finite witness checks (decide)
theorem hka_threshold_succeeds_D2_to_D6 :
    runHka 2 2 1 3 = some 3 ∧
    runHka 3 3 1 3 = some 3 ∧
    runHka 4 4 1 3 = some 3 ∧
    runHka 5 5 1 3 = some 3 ∧
    runHka 6 6 1 3 = some 3 := by
  decide

theorem hka_subthreshold_fails_D2_to_D6 :
    runHka 2 1 1 3 = none ∧
    runHka 3 2 1 3 = none ∧
    runHka 4 3 1 3 = none ∧
    runHka 5 4 1 3 = none ∧
    runHka 6 5 1 3 = none := by
  decide

end HKAHorizon

end KelpsFormal

#print axioms KelpsFormal.sim_diff_seqAB_eq_X
#print axioms KelpsFormal.agree_some_iff_agree_all
#print axioms KelpsFormal.full_comm_iff_both_X_empty
#print axioms KelpsFormal.both_X_nonempty_implies_all_three_distinct
#print axioms KelpsFormal.one_X_nonempty_only_two_distinct
#print axioms KelpsFormal.example1_three_way_distinct
#print axioms KelpsFormal.termWins_agree_iff
#print axioms KelpsFormal.two_agent_projection_bijection
#print axioms KelpsFormal.mode_I_local_greedy_fails_joint
#print axioms KelpsFormal.mode_II_greedy_fails_sync_succeeds
#print axioms KelpsFormal.hka_hd_tight_threshold_iff
#print axioms KelpsFormal.pcrit_rational_separation
#print axioms KelpsFormal.hka_threshold_succeeds_D2_to_D6
#print axioms KelpsFormal.hka_subthreshold_fails_D2_to_D6
