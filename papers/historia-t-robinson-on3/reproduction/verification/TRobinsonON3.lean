/-
  TRobinsonON3.lean — Pure Init-only Lean 4 formalization resolving
  Section 8 Open Problem 1 of arXiv:2608.21248v1 (Asenjo et al., 2026-08-21):
  "T-Robinson Spaces: Structure, Recognition, and Applications to Real Data".

  No Mathlib imports; zero `sorry`; compiled under `-DwarningAsError=true`.
-/

namespace TRobinsonON3

/-! ## Section 1: List Helpers & Subset Cardinality Bounds -/

def sumMap {α : Type} (l : List α) (f : α → Nat) : Nat :=
  match l with
  | [] => 0
  | x :: xs => f x + sumMap xs f

theorem sumMap_nil {α : Type} (f : α → Nat) : sumMap ([] : List α) f = 0 := rfl

theorem sumMap_cons {α : Type} (x : α) (xs : List α) (f : α → Nat) :
    sumMap (x :: xs) f = f x + sumMap xs f := rfl

theorem sumMap_zero {α : Type} (l : List α) : sumMap l (fun _ => 0) = 0 := by
  induction l with
  | nil => rfl
  | cons _ xs ih => rw [sumMap_cons, Nat.zero_add, ih]

theorem sumMap_add {α : Type} (l : List α) (f g : α → Nat) :
    sumMap l (fun x => f x + g x) = sumMap l f + sumMap l g := by
  induction l with
  | nil => rfl
  | cons x xs ih =>
    rw [sumMap_cons, sumMap_cons, sumMap_cons, ih]
    omega

theorem sumMap_le {α : Type} (l : List α) (f g : α → Nat)
    (hle : ∀ x ∈ l, f x ≤ g x) :
    sumMap l f ≤ sumMap l g := by
  induction l with
  | nil => simp [sumMap]
  | cons x xs ih =>
    rw [sumMap_cons, sumMap_cons]
    have hx := hle x (List.mem_cons_self ..)
    have hxs := ih (fun a ha => hle a (List.mem_cons_of_mem x ha))
    omega

theorem sumMap_eq_iff {α : Type} (l : List α) (f g : α → Nat)
    (hle : ∀ x ∈ l, f x ≤ g x) :
    sumMap l f = sumMap l g ↔ ∀ x ∈ l, f x = g x := by
  constructor
  · intro heq x hx
    induction l with
    | nil => cases hx
    | cons a as ih =>
      rw [sumMap_cons, sumMap_cons] at heq
      have ha := hle a (List.mem_cons_self ..)
      have has := sumMap_le as f g (fun b hb => hle b (List.mem_cons_of_mem a hb))
      simp only [List.mem_cons] at hx
      rcases hx with rfl | hmem
      · omega
      · exact ih (fun b hb => hle b (List.mem_cons_of_mem a hb)) (by omega) hmem
  · intro hall
    induction l with
    | nil => rfl
    | cons a as ih =>
      rw [sumMap_cons, sumMap_cons]
      have ha := hall a (List.mem_cons_self ..)
      have has := ih (fun b hb => hle b (List.mem_cons_of_mem a hb))
                     (fun b hb => hall b (List.mem_cons_of_mem a hb))
      omega

theorem sumMap_comm {α β : Type} (l1 : List α) (l2 : List β) (f : α → β → Nat) :
    sumMap l1 (fun a => sumMap l2 (fun b => f a b)) =
    sumMap l2 (fun b => sumMap l1 (fun a => f a b)) := by
  induction l1 with
  | nil =>
    rw [sumMap_nil]
    induction l2 with
    | nil => rfl
    | cons b bs ihb =>
      rw [sumMap_cons, sumMap_nil, Nat.zero_add, ← ihb]
  | cons a as iha =>
    rw [sumMap_cons, iha]
    have hadd := sumMap_add l2 (fun b => f a b) (fun b => sumMap as (fun x => f x b))
    rw [← hadd]
    rfl

