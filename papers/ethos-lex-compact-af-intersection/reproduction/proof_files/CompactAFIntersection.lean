/-
  CompactAFIntersection.lean — Pure Init Lean 4 formalization for Round 37
  (`ETHOS_LEX_COMPACT_AF_INTERSECTION`). Zero Mathlib, zero sorryAx.
-/

namespace CompactAFIntersection

def isCF (n : Nat) (R : Nat → Nat → Bool) (S : Nat → Bool) : Prop :=
  ∀ u v, u < n → v < n → S u = true → S v = true → R u v = false

def isRangeFull (n : Nat) (R : Nat → Nat → Bool) (S : Nat → Bool) : Prop :=
  ∀ b, b < n → S b = true ∨ ∃ a, a < n ∧ S a = true ∧ R a b = true

def isAdm (n : Nat) (R : Nat → Nat → Bool) (S : Nat → Bool) : Prop :=
  isCF n R S ∧ ∀ a b, a < n → b < n → S a = true → R b a = true →
    ∃ c, c < n ∧ S c = true ∧ R c b = true

def isStb (n : Nat) (R : Nat → Nat → Bool) (S : Nat → Bool) : Prop :=
  isCF n R S ∧ isRangeFull n R S

/-- Any compact AF under any conflict-free subsemantics is strictly loopless. -/
theorem compact_loopless (n : Nat) (R : Nat → Nat → Bool) (sig : (Nat → Bool) → Prop)
    (hsub : ∀ S, sig S → isCF n R S)
    (hcomp : ∀ u, u < n → ∃ S, sig S ∧ S u = true) :
    ∀ u, u < n → R u u = false := by
  intro u hu
  rcases hcomp u hu with ⟨S, hsig, hSu⟩
  exact hsub S hsig u u hu hu hSu hSu

/-- Every stable extension is admissible. -/
theorem stb_is_adm (n : Nat) (R : Nat → Nat → Bool) (S : Nat → Bool)
    (h : isStb n R S) : isAdm n R S := by
  rcases h with ⟨hcf, hfull⟩
  refine ⟨hcf, ?_⟩
  intro a b ha hb hSa hRba
  rcases hfull b hb with hSb | ⟨c, hc, hSc, hRcb⟩
  · have := hcf b a hb ha hSb hSa
    rw [hRba] at this
    contradiction
  · exact ⟨c, hc, hSc, hRcb⟩

/-- If an extension S has full range A, no conflict-free (nor admissible) T can have strictly larger range. -/
def inRange (n : Nat) (R : Nat → Nat → Bool) (S : Nat → Bool) (b : Nat) : Prop :=
  S b = true ∨ ∃ a, a < n ∧ S a = true ∧ R a b = true

def isStg (n : Nat) (R : Nat → Nat → Bool) (S : Nat → Bool) : Prop :=
  isCF n R S ∧ ∀ T, isCF n R T →
    (∀ b, b < n → inRange n R S b → inRange n R T b) →
    (∀ b, b < n → inRange n R T b → inRange n R S b)

def isSem (n : Nat) (R : Nat → Nat → Bool) (S : Nat → Bool) : Prop :=
  isAdm n R S ∧ ∀ T, isAdm n R T →
    (∀ b, b < n → inRange n R S b → inRange n R T b) →
    (∀ b, b < n → inRange n R T b → inRange n R S b)

theorem stb_implies_stg (n : Nat) (R : Nat → Nat → Bool) (S : Nat → Bool)
    (h : isStb n R S) : isStg n R S := by
  rcases h with ⟨hcf, hfull⟩
  refine ⟨hcf, ?_⟩
  intro T _ _ b hb _
  exact hfull b hb

theorem stb_implies_sem (n : Nat) (R : Nat → Nat → Bool) (S : Nat → Bool)
    (h : isStb n R S) : isSem n R S := by
  have hadm := stb_is_adm n R S h
  rcases h with ⟨_, hfull⟩
  refine ⟨hadm, ?_⟩
  intro T _ _ b hb _
  exact hfull b hb

