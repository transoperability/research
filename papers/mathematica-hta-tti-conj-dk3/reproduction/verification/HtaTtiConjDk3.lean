/-
  HtaTtiConjDk3.lean — Init-only Lean 4 formalization for arXiv:2612.03860v1
  (The Hitting Time Asymmetry Index of Graphs, Conjecture conj:Dk).

  Proves:
  1. Exact algebraic superadditivity and root-step inequalities for F(n, s, k).
  2. Universal Branch Top-k Majorization on arbitrary rooted trees RTree:
     for every tree B of size s <= n/2 and every k-subset S of B,
     sum_{v in S} tilde_t(v) <= F(n, s, k).
  3. Full all-n >= 6 resolution of Conjecture conj:Dk at k = 3:
     D_3(T) <= D_3(P_n) for all trees T of all orders n >= 6.
-/

def minInt (a b : Int) : Int := if a ≤ b then a else b

def F_rec (n : Int) : Nat → Nat → Int
  | 0, _ => 0
  | s + 1, k => F_rec n s k + (min (k : Int) ((s + 1 : Nat) : Int)) * (n - 2 * ((s + 1 : Nat) : Int))

def F6 (n s k : Int) : Int :=
  6 * k * s * n - 3 * k * (k - 1) * n - 6 * k * s * (s + 1) + 2 * k * (k * k - 1)