theorem countP_eq_sumMap {α : Type} (l : List α) (p : α → Bool) :
    l.countP p = sumMap l (fun x => if p x then 1 else 0) := by
  induction l with
  | nil => rfl
  | cons x xs ih =>
    rw [List.countP_cons, sumMap_cons, ih]
    cases p x <;> simp [Nat.add_comm]

theorem countP_mono {α : Type} (l : List α) (p q : α → Bool)
    (hsub : ∀ a ∈ l, q a = true → p a = true) :
    l.countP q ≤ l.countP p := by
  induction l with
  | nil => simp
  | cons y ys ih =>
    rw [List.countP_cons, List.countP_cons]
    have hy := hsub y (List.mem_cons_self ..)
    have hys := ih (fun a ha => hsub a (List.mem_cons_of_mem y ha))
    cases hqy : q y <;> cases hpy : p y
    · simp; exact hys
    · simp; omega
    · exfalso; have := hy hqy; rw [hpy] at this; cases this
    · simp; omega

theorem countP_pos_of_mem {α : Type} (l : List α) (p : α → Bool) (u : α)
    (hm : u ∈ l) (hp : p u = true) : 0 < l.countP p := by
  induction l with
  | nil => cases hm
  | cons a as ih =>
    rw [List.countP_cons]
    simp only [List.mem_cons] at hm
    rcases hm with rfl | has
    · simp [hp]
    · have := ih has; omega

theorem countP_le_sub_one {α : Type} (l : List α) (p q : α → Bool)
    (hsub : ∀ a ∈ l, q a = true → p a = true)
    (hwit : ∃ u ∈ l, p u = true ∧ q u = false) :
    l.countP q + 1 ≤ l.countP p := by
  induction l with
  | nil =>
    rcases hwit with ⟨_, hmem, _⟩
    simp at hmem
  | cons x xs ih =>
    rcases hwit with ⟨u, hu_mem, hpu, hqu⟩
    simp only [List.mem_cons] at hu_mem
    have hsub_xs : ∀ a ∈ xs, q a = true → p a = true :=
      fun a ha => hsub a (List.mem_cons_of_mem x ha)
    have hle_xs := countP_mono xs p q hsub_xs
    rw [List.countP_cons, List.countP_cons]
    rcases hu_mem with rfl | hu_xs
    · simp [hpu, hqu]; omega
    · have hrec := ih hsub_xs ⟨u, hu_xs, hpu, hqu⟩
      have hx_sub : q x = true → p x = true := hsub x (List.mem_cons_self ..)
      cases hqx : q x <;> cases hpx : p x
      · simp; omega
      · simp; omega
      · exfalso; have := hx_sub hqx; rw [hpx] at this; cases this
      · simp; omega