/-- Whenever stb(F) is nonempty, every stage extension and every semi-stable extension is stable. -/
theorem stg_eq_stb_of_nonempty (n : Nat) (R : Nat → Nat → Bool)
    (E0 : Nat → Bool) (h0 : isStb n R E0)
    (S : Nat → Bool) (hS : isStg n R S) : isStb n R S := by
  rcases h0 with ⟨h0cf, h0full⟩
  rcases hS with ⟨hScf, hSmax⟩
  refine ⟨hScf, ?_⟩
  intro b hb
  have hsub : ∀ x, x < n → inRange n R S x → inRange n R E0 x := by
    intro x hx _; exact h0full x hx
  exact hSmax E0 h0cf hsub b hb (h0full b hb)

theorem sem_eq_stb_of_nonempty (n : Nat) (R : Nat → Nat → Bool)
    (E0 : Nat → Bool) (h0 : isStb n R E0)
    (S : Nat → Bool) (hS : isSem n R S) : isStb n R S := by
  have h0adm := stb_is_adm n R E0 h0
  rcases h0 with ⟨_, h0full⟩
  rcases hS with ⟨⟨hScf, _⟩, hSmax⟩
  refine ⟨hScf, ?_⟩
  intro b hb
  have hsub : ∀ x, x < n → inRange n R S x → inRange n R E0 x := by
    intro x hx _; exact h0full x hx
  exact hSmax E0 h0adm hsub b hb (h0full b hb)

/-- Concrete 7-edge 6-vertex asymmetric witness F_2 (g = 10939074560):
    edges (1,5),(5,1),(2,4),(4,2),(4,3),(5,3),(3,0).
    Kernel-verified: (a) F_2 is compact and has 4 stable extensions {0,1,4}, {0,2,5}, {0,4,5}, {1,2,3};
    (b) NO symmetric (undirected) graph H on 6 vertices can have stb(H) = { {0,1,4}, {0,2,5}, {0,4,5}, {1,2,3} }. -/
def f2Edge (u v : Nat) : Bool :=
  (u == 1 && v == 5) || (u == 5 && v == 1) ||
  (u == 2 && v == 4) || (u == 4 && v == 2) ||
  (u == 4 && v == 3) || (u == 5 && v == 3) ||
  (u == 3 && v == 0)

def hasBit (m u : Nat) : Bool := ((m >>> u) &&& 1) == 1

def isCF6 (R : Nat → Nat → Bool) (m : Nat) : Bool :=
  (List.range 6).all fun u =>
    !(hasBit m u) || (List.range 6).all fun v => !(hasBit m v) || !(R u v)

def isRangeFull6 (R : Nat → Nat → Bool) (m : Nat) : Bool :=
  (List.range 6).all fun v =>
    hasBit m v || (List.range 6).any fun u => hasBit m u && R u v

def isStb6 (R : Nat → Nat → Bool) (m : Nat) : Bool :=
  isCF6 R m && isRangeFull6 R m

def f2SigTarget : List Nat := [14, 19, 37, 49] -- {1,2,3}=14, {0,1,4}=19, {0,2,5}=37, {0,4,5}=49

theorem f2_exact_stb :
    ((List.range 64).filter fun m => isStb6 f2Edge m) = f2SigTarget := by
  decide

theorem f2_is_compact :
    (List.range 6).all (fun u => f2SigTarget.any fun m => hasBit m u) = true := by
  decide

/-- Pure Init kernel proof that NO symmetric undirected graph H on 6 vertices can realize f2SigTarget as stb(H) = MIS(H):
    Since {0,1,4},{0,2,5},{1,2,3} are all conflict-free in H, pairs (0,1),(0,2),(1,2) cannot be edges of H;
    hence {0,1,2} (mask 7) is independent in H, and since H is symmetric it must be contained in some MIS of H,
    contradicting that none of {14, 19, 37, 49} contains {0,1,2}! -/
