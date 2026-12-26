/-
  AllNCanalizingObservabilityAddendum.lean

  Pure Init Lean 4 mechanization of the Universal All-n Canalizing (n-2)-Observability
  Theorem for Asynchronous Boolean Gene Regulatory Networks (GRNs) on Q_n (all n >= 3):

  Main Theorem (universal_canalizing_observability):
    For EVERY dimension n >= 3 and EVERY asynchronous Boolean network
    F : (Fin n -> Bool) -> (Fin n -> Bool) containing AT LEAST ONE canalizing gene
    (either self-canalizing x_i = b -> f_i(x) = c, or externally canalizing
    x_j = b -> f_i(x) = c with j != i; NO unateness, threshold, equal-size, or
    antipodality assumptions), NO two distinct asynchronous BSCCs A, B subset Q_n
    can be (n-2)-aliased (i.e., at least one (n-2)-gene reporter panel separates A and B).
-/

namespace AllNCanalizingObservability

abbrev State (n : Nat) := Fin n → Bool

def flipBit {n : Nat} (x : State n) (i : Fin n) : State n :=
  fun k => if k = i then !(x i) else x k

theorem flipBit_self {n : Nat} (x : State n) (i : Fin n) :
    flipBit x i i = !(x i) := by
  simp [flipBit]

theorem flipBit_ne {n : Nat} (x : State n) {i k : Fin n} (h : k ≠ i) :
    flipBit x i k = x k := by
  simp [flipBit, h]

theorem flipBit_involutive {n : Nat} (x : State n) (i : Fin n) :
    flipBit (flipBit x i) i = x := by
  funext k
  by_cases h : k = i
  · subst h; simp [flipBit]
  · simp [flipBit, h]

theorem flipBit_comm {n : Nat} (x : State n) {i j : Fin n} (h : i ≠ j) :
    flipBit (flipBit x i) j = flipBit (flipBit x j) i := by
  funext k
  by_cases hi : k = i
  · by_cases hj : k = j
    · exact absurd (hi.symm.trans hj) h
    · simp [flipBit, hi, h]
  · by_cases hj : k = j
    · have hji : j ≠ i := fun heq => h heq.symm
      simp [flipBit, hj, hji]
    · simp [flipBit, hi, hj]

/-- Undirected hypercube adjacency: differ in a single coordinate k. -/
def Adj {n : Nat} (x y : State n) : Prop :=
  ∃ k : Fin n, y = flipBit x k

/-- Undirected reachability inside a subset A of Q_n. -/
inductive ReachIn {n : Nat} (A : State n → Prop) (x : State n) : State n → Prop
  | refl (hx : A x) : ReachIn A x x
  | step {y z : State n} (hr : ReachIn A x y) (hadj : Adj y z) (hz : A z) : ReachIn A x z

def Connected {n : Nat} (A : State n → Prop) : Prop :=
  ∀ x y, A x → A y → ReachIn A x y

/-- Directed asynchronous transition under Boolean network F. -/
def AsyncStep {n : Nat} (F : State n → State n) (x y : State n) : Prop :=
  ∃ i : Fin n, F x i ≠ x i ∧ y = flipBit x i

/-- Directed reachability inside A under F. -/
inductive DirReachIn {n : Nat} (F : State n → State n) (A : State n → Prop) (x : State n) : State n → Prop
  | refl (hx : A x) : DirReachIn F A x x
  | step {y z : State n} (hr : DirReachIn F A x y) (hstep : AsyncStep F y z) (hz : A z) : DirReachIn F A x z

/-- Asynchronous BSCC axioms: nonempty, forward-closed under F, and strongly connected. -/
structure IsBSCC {n : Nat} (F : State n → State n) (A : State n → Prop) : Prop where
  nonempty : ∃ x, A x
  closed : ∀ x i, A x → F x i ≠ x i → A (flipBit x i)
  strongConn : ∀ x y, A x → A y → DirReachIn F A x y

theorem dirReach_to_reach {n : Nat} {F : State n → State n} {A : State n → Prop}
    {x y : State n} (h : DirReachIn F A x y) : ReachIn A x y := by
  induction h with
  | refl hx => exact ReachIn.refl hx
  | step _ hstep hz ih =>
    rcases hstep with ⟨i, _, rfl⟩
    exact ReachIn.step ih ⟨i, rfl⟩ hz

theorem bscc_connected {n : Nat} {F : State n → State n} {A : State n → Prop}
    (hA : IsBSCC F A) : Connected A :=
  fun x y hx hy => dirReach_to_reach (hA.strongConn x y hx hy)

private theorem reachIn_end {n : Nat} {A : State n → Prop} {x y : State n}
    (h : ReachIn A x y) : A y := by
  cases h with
  | refl hx => exact hx
  | step _ _ hz => exact hz

private theorem dirReachIn_end {n : Nat} {F : State n → State n} {A : State n → Prop} {x y : State n}
    (h : DirReachIn F A x y) : A y := by
  cases h with
  | refl hx => exact hx
  | step _ _ hz => exact hz

/-- Two sets A, B are (n-2)-aliased iff for every pair of DISTINCT omitted coordinates (p ≠ q),
    every x in A has a partner y in B agreeing on all coordinates outside {p, q}, and vice versa. -/
def AliasedNMinus2 {n : Nat} (A B : State n → Prop) : Prop :=
  (∀ p q : Fin n, p ≠ q → ∀ x, A x → ∃ y, B y ∧ ∀ r : Fin n, r ≠ p → r ≠ q → y r = x r) ∧
  (∀ p q : Fin n, p ≠ q → ∀ y, B y → ∃ x, A x ∧ ∀ r : Fin n, r ≠ p → r ≠ q → x r = y r)

def DisjointSets {n : Nat} (A B : State n → Prop) : Prop :=
  ∀ x, A x → ¬ B x

/-- A gene i is canalizing under F if fixing x_j = b forces f_i(x) = c. -/
def IsCanalizing {n : Nat} (F : State n → State n) (i : Fin n) : Prop :=
  ∃ (j : Fin n) (b c : Bool), ∀ x : State n, x j = b → F x i = c

/-! ### Helper 1: Coordinate Selection & Boolean Equality Helpers -/

private theorem exists_third_coord {n : Nat} (hn : 3 ≤ n) (a b : Fin n) :
    ∃ c : Fin n, c ≠ a ∧ c ≠ b := by
  let f0 : Fin n := ⟨0, by omega⟩
  let f1 : Fin n := ⟨1, by omega⟩
  let f2 : Fin n := ⟨2, by omega⟩
  have ne01 : f0 ≠ f1 := by intro h; have := congrArg Fin.val h; simp [f0, f1] at this
  have ne02 : f0 ≠ f2 := by intro h; have := congrArg Fin.val h; simp [f0, f2] at this
  have ne12 : f1 ≠ f2 := by intro h; have := congrArg Fin.val h; simp [f1, f2] at this
  by_cases h0a : f0 = a
  · by_cases h1b : f1 = b
    · exact ⟨f2, fun h => ne02 (h0a.trans h.symm), fun h => ne12 (h1b.trans h.symm)⟩
    · exact ⟨f1, fun h => ne01 (h0a.trans h.symm), h1b⟩
  · by_cases h0b : f0 = b
    · by_cases h1a : f1 = a
      · exact ⟨f2, fun h => ne12 (h1a.trans h.symm), fun h => ne02 (h0b.trans h.symm)⟩
      · exact ⟨f1, h1a, fun h => ne01 (h0b.trans h.symm)⟩
    · exact ⟨f0, h0a, h0b⟩