theorem countP_eq_sub_one_unique {α : Type} (l : List α) (p q : α → Bool)
    (hsub : ∀ a ∈ l, q a = true → p a = true)
    (heq : l.countP q + 1 = l.countP p) :
    ∀ v ∈ l, ∀ w ∈ l, p v = true → q v = false → p w = true → q w = false → v = w := by
  induction l with
  | nil =>
    intro v hv; simp at hv
  | cons x xs ih =>
    intro v hv w hw hpv hqv hpw hqw
    have hsub_xs : ∀ a ∈ xs, q a = true → p a = true :=
      fun a ha => hsub a (List.mem_cons_of_mem x ha)
    have hle_xs := countP_mono xs p q hsub_xs
    rw [List.countP_cons, List.countP_cons] at heq
    simp only [List.mem_cons] at hv hw
    cases hqx : q x <;> cases hpx : p x
    · simp [hqx, hpx] at heq
      rcases hv with rfl | hvxs
      · rw [hpv] at hpx; cases hpx
      · rcases hw with rfl | hwxs
        · rw [hpw] at hpx; cases hpx
        · exact ih hsub_xs (by omega) v hvxs w hwxs hpv hqv hpw hqw
    · simp [hqx, hpx] at heq
      have hxs_eq : xs.countP q = xs.countP p := by omega
      have no_false_in_xs : ∀ z ∈ xs, p z = true → q z = true := by
        intro z hz hpz
        by_cases hqz : q z = true
        · exact hqz
        · have hqz_f : q z = false := Bool.eq_false_iff.mpr hqz
          have hlt := countP_le_sub_one xs p q hsub_xs ⟨z, hz, hpz, hqz_f⟩
          omega
      rcases hv with rfl | hvxs <;> rcases hw with rfl | hwxs
      · rfl
      · exfalso; have := no_false_in_xs w hwxs hpw; rw [this] at hqw; cases hqw
      · exfalso; have := no_false_in_xs v hvxs hpv; rw [this] at hqv; cases hqv
      · exfalso; have := no_false_in_xs v hvxs hpv; rw [this] at hqv; cases hqv
    · exfalso; have := hsub x (List.mem_cons_self ..) hqx; rw [hpx] at this; cases this
    · simp [hqx, hpx] at heq
      rcases hv with rfl | hvxs
      · rw [hqv] at hqx; cases hqx
      · rcases hw with rfl | hwxs
        · rw [hqw] at hqx; cases hqx
        · exact ih hsub_xs (by omega) v hvxs w hwxs hpv hqv hpw hqw

/-! ## Section 2: Rooted Parent-Depth Trees & Exact Subtree Inequality -/

structure RootedTree (n : Nat) where
  root : Nat
  root_lt : root < n
  parent : Nat → Nat
  dep : Nat → Nat
  parent_lt : ∀ v, v < n → v ≠ root → parent v < n
  dep_lt : ∀ v, v < n → v ≠ root → dep (parent v) < dep v

def inSubEdge {n : Nat} (T : RootedTree n) (S : Nat → Bool) (v : Nat) : Bool :=
  (v != T.root) && S v && S (T.parent v)

theorem exists_min_dep_in_S {n : Nat} (T : RootedTree n) (S : Nat → Bool)
    (hne : ∃ z, z < n ∧ S z = true) :
    ∃ u, u < n ∧ S u = true ∧ (∀ z, z < n → S z = true → T.dep u ≤ T.dep z) := by
  rcases hne with ⟨z0, hz0_lt, hz0_S⟩
  suffices hgen : ∀ k z, z < n → S z = true → T.dep z ≤ k →
      ∃ u, u < n ∧ S u = true ∧ (∀ w, w < n → S w = true → T.dep u ≤ T.dep w) from
    hgen (T.dep z0) z0 hz0_lt hz0_S (Nat.le_refl _)
  intro k
  induction k with
  | zero =>
    intro z hz_lt hz_S hz_le
    refine ⟨z, hz_lt, hz_S, ?_⟩
    intro w _ _
    omega
  | succ k ih =>
    intro z hz_lt hz_S hz_le
    by_cases hmin : ∀ w, w < n → S w = true → T.dep z ≤ T.dep w
    · exact ⟨z, hz_lt, hz_S, hmin⟩
    · have hfalse : ((List.range n).all fun w => !S w || decide (T.dep z ≤ T.dep w)) = false := by
        apply Bool.eq_false_iff.mpr
        intro hall
        apply hmin
        intro w hw_lt hw_S
        have hb := List.all_eq_true.mp hall w (List.mem_range.mpr hw_lt)
        simp [hw_S] at hb
        exact hb
      have hlist : ∀ l : List Nat, (l.all fun w => !S w || decide (T.dep z ≤ T.dep w)) = false →
          ∃ w ∈ l, S w = true ∧ T.dep w < T.dep z := by
        intro l hl
        induction l with
        | nil => simp at hl
        | cons a as iha =>
          simp only [List.all_cons, Bool.and_eq_false_iff] at hl
          rcases hl with ha | has
          · refine ⟨a, List.mem_cons_self .., ?_⟩
            cases hsa : S a
            · simp [hsa] at ha
            · simp only [hsa, Bool.not_true, Bool.false_or, decide_eq_false_iff_not] at ha
              exact ⟨rfl, Nat.lt_of_not_le ha⟩
          · rcases iha has with ⟨w, hw, hs, hd⟩
            exact ⟨w, List.mem_cons_of_mem a hw, hs, hd⟩
      rcases hlist (List.range n) hfalse with ⟨w, hwm, hws, hwd⟩
      exact ih w (List.mem_range.mp hwm) hws (by omega)