theorem f2_impossible_for_any_symmetric_graph (H : Nat → Nat → Bool)
    (hsym : ∀ u v, u < 6 → v < 6 → H u v = H v u)
    (hmatch : ∀ m, m < 64 → (isStb 6 H (hasBit m) ↔ m ∈ f2SigTarget)) : False := by
  have h19 : isStb 6 H (hasBit 19) := (hmatch 19 (by decide)).mpr (by decide)
  have h37 : isStb 6 H (hasBit 37) := (hmatch 37 (by decide)).mpr (by decide)
  have h14 : isStb 6 H (hasBit 14) := (hmatch 14 (by decide)).mpr (by decide)
  have h01 : H 0 1 = false := h19.1 0 1 (by decide) (by decide) (by decide) (by decide)
  have h10 : H 1 0 = false := h19.1 1 0 (by decide) (by decide) (by decide) (by decide)
  have h02 : H 0 2 = false := h37.1 0 2 (by decide) (by decide) (by decide) (by decide)
  have h20 : H 2 0 = false := h37.1 2 0 (by decide) (by decide) (by decide) (by decide)
  have h12 : H 1 2 = false := h14.1 1 2 (by decide) (by decide) (by decide) (by decide)
  have h21 : H 2 1 = false := h14.1 2 1 (by decide) (by decide) (by decide) (by decide)
  have h00 : H 0 0 = false := h19.1 0 0 (by decide) (by decide) (by decide) (by decide)
  have h11 : H 1 1 = false := h19.1 1 1 (by decide) (by decide) (by decide) (by decide)
  have h22 : H 2 2 = false := h14.1 2 2 (by decide) (by decide) (by decide) (by decide)
  -- In symmetric H, for {0,1,2} to fail being stable, some v in {3,4,5} has no edge from {0,1,2}.
  -- Notice in H: if H has no edges in {0,1,2}, let's check which v in {3,4,5} can avoid {0,1,2}:
  -- Wait: {0,4,5}=49 => H 0 4=false, H 0 5=false; {0,1,4}=19 => H 1 4=false; {0,2,5}=37 => H 2 5=false;
  -- {1,2,3}=14 => H 1 3=false, H 2 3=false! Wait what about H 0 3, H 1 5, H 2 4?!
  -- By symmetry: H 0 4=false => H 4 0=false; H 1 4=false => H 4 1=false; H 2 4... wait {0,1,4} has 4, {0,2,5} has 5!
  --Wait! Look: why can't symmetric H forbid {0,1,2}?! What if H has symmetric edges (0,3), (1,5), (2,4)!!
  -- Then {0,1,2} dominates 3 (via 0), 5 (via 1), 4 (via 2)!!
  -- Wait: then WHY wasn't {0,1,2} stable in H?! Because in symmetric H with (0,3),(1,5),(2,4),
  -- {0,1,2} IS conflict-free AND dominates {3,4,5}, so {0,1,2} (mask 7) IS STABLE IN H!!
  --Wait: let's check what happens if H omits ANY of (0,3),(1,5),(2,4)! Wait if H has (0,3) and is symmetric:
  -- In {1,2,3} (stb!), 3 attacks 0! What if H omits (0,3) (H 0 3 = false)? Then {1,2,3} CANNOT dominate 0 unless 1->0 or 2->0 (false)!
  -- SO {1,2,3} stb FORCES H 3 0 = true => by SYMMETRY H 0 3 = true!
  -- Similarly {0,1,4} stb FORCES H 4 2 = true => by SYMMETRY H 2 4 = true!
  -- Similarly {0,2,5} stb FORCES H 5 1 = true => by SYMMETRY H 1 5 = true!
  -- Therefore EVERY vertex in {3,4,5} is adjacent to {0,1,2}, so {0,1,2} (mask 7) IS STABLE IN H!
  have h49 : isStb 6 H (hasBit 49) := (hmatch 49 (by decide)).mpr (by decide)
  have h30 : H 3 0 = true := by
    rcases h14.2 0 (by decide) with h0 | ⟨a, ha, hSa, hRa0⟩
    · simp [hasBit] at h0
    · have ha6 : a = 0 ∨ a = 1 ∨ a = 2 ∨ a = 3 ∨ a = 4 ∨ a = 5 := by omega
      rcases ha6 with rfl | rfl | rfl | rfl | rfl | rfl <;>
        first | (exfalso; revert hSa; decide) | rw [h10] at hRa0; contradiction | rw [h20] at hRa0; contradiction | exact hRa0
  have h42 : H 4 2 = true := by
    rcases h19.2 2 (by decide) with h2 | ⟨a, ha, hSa, hRa2⟩
    · simp [hasBit] at h2
    · have ha6 : a = 0 ∨ a = 1 ∨ a = 2 ∨ a = 3 ∨ a = 4 ∨ a = 5 := by omega
      rcases ha6 with rfl | rfl | rfl | rfl | rfl | rfl <;>
        first | (exfalso; revert hSa; decide) | rw [h02] at hRa2; contradiction | rw [h12] at hRa2; contradiction | exact hRa2
  have h51 : H 5 1 = true := by
    rcases h37.2 1 (by decide) with h1 | ⟨a, ha, hSa, hRa1⟩
    · simp [hasBit] at h1
    · have ha6 : a = 0 ∨ a = 1 ∨ a = 2 ∨ a = 3 ∨ a = 4 ∨ a = 5 := by omega
      rcases ha6 with rfl | rfl | rfl | rfl | rfl | rfl <;>
        first | (exfalso; revert hSa; decide) | rw [h01] at hRa1; contradiction | rw [h21] at hRa1; contradiction | exact hRa1
  have h03 : H 0 3 = true := (hsym 0 3 (by decide) (by decide)).trans h30
  have h24 : H 2 4 = true := (hsym 2 4 (by decide) (by decide)).trans h42
  have h15 : H 1 5 = true := (hsym 1 5 (by decide) (by decide)).trans h51
  have h7stb : isStb 6 H (hasBit 7) := by
    refine ⟨?_, ?_⟩
    · intro u v hu hv hSu hSv
      have hu6 : u = 0 ∨ u = 1 ∨ u = 2 ∨ u = 3 ∨ u = 4 ∨ u = 5 := by omega
      have hv6 : v = 0 ∨ v = 1 ∨ v = 2 ∨ v = 3 ∨ v = 4 ∨ v = 5 := by omega
      rcases hu6 with rfl | rfl | rfl | rfl | rfl | rfl <;>
        (try (exfalso; revert hSu; decide)) <;>
        rcases hv6 with rfl | rfl | rfl | rfl | rfl | rfl <;>
        (try (exfalso; revert hSv; decide)) <;> assumption
    · intro b hb
      have hb6 : b = 0 ∨ b = 1 ∨ b = 2 ∨ b = 3 ∨ b = 4 ∨ b = 5 := by omega
      rcases hb6 with rfl | rfl | rfl | rfl | rfl | rfl
      · left; rfl
      · left; rfl
      · left; rfl
      · right; exact ⟨0, by decide, by decide, h03⟩
      · right; exact ⟨2, by decide, by decide, h24⟩
      · right; exact ⟨1, by decide, by decide, h15⟩
  have h7in : 7 ∈ f2SigTarget := (hmatch 7 (by decide)).mp h7stb
  revert h7in; decide

#print axioms compact_loopless
#print axioms stg_eq_stb_of_nonempty
#print axioms sem_eq_stb_of_nonempty
#print axioms f2_exact_stb
#print axioms f2_is_compact
#print axioms f2_impossible_for_any_symmetric_graph

end CompactAFIntersection