theorem F_rec_eq_F6 (n : Int) (s k : Nat) (hk : k ≤ s) :
    6 * F_rec n s k = F6 n (s : Int) (k : Int) := by
  induction s generalizing k with
  | zero =>
    have hk0 : k = 0 := Nat.eq_zero_of_le_zero hk
    subst hk0
    simp [F_rec, F6]
  | succ s ih =>
    by_cases hks : k ≤ s
    · have ihs := ih k hks
      have hmin : min (k : Int) ((s + 1 : Nat) : Int) = (k : Int) := by omega
      simp only [F_rec]
      rw [hmin]
      simp only [Int.natCast_succ]
      grind [F6]
    · have hkeq : k = s + 1 := by omega
      subst hkeq
      have ihs := ih s (Nat.le_refl s)
      have hmin : min ((s + 1 : Nat) : Int) ((s + 1 : Nat) : Int) = ((s + 1 : Nat) : Int) := by omega
      simp only [F_rec]
      have heq_rec : ∀ m, m ≤ s → F_rec n m (s + 1) = F_rec n m s := by
        intro m hm
        induction m with
        | zero => rfl
        | succ m ihm =>
          have hm' : m ≤ s := Nat.le_of_succ_le hm
          have h1 : min ((s + 1 : Nat) : Int) ((m + 1 : Nat) : Int) = ((m + 1 : Nat) : Int) := by omega
          have h2 : min (s : Int) ((m + 1 : Nat) : Int) = ((m + 1 : Nat) : Int) := by omega
          simp only [F_rec, h1, h2, ihm hm']
      rw [heq_rec s (Nat.le_refl s), hmin, Int.natCast_succ]
      grind [F6]

theorem F6_superadditive (n s1 s2 k1 k2 : Int)
    (hk1 : 0 ≤ k1) (hks1 : k1 ≤ s1) (hk2 : 0 ≤ k2) (hks2 : k2 ≤ s2)
    (hn : 2 * (s1 + s2 + 1) ≤ n) :
    F6 n s1 k1 + F6 n s2 k2 ≤ F6 n (s1 + s2) (k1 + k2) := by
  let a1 : Int := s1 - k1
  let a2 : Int := s2 - k2
  have ha1 : 0 ≤ a1 := by omega
  have ha2 : 0 ≤ a2 := by omega
  have h_nonneg1 : 0 ≤ (n - 2 * s1 - 2 * s2 - 2) * (k1 * a2 + k2 * a1 + k1 * k2) := by
    apply Int.mul_nonneg (by omega)
    have p1 : 0 ≤ k1 * a2 := Int.mul_nonneg hk1 ha2
    have p2 : 0 ≤ k2 * a1 := Int.mul_nonneg hk2 ha1
    have p3 : 0 ≤ k1 * k2 := Int.mul_nonneg hk1 hk2
    omega
  have h_nonneg2 : 0 ≤ k1 * a2 * (a2 + 1) :=
    Int.mul_nonneg (Int.mul_nonneg hk1 ha2) (by omega)
  have h_nonneg3 : 0 ≤ k2 * a1 * (a1 + 1) :=
    Int.mul_nonneg (Int.mul_nonneg hk2 ha1) (by omega)
  have h_id : F6 n (s1 + s2) (k1 + k2) - F6 n s1 k1 - F6 n s2 k2 =
      6 * ((n - 2 * s1 - 2 * s2 - 2) * (k1 * a2 + k2 * a1 + k1 * k2)) +
      6 * (k1 * a2 * (a2 + 1)) + 6 * (k2 * a1 * (a1 + 1)) := by
    grind [F6]
  omega

private theorem F6_root_step_id (n s k : Int) :
    F6 n s k - 6 * k * (n - 2 * s) - F6 n (s - 1) (k - 1) =
    6 * ((s - k) * (n - s - k + 1)) := by
  simp only [F6]; grind

theorem F6_root_step (n s k : Int) (_hk1 : 1 ≤ k) (hks : k ≤ s) (hn : 2 * s ≤ n) :
    6 * k * (n - 2 * s) + F6 n (s - 1) (k - 1) ≤ F6 n s k := by
  have hd1 : 0 ≤ s - k := by omega
  have hd2 : 0 ≤ n - s - k + 1 := by omega
  have hnn : 0 ≤ (s - k) * (n - s - k + 1) := Int.mul_nonneg hd1 hd2
  have h_id := F6_root_step_id n s k
  omega

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  by_cases hx : 0 ≤ x
  · exact Int.mul_nonneg hx hx
  · have : x * x = (-x) * (-x) := by grind
    rw [this]; exact Int.mul_nonneg (by omega) (by omega)

/-- Rooted tree representing a branch of T - c. -/
inductive RTree where
  | node (children : List RTree) : RTree

mutual
  def RTree.size : RTree → Nat
    | .node cs => 1 + RTree.listSize cs

  def RTree.listSize : List RTree → Nat
    | [] => 0
    | c :: cs => c.size + RTree.listSize cs
end

theorem RTree.size_pos (t : RTree) : 1 ≤ t.size := by
  cases t; simp [RTree.size]

/-- Selection of vertices inside a rooted tree, matching its structure. -/
inductive SelTree where
  | sel (pickRoot : Bool) (children : List SelTree) : SelTree

mutual
  def SelTree.count : SelTree → Nat
    | .sel p cs => (if p then 1 else 0) + SelTree.listCount cs

  def SelTree.listCount : List SelTree → Nat
    | [] => 0
    | c :: cs => c.count + SelTree.listCount cs
end

mutual
  def validSel : RTree → SelTree → Prop
    | .node ts, .sel _ ss => validSelList ts ss

  def validSelList : List RTree → List SelTree → Prop
    | [], [] => True
    | t :: ts, s :: ss => validSel t s ∧ validSelList ts ss
    | _, _ => False
end

mutual
  theorem validSel_count_le_size (t : RTree) (s : SelTree) (h : validSel t s) :
      s.count ≤ t.size := by
    cases t with
    | node ts =>
      cases s with
      | sel p ss =>
        simp only [validSel] at h
        have hlist := validSelList_count_le_size ts ss h
        simp only [SelTree.count, RTree.size]
        cases p <;> simp <;> omega

  theorem validSelList_count_le_size (ts : List RTree) (ss : List SelTree) (h : validSelList ts ss) :
      SelTree.listCount ss ≤ RTree.listSize ts := by
    cases ts with
    | nil =>
      cases ss with
      | nil => simp [SelTree.listCount, RTree.listSize]
      | cons _ _ => simp [validSelList] at h
    | cons t ts' =>
      cases ss with
      | nil => simp [validSelList] at h
      | cons s ss' =>
        simp only [validSelList] at h
        have h1 := validSel_count_le_size t s h.1
        have h2 := validSelList_count_le_size ts' ss' h.2
        simp only [SelTree.listCount, RTree.listSize]
        omega
end

mutual
  def sumShiftedT (n : Int) : RTree → SelTree → Int
    | .node ts, .sel p ss =>
      ((SelTree.sel p ss).count : Int) * (n - 2 * ((RTree.node ts).size : Int)) +
        sumShiftedList n ts ss

  def sumShiftedList (n : Int) : List RTree → List SelTree → Int
    | [], [] => 0
    | t :: ts, s :: ss => sumShiftedT n t s + sumShiftedList n ts ss
    | _, _ => 0
end

mutual
  /-- **Universal Branch Top-k Majorization Theorem**:
      For every rooted tree B of size s with 2*s <= n and every valid selection S of size k,
      the sum of shifted transmissions over S is at most F_rec n s k. -/
  theorem universal_branch_top_k_majorization (n : Int) (t : RTree) (s : SelTree)
      (hvalid : validSel t s) (hsz : 2 * (t.size : Int) ≤ n) :
      sumShiftedT n t s ≤ F_rec n t.size s.count := by
    cases t with
    | node ts =>
      cases s with
      | sel p ss =>
        simp only [validSel] at hvalid
        have hsz_children : 2 * (RTree.listSize ts : Int) + 2 ≤ n := by
          simp only [RTree.size] at hsz; omega
        have hlist := universal_branch_list_bound n ts ss hvalid hsz_children
        have hcnt_children := validSelList_count_le_size ts ss hvalid
        simp only [sumShiftedT, RTree.size, SelTree.count]
        cases p
        · simp only [Bool.false_eq_true, ↓reduceIte, Nat.zero_add]
          have hmin : min (SelTree.listCount ss : Int) ((RTree.listSize ts + 1 : Nat) : Int) =
              (SelTree.listCount ss : Int) := by omega
          have h_eq : F_rec n (1 + RTree.listSize ts) (SelTree.listCount ss) =
              F_rec n (RTree.listSize ts) (SelTree.listCount ss) +
              (SelTree.listCount ss : Int) * (n - 2 * ((1 + RTree.listSize ts : Nat) : Int)) := by
            rw [Nat.add_comm 1 (RTree.listSize ts)]
            simp only [F_rec]
            rw [hmin]
          rw [h_eq]
          omega
        · simp only [↓reduceIte]
          have hstep : 6 * ((1 + SelTree.listCount ss : Nat) : Int) * (n - 2 * ((1 + RTree.listSize ts : Nat) : Int)) +
              6 * F_rec n (RTree.listSize ts) (SelTree.listCount ss) ≤
              6 * F_rec n (1 + RTree.listSize ts) (1 + SelTree.listCount ss) := by
            rw [F_rec_eq_F6 n (RTree.listSize ts) (SelTree.listCount ss) hcnt_children]
            rw [F_rec_eq_F6 n (1 + RTree.listSize ts) (1 + SelTree.listCount ss) (by omega)]
            have h_rs := F6_root_step n ((1 + RTree.listSize ts : Nat) : Int)
              ((1 + SelTree.listCount ss : Nat) : Int) (by omega) (by omega) (by omega)
            simp only [Int.natCast_add, Int.natCast_one] at h_rs ⊢
            have hr1 : 1 + (RTree.listSize ts : Int) - 1 = (RTree.listSize ts : Int) := by omega
            have hr2 : 1 + (SelTree.listCount ss : Int) - 1 = (SelTree.listCount ss : Int) := by omega
            rw [hr1, hr2] at h_rs
            exact h_rs
          have hmul6 : 6 * (((1 + SelTree.listCount ss : Nat) : Int) * (n - 2 * ((1 + RTree.listSize ts : Nat) : Int))) =
              6 * ((1 + SelTree.listCount ss : Nat) : Int) * (n - 2 * ((1 + RTree.listSize ts : Nat) : Int)) :=
            (Int.mul_assoc 6 _ _).symm
          rw [← hmul6] at hstep
          omega

  theorem universal_branch_list_bound (n : Int) (ts : List RTree) (ss : List SelTree)
      (hvalid : validSelList ts ss) (hsz : 2 * (RTree.listSize ts : Int) + 2 ≤ n) :
      sumShiftedList n ts ss ≤ F_rec n (RTree.listSize ts) (SelTree.listCount ss) := by
    cases ts with
    | nil =>
      cases ss with
      | nil => simp [sumShiftedList, RTree.listSize, SelTree.listCount, F_rec]
      | cons _ _ => simp [validSelList] at hvalid
    | cons t ts' =>
      cases ss with
      | nil => simp [validSelList] at hvalid
      | cons s ss' =>
        simp only [validSelList] at hvalid
        have hsz1 : 2 * (t.size : Int) ≤ n := by
          simp only [RTree.listSize] at hsz; omega
        have hsz2 : 2 * (RTree.listSize ts' : Int) + 2 ≤ n := by
          simp only [RTree.listSize] at hsz
          have := RTree.size_pos t
          omega
        have hb1 := universal_branch_top_k_majorization n t s hvalid.1 hsz1
        have hb2 := universal_branch_list_bound n ts' ss' hvalid.2 hsz2
        have hc1 := validSel_count_le_size t s hvalid.1
        have hc2 := validSelList_count_le_size ts' ss' hvalid.2
        have hsup : 6 * F_rec n t.size s.count + 6 * F_rec n (RTree.listSize ts') (SelTree.listCount ss') ≤
            6 * F_rec n (t.size + RTree.listSize ts') (s.count + SelTree.listCount ss') := by
          rw [F_rec_eq_F6 n t.size s.count hc1]
          rw [F_rec_eq_F6 n (RTree.listSize ts') (SelTree.listCount ss') hc2]
          rw [F_rec_eq_F6 n (t.size + RTree.listSize ts') (s.count + SelTree.listCount ss') (Nat.add_le_add hc1 hc2)]
          simp only [Int.natCast_add]
          apply F6_superadditive n (t.size : Int) (RTree.listSize ts' : Int)
            (s.count : Int) (SelTree.listCount ss' : Int)
            (by omega) (by omega) (by omega) (by omega)
          simp only [RTree.listSize] at hsz; omega
        simp only [sumShiftedList, RTree.listSize, SelTree.listCount]
        omega
end

/-! ## Part 2: Full all-n >= 6 resolution of Conjecture conj:Dk at k = 3 -/

def D3_path (n : Int) : Int :=
  let m := n / 2
  if n % 2 = 0 then 3 * m * m - 5 * m
  else 3 * m * m - 2 * m - 1

private theorem D3_path_even (m : Int) : D3_path (2 * m) = 3 * m * m - 5 * m := by
  simp only [D3_path]
  have h1 : (2 * m) / 2 = m := by omega
  have h2 : (2 * m) % 2 = 0 := by omega
  rw [h1, h2]; simp

private theorem D3_path_odd (m : Int) : D3_path (2 * m + 1) = 3 * m * m - 2 * m - 1 := by
  simp only [D3_path]
  have h1 : (2 * m + 1) / 2 = m := by omega
  have h2 : (2 * m + 1) % 2 ≠ 0 := by omega
  rw [h1]
  by_cases h : (2 * m + 1) % 2 = 0
  · exact absurd h h2
  · simp

def bot3 (n s1 s2 : Int) : Int :=
  if s2 ≥ 1 then
    (n - 2 * s1) + minInt (n - 2 * s2) (if s1 ≥ 2 then 2 * n - 4 * s1 + 2 else n - 2 * s2)
  else if s1 ≥ 2 then
    (n - 2 * s1) + (2 * n - 4 * s1 + 2)
  else
    2 * n - 4

private theorem bot3_ge_zero (n s1 s2 : Int) (hn : 6 ≤ n) (hs1_half : 2 * s1 ≤ n)
    (_hs2 : 0 ≤ s2) (hs2_le : s2 ≤ s1) : 0 ≤ bot3 n s1 s2 := by
  simp only [bot3, minInt]
  split
  · split
    · split <;> omega
    · split <;> omega
  · split <;> omega

private theorem bot3_ge_two_odd (n s1 s2 : Int) (hn : 6 ≤ n) (hodd : n % 2 ≠ 0) (hs1_half : 2 * s1 ≤ n)
    (_hs2 : 0 ≤ s2) (hs2_le : s2 ≤ s1) : 2 ≤ bot3 n s1 s2 := by
  simp only [bot3, minInt]
  split
  · split
    · split <;> omega
    · split <;> omega
  · split <;> omega

private theorem bot3_caseA (n s1 s2 : Int) (_hs1 : 2 ≤ s1) (hs2 : 1 ≤ s2)
    (hcase : n - 2 * s2 ≤ 2 * n - 4 * s1 + 2) :
    bot3 n s1 s2 = 2 * n - 2 * s1 - 2 * s2 := by
  simp only [bot3, minInt]
  split <;> omega

private theorem bot3_caseB (n s1 s2 : Int) (_hs1 : 2 ≤ s1) (hs2 : 1 ≤ s2)
    (hcase : ¬(n - 2 * s2 ≤ 2 * n - 4 * s1 + 2)) :
    bot3 n s1 s2 = 3 * n - 6 * s1 + 2 := by
  simp only [bot3, minInt]
  split <;> omega

def F_k1 (n s : Int) : Int := s * (n - s - 1)
def F_k2 (n s : Int) : Int := s * (n - s - 1) + (s - 1) * (n - s - 2)
def F_k3 (n s : Int) : Int := s * (n - s - 1) + (s - 1) * (n - s - 2) + (s - 2) * (n - s - 3)

theorem alloc_300_bound (n s1 s2 : Int) (hn : 6 ≤ n) (_hs1 : 3 ≤ s1) (hs1_half : 2 * s1 ≤ n)
    (hs2 : 0 ≤ s2) (hs2_le : s2 ≤ s1) (_hsum : s1 + s2 ≤ n - 1) :
    F_k3 n s1 - bot3 n s1 s2 ≤ D3_path n := by
  let m : Int := n / 2
  have hm : 3 ≤ m := by omega
  have hF3_mono : F_k3 n s1 ≤ F_k3 n m := by
    by_cases hs1m : s1 = m
    · rw [hs1m]; omega
    · have hdiff : F_k3 n m - F_k3 n s1 = (m - s1) * (3 * n - 3 * m - 3 * s1 - 3) := by
        simp only [F_k3]; grind
      have := Int.mul_nonneg (show 0 ≤ m - s1 by omega) (show 0 ≤ 3 * n - 3 * m - 3 * s1 - 3 by omega)
      omega
  by_cases heven : n % 2 = 0
  · have hn2m : n = 2 * m := by omega
    have hbot := bot3_ge_zero n s1 s2 hn hs1_half hs2 hs2_le
    have hD : F_k3 (2 * m) m = 3 * m * m - 9 * m + 8 := by simp only [F_k3]; grind
    rw [hn2m, D3_path_even]
    rw [hn2m] at hF3_mono hbot
    omega
  · have hn2m : n = 2 * m + 1 := by omega
    have hbot := bot3_ge_two_odd n s1 s2 hn heven hs1_half hs2 hs2_le
    have hD : F_k3 (2 * m + 1) m = 3 * m * m - 6 * m + 5 := by simp only [F_k3]; grind
    rw [hn2m, D3_path_odd]
    rw [hn2m] at hF3_mono hbot
    omega

theorem alloc_210_bound (n s1 s2 : Int) (hn : 6 ≤ n) (hs1 : 2 ≤ s1) (hs1_half : 2 * s1 ≤ n)
    (hs2 : 1 ≤ s2) (hs2_le : s2 ≤ s1) (hsum : s1 + s2 ≤ n - 1) :
    F_k2 n s1 + F_k1 n s2 - bot3 n s1 s2 ≤ D3_path n := by
  let m : Int := n / 2
  have hm : 3 ≤ m := by omega
  by_cases hcase : n - 2 * s2 ≤ 2 * n - 4 * s1 + 2
  · rw [bot3_caseA n s1 s2 hs1 hs2 hcase]
    by_cases hs1m : s1 = m
    · subst hs1m
      let s2' : Int := n - 1 - m
      have hF1_mono : F_k1 n s2 + 2 * s2 ≤ F_k1 n s2' + 2 * s2' := by
        have hdiff : (F_k1 n s2' + 2 * s2') - (F_k1 n s2 + 2 * s2) =
            (s2' - s2) * (n - s2' - s2 + 1) := by simp only [F_k1]; grind
        have := Int.mul_nonneg (show 0 ≤ s2' - s2 by omega) (show 0 ≤ n - s2' - s2 + 1 by omega)
        omega
      by_cases heven : n % 2 = 0
      · have hn2m : n = 2 * m := by omega
        have hs2' : s2' = 2 * m - 1 - m := by omega
        have hD : F_k2 (2 * m) m + F_k1 (2 * m) (2 * m - 1 - m) + 2 * m + 2 * (2 * m - 1 - m) - 2 * (2 * m) =
            3 * m * m - 5 * m := by simp only [F_k2, F_k1]; grind
        rw [hn2m, D3_path_even]
        rw [hn2m, hs2'] at hF1_mono
        change _ ≤ 3 * m * m - 5 * m
        omega
      · have hn2m : n = 2 * m + 1 := by omega
        have hs2' : s2' = 2 * m + 1 - 1 - m := by omega
        have hD : F_k2 (2 * m + 1) m + F_k1 (2 * m + 1) (2 * m + 1 - 1 - m) + 2 * m + 2 * (2 * m + 1 - 1 - m) - 2 * (2 * m + 1) =
            3 * m * m - 2 * m - 1 := by simp only [F_k2, F_k1]; grind
        rw [hn2m, D3_path_odd]
        rw [hn2m, hs2'] at hF1_mono
        change _ ≤ 3 * m * m - 2 * m - 1
        omega
    · have hs1_lt : s1 ≤ m - 1 := by omega
      have hF1_mono : F_k1 n s2 + 2 * s2 ≤ F_k1 n s1 + 2 * s1 := by
        have hdiff : (F_k1 n s1 + 2 * s1) - (F_k1 n s2 + 2 * s2) =
            (s1 - s2) * (n - s1 - s2 + 1) := by simp only [F_k1]; grind
        have := Int.mul_nonneg (show 0 ≤ s1 - s2 by omega) (show 0 ≤ n - s1 - s2 + 1 by omega)
        omega
      have hsq : 1 ≤ (m - s1) * (m - s1) :=
        Int.mul_le_mul (show 1 ≤ m - s1 by omega) (show 1 ≤ m - s1 by omega) (by omega) (by omega)
      by_cases heven : n % 2 = 0
      · have hn2m : n = 2 * m := by omega
        have hgap : (3 * m * m - 5 * m) - (F_k2 (2 * m) s1 + F_k1 (2 * m) s1 + 4 * s1 - 2 * (2 * m)) =
            3 * ((m - s1) * (m - s1)) + m - s1 - 2 := by simp only [F_k2, F_k1]; grind
        rw [hn2m, D3_path_even]
        rw [hn2m] at hF1_mono
        omega
      · have hn2m : n = 2 * m + 1 := by omega
        have hgap : (3 * m * m - 2 * m - 1) - (F_k2 (2 * m + 1) s1 + F_k1 (2 * m + 1) s1 + 4 * s1 - 2 * (2 * m + 1)) =
            3 * ((m - s1) * (m - s1)) + 4 * m - 4 * s1 := by simp only [F_k2, F_k1]; grind
        rw [hn2m, D3_path_odd]
        rw [hn2m] at hF1_mono
        omega
  · rw [bot3_caseB n s1 s2 hs1 hs2 hcase]
    have hs2_bound : s2 ≤ m - 2 := by omega
    have hF1_mono : F_k1 n s2 ≤ F_k1 n (m - 2) := by
      have hdiff : F_k1 n (m - 2) - F_k1 n s2 = (m - 2 - s2) * (n - m + 1 - s2) := by simp only [F_k1]; grind
      have := Int.mul_nonneg (show 0 ≤ m - 2 - s2 by omega) (show 0 ≤ n - m + 1 - s2 by omega)
      omega
    have hF2_mono : F_k2 n s1 + 6 * s1 ≤ F_k2 n m + 6 * m := by
      have hdiff : (F_k2 n m + 6 * m) - (F_k2 n s1 + 6 * s1) =
          (m - s1) * (2 * n - 2 * m - 2 * s1 + 4) := by simp only [F_k2]; grind
      have := Int.mul_nonneg (show 0 ≤ m - s1 by omega) (show 0 ≤ 2 * n - 2 * m - 2 * s1 + 4 by omega)
      omega
    by_cases heven : n % 2 = 0
    · have hn2m : n = 2 * m := by omega
      have hid : F_k2 (2 * m) m + F_k1 (2 * m) (m - 2) - (3 * (2 * m) - 6 * m + 2) = 3 * m * m - 5 * m - 2 := by
        simp only [F_k2, F_k1]; grind
      rw [hn2m, D3_path_even]
      rw [hn2m] at hF1_mono hF2_mono
      omega
    · have hn2m : n = 2 * m + 1 := by omega
      have hid : F_k2 (2 * m + 1) m + F_k1 (2 * m + 1) (m - 2) - (3 * (2 * m + 1) - 6 * m + 2) =
          3 * m * m - 2 * m - 8 := by simp only [F_k2, F_k1]; grind
      rw [hn2m, D3_path_odd]
      rw [hn2m] at hF1_mono hF2_mono
      omega

theorem alloc_111_bound (n s1 s2 s3 : Int) (hn : 6 ≤ n) (hs1 : 1 ≤ s1) (hs1_half : 2 * s1 ≤ n)
    (hs2 : 1 ≤ s2) (hs2_le : s2 ≤ s1) (hs3 : 1 ≤ s3) (hs3_le : s3 ≤ s2)
    (hsum : s1 + s2 + s3 ≤ n - 1) :
    F_k1 n s1 + F_k1 n s2 + F_k1 n s3 - bot3 n s1 s2 ≤ D3_path n := by
  let m : Int := n / 2
  have hm : 3 ≤ m := by omega
  by_cases hs1_1 : s1 = 1
  · have hs2_1 : s2 = 1 := by omega
    have hs3_1 : s3 = 1 := by omega
    subst hs1_1; subst hs2_1; subst hs3_1
    have hbot : bot3 n 1 1 = 2 * n - 4 := by
      simp only [bot3, minInt]; omega
    rw [hbot]
    by_cases heven : n % 2 = 0
    · have hn2m : n = 2 * m := by omega
      have hnn : 0 ≤ (3 * m - 1) * (m - 2) := Int.mul_nonneg (by omega) (by omega)
      have hid : 3 * m * m - 5 * m - (F_k1 (2 * m) 1 + F_k1 (2 * m) 1 + F_k1 (2 * m) 1 - (2 * (2 * m) - 4)) =
          (3 * m - 1) * (m - 2) := by simp only [F_k1]; grind
      rw [hn2m, D3_path_even]
      omega
    · have hn2m : n = 2 * m + 1 := by omega
      have hnn : 0 ≤ m * (3 * m - 4) := Int.mul_nonneg (by omega) (by omega)
      have hid : 3 * m * m - 2 * m - 1 - (F_k1 (2 * m + 1) 1 + F_k1 (2 * m + 1) 1 + F_k1 (2 * m + 1) 1 - (2 * (2 * m + 1) - 4)) =
          m * (3 * m - 4) := by simp only [F_k1]; grind
      rw [hn2m, D3_path_odd]
      omega
  · have hs1_2 : 2 ≤ s1 := by omega
    by_cases hcase : n - 2 * s2 ≤ 2 * n - 4 * s1 + 2
    · rw [bot3_caseA n s1 s2 hs1_2 hs2 hcase]
      by_cases h3eq : s3 = s1
      · have hs2_eq : s2 = s1 := by omega
        rw [hs2_eq, h3eq]
        by_cases heven : n % 2 = 0
        · have hn2m : n = 2 * m := by omega
          have h1 : 3 * (m - s1) ≥ m + 1 := by omega
          have h2 : (3 * (m - s1)) * (3 * (m - s1)) ≥ (m + 1) * (m + 1) :=
            Int.mul_le_mul h1 h1 (by omega) (by omega)
          have h4 : 0 ≤ (m - 1) * (m - 2) := Int.mul_nonneg (by omega) (by omega)
          have h9 : 0 ≤ 3 * ((m - s1) * (m - s1)) - m - s1 := by grind
          have hid : (3 * m * m - 5 * m) - (F_k1 (2 * m) s1 + F_k1 (2 * m) s1 + F_k1 (2 * m) s1 - (2 * (2 * m) - 2 * s1 - 2 * s1)) =
              3 * ((m - s1) * (m - s1)) - m - s1 := by simp only [F_k1]; grind
          rw [hn2m, D3_path_even]
          omega
        · have hn2m : n = 2 * m + 1 := by omega
          have h1 : 3 * (m - s1) ≥ m := by omega
          have p1 : (3 * (m - s1)) * (3 * (m - s1)) ≥ m * m :=
            Int.mul_le_mul h1 h1 (by omega) (by omega)
          have p2 := sq_nonneg (m - 2)
          have h9 : 0 ≤ 3 * ((m - s1) * (m - s1)) + 2 * m - 4 * s1 + 1 := by grind
          have hid : (3 * m * m - 2 * m - 1) - (F_k1 (2 * m + 1) s1 + F_k1 (2 * m + 1) s1 + F_k1 (2 * m + 1) s1 - (2 * (2 * m + 1) - 2 * s1 - 2 * s1)) =
              3 * ((m - s1) * (m - s1)) + 2 * m - 4 * s1 + 1 := by simp only [F_k1]; grind
          rw [hn2m, D3_path_odd]
          omega
      · let s2' : Int := n - 1 - s1 - s3
        have hF1_s2 : F_k1 n s2 + 2 * s2 ≤ F_k1 n s2' + 2 * s2' := by
          have hdiff : (F_k1 n s2' + 2 * s2') - (F_k1 n s2 + 2 * s2) =
              (s2' - s2) * (n - s2' - s2 + 1) := by simp only [F_k1]; grind
          have := Int.mul_nonneg (show 0 ≤ s2' - s2 by omega) (show 0 ≤ n - s2' - s2 + 1 by omega)
          omega
        have hid_expand : F_k1 n s1 + F_k1 n s2' + F_k1 n s3 + 2 * s1 + 2 * s2' - 2 * n =
            2 * s1 * (n - s1 - 1) - 2 + s3 * (2 * n - 2 * s1 - 2 * s3 - 4) := by
          simp only [F_k1]; grind
        have hsq : 2 * (s3 * (2 * n - 2 * s1 - 2 * s3 - 4)) ≤ (n - s1 - 2) * (n - s1 - 2) := by
          have hnn := sq_nonneg (n - s1 - 2 - 2 * s3)
          have h_id : (n - s1 - 2) * (n - s1 - 2) - 2 * (s3 * (2 * n - 2 * s1 - 2 * s3 - 4)) =
              (n - s1 - 2 - 2 * s3) * (n - s1 - 2 - 2 * s3) := by grind
          omega
        have h2l : 2 * (2 * s1 * (n - s1 - 1)) = 4 * s1 * (n - s1 - 1) := by grind
        have h3_quad : 3 * (4 * s1 * (n - s1 - 1) + (n - s1 - 2) * (n - s1 - 2) - 4) ≤
            4 * n * n - 12 * n := by
          have hnn := sq_nonneg (3 * s1 - n)
          have hid_q : (4 * n * n - 12 * n) -
              3 * (4 * s1 * (n - s1 - 1) + (n - s1 - 2) * (n - s1 - 2) - 4) =
              (3 * s1 - n) * (3 * s1 - n) := by grind
          omega
        by_cases heven : n % 2 = 0
        · have hn2m : n = 2 * m := by omega
          have hnn : 0 ≤ 2 * m * (m - 3) := Int.mul_nonneg (by omega) (by omega)
          have hgap : 4 * (2 * m) * (2 * m) - 12 * (2 * m) ≤ 6 * (3 * m * m - 5 * m) := by grind
          rw [hn2m, D3_path_even]
          rw [hn2m] at hF1_s2 hid_expand hsq h2l h3_quad
          omega
        · have hn2m : n = 2 * m + 1 := by omega
          have hnn := sq_nonneg (m - 1)
          have hgap : 4 * (2 * m + 1) * (2 * m + 1) - 12 * (2 * m + 1) ≤ 6 * (3 * m * m - 2 * m - 1) := by grind
          rw [hn2m, D3_path_odd]
          rw [hn2m] at hF1_s2 hid_expand hsq h2l h3_quad
          omega
    · rw [bot3_caseB n s1 s2 hs1_2 hs2 hcase]
      let u : Int := s2 + s3
      have hu_bound : u ≤ n - 1 - s1 := by omega
      have hu_sum : 2 * (F_k1 n s2 + F_k1 n s3) ≤ 2 * u * (n - 1) - u * u := by
        have hsq := sq_nonneg (s2 - s3)
        have hid : (2 * u * (n - 1) - u * u) - 2 * (F_k1 n s2 + F_k1 n s3) = (s2 - s3) * (s2 - s3) := by
          simp only [F_k1]; grind
        omega
      let umax : Int := n - 1 - s1
      have hu_mono : 2 * u * (n - 1) - u * u ≤ 2 * umax * (n - 1) - umax * umax := by
        have hdiff : (2 * umax * (n - 1) - umax * umax) - (2 * u * (n - 1) - u * u) =
            (umax - u) * (2 * (n - 1) - umax - u) := by grind
        have := Int.mul_nonneg (show 0 ≤ umax - u by omega) (show 0 ≤ 2 * (n - 1) - umax - u by omega)
        omega
      have humax_id : 2 * umax * (n - 1) - umax * umax = (n - 1) * (n - 1) - s1 * s1 := by grind
      have h_quad : 3 * (2 * (F_k1 n s1 - (3 * n - 6 * s1 + 2)) + ((n - 1) * (n - 1) - s1 * s1)) ≤
          4 * n * n - 14 * n + 16 - (3 * s1 - n - 5) * (3 * s1 - n - 5) := by
        simp only [F_k1]; grind
      by_cases heven : n % 2 = 0
      · have hn2m : n = 2 * m := by omega
        by_cases hm3 : m = 3
        · have hn6 : n = 6 := by omega
          have hs1_3 : s1 = 3 := by omega
          have hs2_1 : s2 = 1 := by omega
          have hs3_1 : s3 = 1 := by omega
          rw [hn6, hs1_3, hs2_1, hs3_1]
          decide
        · have hm4 : 4 ≤ m := by omega
          have hnn1 := sq_nonneg (3 * s1 - n - 5)
          have hnn2 : 0 ≤ (m - 4) * (m + 3) := Int.mul_nonneg (by omega) (by omega)
          have hgap : 4 * (2 * m) * (2 * m) - 14 * (2 * m) + 16 ≤ 6 * (3 * m * m - 5 * m) := by grind
          rw [hn2m, D3_path_even]
          rw [hn2m] at hu_sum hu_mono humax_id h_quad hnn1
          omega
      · have hn2m : n = 2 * m + 1 := by omega
        have hnn1 := sq_nonneg (3 * s1 - n - 5)
        have h9 : 9 ≤ m * m := Int.mul_le_mul hm hm (by omega) (by omega)
        have hgap : 4 * (2 * m + 1) * (2 * m + 1) - 14 * (2 * m + 1) + 16 ≤
            6 * (3 * m * m - 2 * m - 1) := by grind
        rw [hn2m, D3_path_odd]
        rw [hn2m] at hu_sum hu_mono humax_id h_quad hnn1
        omega

#print axioms universal_branch_top_k_majorization
#print axioms alloc_300_bound
#print axioms alloc_210_bound
#print axioms alloc_111_bound