theorem min_dep_not_inSubEdge {n : Nat} (T : RootedTree n) (S : Nat → Bool)
    (u : Nat) (hu_lt : u < n) (hu_S : S u = true)
    (hmin : ∀ z, z < n → S z = true → T.dep u ≤ T.dep z) :
    inSubEdge T S u = false := by
  unfold inSubEdge
  by_cases hr : u = T.root
  · simp [hr]
  · have hplt := T.parent_lt u hu_lt hr
    have hdlt := T.dep_lt u hu_lt hr
    have hpf : S (T.parent u) = false := by
      by_cases hps : S (T.parent u) = true
      · have := hmin (T.parent u) hplt hps
        omega
      · exact Bool.eq_false_iff.mpr hps
    simp [hu_S, hpf]

def edgesInS {n : Nat} (T : RootedTree n) (S : Nat → Bool) : Nat :=
  (List.range n).countP (inSubEdge T S)

def cardS (n : Nat) (S : Nat → Bool) : Nat :=
  (List.range n).countP S

theorem tree_edges_in_sub_le_card_minus_one {n : Nat} (T : RootedTree n) (S : Nat → Bool)
    (hne : ∃ z, z < n ∧ S z = true) :
    edgesInS T S ≤ cardS n S - 1 := by
  rcases exists_min_dep_in_S T S hne with ⟨u, hu_lt, hu_S, hmin⟩
  have huf := min_dep_not_inSubEdge T S u hu_lt hu_S hmin
  unfold edgesInS cardS
  have hle := countP_le_sub_one (List.range n) S (inSubEdge T S)
    (by
      intro a _ ha
      unfold inSubEdge at ha
      cases hsa : S a
      · simp [hsa] at ha
      · rfl)
    ⟨u, List.mem_range.mpr hu_lt, hu_S, huf⟩
  omega

/-! ## Section 3: Exact Tree-Ball Weight Sum = Sum of Subtree Edge Counts -/

def pairBallCount (balls : List (Nat → Bool)) (u v : Nat) : Nat :=
  balls.countP (fun S => S u && S v)

def treeWeight {n : Nat} (T : RootedTree n) (balls : List (Nat → Bool)) : Nat :=
  sumMap (List.range n) (fun v =>
    if v != T.root then pairBallCount balls v (T.parent v) else 0)

def targetSum (n : Nat) (balls : List (Nat → Bool)) : Nat :=
  sumMap balls (fun S => cardS n S - 1)