private theorem exists_two_outside {n : Nat} (hn : 4 ≤ n) (a b : Fin n) :
    ∃ p q : Fin n, p ≠ a ∧ p ≠ b ∧ q ≠ a ∧ q ≠ b ∧ p ≠ q := by
  let c0 : Fin n := ⟨0, by omega⟩
  let c1 : Fin n := ⟨1, by omega⟩
  let c2 : Fin n := ⟨2, by omega⟩
  let c3 : Fin n := ⟨3, by omega⟩
  have ne01 : c0 ≠ c1 := by intro h; have := congrArg Fin.val h; simp [c0, c1] at this
  have ne02 : c0 ≠ c2 := by intro h; have := congrArg Fin.val h; simp [c0, c2] at this
  have ne03 : c0 ≠ c3 := by intro h; have := congrArg Fin.val h; simp [c0, c3] at this
  have ne12 : c1 ≠ c2 := by intro h; have := congrArg Fin.val h; simp [c1, c2] at this
  have ne13 : c1 ≠ c3 := by intro h; have := congrArg Fin.val h; simp [c1, c3] at this
  have ne23 : c2 ≠ c3 := by intro h; have := congrArg Fin.val h; simp [c2, c3] at this
  by_cases h0 : c0 ≠ a ∧ c0 ≠ b
  · by_cases h1 : c1 ≠ a ∧ c1 ≠ b
    · exact ⟨c0, c1, h0.1, h0.2, h1.1, h1.2, ne01⟩
    · by_cases h2 : c2 ≠ a ∧ c2 ≠ b
      · exact ⟨c0, c2, h0.1, h0.2, h2.1, h2.2, ne02⟩
      · have h3ok : c3 ≠ a ∧ c3 ≠ b := by
          constructor <;> intro heq <;> subst heq
          · exact h1 ⟨ne13, fun h => h2 ⟨ne23, fun h' => ne12 (h.trans h'.symm)⟩⟩
          · exact h1 ⟨fun h => h2 ⟨fun h' => ne12 (h.trans h'.symm), ne23⟩, ne13⟩
        exact ⟨c0, c3, h0.1, h0.2, h3ok.1, h3ok.2, ne03⟩
  · by_cases h1 : c1 ≠ a ∧ c1 ≠ b
    · by_cases h2 : c2 ≠ a ∧ c2 ≠ b
      · exact ⟨c1, c2, h1.1, h1.2, h2.1, h2.2, ne12⟩
      · have h3ok : c3 ≠ a ∧ c3 ≠ b := by
          constructor <;> intro heq <;> subst heq
          · exact h0 ⟨ne03, fun h => h2 ⟨ne23, fun h' => ne02 (h.trans h'.symm)⟩⟩
          · exact h0 ⟨fun h => h2 ⟨fun h' => ne02 (h.trans h'.symm), ne23⟩, ne03⟩
        exact ⟨c1, c3, h1.1, h1.2, h3ok.1, h3ok.2, ne13⟩
    · have h2ok : c2 ≠ a ∧ c2 ≠ b := by
        constructor <;> intro heq <;> subst heq
        · exact h0 ⟨ne02, fun h => h1 ⟨ne12, fun h' => ne01 (h.trans h'.symm)⟩⟩
        · exact h0 ⟨fun h => h1 ⟨fun h' => ne01 (h.trans h'.symm), ne12⟩, ne02⟩
      have h3ok : c3 ≠ a ∧ c3 ≠ b := by
        constructor <;> intro heq <;> subst heq
        · exact h0 ⟨ne03, fun h => h1 ⟨ne13, fun h' => ne01 (h.trans h'.symm)⟩⟩
        · exact h0 ⟨fun h => h1 ⟨fun h' => ne01 (h.trans h'.symm), ne13⟩, ne03⟩
      exact ⟨c2, c3, h2ok.1, h2ok.2, h3ok.1, h3ok.2, ne23⟩

private theorem bool_eq_not_of_ne {a b : Bool} (h : a ≠ b) : a = !b := by
  cases a <;> cases b <;> simp_all

private theorem bool_not_ne_self (b : Bool) : (!b) ≠ b := by
  cases b <;> decide

private theorem eq_or_flipBit_of_agree_except {n : Nat} {x y : State n} {k : Fin n}
    (h : ∀ r : Fin n, r ≠ k → y r = x r) :
    y = x ∨ y = flipBit x k := by
  by_cases hk : y k = x k
  · left
    funext r
    by_cases hr : r = k
    · subst hr; exact hk
    · exact h r hr
  · right
    funext r
    by_cases hr : r = k
    · subst hr; rw [flipBit_self]; exact bool_eq_not_of_ne hk
    · rw [flipBit_ne x hr]; exact h r hr

private theorem exists_diff_coord {n : Nat} {x y : State n} (h : y ≠ x) :
    ∃ r : Fin n, y r ≠ x r := by
  by_cases hall : ∀ r, y r = x r
  · exact absurd (funext hall) h
  · exact Classical.byContradiction (fun hno =>
      hall (fun r => Classical.byContradiction (fun hne => hno ⟨r, hne⟩)))

/-! ### Helper 2: Slice Edge-Separation & Zero-Edge Cut Principle -/

private theorem slice_edgeless_of_aliased {n : Nat}
    {A B : State n → Prop} (hdisj : DisjointSets A B) (halias : AliasedNMinus2 A B)
    (i : Fin n) (d : Bool) (hBslice : ∀ y, B y → y i = d)
    {x : State n} {k : Fin n} (hki : k ≠ i) (hx : A x) (hxk : A (flipBit x k))
    (hxi : x i = d) : False := by
  rcases halias.1 i k (fun h => hki h.symm) x hx with ⟨y, hyB, hagree⟩
  have hyi : y i = d := hBslice y hyB
  have hagree_k : ∀ r : Fin n, r ≠ k → y r = x r := by
    intro r hrk
    by_cases hri : r = i
    · subst hri; rw [hyi, hxi]
    · exact hagree r hri hrk
  rcases eq_or_flipBit_of_agree_except hagree_k with rfl | rfl
  · exact hdisj y hx hyB
  · exact hdisj (flipBit x k) hxk hyB

theorem same_slice_impossible {n : Nat} (hn : 3 ≤ n)
    {A B : State n → Prop} (hdisj : DisjointSets A B) (halias : AliasedNMinus2 A B)
    (hAconn : Connected A) (hAne : ∃ x, A x) (hBne : ∃ y, B y)
    (i : Fin n) (d : Bool)
    (hAslice : ∀ x, A x → x i = d) (hBslice : ∀ y, B y → y i = d) : False := by
  rcases hAne with ⟨x0, hx0⟩
  rcases hBne with ⟨y0, hy0⟩
  have hA_sing : ∀ x, A x → x = x0 := by
    intro x hx
    have hreach := hAconn x0 x hx0 hx
    induction hreach with
    | refl _ => rfl
    | step hr hadj hc ih =>
      rcases hadj with ⟨k, rfl⟩
      have hbA : A _ := reachIn_end hr
      by_cases hki : k = i
      · subst hki
        have hbi := hAslice _ hbA
        have hci := hAslice _ hc
        rw [flipBit_self, hbi] at hci
        exact absurd hci (bool_not_ne_self d)
      · exact absurd (slice_edgeless_of_aliased hdisj halias i d hBslice hki hbA hc (hAslice _ hbA)) id
  rcases exists_diff_coord (fun heq : y0 = x0 => hdisj x0 hx0 (heq ▸ hy0)) with ⟨r, hry⟩
  have hri : r ≠ i := by
    intro heq; subst heq; rw [hAslice x0 hx0, hBslice y0 hy0] at hry; exact hry rfl
  rcases exists_third_coord hn i r with ⟨k, hki, hkr⟩
  rcases halias.2 i k (fun h => hki h.symm) y0 hy0 with ⟨x, hxA, hagree⟩
  have hxeq := hA_sing x hxA
  have hxr := hagree r hri (fun h => hkr h.symm)
  rw [hxeq] at hxr
  exact hry hxr.symm

private theorem connected_cut_empty {n : Nat} {A U : State n → Prop}
    (hconn : Connected A)
    (hno_cross : ∀ x y, A x → A y → Adj x y → (U x ↔ U y))
    {x0 y0 : State n} (hx0 : A x0) (hy0 : A y0) (hUx0 : U x0) : U y0 := by
  have hreach := hconn x0 y0 hx0 hy0
  induction hreach with
  | refl _ => exact hUx0
  | step hr hadj hc ih =>
    exact (hno_cross _ _ (reachIn_end hr) hc hadj).mp (ih (reachIn_end hr))

/-! ### Theorem 1 (Case 1): Self-Canalizing Trap (x_i = b -> f_i(x) = b) -/

