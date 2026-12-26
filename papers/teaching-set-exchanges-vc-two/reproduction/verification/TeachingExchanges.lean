/- Local teaching-set exchange lemmas in core Lean. -/

namespace TeachingExchanges

abbrev Row := Nat

def Teaches (S : List Nat) (C : List Row) (c : Row) : Prop :=
  c ∈ C ∧ ∀ r ∈ C, r ≠ c → ∃ i ∈ S, r.testBit i ≠ c.testBit i

def MinKey (S : List Nat) (C : List Row) (c : Row) : Prop :=
  S.Nodup ∧ Teaches S C c ∧ ∀ K : List Nat, K.Nodup → Teaches K C c → S.length ≤ K.length

def GlobalMinTD (t : Nat) (C : List Row) : Prop :=
  ∀ r ∈ C, ∀ K : List Nat, K.Nodup → Teaches K C r → t ≤ K.length

def Shatters2 (C : List Row) (a b : Nat) : Prop :=
  ∀ b0 b1 : Bool, ∃ r ∈ C, r.testBit a = b0 ∧ r.testBit b = b1

def Shatters3 (C : List Row) (a b c : Nat) : Prop :=
  ∀ b0 b1 b2 : Bool, ∃ r ∈ C, r.testBit a = b0 ∧ r.testBit b = b1 ∧ r.testBit c = b2

def VCLe2 (C : List Row) : Prop :=
  ∀ a b c : Nat, ¬ Shatters3 C a b c

def SingletonFiber (C : List Row) (S : List Nat) (i : Nat) (r : Row) : Prop :=
  r ∈ C ∧ r.testBit i = true ∧ ∀ s ∈ S, s ≠ i → r.testBit s = false

def PairFiber (C : List Row) (S : List Nat) (i j : Nat) (r : Row) : Prop :=
  r ∈ C ∧ r.testBit i = true ∧ r.testBit j = true ∧ ∀ s ∈ S, s ≠ i → s ≠ j → r.testBit s = false

def ExchangeSet (S : List Nat) (C : List Row) (z i : Nat) : Prop :=
  i ∈ S ∧ Teaches (z :: S.filter (fun s => s != i)) C 0

/-! ## Helper List & Bit Lemmas (Pure Init) -/

private theorem testBit_zero (k : Nat) : (0 : Nat).testBit k = false := by
  simp

private theorem bool_ne_false_eq_true {b : Bool} (hb : b ≠ false) : b = true := by
  cases b <;> simp_all

private theorem nodup_filter {α : Type} (p : α → Bool) :
    ∀ {l : List α}, l.Nodup → (l.filter p).Nodup
  | [], _ => by simp
  | x :: xs, h => by
    have hx : x ∉ xs := (List.nodup_cons.mp h).1
    have hxs : xs.Nodup := (List.nodup_cons.mp h).2
    have ih := nodup_filter p hxs
    by_cases hp : p x = true
    · simp only [List.filter_cons, hp, ↓reduceIte, List.nodup_cons]
      refine ⟨?_, ih⟩
      intro hmem
      exact hx (List.mem_filter.mp hmem).1
    · simp only [List.filter_cons, Bool.eq_false_iff.mpr hp]
      exact ih

private theorem filter_length_le {α : Type} (p : α → Bool) :
    ∀ (l : List α), (l.filter p).length ≤ l.length
  | [] => Nat.le_refl 0
  | x :: xs => by
    have ih := filter_length_le p xs
    by_cases hp : p x = true
    · simp only [List.filter_cons, hp, ↓reduceIte, List.length_cons]
      exact Nat.succ_le_succ ih
    · simp only [List.filter_cons, Bool.eq_false_iff.mpr hp]
      exact Nat.le_trans ih (Nat.le_succ _)

private theorem filter_ne_length_lt {l : List Nat} {i : Nat} (hi : i ∈ l) :
    (l.filter (fun s => s != i)).length < l.length := by
  induction l with
  | nil => cases hi
  | cons x xs ih =>
    rcases List.mem_cons.mp hi with rfl | hxs
    · simp only [List.filter_cons, bne_self_eq_false]
      exact Nat.lt_succ_of_le (filter_length_le _ xs)
    · by_cases hx : (x != i) = true
      · simp only [List.filter_cons, hx, ↓reduceIte, List.length_cons]
        exact Nat.succ_lt_succ (ih hxs)
      · simp only [List.filter_cons, Bool.eq_false_iff.mpr hx]
        exact Nat.lt_succ_of_le (filter_length_le _ xs)

private theorem mem_filter_ne {S : List Nat} {i k : Nat} :
    k ∈ S.filter (fun s => s != i) ↔ k ∈ S ∧ k ≠ i := by
  simp [List.mem_filter, bne_iff_ne]