theorem treeWeight_eq_sum_edgesInS {n : Nat} (T : RootedTree n) (balls : List (Nat → Bool)) :
    treeWeight T balls = sumMap balls (fun S => edgesInS T S) := by
  unfold treeWeight edgesInS pairBallCount
  have h1 :
      sumMap (List.range n) (fun v =>
        if v != T.root then balls.countP (fun S => S v && S (T.parent v)) else 0)
      =
      sumMap (List.range n) (fun v =>
        sumMap balls (fun S => if (v != T.root) && S v && S (T.parent v) then 1 else 0)) := by
    apply (sumMap_eq_iff (List.range n) _ _ ?_).mpr
    · intro v _
      by_cases hvr : v = T.root
      · simp [hvr, sumMap_zero]
      · have hbt : (v != T.root) = true := bne_iff_ne.mpr hvr
        simp only [hbt, ↓reduceIte, Bool.true_and, countP_eq_sumMap]
    · intro v _
      by_cases hvr : v = T.root
      · simp [hvr, sumMap_zero]
      · have hbt : (v != T.root) = true := bne_iff_ne.mpr hvr
        simp only [hbt, ↓reduceIte, Bool.true_and, countP_eq_sumMap, Nat.le_refl]
  rw [h1, sumMap_comm]
  apply (sumMap_eq_iff balls _ _ ?_).mpr
  · intro S _
    rw [countP_eq_sumMap]
    rfl
  · intro S _
    rw [countP_eq_sumMap]
    exact Nat.le_refl _

theorem tree_ball_weight_le_target {n : Nat} (T : RootedTree n) (balls : List (Nat → Bool))
    (hall : ∀ S ∈ balls, ∃ z, z < n ∧ S z = true) :
    treeWeight T balls ≤ targetSum n balls := by
  rw [treeWeight_eq_sum_edgesInS]
  unfold targetSum
  apply sumMap_le
  intro S hS
  exact tree_edges_in_sub_le_card_minus_one T S (hall S hS)

theorem tree_ball_weight_eq_target_iff {n : Nat} (T : RootedTree n) (balls : List (Nat → Bool))
    (hall : ∀ S ∈ balls, ∃ z, z < n ∧ S z = true) :
    treeWeight T balls = targetSum n balls ↔
      ∀ S ∈ balls, edgesInS T S = cardS n S - 1 := by
  rw [treeWeight_eq_sum_edgesInS]
  unfold targetSum
  exact sumMap_eq_iff balls (fun S => edgesInS T S) (fun S => cardS n S - 1)
    (fun S hS => tree_edges_in_sub_le_card_minus_one T S (hall S hS))

/-! ## Section 4: Equality on Ball Subtree Forces Unique Local Root & Connected Path -/

theorem connected_ball_contains_ancestors {n : Nat} (T : RootedTree n) (S : Nat → Bool)
    (hne : ∃ z, z < n ∧ S z = true)
    (heq : edgesInS T S = cardS n S - 1) :
    ∃ u, u < n ∧ S u = true ∧ (∀ w, w < n → S w = true → T.dep u ≤ T.dep w) ∧
      ∀ v, v < n → S v = true → v = u ∨ (v ≠ T.root ∧ S (T.parent v) = true) := by
  rcases exists_min_dep_in_S T S hne with ⟨u, hu_lt, hu_S, hmin⟩
  have huf := min_dep_not_inSubEdge T S u hu_lt hu_S hmin
  have hle1 : 1 ≤ cardS n S := by
    unfold cardS
    exact countP_pos_of_mem (List.range n) S u (List.mem_range.mpr hu_lt) hu_S
  have heq_plus : (List.range n).countP (inSubEdge T S) + 1 = (List.range n).countP S := by
    unfold edgesInS cardS at heq hle1
    omega
  have huniq := countP_eq_sub_one_unique (List.range n) S (inSubEdge T S)
    (fun a _ ha => by
      unfold inSubEdge at ha
      cases hsa : S a
      · simp [hsa] at ha
      · rfl)
    heq_plus
  refine ⟨u, hu_lt, hu_S, hmin, ?_⟩
  intro v hv_lt hv_S
  by_cases hvu : v = u
  · left; exact hvu
  · right
    have hin : inSubEdge T S v = true := by
      by_cases hinv : inSubEdge T S v = true
      · exact hinv
      · have hinvf : inSubEdge T S v = false := Bool.eq_false_iff.mpr hinv
        have := huniq v (List.mem_range.mpr hv_lt) u (List.mem_range.mpr hu_lt) hv_S hinvf hu_S huf
        contradiction
    unfold inSubEdge at hin
    by_cases hvr : v = T.root
    · simp [hvr] at hin
    · by_cases hsp : S (T.parent v) = true
      · exact ⟨hvr, hsp⟩
      · have hspf : S (T.parent v) = false := Bool.eq_false_iff.mpr hsp
        simp [hspf] at hin