theorem self_canalizing_trap_impossible {n : Nat} (hn : 3 ≤ n)
    {F : State n → State n} {A B : State n → Prop}
    (hA : IsBSCC F A) (hB : IsBSCC F B)
    (hdisj : DisjointSets A B) (halias : AliasedNMinus2 A B)
    (i : Fin n) (b : Bool) (hcan : ∀ x, x i = b → F x i = b) : False := by
  have hconst : ∀ {C : State n → Prop}, IsBSCC F C →
      (∀ x, C x → x i = b) ∨ (∀ x, C x → x i = !b) := by
    intro C hC
    by_cases hex : ∃ x0, C x0 ∧ x0 i = b
    · left
      rcases hex with ⟨x0, hx0C, hx0i⟩
      intro y hyC
      have hdr := hC.strongConn x0 y hx0C hyC
      induction hdr with
      | refl _ => exact hx0i
      | step hr hstep _ ih =>
        have hprev := ih (dirReachIn_end hr)
        rcases hstep with ⟨k, hfk, rfl⟩
        by_cases hki : k = i
        · subst hki
          have hf := hcan _ hprev
          rw [hprev] at hfk
          exact absurd hf hfk
        · rw [flipBit_ne _ (fun h => hki h.symm), hprev]
    · right
      intro x hxC
      exact bool_eq_not_of_ne (fun hxi => hex ⟨x, hxC, hxi⟩)
  rcases exists_third_coord hn i i with ⟨p, hpi, _⟩
  rcases exists_third_coord hn i p with ⟨q, hqi, hqp⟩
  have hpq : p ≠ q := fun h => hqp h.symm
  rcases hconst hA with hAb | hAnb <;> rcases hconst hB with hBb | hBnb
  · exact same_slice_impossible hn hdisj halias (bscc_connected hA) hA.nonempty hB.nonempty i b hAb hBb
  · rcases hA.nonempty with ⟨x0, hx0⟩
    rcases halias.1 p q hpq x0 hx0 with ⟨y0, hy0, hagree⟩
    have h3 := hagree i (fun h => hpi h.symm) (fun h => hqi h.symm)
    rw [hAb x0 hx0, hBnb y0 hy0] at h3
    exact absurd h3 (bool_not_ne_self b)
  · rcases hA.nonempty with ⟨x0, hx0⟩
    rcases halias.1 p q hpq x0 hx0 with ⟨y0, hy0, hagree⟩
    have h3 := hagree i (fun h => hpi h.symm) (fun h => hqi h.symm)
    rw [hAnb x0 hx0, hBb y0 hy0] at h3
    exact absurd h3.symm (bool_not_ne_self b)
  · exact same_slice_impossible hn hdisj halias (bscc_connected hA) hA.nonempty hB.nonempty i (!b) hAnb hBnb

/-! ### Theorem 2 (Case 2): Self-Canalizing Repeller (x_i = b -> f_i(x) = !b) -/

theorem self_canalizing_repeller_impossible {n : Nat} (hn : 3 ≤ n)
    {F : State n → State n} {A B : State n → Prop}
    (hA : IsBSCC F A) (hB : IsBSCC F B)
    (hdisj : DisjointSets A B) (halias : AliasedNMinus2 A B)
    (i : Fin n) (b : Bool) (hcan : ∀ x, x i = b → F x i = !b) : False := by
  have hliftA : ∀ x, A x → x i = b → A (flipBit x i) := fun x hx hxi =>
    hA.closed x i hx (by rw [hcan x hxi, hxi]; exact bool_not_ne_self b)
  have hliftB : ∀ y, B y → y i = b → B (flipBit y i) := fun y hy hyi =>
    hB.closed y i hy (by rw [hcan y hyi, hyi]; exact bool_not_ne_self b)
  have hA1_edgeless : ∀ x k, k ≠ i → A x → x i = !b → A (flipBit x k) → False := by
    intro x k hki hx hxi hxk
    rcases halias.1 i k (fun h => hki h.symm) x hx with ⟨y, hyB, hagree⟩
    have hy1 : ∃ y1, B y1 ∧ y1 i = !b ∧ ∀ r, r ≠ i → r ≠ k → y1 r = x r := by
      by_cases hyi : y i = b
      · refine ⟨flipBit y i, hliftB y hyB hyi, by rw [flipBit_self, hyi], ?_⟩
        intro r hri hrk; rw [flipBit_ne y hri]; exact hagree r hri hrk
      · exact ⟨y, hyB, bool_eq_not_of_ne hyi, hagree⟩
    rcases hy1 with ⟨y1, hy1B, hy1i, hagree1⟩
    have hagree_k : ∀ r, r ≠ k → y1 r = x r := by
      intro r hrk
      by_cases hri : r = i
      · subst hri; rw [hy1i, hxi]
      · exact hagree1 r hri hrk
    rcases eq_or_flipBit_of_agree_except hagree_k with rfl | rfl
    · exact hdisj y1 hx hy1B
    · exact hdisj (flipBit x k) hxk hy1B
  have hA_no_horiz : ∀ x k, k ≠ i → A x → A (flipBit x k) → False := by
    intro x k hki hx hxk
    by_cases hxi : x i = b
    · have hx' := hliftA x hx hxi
      have hxk' : A (flipBit (flipBit x k) i) :=
        hliftA (flipBit x k) hxk (by rw [flipBit_ne x (fun h => hki h.symm), hxi])
      rw [flipBit_comm x hki] at hxk'
      exact hA1_edgeless (flipBit x i) k hki hx' (by rw [flipBit_self, hxi]) hxk'
    · exact hA1_edgeless x k hki hx (bool_eq_not_of_ne hxi) hxk
  rcases hA.nonempty with ⟨x0, hx0⟩
  have hA_const_off_i : ∀ x, A x → ∀ r, r ≠ i → x r = x0 r := by
    intro x hx
    have hreach := bscc_connected hA x0 x hx0 hx
    induction hreach with
    | refl _ => intro r _; rfl
    | step hr hadj hv ih =>
      rcases hadj with ⟨k, rfl⟩
      by_cases hki : k = i
      · subst hki; intro r hri; rw [flipBit_ne _ hri]; exact ih (reachIn_end hr) r hri
      · exact absurd (hA_no_horiz _ k hki (reachIn_end hr) hv) id
  rcases hB.nonempty with ⟨y_raw, hy_raw⟩
  have hex_x1 : ∃ x1, A x1 ∧ x1 i = !b := by
    by_cases h : x0 i = b
    · exact ⟨flipBit x0 i, hliftA x0 hx0 h, by rw [flipBit_self, h]⟩
    · exact ⟨x0, hx0, bool_eq_not_of_ne h⟩
  have hex_y1 : ∃ y1, B y1 ∧ y1 i = !b := by
    by_cases h : y_raw i = b
    · exact ⟨flipBit y_raw i, hliftB y_raw hy_raw h, by rw [flipBit_self, h]⟩
    · exact ⟨y_raw, hy_raw, bool_eq_not_of_ne h⟩
  rcases hex_x1 with ⟨x1, hx1A, hx1i⟩
  rcases hex_y1 with ⟨y1, hy1B, hy1i⟩
  rcases exists_diff_coord (fun heq : y1 = x1 => hdisj x1 hx1A (heq ▸ hy1B)) with ⟨r, hry⟩
  have hri : r ≠ i := by
    intro heq; subst heq; rw [hx1i, hy1i] at hry; exact hry rfl
  rcases exists_third_coord hn i r with ⟨k, hki, hkr⟩
  rcases halias.2 i k (fun h => hki h.symm) y1 hy1B with ⟨x2, hx2A, hagree⟩
  have h2r := hagree r hri (fun h => hkr h.symm)
  rw [hA_const_off_i x2 hx2A r hri, ← hA_const_off_i x1 hx1A r hri] at h2r
  exact hry h2r.symm

/-! ### Theorem 3 (Case 3): External Canalization (j != i, x_j = b -> f_i(x) = c) -/