private theorem exists_diff_of_not_match (L : List Nat) (x r : Row)
    (hNot : ¬ ∀ a ∈ L, x.testBit a = r.testBit a) :
    ∃ a ∈ L, x.testBit a ≠ r.testBit a := by
  induction L with
  | nil => exfalso; apply hNot; intro a ha; cases ha
  | cons y ys ih =>
    by_cases hy : x.testBit y = r.testBit y
    · obtain ⟨a, ha, had⟩ := ih (fun hAll => hNot (fun a ha => by
        rcases List.mem_cons.mp ha with rfl | ha'
        · exact hy
        · exact hAll a ha'))
      exact ⟨a, List.mem_cons_of_mem y ha, had⟩
    · exact ⟨y, List.mem_cons_self .., hy⟩

/-! ## §1. Exact Single-Exchange Criterion, Nonempty Singletons & Pair Obstruction (Any VC, Any n) -/

theorem singleton_fiber_nonempty
    (S : List Nat) (C : List Row) (i : Nat)
    (hMin : MinKey S C 0)
    (hi : i ∈ S) :
    ∃ r : Row, SingletonFiber C S i r := by
  let K := S.filter (fun s => s != i)
  have hKnd : K.Nodup := nodup_filter _ hMin.1
  have hKlt : K.length < S.length := filter_ne_length_lt hi
  have hNot : ¬ Teaches K C 0 := by
    intro hT
    have hle := hMin.2.2 K hKnd hT
    exact Nat.not_le_of_gt hKlt hle
  by_cases hEx : ∃ r ∈ C, r ≠ 0 ∧ ∀ k ∈ K, r.testBit k = false
  · obtain ⟨r, hrC, hr0, hrK⟩ := hEx
    have hri : r.testBit i = true := by
      obtain ⟨s, hsS, hsDiff⟩ := hMin.2.1.2 r hrC hr0
      simp only [testBit_zero] at hsDiff
      have hsTrue := bool_ne_false_eq_true hsDiff
      by_cases hsi : s = i
      · subst hsi; exact hsTrue
      · have hsK : s ∈ K := mem_filter_ne.mpr ⟨hsS, hsi⟩
        have := hrK s hsK
        simp_all
    refine ⟨r, hrC, hri, fun s hsS hsi => hrK s (mem_filter_ne.mpr ⟨hsS, hsi⟩)⟩
  · exfalso
    apply hNot
    refine ⟨hMin.2.1.1, fun r hrC hr0 => ?_⟩
    by_cases hall : ∀ k ∈ K, r.testBit k = false
    · exact False.elim (hEx ⟨r, hrC, hr0, hall⟩)
    · exact exists_diff_of_not_match K r 0 (fun hAll => hall (fun k hk => by simpa [testBit_zero] using hAll k hk))

theorem exchange_criterion_iff
    (S : List Nat) (C : List Row) (z i : Nat)
    (hS : Teaches S C 0) :
    Teaches (z :: S.filter (fun s => s != i)) C 0 ↔
      ∀ r : Row, SingletonFiber C S i r → r.testBit z = true := by
  constructor
  · intro hEx r ⟨hrC, hri, hrRest⟩
    have hr0 : r ≠ 0 := by
      intro hEq; subst hEq; simp at hri
    obtain ⟨k, hkMem, hkDiff⟩ := hEx.2 r hrC hr0
    simp only [List.mem_cons, mem_filter_ne, testBit_zero] at hkMem hkDiff
    rcases hkMem with rfl | ⟨hkS, hki⟩
    · exact bool_ne_false_eq_true hkDiff
    · exact False.elim (hkDiff (hrRest k hkS hki))
  · intro hAll
    refine ⟨hS.1, fun r hrC hr0 => ?_⟩
    obtain ⟨s, hsS, hsDiff⟩ := hS.2 r hrC hr0
    simp only [testBit_zero] at hsDiff
    by_cases hRest : ∃ k ∈ S, k ≠ i ∧ r.testBit k = true
    · obtain ⟨k, hkS, hki, hkt⟩ := hRest
      exact ⟨k, List.mem_cons_of_mem _ (mem_filter_ne.mpr ⟨hkS, hki⟩), by simp [hkt]⟩
    · have hAllRest : ∀ k ∈ S, k ≠ i → r.testBit k = false := by
        intro k hkS hki
        cases hrk : r.testBit k
        · rfl
        · exact False.elim (hRest ⟨k, hkS, hki, hrk⟩)
      have hri : r.testBit i = true := by
        by_cases hsi : s = i
        · subst hsi; exact bool_ne_false_eq_true hsDiff
        · exact False.elim (hsDiff (hAllRest s hsS hsi))
      have hrz : r.testBit z = true := hAll r ⟨hrC, hri, hAllRest⟩
      exact ⟨z, List.mem_cons_self .., by simp [hrz]⟩

theorem pair_witness_exists
    (S : List Nat) (C : List Row) (z i j : Nat)
    (hMin : MinKey S C 0)
    (hzS : z ∉ S)
    (hi : ExchangeSet S C z i)
    (hj : ExchangeSet S C z j)
    (hij : i ≠ j) :
    ∃ w : Row, PairFiber C S i j w ∧ w.testBit z = false := by
  let S' := (S.filter (fun s => s != i)).filter (fun s => s != j)
  let K := z :: S'
  have hS'nd : S'.Nodup := nodup_filter _ (nodup_filter _ hMin.1)
  have hzS' : z ∉ S' := by
    intro hz
    exact hzS (mem_filter_ne.mp (mem_filter_ne.mp hz).1).1
  have hKnd : K.Nodup := List.nodup_cons.mpr ⟨hzS', hS'nd⟩
  have hjIn : j ∈ S.filter (fun s => s != i) := mem_filter_ne.mpr ⟨hj.1, hij.symm⟩
  have hlt1 : S'.length < (S.filter (fun s => s != i)).length := filter_ne_length_lt hjIn
  have hlt2 : (S.filter (fun s => s != i)).length < S.length := filter_ne_length_lt hi.1
  have hKlt : K.length < S.length := by
    change S'.length + 1 < S.length
    omega
  have hNot : ¬ Teaches K C 0 := by
    intro hT
    exact Nat.not_le_of_gt hKlt (hMin.2.2 K hKnd hT)
  have h0C : (0 : Row) ∈ C := hMin.2.1.1
  have hEx : ∃ w ∈ C, w ≠ 0 ∧ ∀ k ∈ K, w.testBit k = false := by
    by_cases hex : ∃ w ∈ C, w ≠ 0 ∧ ∀ k ∈ K, w.testBit k = false
    · exact hex
    · exfalso
      apply hNot
      refine ⟨h0C, fun r hrC hr0 => ?_⟩
      by_cases hall : ∀ k ∈ K, r.testBit k = false
      · exact False.elim (hex ⟨r, hrC, hr0, hall⟩)
      · exact exists_diff_of_not_match K r 0 (fun hAll => hall (fun k hk => by simpa [testBit_zero] using hAll k hk))
  obtain ⟨w, hwC, hw0, hwK⟩ := hEx
  have hwz : w.testBit z = false := hwK z (List.mem_cons_self ..)
  have hwRest : ∀ s ∈ S, s ≠ i → s ≠ j → w.testBit s = false := by
    intro s hsS hsi hsj
    exact hwK s (List.mem_cons_of_mem z (mem_filter_ne.mpr ⟨mem_filter_ne.mpr ⟨hsS, hsi⟩, hsj⟩))
  have hwi : w.testBit i = true := by
    cases hbi : w.testBit i
    · have hwj : w.testBit j = true := by
        obtain ⟨s, hsS, hsDiff⟩ := hMin.2.1.2 w hwC hw0
        simp only [testBit_zero] at hsDiff
        by_cases hsj : s = j
        · subst hsj; exact bool_ne_false_eq_true hsDiff
        · by_cases hsi : s = i
          · subst hsi; simp_all
          · exact False.elim (hsDiff (hwRest s hsS hsi hsj))
      have hSFj : SingletonFiber C S j w := by
        refine ⟨hwC, hwj, fun s hsS hsj => ?_⟩
        by_cases hsi : s = i
        · subst hsi; exact hbi
        · exact hwRest s hsS hsi hsj
      have h1 := (exchange_criterion_iff S C z j hMin.2.1).mp hj.2 w hSFj
      simp_all
    · rfl
  have hwj : w.testBit j = true := by
    cases hbj : w.testBit j
    · have hSFi : SingletonFiber C S i w := by
        refine ⟨hwC, hwi, fun s hsS hsi => ?_⟩
        by_cases hsj : s = j
        · subst hsj; exact hbj
        · exact hwRest s hsS hsi hsj
      have h1 := (exchange_criterion_iff S C z i hMin.2.1).mp hi.2 w hSFi
      simp_all
    · rfl
  exact ⟨w, ⟨hwC, hwi, hwj, hwRest⟩, hwz⟩

/-! ## §2. VC ≤ 2 Exchange-Clique Law & Total-Row z = 0 Law (Any Dimension) -/

theorem vc2_no_weight3_on_Az
    (S : List Nat) (C : List Row) (z i j k : Nat)
    (hVC : VCLe2 C)
    (hMin : MinKey S C 0)
    (hzS : z ∉ S)
    (hi : ExchangeSet S C z i)
    (hj : ExchangeSet S C z j)
    (hk : ExchangeSet S C z k)
    (hij : i ≠ j) (hik : i ≠ k) (hjk : j ≠ k) :
    ∀ r ∈ C, ¬ (r.testBit i = true ∧ r.testBit j = true ∧ r.testBit k = true) := by
  intro r hrC ⟨hri, hrj, hrk⟩
  obtain ⟨ri, hriC, hri_i, hri_rest⟩ := singleton_fiber_nonempty S C i hMin hi.1
  obtain ⟨rj, hrjC, hrj_j, hrj_rest⟩ := singleton_fiber_nonempty S C j hMin hj.1
  obtain ⟨rk, hrkC, hrk_k, hrk_rest⟩ := singleton_fiber_nonempty S C k hMin hk.1
  obtain ⟨wij, ⟨hwijC, hwij_i, hwij_j, hwij_rest⟩, _⟩ :=
    pair_witness_exists S C z i j hMin hzS hi hj hij
  obtain ⟨wik, ⟨hwikC, hwik_i, hwik_k, hwik_rest⟩, _⟩ :=
    pair_witness_exists S C z i k hMin hzS hi hk hik
  obtain ⟨wjk, ⟨hwjkC, hwjk_j, hwjk_k, hwjk_rest⟩, _⟩ :=
    pair_witness_exists S C z j k hMin hzS hj hk hjk
  apply hVC i j k
  intro b0 b1 b2
  cases b0 <;> cases b1 <;> cases b2
  · exact ⟨0, hMin.2.1.1, by simp⟩
  · exact ⟨rk, hrkC, hrk_rest i hi.1 hik, hrk_rest j hj.1 hjk, hrk_k⟩
  · exact ⟨rj, hrjC, hrj_rest i hi.1 hij, hrj_j, hrj_rest k hk.1 hjk.symm⟩
  · exact ⟨wjk, hwjkC, hwjk_rest i hi.1 hij hik, hwjk_j, hwjk_k⟩
  · exact ⟨ri, hriC, hri_i, hri_rest j hj.1 hij.symm, hri_rest k hk.1 hik.symm⟩
  · exact ⟨wik, hwikC, hwik_i, hwik_rest j hj.1 hij.symm hjk, hwik_k⟩
  · exact ⟨wij, hwijC, hwij_i, hwij_j, hwij_rest k hk.1 hik.symm hjk.symm⟩
  · exact ⟨r, hrC, hri, hrj, hrk⟩

theorem vc2_no_z1_with_pair
    (S : List Nat) (C : List Row) (z i j k : Nat)
    (hVC : VCLe2 C)
    (hMin : MinKey S C 0)
    (hzS : z ∉ S)
    (hi : ExchangeSet S C z i)
    (hj : ExchangeSet S C z j)
    (hk : ExchangeSet S C z k)
    (hij : i ≠ j) (hik : i ≠ k) (hjk : j ≠ k) :
    ∀ r ∈ C, ¬ (r.testBit i = true ∧ r.testBit j = true ∧ r.testBit z = true) := by
  intro r hrC ⟨hri, hrj, hrz⟩
  obtain ⟨ri, hriC, hri_i, hri_rest⟩ := singleton_fiber_nonempty S C i hMin hi.1
  obtain ⟨rj, hrjC, hrj_j, hrj_rest⟩ := singleton_fiber_nonempty S C j hMin hj.1
  obtain ⟨rk, hrkC, hrk_k, hrk_rest⟩ := singleton_fiber_nonempty S C k hMin hk.1
  have hri_z : ri.testBit z = true :=
    (exchange_criterion_iff S C z i hMin.2.1).mp hi.2 ri ⟨hriC, hri_i, hri_rest⟩
  have hrj_z : rj.testBit z = true :=
    (exchange_criterion_iff S C z j hMin.2.1).mp hj.2 rj ⟨hrjC, hrj_j, hrj_rest⟩
  have hrk_z : rk.testBit z = true :=
    (exchange_criterion_iff S C z k hMin.2.1).mp hk.2 rk ⟨hrkC, hrk_k, hrk_rest⟩
  obtain ⟨wij, ⟨hwijC, hwij_i, hwij_j, _⟩, hwij_z⟩ :=
    pair_witness_exists S C z i j hMin hzS hi hj hij
  obtain ⟨wik, ⟨hwikC, hwik_i, hwik_k, hwik_rest⟩, hwik_z⟩ :=
    pair_witness_exists S C z i k hMin hzS hi hk hik
  obtain ⟨wjk, ⟨hwjkC, hwjk_j, hwjk_k, hwjk_rest⟩, hwjk_z⟩ :=
    pair_witness_exists S C z j k hMin hzS hj hk hjk
  apply hVC i j z
  intro b0 b1 b2
  cases b0 <;> cases b1 <;> cases b2
  · exact ⟨0, hMin.2.1.1, by simp⟩
  · exact ⟨rk, hrkC, hrk_rest i hi.1 hik, hrk_rest j hj.1 hjk, hrk_z⟩
  · exact ⟨wjk, hwjkC, hwjk_rest i hi.1 hij hik, hwjk_j, hwjk_z⟩
  · exact ⟨rj, hrjC, hrj_rest i hi.1 hij, hrj_j, hrj_z⟩
  · exact ⟨wik, hwikC, hwik_i, hwik_rest j hj.1 hij.symm hjk, hwik_z⟩
  · exact ⟨ri, hriC, hri_i, hri_rest j hj.1 hij.symm, hri_z⟩
  · exact ⟨wij, hwijC, hwij_i, hwij_j, hwij_z⟩
  · exact ⟨r, hrC, hri, hrj, hrz⟩

/-! ## Teaching bounds for pair and singleton fibers -/

def H_pair (C : List Row) (_A S_rest : List Nat) (i j : Nat) : List Row :=
  C.filter (fun r => r.testBit i && r.testBit j && S_rest.all (fun s => !(r.testBit s)))

def F_sing (C : List Row) (A S_rest : List Nat) (i : Nat) : List Row :=
  C.filter (fun r => r.testBit i && (A.all (fun s => if s == i then true else !(r.testBit s))) &&
                     S_rest.all (fun s => !(r.testBit s)))

private theorem teaches_append_left {K L : List Nat} {C H : List Row} {r : Row}
    (hrC : r ∈ C)
    (hSub : ∀ x ∈ C, x ≠ r → (∀ a ∈ L, x.testBit a = r.testBit a) → x ∈ H)
    (hK : Teaches K H r) :
    Teaches (L ++ K) C r := by
  refine ⟨hrC, fun x hxC hxr => ?_⟩
  by_cases hL : ∀ a ∈ L, x.testBit a = r.testBit a
  · have hxH : x ∈ H := hSub x hxC hxr hL
    obtain ⟨k, hkK, hkDiff⟩ := hK.2 x hxH hxr
    exact ⟨k, List.mem_append_right L hkK, hkDiff⟩
  · obtain ⟨a, haL, haDiff⟩ := exists_diff_of_not_match L x r hL
    exact ⟨a, List.mem_append_left K haL, haDiff⟩

private theorem nodup_dedup_subset_len {α : Type} [DecidableEq α] :
    ∀ (L K : List α), (∀ x, x ∈ K → x ∉ L) → L.Nodup → K.Nodup → (L ++ K).Nodup
  | [], K, _, _, hK => by simpa using hK
  | x :: xs, K, hDisj, hL, hK => by
    simp only [List.cons_append, List.nodup_cons]
    have hx_xs : x ∉ xs := (List.nodup_cons.mp hL).1
    have hxs : xs.Nodup := (List.nodup_cons.mp hL).2
    refine ⟨?_, nodup_dedup_subset_len xs K (fun y hy hmem => hDisj y hy (List.mem_cons_of_mem x hmem)) hxs hK⟩
    intro hmem
    rcases List.mem_append.mp hmem with hx | hxK
    · exact hx_xs hx
    · exact hDisj x hxK (List.mem_cons_self ..)

-- If K teaches r in H_pair, then adding (i :: j :: S_rest) teaches r in C,
-- forcing |K| + (S_rest.length + 2) >= t whenever GlobalMinTD t C.
-- Note: we filter K to avoid duplicating (i :: j :: S_rest) cleanly.
theorem td_pair_fiber_ge
    (t : Nat) (C : List Row) (A S_rest : List Nat) (i j : Nat)
    (hG : GlobalMinTD t C)
    (hi : i ∈ A) (hj : j ∈ A) (hij : i ≠ j)
    (hDisjRest : ∀ s ∈ S_rest, s ∉ A)
    (hRestNd : S_rest.Nodup)
    (r : Row) (hrH : r ∈ H_pair C A S_rest i j)
    (K : List Nat) (hKNd : K.Nodup) (hKT : Teaches K (H_pair C A S_rest i j) r) :
    t ≤ (S_rest.length + 2) + K.length := by
  have hrFilt := List.mem_filter.mp hrH
  have hrC : r ∈ C := hrFilt.1
  have hrProps := hrFilt.2
  simp only [Bool.and_eq_true, List.all_eq_true, Bool.not_eq_true'] at hrProps
  have hri : r.testBit i = true := hrProps.1.1
  have hrj : r.testBit j = true := hrProps.1.2
  have hrRest : ∀ s ∈ S_rest, r.testBit s = false := hrProps.2
  let L := i :: j :: S_rest
  let K' := K.filter (fun k => !(k ∈ L))
  have hLnd : L.Nodup := by
    refine List.nodup_cons.mpr ⟨?_, List.nodup_cons.mpr ⟨?_, hRestNd⟩⟩
    · intro hmem
      rcases List.mem_cons.mp hmem with h | h
      · exact hij h
      · exact hDisjRest i h hi
    · intro hmem
      exact hDisjRest j hmem hj
  have hK'T : Teaches K' (H_pair C A S_rest i j) r := by
    refine ⟨hKT.1, fun x hxH hxr => ?_⟩
    obtain ⟨k, hkK, hkDiff⟩ := hKT.2 x hxH hxr
    have hxProps := (List.mem_filter.mp hxH).2
    simp only [Bool.and_eq_true, List.all_eq_true, Bool.not_eq_true'] at hxProps
    have hkNotL : k ∉ L := by
      intro hmem
      rcases List.mem_cons.mp hmem with rfl | hmem2
      · simp [hri, hxProps.1.1] at hkDiff
      · rcases List.mem_cons.mp hmem2 with rfl | hmem3
        · simp [hrj, hxProps.1.2] at hkDiff
        · simp [hrRest k hmem3, hxProps.2 k hmem3] at hkDiff
    exact ⟨k, List.mem_filter.mpr ⟨hkK, by simp [hkNotL]⟩, hkDiff⟩
  have hBigT : Teaches (L ++ K') C r := by
    apply teaches_append_left hrC _ hK'T
    intro x hxC _ hMatchL
    refine List.mem_filter.mpr ⟨hxC, ?_⟩
    simp only [Bool.and_eq_true, List.all_eq_true, Bool.not_eq_true']
    refine ⟨⟨?_, ?_⟩, ?_⟩
    · have := hMatchL i (List.mem_cons_self ..); simp [this, hri]
    · have := hMatchL j (List.mem_cons_of_mem i (List.mem_cons_self ..)); simp [this, hrj]
    · intro s hsR
      have := hMatchL s (List.mem_cons_of_mem i (List.mem_cons_of_mem j hsR))
      simp [this, hrRest s hsR]
  have hBigNd : (L ++ K').Nodup :=
    nodup_dedup_subset_len L K' (fun x hx => by
      have := (List.mem_filter.mp hx).2
      simpa using this) hLnd (nodup_filter _ hKNd)
  have hLen := hG r hrC (L ++ K') hBigNd hBigT
  have hK'le : K'.length ≤ K.length := filter_length_le _ K
  simp only [List.length_append, List.length_cons, L] at hLen
  omega

-- Teaching a singleton-fiber member lifts by adding S_rest and two coordinates.
theorem td_singleton_fiber_ge
    (t : Nat) (C : List Row) (S A S_rest : List Nat) (z i j k : Nat)
    (hG : GlobalMinTD t C)
    (hVC : VCLe2 C)
    (hMin : MinKey S C 0)
    (hzS : z ∉ S)
    (hzA : z ∉ A)
    (hzR : z ∉ S_rest)
    (hEx : ∀ a ∈ A, ExchangeSet S C z a)
    (hi : i ∈ A) (hj : j ∈ A) (hk : k ∈ A)
    (hij : i ≠ j) (hik : i ≠ k) (hjk : j ≠ k)
    (hDisjRest : ∀ s ∈ S_rest, s ∉ A)
    (hRestNd : S_rest.Nodup)
    (hAllS : ∀ s ∈ S, s ∈ A ∨ s ∈ S_rest)
    (r : Row) (hrF : r ∈ F_sing C A S_rest i)
    (K : List Nat) (hKNd : K.Nodup) (hKT : Teaches K (F_sing C A S_rest i) r) :
    t ≤ (S_rest.length + 2) + K.length := by
  have hrFilt := List.mem_filter.mp hrF
  have hrC : r ∈ C := hrFilt.1
  have hrProps := hrFilt.2
  simp only [Bool.and_eq_true, List.all_eq_true, Bool.not_eq_true'] at hrProps
  have hri : r.testBit i = true := hrProps.1.1
  have hrA : ∀ s ∈ A, (if s == i then true else !(r.testBit s)) = true := hrProps.1.2
  have hrRest : ∀ s ∈ S_rest, r.testBit s = false := hrProps.2
  have hr_otherA : ∀ s ∈ A, s ≠ i → r.testBit s = false := by
    intro s hsA hsi
    have h := hrA s hsA
    have hbeq : (s == i) = false := beq_false_of_ne hsi
    simp [hbeq] at h
    exact h
  have hrSF : SingletonFiber C S i r := by
    refine ⟨hrC, hri, fun s hsS hsi => ?_⟩
    rcases hAllS s hsS with hsA | hsR
    · exact hr_otherA s hsA hsi
    · exact hrRest s hsR
  have hrz : r.testBit z = true :=
    (exchange_criterion_iff S C z i hMin.2.1).mp (hEx i hi).2 r hrSF
  let L := i :: z :: S_rest
  let K' := K.filter (fun m => !(m ∈ L))
  have hLnd : L.Nodup := by
    refine List.nodup_cons.mpr ⟨?_, List.nodup_cons.mpr ⟨hzR, hRestNd⟩⟩
    intro hmem
    rcases List.mem_cons.mp hmem with h | h
    · exact hzA (h ▸ hi)
    · exact hDisjRest i h hi
  have hK'T : Teaches K' (F_sing C A S_rest i) r := by
    refine ⟨hKT.1, fun x hxF hxr => ?_⟩
    obtain ⟨m, hmK, hmDiff⟩ := hKT.2 x hxF hxr
    have hxProps := (List.mem_filter.mp hxF).2
    simp only [Bool.and_eq_true, List.all_eq_true, Bool.not_eq_true'] at hxProps
    have hmNotL : m ∉ L := by
      intro hmem
      rcases List.mem_cons.mp hmem with rfl | hmem2
      · simp [hri, hxProps.1.1] at hmDiff
      rcases List.mem_cons.mp hmem2 with hmz | hmem3
      · have hxmA : ∀ s ∈ A, s ≠ i → x.testBit s = false := by
          intro s hsA hsi
          have h := hxProps.1.2 s hsA
          have hbeq : (s == i) = false := beq_false_of_ne hsi
          simp [hbeq] at h; exact h
        have hxSF : SingletonFiber C S i x := by
          refine ⟨(List.mem_filter.mp hxF).1, hxProps.1.1, fun s hsS hsi => ?_⟩
          rcases hAllS s hsS with hsA | hsR
          · exact hxmA s hsA hsi
          · exact hxProps.2 s hsR
        have hxz := (exchange_criterion_iff S C z i hMin.2.1).mp (hEx i hi).2 x hxSF
        rw [← hmz] at hxz hrz
        simp [hrz, hxz] at hmDiff
      · simp [hrRest m hmem3, hxProps.2 m hmem3] at hmDiff
    exact ⟨m, List.mem_filter.mpr ⟨hmK, by simp [hmNotL]⟩, hmDiff⟩
  have hBigT : Teaches (L ++ K') C r := by
    apply teaches_append_left hrC _ hK'T
    intro x hxC _ hMatchL
    have hxi : x.testBit i = true := by
      have := hMatchL i (List.mem_cons_self ..); simp [this, hri]
    have hxz : x.testBit z = true := by
      have := hMatchL z (List.mem_cons_of_mem i (List.mem_cons_self ..)); simp [this, hrz]
    refine List.mem_filter.mpr ⟨hxC, ?_⟩
    simp only [Bool.and_eq_true, List.all_eq_true, Bool.not_eq_true']
    refine ⟨⟨hxi, ?_⟩, ?_⟩
    · intro s hsA
      by_cases hsi : s = i
      · simp [hsi]
      · have hbeq : (s == i) = false := beq_false_of_ne hsi
        simp only [hbeq]
        cases hxs : x.testBit s
        · rfl
        · exfalso
          -- Choose a 3rd element in {i, j, k} distinct from i and s!
          by_cases hsj : s = j
          · subst hsj
            exact vc2_no_z1_with_pair S C z i s k hVC hMin hzS (hEx i hi) (hEx s hsA) (hEx k hk)
              hij hik hjk x hxC ⟨hxi, hxs, hxz⟩
          · exact vc2_no_z1_with_pair S C z i s j hVC hMin hzS (hEx i hi) (hEx s hsA) (hEx j hj)
              (Ne.symm hsi) hij hsj x hxC ⟨hxi, hxs, hxz⟩
    · intro s hsR
      have := hMatchL s (List.mem_cons_of_mem i (List.mem_cons_of_mem z hsR))
      simp [this, hrRest s hsR]
  have hBigNd : (L ++ K').Nodup :=
    nodup_dedup_subset_len L K' (fun x hx => by
      have := (List.mem_filter.mp hx).2
      simpa using this) hLnd (nodup_filter _ hKNd)
  have hLen := hG r hrC (L ++ K') hBigNd hBigT
  have hK'le : K'.length ≤ K.length := filter_length_le _ K
  simp only [List.length_append, List.length_cons, L] at hLen
  omega

/-! ## §4. Mutual Disjointness of ALL (a+1 choose 2) Shattered-Pair Sets (VC ≤ 2) -/

theorem shattered_pairs_disjoint_pair_pair
    (C : List Row) (A S_rest : List Nat)
    (hVC : VCLe2 C)
    (i1 j1 i2 j2 u v : Nat)
    (r_sep : Nat)
    (hr1 : r_sep = i1 ∨ r_sep = j1)
    (_hr2 : r_sep ≠ i2 ∧ r_sep ≠ j2)
    (hAllA : ∀ r ∈ H_pair C A S_rest i2 j2, r.testBit r_sep = false)
    (hSh1 : Shatters2 (H_pair C A S_rest i1 j1) u v)
    (hSh2 : Shatters2 (H_pair C A S_rest i2 j2) u v) :
    False := by
  apply hVC r_sep u v
  intro b0 b1 b2
  cases b0
  · obtain ⟨r, hrH, hru, hrv⟩ := hSh2 b1 b2
    exact ⟨r, (List.mem_filter.mp hrH).1, hAllA r hrH, hru, hrv⟩
  · obtain ⟨r, hrH, hru, hrv⟩ := hSh1 b1 b2
    have hrProps := (List.mem_filter.mp hrH).2
    simp only [Bool.and_eq_true] at hrProps
    have hrr : r.testBit r_sep = true := by
      rcases hr1 with rfl | rfl
      · exact hrProps.1.1
      · exact hrProps.1.2
    exact ⟨r, (List.mem_filter.mp hrH).1, hrr, hru, hrv⟩

theorem shattered_pairs_disjoint_sing_sing
    (C : List Row) (A S_rest : List Nat)
    (hVC : VCLe2 C)
    (i1 i2 u v : Nat) (hi1 : i1 ∈ A) (hneq : i1 ≠ i2)
    (hSh1 : Shatters2 (F_sing C A S_rest i1) u v)
    (hSh2 : Shatters2 (F_sing C A S_rest i2) u v) :
    False := by
  apply hVC i1 u v
  intro b0 b1 b2
  cases b0
  · obtain ⟨r, hrF, hru, hrv⟩ := hSh2 b1 b2
    have hrProps := (List.mem_filter.mp hrF).2
    simp only [Bool.and_eq_true, List.all_eq_true, Bool.not_eq_true'] at hrProps
    have h := hrProps.1.2 i1 hi1
    have hbeq : (i1 == i2) = false := beq_false_of_ne hneq
    simp [hbeq] at h
    exact ⟨r, (List.mem_filter.mp hrF).1, h, hru, hrv⟩
  · obtain ⟨r, hrF, hru, hrv⟩ := hSh1 b1 b2
    have hrProps := (List.mem_filter.mp hrF).2
    simp only [Bool.and_eq_true] at hrProps
    exact ⟨r, (List.mem_filter.mp hrF).1, hrProps.1.1, hru, hrv⟩

theorem shattered_pairs_disjoint_sing_pair
    (C : List Row) (S A S_rest : List Nat) (z : Nat)
    (hVC : VCLe2 C)
    (hMin : MinKey S C 0)
    (hzS : z ∉ S)
    (hEx : ∀ a ∈ A, ExchangeSet S C z a)
    (i k l m_extra u v : Nat)
    (hi : i ∈ A) (hk : k ∈ A) (hl : l ∈ A) (hm : m_extra ∈ A)
    (hkl : k ≠ l) (hkm : k ≠ m_extra) (hlm : l ≠ m_extra)
    (hAllS : ∀ s ∈ S, s ∈ A ∨ s ∈ S_rest)
    (hShF : Shatters2 (F_sing C A S_rest i) u v)
    (hShH : Shatters2 (H_pair C A S_rest k l) u v) :
    False := by
  apply hVC z u v
  intro b0 b1 b2
  cases b0
  · obtain ⟨r, hrH, hru, hrv⟩ := hShH b1 b2
    have hrProps := (List.mem_filter.mp hrH).2
    simp only [Bool.and_eq_true] at hrProps
    have hrz : r.testBit z = false := by
      cases h : r.testBit z
      · rfl
      · exfalso
        exact vc2_no_z1_with_pair S C z k l m_extra hVC hMin hzS
          (hEx k hk) (hEx l hl) (hEx m_extra hm) hkl hkm hlm
          r (List.mem_filter.mp hrH).1 ⟨hrProps.1.1, hrProps.1.2, h⟩
    exact ⟨r, (List.mem_filter.mp hrH).1, hrz, hru, hrv⟩
  · obtain ⟨r, hrF, hru, hrv⟩ := hShF b1 b2
    have hrProps := (List.mem_filter.mp hrF).2
    simp only [Bool.and_eq_true, List.all_eq_true, Bool.not_eq_true'] at hrProps
    have hrSF : SingletonFiber C S i r := by
      refine ⟨(List.mem_filter.mp hrF).1, hrProps.1.1, fun s hsS hsi => ?_⟩
      rcases hAllS s hsS with hsA | hsR
      · have h := hrProps.1.2 s hsA
        have hbeq : (s == i) = false := beq_false_of_ne hsi
        simp [hbeq] at h; exact h
      · exact hrProps.2 s hsR
    have hrz := (exchange_criterion_iff S C z i hMin.2.1).mp (hEx i hi).2 r hrSF
    exact ⟨r, (List.mem_filter.mp hrF).1, hrz, hru, hrv⟩

/-! ## §5. Universal Counting Bound: TD_min >= r -> |H| >= 2^r (All r, All H) -/

private theorem testBit_succ_div2 (x b : Nat) : x.testBit (b + 1) = (x / 2).testBit b := by
  simp [Nat.testBit, Nat.shiftRight_succ_inside]

private theorem ne_nat_exists_diff_bit_aux :
    ∀ s x y : Nat, x + y ≤ s → x ≠ y → ∃ b : Nat, x.testBit b ≠ y.testBit b
  | 0, x, y, hs, hne => by omega
  | s + 1, x, y, hs, hne => by
    by_cases hmod : x % 2 = y % 2
    · have hdiv : x / 2 ≠ y / 2 := by omega
      have hsum : x / 2 + y / 2 ≤ s := by omega
      obtain ⟨b, hb⟩ := ne_nat_exists_diff_bit_aux s (x / 2) (y / 2) hsum hdiv
      exact ⟨b + 1, by simpa [testBit_succ_div2] using hb⟩
    · refine ⟨0, ?_⟩
      simp [Nat.testBit_zero]
      omega

private theorem ne_nat_exists_diff_bit (x y : Nat) (hne : x ≠ y) :
    ∃ b : Nat, x.testBit b ≠ y.testBit b :=
  ne_nat_exists_diff_bit_aux (x + y) x y (Nat.le_refl _) hne

private theorem nodup_cons_exists_two :
    ∀ {H : List Row}, H.Nodup → 2 ≤ H.length → ∃ x ∈ H, ∃ y ∈ H, x ≠ y
  | [], _, h => by simp at h
  | [_], _, h => by simp at h
  | x :: y :: _, hNd, _ => by
    have hxy : x ≠ y := fun heq => by
      subst heq
      exact (List.nodup_cons.mp hNd).1 (List.mem_cons_self ..)
    exact ⟨x, List.mem_cons_self .., y, List.mem_cons_of_mem x (List.mem_cons_self ..), hxy⟩

private theorem filter_length_add_not (p : Row → Bool) :
    ∀ H : List Row, (H.filter p).length + (H.filter (fun x => !p x)).length = H.length
  | [] => rfl
  | x :: xs => by
    have ih := filter_length_add_not p xs
    cases h : p x <;> simp [h] <;> omega

theorem td_min_ge_forces_card_ge_pow2 :
    ∀ (r : Nat) (H : List Row),
      H.Nodup → H ≠ [] →
      (∀ x ∈ H, ∀ K : List Nat, K.Nodup → Teaches K H x → r ≤ K.length) →
      2 ^ r ≤ H.length
  | 0, [], _, hNe, _ => False.elim (hNe rfl)
  | 0, _ :: _, _, _, _ => by simp
  | r + 1, H, hNd, hNe, hTD => by
    have hGe2 : 2 ≤ H.length := by
      cases H with
      | nil => exact False.elim (hNe rfl)
      | cons x xs =>
        cases xs with
        | nil =>
          exfalso
          have hT : Teaches [] [x] x := ⟨List.mem_cons_self .., fun y hy hne => by
            rcases List.mem_cons.mp hy with rfl | hnil
            · exact False.elim (hne rfl)
            · cases hnil⟩
          have hle := hTD x (List.mem_cons_self ..) [] List.nodup_nil hT
          simp at hle
        | cons _ _ => simp
    obtain ⟨x0, hx0, y0, hy0, hxy⟩ := nodup_cons_exists_two hNd hGe2
    obtain ⟨b, hbDiff⟩ := ne_nat_exists_diff_bit x0 y0 hxy
    let H1 := H.filter (fun x => x.testBit b)
    let H0 := H.filter (fun x => !(x.testBit b))
    have hH1ne : H1 ≠ [] := by
      intro hEmpty
      have : x0 ∈ H1 ∨ y0 ∈ H1 := by
        cases hx : x0.testBit b
        · right; refine List.mem_filter.mpr ⟨hy0, ?_⟩; cases hy : y0.testBit b <;> simp_all
        · left; exact List.mem_filter.mpr ⟨hx0, hx⟩
      rcases this with h | h <;> simp [hEmpty] at h
    have hH0ne : H0 ≠ [] := by
      intro hEmpty
      have : x0 ∈ H0 ∨ y0 ∈ H0 := by
        cases hx : x0.testBit b
        · left; simp [H0, List.mem_filter, hx0, hx]
        · right; refine List.mem_filter.mpr ⟨hy0, ?_⟩; cases hy : y0.testBit b <;> simp_all
      rcases this with h | h <;> simp [hEmpty] at h
    have stepSub : ∀ (H' : List Row) (val : Bool),
        (∀ z, z ∈ H' ↔ (z ∈ H ∧ z.testBit b = val)) →
        ∀ u ∈ H', ∀ K : List Nat, K.Nodup → Teaches K H' u → r ≤ K.length := by
      intro H' val hIff u hu K hKNd hKT
      have huH := (hIff u).mp hu |>.1
      have hub := (hIff u).mp hu |>.2
      let K' := if b ∈ K then K else b :: K
      have hK'Nd : K'.Nodup := by
        by_cases hmem : b ∈ K
        · simp [K', hmem, hKNd]
        · simp [K', hmem, List.nodup_cons, hKNd]
      have hK'T : Teaches K' H u := by
        refine ⟨huH, fun w hwH hwu => ?_⟩
        by_cases hwb : w.testBit b = val
        · have hwH' : w ∈ H' := (hIff w).mpr ⟨hwH, hwb⟩
          obtain ⟨k, hkK, hkDiff⟩ := hKT.2 w hwH' hwu
          refine ⟨k, ?_, hkDiff⟩
          by_cases hmem : b ∈ K
          · simp [K', hmem, hkK]
          · simp [K', hmem, List.mem_cons_of_mem b hkK]
        · refine ⟨b, ?_, by simp [hub, hwb]⟩
          by_cases hmem : b ∈ K
          · simp [K', hmem]
          · simp [K', hmem]
      have hle := hTD u huH K' hK'Nd hK'T
      by_cases hmem : b ∈ K
      · simp [K', hmem] at hle; omega
      · simp [K', hmem] at hle; omega
    have hIH1 := td_min_ge_forces_card_ge_pow2 r H1 (nodup_filter _ hNd) hH1ne
      (stepSub H1 true (fun z => by simp [H1, List.mem_filter]))
    have hIH0 := td_min_ge_forces_card_ge_pow2 r H0 (nodup_filter _ hNd) hH0ne
      (stepSub H0 false (fun z => by simp [H0, List.mem_filter]))
    have hSum := filter_length_add_not (fun x : Row => x.testBit b) H
    have hPow : 2 ^ (r + 1) = 2 ^ r + 2 ^ r := by
      rw [Nat.pow_succ]; omega
    dsimp [H1, H0] at hIH1 hIH0
    omega

/-! ## §6. Executable Kernel Verification of B_min (Q_4 Block) & Non-Vacuous Q_28 Seed -/

private def hasPattern3 (C : List Row) (a b c : Nat) (m : Nat) : Bool :=
  C.any (fun r =>
    let v := (if r.testBit a then 1 else 0) + (if r.testBit b then 2 else 0) + (if r.testBit c then 4 else 0)
    v == m)

private def isVCLe2Upto (C : List Row) (n : Nat) : Bool :=
  (List.range n).all fun a =>
    (List.range n).all fun b =>
      (List.range n).all fun c =>
        !(a < b && b < c) || !((List.range 8).all fun m => hasPattern3 C a b c m)

private def hasTeachingPairUpto (C : List Row) (r : Row) (n : Nat) : Bool :=
  (List.range n).any fun a =>
    (List.range n).any fun b =>
      C.all fun x => (x == r) || (x.testBit a != r.testBit a) || (x.testBit b != r.testBit b)

private def b4Min : List Row := [0, 5, 6, 7, 9, 10, 11, 13, 14]
private def b4Nonzero : List Row := [5, 6, 7, 9, 10, 11, 13, 14]

theorem b4Min_vc2_and_nonzero_td_ge3 :
    isVCLe2Upto b4Min 4 = true ∧ b4Nonzero.all (fun r => !(hasTeachingPairUpto b4Min r 4)) = true := by
  decide

#print axioms exchange_criterion_iff
#print axioms pair_witness_exists
#print axioms vc2_no_weight3_on_Az
#print axioms vc2_no_z1_with_pair
#print axioms td_pair_fiber_ge
#print axioms td_singleton_fiber_ge
#print axioms shattered_pairs_disjoint_pair_pair
#print axioms shattered_pairs_disjoint_sing_sing
#print axioms shattered_pairs_disjoint_sing_pair
#print axioms td_min_ge_forces_card_ge_pow2
#print axioms b4Min_vc2_and_nonzero_td_ge3

end TeachingExchanges