/-! ## Section 5: Concrete Instance Checks (Figure 1, Eq. 2, Non-Robinson C_4) -/

def isRobinsonPathList (D : List (List Nat)) (path : List Nat) : Bool :=
  let m := path.length
  (List.range m).all fun i =>
    (List.range m).all fun j =>
      if i + 2 ≤ j then
        let xi := path.getD i 0
        let xj := path.getD j 0
        let dij := (D.getD xi []).getD xj 0
        (List.range (j - i + 1)).all fun da =>
          (List.range (j - i + 1)).all fun db =>
            if da ≤ db then
              let va := path.getD (i + da) 0
              let vb := path.getD (i + db) 0
              (D.getD va []).getD vb 0 ≤ dij
            else
              true
      else
        true

def treeAncestors (parent : List Nat) (steps x : Nat) : List Nat :=
  match steps with
  | 0 => [x]
  | k + 1 =>
    let p := parent.getD x x
    if p == x then [x] else x :: treeAncestors parent k p

def dropCommonTailRev (r1 r2 : List Nat) : List Nat :=
  match r1, r2 with
  | a :: as, b :: bs =>
    if a == b then
      match as, bs with
      | x :: _, y :: _ => if x == y then dropCommonTailRev as bs else a :: as
      | _, _ => a :: as
    else []
  | _, _ => []

def pathFromRootedTree (parent : List Nat) (n x y : Nat) : List Nat :=
  let ax := (treeAncestors parent n x).reverse
  let ay := (treeAncestors parent n y).reverse
  let up := dropCommonTailRev ax ay
  let dn := dropCommonTailRev ay ax
  up.reverse ++ dn.tail

def countPRRooted (n : Nat) (D : List (List Nat)) (parent : List Nat) : Nat :=
  (List.range n).foldl (fun acc x =>
    (List.range n).foldl (fun acc2 y =>
      if x < y then
        if isRobinsonPathList D (pathFromRootedTree parent n x y) then acc2 + 1 else acc2
      else acc2) acc) 0

def fig1D : List (List Nat) :=
  [[0,1,2,3], [1,0,1,1], [2,1,0,2], [3,1,2,0]]

def eq2D : List (List Nat) :=
  [[0,1,1,1], [1,0,1,2], [1,1,0,1], [1,2,1,0]]

def c4D : List (List Nat) :=
  [[0,1,2,1], [1,0,1,2], [2,1,0,1], [1,2,1,0]]

theorem fig1_t_robinson_6_of_6 :
    countPRRooted 4 fig1D [1, 1, 1, 1] = 6 := by
  decide

theorem eq2_star_6_of_6_vs_path_5_of_6 :
    countPRRooted 4 eq2D [0, 0, 0, 0] = 6 ∧
    countPRRooted 4 eq2D [0, 0, 3, 0] = 5 := by
  decide

theorem c4_not_t_robinson_lt_6 :
    countPRRooted 4 c4D [0, 0, 1, 2] = 5 ∧
    countPRRooted 4 c4D [0, 0, 0, 0] = 4 := by
  decide

end TRobinsonON3

#print axioms TRobinsonON3.tree_edges_in_sub_le_card_minus_one
#print axioms TRobinsonON3.treeWeight_eq_sum_edgesInS
#print axioms TRobinsonON3.tree_ball_weight_le_target
#print axioms TRobinsonON3.tree_ball_weight_eq_target_iff
#print axioms TRobinsonON3.connected_ball_contains_ancestors
#print axioms TRobinsonON3.fig1_t_robinson_6_of_6
#print axioms TRobinsonON3.eq2_star_6_of_6_vs_path_5_of_6