private theorem external_canalized_slice_partition {n : Nat}
    {F : State n → State n} {A B : State n → Prop}
    (hA : IsBSCC F A) (hB : IsBSCC F B)
    (hdisj : DisjointSets A B) (halias : AliasedNMinus2 A B)
    {j i : Fin n} (hji : j ≠ i) (b c : Bool)
    (hcan : ∀ x, x j = b → F x i = c)
    (hAne_bc : ∃ x0, A x0 ∧ x0 j = b ∧ x0 i = c) :
    (∀ x k, k ≠ j → k ≠ i → A x → x j = b → x i = c → A (flipBit x k) → False)
    ∧ (∀ x k, k ≠ j → k ≠ i → B x → x j = b → x i = c → B (flipBit x k) → False)
    ∧ (∀ x, x j = b → x i = c → A x ∨ B x) := by
  have hliftA : ∀ x, A x → x j = b → x i = !c → A (flipBit x i) := fun x hx hxj hxi =>
    hA.closed x i hx (by rw [hcan x hxj, hxi]; exact (bool_not_ne_self c).symm)
  have hliftB : ∀ y, B y → y j = b → y i = !c → B (flipBit y i) := fun y hy hyj hyi =>
    hB.closed y i hy (by rw [hcan y hyj, hyi]; exact (bool_not_ne_self c).symm)
  have hstep_AB : ∀ x k, k ≠ j → k ≠ i → A x → x j = b → x i = c → B (flipBit x k) := by
    intro x k hkj hki hx hxj hxi
    rcases halias.1 i k (fun h => hki h.symm) x hx with ⟨y, hyB, hagree⟩
    have hyj : y j = b := by rw [hagree j hji (fun h => hkj h.symm), hxj]
    have hy1 : ∃ y1, B y1 ∧ y1 j = b ∧ y1 i = c ∧ ∀ r, r ≠ i → r ≠ k → y1 r = x r := by
      by_cases hyi : y i = c
      · exact ⟨y, hyB, hyj, hyi, hagree⟩
      · have hyi' := bool_eq_not_of_ne hyi
        refine ⟨flipBit y i, hliftB y hyB hyj hyi',
          by rw [flipBit_ne y hji, hyj], by rw [flipBit_self, hyi']; simp, ?_⟩
        intro r hri hrk; rw [flipBit_ne y hri]; exact hagree r hri hrk
    rcases hy1 with ⟨y1, hy1B, _, hy1i, hagree1⟩
    have hagree_k : ∀ r, r ≠ k → y1 r = x r := by
      intro r hrk
      by_cases hri : r = i
      · subst hri; rw [hy1i, hxi]
      · exact hagree1 r hri hrk
    rcases eq_or_flipBit_of_agree_except hagree_k with rfl | rfl
    · exact absurd hy1B (hdisj y1 hx)
    · exact hy1B
  have hstep_BA : ∀ y k, k ≠ j → k ≠ i → B y → y j = b → y i = c → A (flipBit y k) := by
    intro y k hkj hki hy hyj hyi
    rcases halias.2 i k (fun h => hki h.symm) y hy with ⟨x, hxA, hagree⟩
    have hxj : x j = b := by rw [hagree j hji (fun h => hkj h.symm), hyj]
    have hx1 : ∃ x1, A x1 ∧ x1 j = b ∧ x1 i = c ∧ ∀ r, r ≠ i → r ≠ k → x1 r = y r := by
      by_cases hxi : x i = c
      · exact ⟨x, hxA, hxj, hxi, hagree⟩
      · have hxi' := bool_eq_not_of_ne hxi
        refine ⟨flipBit x i, hliftA x hxA hxj hxi',
          by rw [flipBit_ne x hji, hxj], by rw [flipBit_self, hxi']; simp, ?_⟩
        intro r hri hrk; rw [flipBit_ne x hri]; exact hagree r hri hrk
    rcases hx1 with ⟨x1, hx1A, _, hx1i, hagree1⟩
    have hagree_k : ∀ r, r ≠ k → x1 r = y r := by
      intro r hrk
      by_cases hri : r = i
      · subst hri; rw [hx1i, hyi]
      · exact hagree1 r hri hrk
    rcases eq_or_flipBit_of_agree_except hagree_k with rfl | rfl
    · exact absurd hy (hdisj x1 hx1A)
    · exact hx1A
  refine ⟨?_, ?_, ?_⟩
  · intro x k hkj hki hx hxj hxi hxk
    exact hdisj (flipBit x k) hxk (hstep_AB x k hkj hki hx hxj hxi)
  · intro y k hkj hki hy hyj hyi hyk
    exact hdisj (flipBit y k) (hstep_BA y k hkj hki hy hyj hyi) hyk
  · rcases hAne_bc with ⟨x0, hx0A, hx0j, hx0i⟩
    have hwalk : ∀ (m : Nat), m ≤ n → ∀ z : State n,
        z j = b → z i = c → (∀ r : Fin n, m ≤ r.val → z r = x0 r) → A z ∨ B z := by
      intro m
      induction m with
      | zero =>
        intro _ z _ _ hagree
        have hzeq : z = x0 := funext (fun r => hagree r (Nat.zero_le _))
        rw [hzeq]; exact Or.inl hx0A
      | succ m ih =>
        intro hm z hzj hzi hagree
        let idx : Fin n := ⟨m, hm⟩
        by_cases hsame : z idx = x0 idx
        · apply ih (Nat.le_of_succ_le hm) z hzj hzi
          intro r hr
          by_cases hrm : r.val = m
          · have hreq : r = idx := Fin.ext hrm
            rw [hreq]; exact hsame
          · exact hagree r (by omega)
        · have hidx_j : idx ≠ j := by
            intro heq; subst heq; rw [hzj, hx0j] at hsame; exact hsame rfl
          have hidx_i : idx ≠ i := by
            intro heq; subst heq; rw [hzi, hx0i] at hsame; exact hsame rfl
          let z' := flipBit z idx
          have hz'j : z' j = b := by dsimp [z']; rw [flipBit_ne z (fun h => hidx_j h.symm), hzj]
          have hz'i : z' i = c := by dsimp [z']; rw [flipBit_ne z (fun h => hidx_i h.symm), hzi]
          have hz'ag : ∀ r : Fin n, m ≤ r.val → z' r = x0 r := by
            intro r hr
            by_cases hrm : r.val = m
            · have hreq : r = idx := Fin.ext hrm
              rw [hreq]; dsimp [z']; rw [flipBit_self]
              exact (bool_eq_not_of_ne (fun heq => hsame heq.symm)).symm
            · have hrne : r ≠ idx := fun heq => hrm (congrArg Fin.val heq)
              dsimp [z']; rw [flipBit_ne z hrne]
              exact hagree r (by omega)
          have hprev := ih (Nat.le_of_succ_le hm) z' hz'j hz'i hz'ag
          have hback : flipBit z' idx = z := flipBit_involutive z idx
          rcases hprev with hAz' | hBz'
          · right; rw [← hback]; exact hstep_AB z' idx hidx_j hidx_i hAz' hz'j hz'i
          · left; rw [← hback]; exact hstep_BA z' idx hidx_j hidx_i hBz' hz'j hz'i
    intro z hzj hzi
    exact hwalk n (Nat.le_refl n) z hzj hzi (fun r hr => absurd hr (Nat.not_le.mpr r.isLt))

theorem external_canalizing_impossible_n_ge_4 {n : Nat} (hn : 4 ≤ n)
    {F : State n → State n} {A B : State n → Prop}
    (hA : IsBSCC F A) (hB : IsBSCC F B)
    (hdisj : DisjointSets A B) (halias : AliasedNMinus2 A B)
    {j i : Fin n} (hji : j ≠ i) (b c : Bool)
    (hcan : ∀ x, x j = b → F x i = c) : False := by
  have hliftA : ∀ x, A x → x j = b → x i = !c → A (flipBit x i) := fun x hx hxj hxi =>
    hA.closed x i hx (by rw [hcan x hxj, hxi]; exact (bool_not_ne_self c).symm)
  have hliftB : ∀ y, B y → y j = b → y i = !c → B (flipBit y i) := fun y hy hyj hyi =>
    hB.closed y i hy (by rw [hcan y hyj, hyi]; exact (bool_not_ne_self c).symm)
  by_cases hAhit : ∃ x0, A x0 ∧ x0 j = b
  · rcases hAhit with ⟨x0, hx0A, hx0j⟩
    have hAne_bc : ∃ x1, A x1 ∧ x1 j = b ∧ x1 i = c := by
      by_cases h : x0 i = c
      · exact ⟨x0, hx0A, hx0j, h⟩
      · have h' := bool_eq_not_of_ne h
        exact ⟨flipBit x0 i, hliftA x0 hx0A hx0j h',
          by rw [flipBit_ne x0 hji, hx0j], by rw [flipBit_self, h']; simp⟩
    rcases external_canalized_slice_partition hA hB hdisj halias hji b c hcan hAne_bc with
      ⟨hA_edgeless, hB_edgeless, hpart_bc⟩
    have hA_bnc_edgeless : ∀ x k, k ≠ j → k ≠ i → A x → x j = b → x i = !c → A (flipBit x k) → False := by
      intro x k hkj hki hx hxj hxi hxk
      have hx' := hliftA x hx hxj hxi
      have hxk' : A (flipBit (flipBit x k) i) :=
        hliftA (flipBit x k) hxk (by rw [flipBit_ne x (fun h => hkj h.symm), hxj])
          (by rw [flipBit_ne x (fun h => hki h.symm), hxi])
      rw [flipBit_comm x hki] at hxk'
      exact hA_edgeless (flipBit x i) k hkj hki hx'
        (by rw [flipBit_ne x hji, hxj]) (by rw [flipBit_self, hxi]; simp) hxk'
    have hB_bnc_edgeless : ∀ y k, k ≠ j → k ≠ i → B y → y j = b → y i = !c → B (flipBit y k) → False := by
      intro y k hkj hki hy hyj hyi hyk
      have hy' := hliftB y hy hyj hyi
      have hyk' : B (flipBit (flipBit y k) i) :=
        hliftB (flipBit y k) hyk (by rw [flipBit_ne y (fun h => hkj h.symm), hyj])
          (by rw [flipBit_ne y (fun h => hki h.symm), hyi])
      rw [flipBit_comm y hki] at hyk'
      exact hB_edgeless (flipBit y i) k hkj hki hy'
        (by rw [flipBit_ne y hji, hyj]) (by rw [flipBit_self, hyi]; simp) hyk'
    rcases exists_two_outside hn j i with ⟨p, q, hpj, hpi, hqj, hqi, hpq⟩
    have hescapeA : ∀ x, A x → x j = b → x i = c →
        A (flipBit x j) ∨ A (flipBit (flipBit x j) i) := by
      intro x hxA hxj hxi
      have hB1 : B (flipBit x p) := by
        rcases hpart_bc (flipBit x p) (by rw [flipBit_ne x (fun h => hpj h.symm), hxj])
          (by rw [flipBit_ne x (fun h => hpi h.symm), hxi]) with hA1 | hB1
        · exact absurd hA1 (hA_edgeless x p hpj hpi hxA hxj hxi)
        · exact hB1
      have hA2 : A (flipBit (flipBit x p) q) := by
        have h1j : flipBit x p j = b := by rw [flipBit_ne x (fun h => hpj h.symm), hxj]
        have h1i : flipBit x p i = c := by rw [flipBit_ne x (fun h => hpi h.symm), hxi]
        rcases hpart_bc (flipBit (flipBit x p) q) (by rw [flipBit_ne _ (fun h => hqj h.symm), h1j])
          (by rw [flipBit_ne _ (fun h => hqi h.symm), h1i]) with hA2 | hB2
        · exact hA2
        · exact absurd hB2 (hB_edgeless (flipBit x p) q hqj hqi hB1 h1j h1i)
      by_cases hok : A (flipBit x j) ∨ A (flipBit (flipBit x j) i)
      · exact hok
      · exfalso
        let U : State n → Prop := fun z => z = x ∨ z = flipBit x i
        have hno_cross : ∀ u v, A u → A v → Adj u v → (U u ↔ U v) := by
          intro u v huA hvA hadj
          have hdir : ∀ a w, A a → A w → Adj a w → U a → U w := by
            intro a w haA hwA ⟨k, hwk⟩ hUa
            subst hwk
            rcases hUa with rfl | rfl
            · by_cases hki : k = i
              · subst hki; exact Or.inr rfl
              · by_cases hkj : k = j
                · subst hkj; exact absurd (Or.inl hwA) hok
                · exact absurd hwA (hA_edgeless a k hkj hki haA hxj hxi)
            · by_cases hki : k = i
              · subst hki; rw [flipBit_involutive]; exact Or.inl rfl
              · by_cases hkj : k = j
                · subst hkj
                  rw [flipBit_comm x (fun h => hji h.symm)] at hwA
                  exact absurd (Or.inr hwA) hok
                · exfalso
                  exact hA_bnc_edgeless (flipBit x i) k hkj hki haA
                    (by rw [flipBit_ne x hji, hxj]) (by rw [flipBit_self, hxi]) hwA
          exact ⟨hdir u v huA hvA hadj,
            hdir v u hvA huA (by rcases hadj with ⟨k, rfl⟩; exact ⟨k, (flipBit_involutive u k).symm⟩)⟩
        have hU2 : U (flipBit (flipBit x p) q) :=
          connected_cut_empty (bscc_connected hA) hno_cross hxA hA2 (Or.inl rfl)
        rcases hU2 with heq | heq
        · have hp_eq := congrFun heq p
          rw [flipBit_ne _ hpq, flipBit_self] at hp_eq
          exact absurd hp_eq (bool_not_ne_self (x p))
        · have hp_eq := congrFun heq p
          rw [flipBit_ne _ hpq, flipBit_self, flipBit_ne x hpi] at hp_eq
          exact absurd hp_eq (bool_not_ne_self (x p))
    have hescapeB : ∀ y, B y → y j = b → y i = c →
        B (flipBit y j) ∨ B (flipBit (flipBit y j) i) := by
      intro y hyB hyj hyi
      have hA1 : A (flipBit y p) := by
        rcases hpart_bc (flipBit y p) (by rw [flipBit_ne y (fun h => hpj h.symm), hyj])
          (by rw [flipBit_ne y (fun h => hpi h.symm), hyi]) with hA1 | hB1
        · exact hA1
        · exact absurd hB1 (hB_edgeless y p hpj hpi hyB hyj hyi)
      have hB2 : B (flipBit (flipBit y p) q) := by
        have h1j : flipBit y p j = b := by rw [flipBit_ne y (fun h => hpj h.symm), hyj]
        have h1i : flipBit y p i = c := by rw [flipBit_ne y (fun h => hpi h.symm), hyi]
        rcases hpart_bc (flipBit (flipBit y p) q) (by rw [flipBit_ne _ (fun h => hqj h.symm), h1j])
          (by rw [flipBit_ne _ (fun h => hqi h.symm), h1i]) with hA2 | hB2
        · exact absurd hA2 (hA_edgeless (flipBit y p) q hqj hqi hA1 h1j h1i)
        · exact hB2
      by_cases hok : B (flipBit y j) ∨ B (flipBit (flipBit y j) i)
      · exact hok
      · exfalso
        let U : State n → Prop := fun z => z = y ∨ z = flipBit y i
        have hno_cross : ∀ u v, B u → B v → Adj u v → (U u ↔ U v) := by
          intro u v huB hvB hadj
          have hdir : ∀ a w, B a → B w → Adj a w → U a → U w := by
            intro a w haB hwB ⟨k, hwk⟩ hUa
            subst hwk
            rcases hUa with rfl | rfl
            · by_cases hki : k = i
              · subst hki; exact Or.inr rfl
              · by_cases hkj : k = j
                · subst hkj; exact absurd (Or.inl hwB) hok
                · exact absurd hwB (hB_edgeless a k hkj hki haB hyj hyi)
            · by_cases hki : k = i
              · subst hki; rw [flipBit_involutive]; exact Or.inl rfl
              · by_cases hkj : k = j
                · subst hkj
                  rw [flipBit_comm y (fun h => hji h.symm)] at hwB
                  exact absurd (Or.inr hwB) hok
                · exfalso
                  exact hB_bnc_edgeless (flipBit y i) k hkj hki haB
                    (by rw [flipBit_ne y hji, hyj]) (by rw [flipBit_self, hyi]) hwB
          exact ⟨hdir u v huB hvB hadj,
            hdir v u hvB huB (by rcases hadj with ⟨k, rfl⟩; exact ⟨k, (flipBit_involutive u k).symm⟩)⟩
        have hU2 : U (flipBit (flipBit y p) q) :=
          connected_cut_empty (bscc_connected hB) hno_cross hyB hB2 (Or.inl rfl)
        rcases hU2 with heq | heq
        · have hp_eq := congrFun heq p
          rw [flipBit_ne _ hpq, flipBit_self] at hp_eq
          exact absurd hp_eq (bool_not_ne_self (y p))
        · have hp_eq := congrFun heq p
          rw [flipBit_ne _ hpq, flipBit_self, flipBit_ne y hpi] at hp_eq
          exact absurd hp_eq (bool_not_ne_self (y p))
    have hcover_A_B : ∀ z, z j = !b → z i = c →
        (A z ∨ A (flipBit z i)) ∧ (B z ∨ B (flipBit z i)) := by
      intro z hzj hzi
      let x := flipBit z j
      have hxj : x j = b := by dsimp [x]; rw [flipBit_self, hzj]; simp
      have hxi : x i = c := by dsimp [x]; rw [flipBit_ne z (fun h => hji h.symm), hzi]
      have hxz : flipBit x j = z := flipBit_involutive z j
      have hcases_y : ∀ y, (∀ r, r ≠ j → r ≠ i → y r = x r) → y j ≠ b →
          y = z ∨ y = flipBit z i := by
        intro y hag hyj
        have hyj' := bool_eq_not_of_ne hyj
        have hagree_i : ∀ r, r ≠ i → y r = z r := by
          intro r hri
          by_cases hrj : r = j
          · subst hrj; rw [hyj', hzj]
          · rw [hag r hrj hri]; dsimp [x]; exact flipBit_ne z hrj
        exact eq_or_flipBit_of_agree_except hagree_i
      rcases hpart_bc x hxj hxi with hAx | hBx
      · constructor
        · rw [← hxz]; exact hescapeA x hAx hxj hxi
        · rcases halias.1 j i hji x hAx with ⟨y, hyB, hag⟩
          by_cases hyj : y j = b
          · exfalso
            have hy1B : B x := by
              have hagree_i : ∀ r, r ≠ i → y r = x r := by
                intro r hri
                by_cases hrj : r = j
                · subst hrj; rw [hyj, hxj]
                · exact hag r hrj hri
              rcases eq_or_flipBit_of_agree_except hagree_i with rfl | rfl
              · exact hyB
              · have h := hliftB (flipBit x i) hyB (by rw [flipBit_ne x hji, hxj]) (by rw [flipBit_self, hxi])
                rw [flipBit_involutive] at h; exact h
            exact hdisj x hAx hy1B
          · rcases hcases_y y hag hyj with rfl | rfl
            · exact Or.inl hyB
            · exact Or.inr hyB
      · constructor
        · rcases halias.2 j i hji x hBx with ⟨y, hyA, hag⟩
          by_cases hyj : y j = b
          · exfalso
            have hy1A : A x := by
              have hagree_i : ∀ r, r ≠ i → y r = x r := by
                intro r hri
                by_cases hrj : r = j
                · subst hrj; rw [hyj, hxj]
                · exact hag r hrj hri
              rcases eq_or_flipBit_of_agree_except hagree_i with rfl | rfl
              · exact hyA
              · have h := hliftA (flipBit x i) hyA (by rw [flipBit_ne x hji, hxj]) (by rw [flipBit_self, hxi])
                rw [flipBit_involutive] at h; exact h
            exact hdisj x hy1A hBx
          · rcases hcases_y y hag hyj with rfl | rfl
            · exact Or.inl hyA
            · exact Or.inr hyA
        · rw [← hxz]; exact hescapeB x hBx hxj hxi
    have hdisj_10_11 : ∀ z, z j = !b → z i = c → A z → ¬ A (flipBit z i) := by
      intro z hzj hzi hAz hAz'
      rcases (hcover_A_B z hzj hzi).2 with hBz | hBz'
      · exact hdisj z hAz hBz
      · exact hdisj (flipBit z i) hAz' hBz'
    let lift_nb_c : State n → State n := fun x r => if r = j then !b else if r = i then c else x r
    have hlift_j : ∀ x, lift_nb_c x j = !b := fun x => by simp [lift_nb_c]
    have hlift_i : ∀ x, lift_nb_c x i = c := fun x => by
      have hij : i ≠ j := fun h => hji h.symm
      simp [lift_nb_c, hij]
    have hlift_flip_j : ∀ x, lift_nb_c (flipBit x j) = lift_nb_c x := by
      intro x; funext r
      by_cases hrj : r = j
      · subst hrj; simp [lift_nb_c]
      · by_cases hri : r = i
        · subst hri; simp [lift_nb_c, hrj]
        · simp [lift_nb_c, hrj, hri, flipBit]
    have hlift_flip_i : ∀ x, lift_nb_c (flipBit x i) = lift_nb_c x := by
      intro x; funext r
      by_cases hrj : r = j
      · subst hrj; simp [lift_nb_c]
      · by_cases hri : r = i
        · subst hri; simp [lift_nb_c, hrj]
        · simp [lift_nb_c, hrj, hri, flipBit]
    have hlift_eq_self : ∀ x, x j = !b → x i = c → lift_nb_c x = x := by
      intro x hxj hxi; funext r
      by_cases hrj : r = j
      · subst hrj; simp [lift_nb_c, hxj]
      · by_cases hri : r = i
        · subst hri; simp [lift_nb_c, hrj, hxi]
        · simp [lift_nb_c, hrj, hri]
    have hlift_eq_flip_i : ∀ x, x j = !b → x i = !c → lift_nb_c x = flipBit x i := by
      intro x hxj hxi; funext r
      by_cases hrj : r = j
      · subst hrj; simp [lift_nb_c, flipBit, hji, hxj]
      · by_cases hri : r = i
        · subst hri; simp [lift_nb_c, flipBit, hrj, hxi]
        · simp [lift_nb_c, flipBit, hrj, hri]
    let U : State n → Prop := fun x => A (lift_nb_c x)
    have hno_cross : ∀ u v, A u → A v → Adj u v → (U u ↔ U v) := by
      intro u v huA hvA ⟨k, hvk⟩
      subst hvk
      by_cases hkj : k = j
      · subst hkj; simp [U, hlift_flip_j]
      · by_cases hki : k = i
        · subst hki; simp [U, hlift_flip_i]
        · have hvj : flipBit u k j = u j := flipBit_ne u (fun h => hkj h.symm)
          have hvi : flipBit u k i = u i := flipBit_ne u (fun h => hki h.symm)
          by_cases huj : u j = b
          · by_cases hui : u i = c
            · exact absurd hvA (hA_edgeless u k hkj hki huA huj hui)
            · exact absurd hvA (hA_bnc_edgeless u k hkj hki huA huj (bool_eq_not_of_ne hui))
          · have huj' := bool_eq_not_of_ne huj
            by_cases hui : u i = c
            · have h1 := hlift_eq_self u huj' hui
              have h2 := hlift_eq_self (flipBit u k) (by rw [hvj, huj']) (by rw [hvi, hui])
              simp [U, h1, h2, huA, hvA]
            · have hui' := bool_eq_not_of_ne hui
              have h1 := hlift_eq_flip_i u huj' hui'
              have h2 := hlift_eq_flip_i (flipBit u k) (by rw [hvj, huj']) (by rw [hvi, hui'])
              have hnu : ¬ U u := by
                intro hUu; simp only [U, h1] at hUu
                have h := hdisj_10_11 (flipBit u i) (by rw [flipBit_ne u hji, huj'])
                  (by rw [flipBit_self, hui']; simp) hUu
                rw [flipBit_involutive] at h; exact h huA
              have hnv : ¬ U (flipBit u k) := by
                intro hUv; simp only [U, h2] at hUv
                have h := hdisj_10_11 (flipBit (flipBit u k) i) (by rw [flipBit_ne _ hji, hvj, huj'])
                  (by rw [flipBit_self, hvi, hui']; simp) hUv
                rw [flipBit_involutive] at h; exact h hvA
              exact ⟨fun h => absurd h hnu, fun h => absurd h hnv⟩
    by_cases hU0 : U x0
    · let z0 := lift_nb_c x0
      have hBz0' : B (flipBit z0 i) := by
        rcases (hcover_A_B z0 (hlift_j x0) (hlift_i x0)).2 with hBz0 | hBz0'
        · exact absurd hBz0 (hdisj z0 hU0)
        · exact hBz0'
      rcases halias.2 p q hpq (flipBit z0 i) hBz0' with ⟨a0, ha0A, hag⟩
      have ha0j : a0 j = !b := by rw [hag j (fun h => hpj h.symm) (fun h => hqj h.symm), flipBit_ne z0 hji]; exact hlift_j x0
      have ha0i : a0 i = !c := by rw [hag i (fun h => hpi h.symm) (fun h => hqi h.symm), flipBit_self]; dsimp [z0]; rw [hlift_i x0]
      have hUa0 : U a0 := connected_cut_empty (bscc_connected hA) hno_cross hx0A ha0A hU0
      have h1 := hlift_eq_flip_i a0 ha0j ha0i
      simp only [U, h1] at hUa0
      have h := hdisj_10_11 (flipBit a0 i) (by rw [flipBit_ne a0 hji, ha0j]) (by rw [flipBit_self, ha0i]; simp) hUa0
      rw [flipBit_involutive] at h
      exact h ha0A
    · let z0 := lift_nb_c x0
      have hBz0 : B z0 := by
        have hAz0' : A (flipBit z0 i) := by
          rcases (hcover_A_B z0 (hlift_j x0) (hlift_i x0)).1 with hAz0 | hAz0'
          · exact absurd hAz0 hU0
          · exact hAz0'
        rcases (hcover_A_B z0 (hlift_j x0) (hlift_i x0)).2 with hBz0 | hBz0'
        · exact hBz0
        · exact absurd hBz0' (hdisj (flipBit z0 i) hAz0')
      rcases halias.2 p q hpq z0 hBz0 with ⟨a0, ha0A, hag⟩
      have ha0j : a0 j = !b := by rw [hag j (fun h => hpj h.symm) (fun h => hqj h.symm)]; exact hlift_j x0
      have ha0i : a0 i = c := by rw [hag i (fun h => hpi h.symm) (fun h => hqi h.symm)]; exact hlift_i x0
      have hUa0 : U a0 := by simp [U, hlift_eq_self a0 ha0j ha0i, ha0A]
      exact hU0 (connected_cut_empty (bscc_connected hA) hno_cross ha0A hx0A hUa0)
  · have hAslice : ∀ x, A x → x j = !b := fun x hx => bool_eq_not_of_ne (fun hxj => hAhit ⟨x, hx, hxj⟩)
    have hBslice : ∀ y, B y → y j = !b := by
      intro y hy
      rcases exists_third_coord (by omega : 3 ≤ n) j i with ⟨k, hkj, hki⟩
      rcases halias.2 i k (fun h => hki h.symm) y hy with ⟨x, hxA, hag⟩
      have h1 := hag j hji (fun h => hkj h.symm)
      rw [hAslice x hxA] at h1
      exact h1.symm
    exact same_slice_impossible (by omega) hdisj halias (bscc_connected hA) hA.nonempty hB.nonempty j (!b) hAslice hBslice

theorem external_canalizing_impossible_n_eq_3 {n : Nat} (hn : n = 3)
    {F : State n → State n} {A B : State n → Prop}
    (hA : IsBSCC F A) (hB : IsBSCC F B)
    (hdisj : DisjointSets A B) (halias : AliasedNMinus2 A B)
    {j i : Fin n} (hji : j ≠ i) (b c : Bool)
    (hcan : ∀ x, x j = b → F x i = c) : False := by
  have hn3 : 3 ≤ n := by omega
  rcases exists_third_coord hn3 j i with ⟨k, hkj, hki⟩
  have hfin3 : ∀ r : Fin n, r = j ∨ r = i ∨ r = k := by
    intro r
    have hjv := j.isLt; have hiv := i.isLt; have hkv := k.isLt; have hrv := r.isLt
    have h1 : j.val ≠ i.val := fun h => hji (Fin.ext h)
    have h2 : k.val ≠ j.val := fun h => hkj (Fin.ext h)
    have h3 : k.val ≠ i.val := fun h => hki (Fin.ext h)
    by_cases h1' : r.val = j.val
    · exact Or.inl (Fin.ext h1')
    · by_cases h2' : r.val = i.val
      · exact Or.inr (Or.inl (Fin.ext h2'))
      · right; right; apply Fin.ext; omega
  have hliftA : ∀ x, A x → x j = b → x i = !c → A (flipBit x i) := fun x hx hxj hxi =>
    hA.closed x i hx (by rw [hcan x hxj, hxi]; exact (bool_not_ne_self c).symm)
  have hliftB : ∀ y, B y → y j = b → y i = !c → B (flipBit y i) := fun y hy hyj hyi =>
    hB.closed y i hy (by rw [hcan y hyj, hyi]; exact (bool_not_ne_self c).symm)
  by_cases hAhit : ∃ x0, A x0 ∧ x0 j = b
  · rcases hAhit with ⟨x0, hx0A, hx0j⟩
    have hAne_bc : ∃ x1, A x1 ∧ x1 j = b ∧ x1 i = c := by
      by_cases h : x0 i = c
      · exact ⟨x0, hx0A, hx0j, h⟩
      · have h' := bool_eq_not_of_ne h
        exact ⟨flipBit x0 i, hliftA x0 hx0A hx0j h',
          by rw [flipBit_ne x0 hji, hx0j], by rw [flipBit_self, h']; simp⟩
    rcases hAne_bc with ⟨x1, hx1A, hx1j, hx1i⟩
    rcases external_canalized_slice_partition hA hB hdisj halias hji b c hcan ⟨x1, hx1A, hx1j, hx1i⟩ with
      ⟨hA_edgeless, _, hpart_bc⟩
    let y1 := flipBit x1 k
    have hy1j : y1 j = b := by dsimp [y1]; rw [flipBit_ne x1 (fun h => hkj h.symm), hx1j]
    have hy1i : y1 i = c := by dsimp [y1]; rw [flipBit_ne x1 (fun h => hki h.symm), hx1i]
    have hy1k : y1 k = !(x1 k) := flipBit_self x1 k
    have hy1B : B y1 := by
      rcases hpart_bc y1 hy1j hy1i with hA1 | hB1
      · exact absurd hA1 (hA_edgeless x1 k hkj hki hx1A hx1j hx1i)
      · exact hB1
    rcases halias.2 j i hji y1 hy1B with ⟨a', ha'A, hag_a⟩
    have ha'k : a' k = y1 k := hag_a k hkj hki
    have ha'_ne_x1 : a' ≠ x1 := by
      intro heq; rw [heq, hy1k] at ha'k; exact absurd ha'k.symm (bool_not_ne_self (x1 k))
    have hA_x1j : A (flipBit x1 j) := by
      have hfirst : ∀ z, DirReachIn F A x1 z → z ≠ x1 → ∃ w, AsyncStep F x1 w ∧ A w := by
        intro z hdz
        induction hdz with
        | refl _ => intro hne; exact absurd rfl hne
        | @step u v hr hstep hv ih =>
          intro _
          by_cases hux : u = x1
          · subst hux; exact ⟨v, hstep, hv⟩
          · exact ih hux
      rcases hfirst a' (hA.strongConn x1 a' hx1A ha'A) ha'_ne_x1 with ⟨w, ⟨m, hfm, rfl⟩, hwA⟩
      rcases hfin3 m with rfl | rfl | rfl
      · exact hwA
      · exact absurd (hcan x1 hx1j) (by rw [hx1i] at hfm; exact hfm)
      · exact absurd hy1B (hdisj y1 hwA)
    rcases halias.1 j i hji x1 hx1A with ⟨b', hb'B, hag_b⟩
    have hb'k : b' k = x1 k := hag_b k hkj hki
    have hb'_ne_y1 : b' ≠ y1 := by
      intro heq; rw [heq, hy1k] at hb'k; exact absurd hb'k (bool_not_ne_self (x1 k))
    have hB_y1j : B (flipBit y1 j) := by
      have hfirst : ∀ z, DirReachIn F B y1 z → z ≠ y1 → ∃ w, AsyncStep F y1 w ∧ B w := by
        intro z hdz
        induction hdz with
        | refl _ => intro hne; exact absurd rfl hne
        | @step u v hr hstep hv ih =>
          intro _
          by_cases huy : u = y1
          · subst huy; exact ⟨v, hstep, hv⟩
          · exact ih huy
      rcases hfirst b' (hB.strongConn y1 b' hy1B hb'B) hb'_ne_y1 with ⟨w, ⟨m, hfm, rfl⟩, hwB⟩
      rcases hfin3 m with rfl | rfl | rfl
      · exact hwB
      · exact absurd (hcan y1 hy1j) (by rw [hy1i] at hfm; exact hfm)
      · dsimp [y1] at hwB; rw [flipBit_involutive] at hwB; exact absurd hwB (hdisj x1 hx1A)
    have hnotA_y1i : ¬ A (flipBit y1 i) := by
      intro h
      have h' := hliftA (flipBit y1 i) h (by rw [flipBit_ne y1 hji, hy1j]) (by rw [flipBit_self, hy1i])
      rw [flipBit_involutive] at h'; exact hdisj y1 h' hy1B
    have hnotB_x1i : ¬ B (flipBit x1 i) := by
      intro h
      have h' := hliftB (flipBit x1 i) h (by rw [flipBit_ne x1 hji, hx1j]) (by rw [flipBit_self, hx1i])
      rw [flipBit_involutive] at h'; exact hdisj x1 hx1A h'
    -- Helper to identify any 3-bit state by its (j, i, k) values
    have hB_x1ji : B (flipBit (flipBit x1 j) i) := by
      by_cases hj' : b' j = b
      · by_cases hi' : b' i = c
        · have heq : b' = x1 := funext (fun r => by
            rcases hfin3 r with rfl | rfl | rfl
            · rw [hj', hx1j]
            · rw [hi', hx1i]
            · exact hb'k)
          exact absurd (heq ▸ hb'B) (hdisj x1 hx1A)
        · have hi'' := bool_eq_not_of_ne hi'
          have heq : b' = flipBit x1 i := funext (fun r => by
            rcases hfin3 r with rfl | rfl | rfl
            · rw [flipBit_ne x1 hji, hj', hx1j]
            · rw [flipBit_self, hx1i, hi'']
            · rw [flipBit_ne x1 hki]; exact hb'k)
          exact absurd (heq ▸ hb'B) hnotB_x1i
      · have hj'' := bool_eq_not_of_ne hj'
        by_cases hi' : b' i = c
        · have heq : b' = flipBit x1 j := funext (fun r => by
            rcases hfin3 r with rfl | rfl | rfl
            · rw [flipBit_self, hx1j, hj'']
            · rw [flipBit_ne x1 (fun h => hji h.symm), hi', hx1i]
            · rw [flipBit_ne x1 hkj]; exact hb'k)
          exact absurd (heq ▸ hb'B) (hdisj (flipBit x1 j) hA_x1j)
        · have hi'' := bool_eq_not_of_ne hi'
          have heq : b' = flipBit (flipBit x1 j) i := funext (fun r => by
            rcases hfin3 r with rfl | rfl | rfl
            · rw [flipBit_ne _ hji, flipBit_self, hx1j, hj'']
            · rw [flipBit_self, flipBit_ne x1 (fun h => hji h.symm), hx1i, hi'']
            · rw [flipBit_ne _ hki, flipBit_ne x1 hkj]; exact hb'k)
          rw [← heq]; exact hb'B
    have ha'_eq : a' = flipBit (flipBit y1 j) i := by
      by_cases hj' : a' j = b
      · by_cases hi' : a' i = c
        · have heq : a' = y1 := funext (fun r => by
            rcases hfin3 r with rfl | rfl | rfl
            · rw [hj', hy1j]
            · rw [hi', hy1i]
            · exact ha'k)
          exact absurd hy1B (hdisj y1 (heq ▸ ha'A))
        · have hi'' := bool_eq_not_of_ne hi'
          have heq : a' = flipBit y1 i := funext (fun r => by
            rcases hfin3 r with rfl | rfl | rfl
            · rw [flipBit_ne y1 hji, hj', hy1j]
            · rw [flipBit_self, hy1i, hi'']
            · rw [flipBit_ne y1 hki]; exact ha'k)
          exact absurd (heq ▸ ha'A) hnotA_y1i
      · have hj'' := bool_eq_not_of_ne hj'
        by_cases hi' : a' i = c
        · have heq : a' = flipBit y1 j := funext (fun r => by
            rcases hfin3 r with rfl | rfl | rfl
            · rw [flipBit_self, hy1j, hj'']
            · rw [flipBit_ne y1 (fun h => hji h.symm), hi', hy1i]
            · rw [flipBit_ne y1 hkj]; exact ha'k)
          exact absurd hB_y1j (hdisj (flipBit y1 j) (heq ▸ ha'A))
        · have hi'' := bool_eq_not_of_ne hi'
          funext r
          rcases hfin3 r with rfl | rfl | rfl
          · rw [flipBit_ne _ hji, flipBit_self, hy1j, hj'']
          · rw [flipBit_self, flipBit_ne y1 (fun h => hji h.symm), hy1i, hi'']
          · rw [flipBit_ne _ hki, flipBit_ne y1 hkj]; exact ha'k
    have hfirst_undir : ∀ z, ReachIn A a' z → z ≠ a' → ∃ m, A (flipBit a' m) := by
      intro z hrz
      induction hrz with
      | refl _ => intro hne; exact absurd rfl hne
      | @step u v hr hadj hv ih =>
        intro _
        by_cases hua : u = a'
        · subst hua; rcases hadj with ⟨m, rfl⟩; exact ⟨m, hv⟩
        · exact ih hua
    rcases hfirst_undir x1 (bscc_connected hA a' x1 ha'A hx1A) (fun h => ha'_ne_x1 h.symm) with ⟨m, hmA⟩
    rw [ha'_eq] at hmA
    rcases hfin3 m with hmj | hmi | hmk
    · rw [hmj] at hmA
      rw [flipBit_comm (flipBit y1 j) (fun h => hji h.symm), flipBit_involutive] at hmA
      exact hnotA_y1i hmA
    · rw [hmi, flipBit_involutive] at hmA
      exact hdisj (flipBit y1 j) hmA hB_y1j
    · rw [hmk] at hmA
      have heq : flipBit (flipBit (flipBit y1 j) i) k = flipBit (flipBit x1 j) i := by
        rw [flipBit_comm (flipBit y1 j) (fun h => hki h.symm),
            flipBit_comm y1 (fun h => hkj h.symm)]
        dsimp [y1]; rw [flipBit_involutive]
      rw [heq] at hmA
      exact hdisj _ hmA hB_x1ji
  · have hAslice : ∀ x, A x → x j = !b := fun x hx => bool_eq_not_of_ne (fun hxj => hAhit ⟨x, hx, hxj⟩)
    have hBslice : ∀ y, B y → y j = !b := by
      intro y hy
      rcases halias.2 i k (fun h => hki h.symm) y hy with ⟨x, hxA, hag⟩
      have h1 := hag j hji (fun h => hkj h.symm)
      rw [hAslice x hxA] at h1
      exact h1.symm
    exact same_slice_impossible hn3 hdisj halias (bscc_connected hA) hA.nonempty hB.nonempty j (!b) hAslice hBslice

/-! ### Master Theorem: Universal All-n Canalizing (n-2)-Observability (ALL n >= 3) -/

theorem universal_canalizing_observability {n : Nat} (hn : 3 ≤ n)
    {F : State n → State n} {A B : State n → Prop}
    (hA : IsBSCC F A) (hB : IsBSCC F B)
    (hdisj : DisjointSets A B) (halias : AliasedNMinus2 A B)
    (i : Fin n) (hcan : IsCanalizing F i) : False := by
  rcases hcan with ⟨j, b, c, hrule⟩
  by_cases hji : j = i
  · subst hji
    by_cases hcb : c = b
    · subst hcb; exact self_canalizing_trap_impossible hn hA hB hdisj halias j c hrule
    · have hcn := bool_eq_not_of_ne hcb
      subst hcn; exact self_canalizing_repeller_impossible hn hA hB hdisj halias j b hrule
  · by_cases hn3 : n = 3
    · exact external_canalizing_impossible_n_eq_3 hn3 hA hB hdisj halias hji b c hrule
    · exact external_canalizing_impossible_n_ge_4 (by omega) hA hB hdisj halias hji b c hrule

end AllNCanalizingObservability

#print axioms AllNCanalizingObservability.same_slice_impossible
#print axioms AllNCanalizingObservability.self_canalizing_trap_impossible
#print axioms AllNCanalizingObservability.self_canalizing_repeller_impossible
#print axioms AllNCanalizingObservability.external_canalizing_impossible_n_ge_4
#print axioms AllNCanalizingObservability.external_canalizing_impossible_n_eq_3
#print axioms AllNCanalizingObservability.universal_canalizing_observability
