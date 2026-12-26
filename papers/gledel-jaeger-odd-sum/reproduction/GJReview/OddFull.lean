import GJReview.Statement

/-!
  # Theorem 2 of the paper, in full

  For positive `a, b, c` with `s = a + b + c` odd and `s ≥ 5`, every resolving list of questions
  for `K_a □ K_b □ K_c` has length at least `s / 2` (`= ⌊s/2⌋`): theorem `odd_lower` at the end,
  stated on the definitions of `GJReview/Statement.lean`. Core Lean 4 only (no Mathlib).

  Map to the paper (Section 4):
  * Lemma 4(a): `miss0_le`, `miss1_le`, `miss2_le`.  (b): `b01`, `b02`, `b12`.
    (d): `d01`, `d02`, `d12`.  (e): `e0`, `e1`, `e2`.  Lemma 4(c) is not used.
  * Step 1 (counting) and Step 2 (shape): `tight`.  The proof works directly with any list of
    length at most m = (s-3)/2, so no padding to length m is needed; repeated questions are allowed.
  * Step 3 (collision) for a question whose singleton is on peg 0: `stepA` (the four rows of the
    paper's table).  Questions with the singleton on peg 1 or 2 are reduced to this case by
    rotating the pegs (`rot`, `resolves_rot`).
  * `no_short_resolving_list`: the same statement as `¬ HasResolvingList a b c (s/2 - 1)`.
-/

namespace GJReview
namespace OddFull

/-! ## Sums -/

/-- `rsum n f = f 0 + … + f (n-1)`. -/
def rsum : Nat → (Nat → Nat) → Nat
  | 0, _ => 0
  | n + 1, f => rsum n f + f n

/-- Sum over a list of questions. -/
def lsum : List Word → (Word → Nat) → Nat
  | [], _ => 0
  | q :: t, f => f q + lsum t f

@[simp] theorem rsum_zero (f : Nat → Nat) : rsum 0 f = 0 := rfl
@[simp] theorem rsum_succ (n : Nat) (f : Nat → Nat) : rsum (n + 1) f = rsum n f + f n := rfl
@[simp] theorem lsum_nil (f : Word → Nat) : lsum [] f = 0 := rfl
@[simp] theorem lsum_cons (q : Word) (t : List Word) (f : Word → Nat) :
    lsum (q :: t) f = f q + lsum t f := rfl

@[simp] theorem rsum_const_zero (n : Nat) : rsum n (fun _ => 0) = 0 := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [rsum_succ, ih]

theorem rsum_add (n : Nat) (f g : Nat → Nat) :
    rsum n (fun v => f v + g v) = rsum n f + rsum n g := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [rsum_succ, ih]; omega

theorem rsum_mul (n k : Nat) (f : Nat → Nat) : rsum n (fun v => k * f v) = k * rsum n f := by
  induction n with
  | zero => simp
  | succ n ih => simp only [rsum_succ, ih, Nat.mul_add]

theorem rsum_le (n : Nat) (f g : Nat → Nat) (h : ∀ v, v < n → f v ≤ g v) :
    rsum n f ≤ rsum n g := by
  induction n with
  | zero => simp
  | succ n ih =>
    simp only [rsum_succ]
    have h1 := ih (fun v hv => h v (by omega))
    have h2 := h n (by omega)
    omega

theorem rsum_congr (n : Nat) (f g : Nat → Nat) (h : ∀ v, v < n → f v = g v) :
    rsum n f = rsum n g := by
  induction n with
  | zero => simp
  | succ n ih =>
    simp only [rsum_succ]
    rw [ih (fun v hv => h v (by omega)), h n (by omega)]

/-- If `f ≤ g` pointwise and the sums agree, then `f = g` pointwise. -/
theorem rsum_eq_of_le (n : Nat) (f g : Nat → Nat) (h : ∀ v, v < n → f v ≤ g v)
    (he : rsum n f = rsum n g) : ∀ v, v < n → f v = g v := by
  induction n with
  | zero => intro v hv; omega
  | succ n ih =>
    simp only [rsum_succ] at he
    have h1 := rsum_le n f g (fun v hv => h v (by omega))
    have h2 := h n (by omega)
    have hn : f n = g n := by omega
    have hr : rsum n f = rsum n g := by omega
    intro v hv
    by_cases hvn : v = n
    · subst hvn; exact hn
    · exact ih (fun w hw => h w (by omega)) hr v (by omega)

/-- The indicator sum of a point in range. -/
theorem rsum_ite_eq (n w : Nat) (f : Nat → Nat) (hw : w < n) :
    rsum n (fun v => if w = v then f v else 0) = f w := by
  induction n with
  | zero => omega
  | succ n ih =>
    simp only [rsum_succ]
    by_cases h : w = n
    · subst h
      have : rsum w (fun v => if w = v then f v else 0) = 0 := by
        have := rsum_congr w (fun v => if w = v then f v else 0) (fun _ => 0)
          (fun v hv => by simp; omega)
        rw [this]; clear this
        induction w with
        | zero => rfl
        | succ k ihk => simp only [rsum_succ]; omega
      simp [this]
    · rw [ih (by omega)]; simp [h]

theorem rsum_pos (n : Nat) (p : Nat → Prop) [DecidablePred p]
    (h : 1 ≤ rsum n (fun v => if p v then 1 else 0)) : ∃ v, v < n ∧ p v := by
  induction n with
  | zero => simp at h
  | succ n ih =>
    simp only [rsum_succ] at h
    by_cases hp : p n
    · exact ⟨n, by omega, hp⟩
    · simp [hp] at h
      obtain ⟨v, hv, hpv⟩ := ih h
      exact ⟨v, by omega, hpv⟩

theorem rsum_two (n : Nat) (p : Nat → Prop) [DecidablePred p]
    (h : 2 ≤ rsum n (fun v => if p v then 1 else 0)) :
    ∃ v w, v < n ∧ w < n ∧ v ≠ w ∧ p v ∧ p w := by
  induction n with
  | zero => simp at h
  | succ n ih =>
    simp only [rsum_succ] at h
    by_cases hp : p n
    · simp [hp] at h
      obtain ⟨v, hv, hpv⟩ := rsum_pos n p (by omega)
      exact ⟨v, n, by omega, by omega, by omega, hpv, hp⟩
    · simp [hp] at h
      obtain ⟨v, w, hv, hw, hvw, hpv, hpw⟩ := ih h
      exact ⟨v, w, by omega, by omega, hvw, hpv, hpw⟩

theorem lsum_add (l : List Word) (f g : Word → Nat) :
    lsum l (fun q => f q + g q) = lsum l f + lsum l g := by
  induction l with
  | nil => rfl
  | cons q t ih => simp only [lsum_cons, ih]; omega

theorem lsum_le (l : List Word) (f g : Word → Nat) (h : ∀ q ∈ l, f q ≤ g q) :
    lsum l f ≤ lsum l g := by
  induction l with
  | nil => simp
  | cons q t ih =>
    simp only [lsum_cons]
    have h1 := ih (fun r hr => h r (List.mem_cons_of_mem _ hr))
    have h2 := h q (List.mem_cons_self ..)
    omega

theorem lsum_congr (l : List Word) (f g : Word → Nat) (h : ∀ q ∈ l, f q = g q) :
    lsum l f = lsum l g := by
  have h1 := lsum_le l f g (fun q hq => by rw [h q hq]; exact Nat.le_refl _)
  have h2 := lsum_le l g f (fun q hq => by rw [h q hq]; exact Nat.le_refl _)
  omega

theorem lsum_one (l : List Word) : lsum l (fun _ => 1) = l.length := by
  induction l with
  | nil => rfl
  | cons q t ih => simp only [lsum_cons, ih, List.length_cons]; omega

theorem lsum_eq_of_le (l : List Word) (f g : Word → Nat) (h : ∀ q ∈ l, f q ≤ g q)
    (he : lsum l f = lsum l g) : ∀ q ∈ l, f q = g q := by
  induction l with
  | nil => intro q hq; simp at hq
  | cons q t ih =>
    simp only [lsum_cons] at he
    have h1 := lsum_le t f g (fun r hr => h r (List.mem_cons_of_mem _ hr))
    have h2 := h q (List.mem_cons_self ..)
    intro r hr
    rcases List.mem_cons.mp hr with hrq | hrt
    · subst hrq; omega
    · exact ih (fun w hw => h w (List.mem_cons_of_mem _ hw)) (by omega) r hrt

theorem lsum_pos (l : List Word) (p : Word → Prop) [DecidablePred p]
    (h : 1 ≤ lsum l (fun q => if p q then 1 else 0)) : ∃ q ∈ l, p q := by
  induction l with
  | nil => simp at h
  | cons q t ih =>
    simp only [lsum_cons] at h
    by_cases hp : p q
    · exact ⟨q, List.mem_cons_self .., hp⟩
    · simp [hp] at h
      obtain ⟨r, hr, hpr⟩ := ih h
      exact ⟨r, List.mem_cons_of_mem _ hr, hpr⟩

theorem lsum_mem (l : List Word) (q : Word) (hq : q ∈ l) :
    1 ≤ lsum l (fun r => if r = q then 1 else 0) := by
  induction l with
  | nil => simp at hq
  | cons a t ih =>
    simp only [lsum_cons]
    rcases List.mem_cons.mp hq with h | h
    · subst h; simp
    · have := ih h; omega

/-- Two members satisfying `p`: either different values, or one value occurring twice. -/
theorem lsum_two (l : List Word) (p : Word → Prop) [DecidablePred p]
    (h : 2 ≤ lsum l (fun q => if p q then 1 else 0)) :
    ∃ q ∈ l, ∃ q' ∈ l, p q ∧ p q' ∧
      (q ≠ q' ∨ 2 ≤ lsum l (fun r => if r = q then 1 else 0)) := by
  induction l with
  | nil => simp at h
  | cons a t ih =>
    simp only [lsum_cons] at h
    by_cases hp : p a
    · simp [hp] at h
      obtain ⟨q', hq', hpq'⟩ := lsum_pos t p (by omega)
      refine ⟨a, List.mem_cons_self .., q', List.mem_cons_of_mem _ hq', hp, hpq', ?_⟩
      by_cases hq : a = q'
      · right; subst hq
        have := lsum_mem t a hq'
        simp only [lsum_cons]; simp; omega
      · left; exact hq
    · simp [hp] at h
      obtain ⟨q, hq, q', hq', hpq, hpq', hor⟩ := ih h
      refine ⟨q, List.mem_cons_of_mem _ hq, q', List.mem_cons_of_mem _ hq', hpq, hpq', ?_⟩
      rcases hor with h1 | h1
      · left; exact h1
      · right; simp only [lsum_cons]; omega

/-- Regrouping a sum over questions by the colour on one peg. -/
theorem lsum_regroup (l : List Word) (f : Word → Nat) (n : Nat) (hl : ∀ q ∈ l, f q < n)
    (h : Nat → Nat) :
    lsum l (fun q => h (f q)) =
      rsum n (fun v => lsum l (fun q => if f q = v then 1 else 0) * h v) := by
  induction l with
  | nil => simp only [lsum_nil, Nat.zero_mul, rsum_const_zero]
  | cons q t ih =>
    simp only [lsum_cons]
    rw [ih (fun r hr => hl r (List.mem_cons_of_mem _ hr))]
    have hq := hl q (List.mem_cons_self ..)
    have : rsum n (fun v => ((if f q = v then 1 else 0) +
        lsum t (fun r => if f r = v then 1 else 0)) * h v) =
        rsum n (fun v => if f q = v then h v else 0) +
        rsum n (fun v => lsum t (fun r => if f r = v then 1 else 0) * h v) := by
      rw [← rsum_add]
      apply rsum_congr
      intro v _
      by_cases hv : f q = v <;> simp [hv, Nat.add_mul]
    rw [this, rsum_ite_eq n (f q) h hq]


/-! ## Colour counts -/

/-- `cnt f l v`: number of questions in `l` whose colour on the peg read by `f` is `v`. -/
def cnt (f : Word → Nat) (l : List Word) (v : Nat) : Nat :=
  lsum l (fun q => if f q = v then 1 else 0)

/-- used colours, singletons, missing colours of a peg with `n` colours -/
def occ (f : Word → Nat) (l : List Word) (n : Nat) : Nat :=
  rsum n (fun v => if cnt f l v = 0 then 0 else 1)
def sgl (f : Word → Nat) (l : List Word) (n : Nat) : Nat :=
  rsum n (fun v => if cnt f l v = 1 then 1 else 0)
def miss (f : Word → Nat) (l : List Word) (n : Nat) : Nat :=
  rsum n (fun v => if cnt f l v = 0 then 1 else 0)

abbrev P0 (q : Word) : Nat := q.1
abbrev P1 (q : Word) : Nat := q.2.1
abbrev P2 (q : Word) : Nat := q.2.2

theorem rsum_one (n : Nat) : rsum n (fun _ => 1) = n := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [rsum_succ, ih]

theorem col_len (f : Word → Nat) (l : List Word) (n : Nat) (hl : ∀ q ∈ l, f q < n) :
    rsum n (fun v => cnt f l v) = l.length := by
  have h := lsum_regroup l f n hl (fun _ => 1)
  simp only [lsum_one, Nat.mul_one] at h
  exact h.symm

theorem col_ineq (f : Word → Nat) (l : List Word) (n : Nat) (hl : ∀ q ∈ l, f q < n) :
    2 * occ f l n ≤ l.length + sgl f l n := by
  rw [← col_len f l n hl, occ, sgl, ← rsum_mul, ← rsum_add]
  apply rsum_le
  intro v _
  by_cases h0 : cnt f l v = 0
  · simp [h0]
  · by_cases h1 : cnt f l v = 1
    · simp [h1]
    · simp [h0, h1]; omega

theorem col_tight (f : Word → Nat) (l : List Word) (n : Nat) (hl : ∀ q ∈ l, f q < n)
    (h : 2 * occ f l n = l.length + sgl f l n) : ∀ v, v < n → cnt f l v ≤ 2 := by
  rw [← col_len f l n hl, occ, sgl, ← rsum_mul, ← rsum_add] at h
  have hp := rsum_eq_of_le n _ _ (fun v _ => by
    by_cases h0 : cnt f l v = 0
    · simp [h0]
    · by_cases h1 : cnt f l v = 1
      · simp [h1]
      · simp [h0, h1]; omega) h
  intro v hv
  have := hp v hv
  by_cases h0 : cnt f l v = 0
  · omega
  · by_cases h1 : cnt f l v = 1
    · omega
    · simp [h0, h1] at this; omega

theorem occ_miss (f : Word → Nat) (l : List Word) (n : Nat) :
    occ f l n + miss f l n = n := by
  rw [occ, miss, ← rsum_add]
  conv => rhs; rw [← rsum_one n]
  apply rsum_congr
  intro v _
  by_cases h0 : cnt f l v = 0 <;> simp [h0]

theorem sing_sum (f : Word → Nat) (l : List Word) (n : Nat) (hl : ∀ q ∈ l, f q < n) :
    lsum l (fun q => if cnt f l (f q) = 1 then 1 else 0) = sgl f l n := by
  rw [lsum_regroup l f n hl (fun v => if cnt f l v = 1 then 1 else 0), sgl]
  apply rsum_congr
  intro v _
  show cnt f l v * _ = _
  by_cases h1 : cnt f l v = 1 <;> simp [h1]

theorem cnt_mem (f : Word → Nat) (l : List Word) (q : Word) (hq : q ∈ l) :
    1 ≤ cnt f l (f q) := by
  have h1 := lsum_mem l q hq
  have h2 : lsum l (fun r => if r = q then 1 else 0) ≤ cnt f l (f q) := by
    apply lsum_le
    intro r _
    by_cases h : r = q
    · subst h; simp
    · simp [h]
  omega

theorem cnt_dup (f : Word → Nat) (l : List Word) (q : Word) :
    lsum l (fun r => if r = q then 1 else 0) ≤ cnt f l (f q) := by
  apply lsum_le
  intro r _
  by_cases h : r = q
  · subst h; simp
  · simp [h]

theorem cnt_zero (f : Word → Nat) (l : List Word) (v : Nat) (h : cnt f l v = 0)
    (r : Word) (hr : r ∈ l) : f r ≠ v := by
  intro hrv
  have := cnt_mem f l r hr
  rw [hrv] at this
  omega

theorem cnt_two (f : Word → Nat) (l : List Word) (q r : Word) (hq : q ∈ l) (hr : r ∈ l)
    (hne : r ≠ q) (he : f r = f q) : 2 ≤ cnt f l (f q) := by
  have h1 := lsum_mem l q hq
  have h2 := lsum_mem l r hr
  have h3 : lsum l (fun s => (if s = q then 1 else 0) + (if s = r then 1 else 0)) ≤
      cnt f l (f q) := by
    apply lsum_le
    intro s _
    by_cases hs : s = q
    · subst hs; simp [Ne.symm hne]
    · by_cases hs' : s = r
      · subst hs'; simp [hs, he]
      · simp [hs, hs']
  rw [lsum_add] at h3
  omega

theorem cnt_three (f : Word → Nat) (l : List Word) (q r t : Word) (hq : q ∈ l) (hr : r ∈ l)
    (ht : t ∈ l) (h1 : r ≠ q) (h2 : t ≠ q) (h3 : t ≠ r) (he : f r = f q) (he' : f t = f q) :
    3 ≤ cnt f l (f q) := by
  have k1 := lsum_mem l q hq
  have k2 := lsum_mem l r hr
  have k3 := lsum_mem l t ht
  have h4 : lsum l (fun s => ((if s = q then 1 else 0) + (if s = r then 1 else 0)) +
      (if s = t then 1 else 0)) ≤ cnt f l (f q) := by
    apply lsum_le
    intro s _
    by_cases hs : s = q
    · subst hs; simp [Ne.symm h1, Ne.symm h2]
    · by_cases hs' : s = r
      · subst hs'; simp [hs, he, Ne.symm h3]
      · by_cases hs'' : s = t
        · subst hs''; simp [hs, hs', he']
        · simp [hs, hs', hs'']
  rw [lsum_add, lsum_add] at h4
  omega

/-- A singleton colour is used by exactly one question. -/
theorem sing_iff (f : Word → Nat) (l : List Word) (q : Word) (hq : q ∈ l)
    (h1 : cnt f l (f q) = 1) (r : Word) (hr : r ∈ l) : f r = f q ↔ r = q := by
  constructor
  · intro he
    apply Classical.byContradiction
    intro hne
    have := cnt_two f l q r hq hr hne he
    omega
  · intro h; rw [h]

theorem lsum_zero (l : List Word) (p : Word → Prop) [DecidablePred p]
    (h : lsum l (fun q => if p q then 1 else 0) = 0) (q : Word) (hq : q ∈ l) : ¬ p q := by
  intro hp
  have : 1 ≤ lsum l (fun q => if p q then 1 else 0) := by
    have h1 := lsum_mem l q hq
    have h2 : lsum l (fun r => if r = q then 1 else 0) ≤ lsum l (fun q => if p q then 1 else 0) := by
      apply lsum_le
      intro r _
      by_cases hr : r = q
      · subst hr; simp [hp]
      · simp [hr]
    omega
  omega

/-- The other question using a double colour. -/
theorem exists_other (f : Word → Nat) (l : List Word) (q : Word) (hq : q ∈ l)
    (hdup : lsum l (fun r => if r = q then 1 else 0) ≤ 1) (h2 : cnt f l (f q) = 2) :
    ∃ q1 ∈ l, q1 ≠ q ∧ f q1 = f q ∧ ∀ r ∈ l, f r = f q → r = q ∨ r = q1 := by
  have hsplit : cnt f l (f q) =
      lsum l (fun r => if r = q then 1 else 0) +
      lsum l (fun r => if f r = f q ∧ r ≠ q then 1 else 0) := by
    rw [cnt, ← lsum_add]
    apply lsum_congr
    intro r _
    by_cases hr : r = q
    · subst hr; simp
    · simp [hr]
  obtain ⟨q1, hq1, hf1, hne1⟩ := lsum_pos l (fun r => f r = f q ∧ r ≠ q) (by omega)
  refine ⟨q1, hq1, hne1, hf1, ?_⟩
  intro r hr hfr
  apply Classical.byContradiction
  intro hno
  have hno' : ¬ (r = q) ∧ ¬ (r = q1) := by
    constructor
    · intro h; exact hno (Or.inl h)
    · intro h; exact hno (Or.inr h)
  have := cnt_three f l q q1 r hq hq1 hr hne1 hno'.1 hno'.2 hf1 hfr
  omega

/-! ## Resolving lists -/

theorem map_eq (l : List Word) (f g : Word → Nat) (h : ∀ r ∈ l, f r = g r) :
    l.map f = l.map g := by
  induction l with
  | nil => rfl
  | cons q t ih =>
    simp only [List.map_cons, h q (List.mem_cons_self ..),
      ih (fun r hr => h r (List.mem_cons_of_mem _ hr))]

theorem res_collide {a b c : Nat} {l : List Word} (hR : Resolves a b c l) {x y : Word}
    (hx : Legal a b c x) (hy : Legal a b c y) (h : ∀ r ∈ l, score r x = score r y) : x = y :=
  hR.2 x y hx hy (map_eq l _ _ h)

theorem legal_mk {a b c : Nat} (x y z : Nat) (h1 : x < a) (h2 : y < b) (h3 : z < c) :
    Legal a b c (x, y, z) := ⟨h1, h2, h3⟩


/-! ## Lemma 4 (a): at most one missing colour per peg -/

theorem miss0_le {a b c : Nat} {l : List Word} (hR : Resolves a b c l) (hb : 1 ≤ b) (hc : 1 ≤ c) :
    miss P0 l a ≤ 1 := by
  apply Nat.le_of_not_lt; intro h
  obtain ⟨v, w, hv, hw, hvw, h0v, h0w⟩ := rsum_two a (fun v => cnt P0 l v = 0) (by unfold miss at h; omega)
  have := res_collide hR (legal_mk v 0 0 hv hb hc) (legal_mk w 0 0 hw hb hc) (fun r hr => by
    have h1 : r.1 ≠ v := cnt_zero P0 l v h0v r hr
    have h2 : r.1 ≠ w := cnt_zero P0 l w h0w r hr
    simp [score, h1, h2])
  exact hvw (congrArg Prod.fst this)

theorem miss1_le {a b c : Nat} {l : List Word} (hR : Resolves a b c l) (ha : 1 ≤ a) (hc : 1 ≤ c) :
    miss P1 l b ≤ 1 := by
  apply Nat.le_of_not_lt; intro h
  obtain ⟨v, w, hv, hw, hvw, h0v, h0w⟩ := rsum_two b (fun v => cnt P1 l v = 0) (by unfold miss at h; omega)
  have := res_collide hR (legal_mk 0 v 0 ha hv hc) (legal_mk 0 w 0 ha hw hc) (fun r hr => by
    have h1 : r.2.1 ≠ v := cnt_zero P1 l v h0v r hr
    have h2 : r.2.1 ≠ w := cnt_zero P1 l w h0w r hr
    simp [score, h1, h2])
  exact hvw (congrArg (fun x : Word => x.2.1) this)

theorem miss2_le {a b c : Nat} {l : List Word} (hR : Resolves a b c l) (ha : 1 ≤ a) (hb : 1 ≤ b) :
    miss P2 l c ≤ 1 := by
  apply Nat.le_of_not_lt; intro h
  obtain ⟨v, w, hv, hw, hvw, h0v, h0w⟩ := rsum_two c (fun v => cnt P2 l v = 0) (by unfold miss at h; omega)
  have := res_collide hR (legal_mk 0 0 v ha hb hv) (legal_mk 0 0 w ha hb hw) (fun r hr => by
    have h1 : r.2.2 ≠ v := cnt_zero P2 l v h0v r hr
    have h2 : r.2.2 ≠ w := cnt_zero P2 l w h0w r hr
    simp [score, h1, h2])
  exact hvw (congrArg (fun x : Word => x.2.2) this)

/-! ## Singleton predicates and Lemma 4 (b) -/

/-- `S0 l q`: the colour of `q` on peg 0 is a singleton (and similarly `S1`, `S2`). -/
abbrev S0 (l : List Word) (q : Word) : Prop := cnt P0 l q.1 = 1
abbrev S1 (l : List Word) (q : Word) : Prop := cnt P1 l q.2.1 = 1
abbrev S2 (l : List Word) (q : Word) : Prop := cnt P2 l q.2.2 = 1

def c01 (l : List Word) : Nat := lsum l (fun q => if S0 l q ∧ S1 l q then 1 else 0)
def c02 (l : List Word) : Nat := lsum l (fun q => if S0 l q ∧ S2 l q then 1 else 0)
def c12 (l : List Word) : Nat := lsum l (fun q => if S1 l q ∧ S2 l q then 1 else 0)

theorem not_dup0 (l : List Word) (q : Word) (h : S0 l q)
    (hd : 2 ≤ lsum l (fun r => if r = q then 1 else 0)) : False := by
  have : lsum l (fun r => if r = q then 1 else 0) ≤ cnt P0 l (P0 q) := cnt_dup P0 l q
  unfold S0 at h; simp only [P0] at this; omega
theorem not_dup1 (l : List Word) (q : Word) (h : S1 l q)
    (hd : 2 ≤ lsum l (fun r => if r = q then 1 else 0)) : False := by
  have : lsum l (fun r => if r = q then 1 else 0) ≤ cnt P1 l (P1 q) := cnt_dup P1 l q
  unfold S1 at h; simp only [P1] at this; omega
theorem not_dup2 (l : List Word) (q : Word) (h : S2 l q)
    (hd : 2 ≤ lsum l (fun r => if r = q then 1 else 0)) : False := by
  have : lsum l (fun r => if r = q then 1 else 0) ≤ cnt P2 l (P2 q) := cnt_dup P2 l q
  unfold S2 at h; simp only [P2] at this; omega

theorem b01 {a b c : Nat} {l : List Word} (hR : Resolves a b c l) (hc : 1 ≤ c) : c01 l ≤ 1 := by
  apply Nat.le_of_not_lt; intro h
  obtain ⟨q, hq, q', hq', ⟨h0, h1⟩, ⟨h0', h1'⟩, hor⟩ := lsum_two l _ h
  rcases hor with hne | hd
  · have e0 := sing_iff P0 l q hq h0
    have e0' := sing_iff P0 l q' hq' h0'
    have e1 := sing_iff P1 l q hq h1
    have e1' := sing_iff P1 l q' hq' h1'
    have lq := hR.1 q hq
    have lq' := hR.1 q' hq'
    have := res_collide hR (legal_mk q.1 q'.2.1 0 lq.1 lq'.2.1 hc) (legal_mk q'.1 q.2.1 0 lq'.1 lq.2.1 hc)
      (fun r hr => by
        have k0 := e0 r hr; have k0' := e0' r hr; have k1 := e1 r hr; have k1' := e1' r hr
        simp only [P0, P1] at k0 k0' k1 k1'
        simp only [score, k0, k0', k1, k1']
        by_cases x1 : r = q <;> by_cases x2 : r = q' <;> simp [x1, x2] <;> omega)
    have h' : q.1 = q'.1 := (Prod.mk.inj this).1
    exact hne ((e0' q hq).mp h')
  · exact not_dup0 l q h0 hd

theorem b02 {a b c : Nat} {l : List Word} (hR : Resolves a b c l) (hb : 1 ≤ b) : c02 l ≤ 1 := by
  apply Nat.le_of_not_lt; intro h
  obtain ⟨q, hq, q', hq', ⟨h0, h1⟩, ⟨h0', h1'⟩, hor⟩ := lsum_two l _ h
  rcases hor with hne | hd
  · have e0 := sing_iff P0 l q hq h0
    have e0' := sing_iff P0 l q' hq' h0'
    have e1 := sing_iff P2 l q hq h1
    have e1' := sing_iff P2 l q' hq' h1'
    have lq := hR.1 q hq
    have lq' := hR.1 q' hq'
    have := res_collide hR (legal_mk q.1 0 q'.2.2 lq.1 hb lq'.2.2) (legal_mk q'.1 0 q.2.2 lq'.1 hb lq.2.2)
      (fun r hr => by
        have k0 := e0 r hr; have k0' := e0' r hr; have k1 := e1 r hr; have k1' := e1' r hr
        simp only [P0, P2] at k0 k0' k1 k1'
        simp only [score, k0, k0', k1, k1']
        by_cases x1 : r = q <;> by_cases x2 : r = q' <;> simp [x1, x2] <;> omega)
    have h' : q.1 = q'.1 := (Prod.mk.inj this).1
    exact hne ((e0' q hq).mp h')
  · exact not_dup0 l q h0 hd

theorem b12 {a b c : Nat} {l : List Word} (hR : Resolves a b c l) (ha : 1 ≤ a) : c12 l ≤ 1 := by
  apply Nat.le_of_not_lt; intro h
  obtain ⟨q, hq, q', hq', ⟨h0, h1⟩, ⟨h0', h1'⟩, hor⟩ := lsum_two l _ h
  rcases hor with hne | hd
  · have e0 := sing_iff P1 l q hq h0
    have e0' := sing_iff P1 l q' hq' h0'
    have e1 := sing_iff P2 l q hq h1
    have e1' := sing_iff P2 l q' hq' h1'
    have lq := hR.1 q hq
    have lq' := hR.1 q' hq'
    have := res_collide hR (legal_mk 0 q.2.1 q'.2.2 ha lq.2.1 lq'.2.2) (legal_mk 0 q'.2.1 q.2.2 ha lq'.2.1 lq.2.2)
      (fun r hr => by
        have k0 := e0 r hr; have k0' := e0' r hr; have k1 := e1 r hr; have k1' := e1' r hr
        simp only [P1, P2] at k0 k0' k1 k1'
        simp only [score, k0, k0', k1, k1']
        by_cases x1 : r = q <;> by_cases x2 : r = q' <;> simp [x1, x2] <;> omega)
    have h' : q.2.1 = q'.2.1 := (Prod.mk.inj (Prod.mk.inj this).2).1
    exact hne ((e0' q hq).mp h')
  · exact not_dup1 l q h0 hd


/-! ## Lemma 4 (d), (e) -/

theorem d01 {a b c α β : Nat} {l : List Word} (hR : Resolves a b c l) (hα : α < a)
    (h0α : cnt P0 l α = 0) (hβ : β < b) (h1β : cnt P1 l β = 0) (hc : 1 ≤ c) : c01 l = 0 := by
  apply Classical.byContradiction; intro h
  obtain ⟨q, hq, h0, h1⟩ := lsum_pos l (fun q => S0 l q ∧ S1 l q) (by unfold c01 at h; omega)
  have e0 := sing_iff P0 l q hq h0
  have e1 := sing_iff P1 l q hq h1
  have lq := hR.1 q hq
  have := res_collide hR (legal_mk q.1 β 0 lq.1 hβ hc) (legal_mk α q.2.1 0 hα lq.2.1 hc)
    (fun r hr => by
      have k0 : r.1 = q.1 ↔ r = q := e0 r hr
      have k1 : r.2.1 = q.2.1 ↔ r = q := e1 r hr
      have nα : r.1 ≠ α := cnt_zero P0 l α h0α r hr
      have nβ : r.2.1 ≠ β := cnt_zero P1 l β h1β r hr
      simp only [score, k0, k1]
      by_cases x1 : r = q <;> simp [x1, nα, nβ] <;> simp_all)
  exact cnt_zero P0 l α h0α q hq (Prod.mk.inj this).1

theorem d02 {a b c α γ : Nat} {l : List Word} (hR : Resolves a b c l) (hα : α < a)
    (h0α : cnt P0 l α = 0) (hγ : γ < c) (h2γ : cnt P2 l γ = 0) (hb : 1 ≤ b) : c02 l = 0 := by
  apply Classical.byContradiction; intro h
  obtain ⟨q, hq, h0, h1⟩ := lsum_pos l (fun q => S0 l q ∧ S2 l q) (by unfold c02 at h; omega)
  have e0 := sing_iff P0 l q hq h0
  have e1 := sing_iff P2 l q hq h1
  have lq := hR.1 q hq
  have := res_collide hR (legal_mk q.1 0 γ lq.1 hb hγ) (legal_mk α 0 q.2.2 hα hb lq.2.2)
    (fun r hr => by
      have k0 : r.1 = q.1 ↔ r = q := e0 r hr
      have k1 : r.2.2 = q.2.2 ↔ r = q := e1 r hr
      have nα : r.1 ≠ α := cnt_zero P0 l α h0α r hr
      have nγ : r.2.2 ≠ γ := cnt_zero P2 l γ h2γ r hr
      simp only [score, k0, k1]
      by_cases x1 : r = q <;> simp [x1, nα, nγ] <;> simp_all <;> omega)
  exact cnt_zero P0 l α h0α q hq (Prod.mk.inj this).1

theorem d12 {a b c β γ : Nat} {l : List Word} (hR : Resolves a b c l) (hβ : β < b)
    (h1β : cnt P1 l β = 0) (hγ : γ < c) (h2γ : cnt P2 l γ = 0) (ha : 1 ≤ a) : c12 l = 0 := by
  apply Classical.byContradiction; intro h
  obtain ⟨q, hq, h0, h1⟩ := lsum_pos l (fun q => S1 l q ∧ S2 l q) (by unfold c12 at h; omega)
  have e0 := sing_iff P1 l q hq h0
  have e1 := sing_iff P2 l q hq h1
  have lq := hR.1 q hq
  have := res_collide hR (legal_mk 0 q.2.1 γ ha lq.2.1 hγ) (legal_mk 0 β q.2.2 ha hβ lq.2.2)
    (fun r hr => by
      have k0 : r.2.1 = q.2.1 ↔ r = q := e0 r hr
      have k1 : r.2.2 = q.2.2 ↔ r = q := e1 r hr
      have nβ : r.2.1 ≠ β := cnt_zero P1 l β h1β r hr
      have nγ : r.2.2 ≠ γ := cnt_zero P2 l γ h2γ r hr
      simp only [score, k0, k1]
      by_cases x1 : r = q <;> simp [x1, nβ, nγ] <;> simp_all <;> omega)
  exact cnt_zero P1 l β h1β q hq (Prod.mk.inj (Prod.mk.inj this).2).1

/-- (e) with missing colours on pegs 0 and 1 (third peg 2). -/
theorem e2 {a b c α β : Nat} {l : List Word} (hR : Resolves a b c l) (hα : α < a)
    (h0α : cnt P0 l α = 0) (hβ : β < b) (h1β : cnt P1 l β = 0) : c02 l = 0 ∨ c12 l = 0 := by
  apply Classical.byContradiction; intro h
  obtain ⟨q, hq, h0, h2⟩ := lsum_pos l (fun q => S0 l q ∧ S2 l q) (by unfold c02 at h; omega)
  obtain ⟨q', hq', h1', h2'⟩ := lsum_pos l (fun q => S1 l q ∧ S2 l q) (by unfold c12 at h; omega)
  have lq := hR.1 q hq
  have lq' := hR.1 q' hq'
  have := res_collide hR (legal_mk q.1 β q'.2.2 lq.1 hβ lq'.2.2) (legal_mk α q'.2.1 q.2.2 hα lq'.2.1 lq.2.2)
    (fun r hr => by
      have k0 : r.1 = q.1 ↔ r = q := sing_iff P0 l q hq h0 r hr
      have k2 : r.2.2 = q.2.2 ↔ r = q := sing_iff P2 l q hq h2 r hr
      have k1' : r.2.1 = q'.2.1 ↔ r = q' := sing_iff P1 l q' hq' h1' r hr
      have k2' : r.2.2 = q'.2.2 ↔ r = q' := sing_iff P2 l q' hq' h2' r hr
      have nα : r.1 ≠ α := cnt_zero P0 l α h0α r hr
      have nβ : r.2.1 ≠ β := cnt_zero P1 l β h1β r hr
      simp only [score, k0, k2, k1', k2', nα, nβ, ↓reduceIte]
      by_cases x1 : r = q <;> by_cases x2 : r = q' <;> simp [x1, x2] <;> omega)
  exact cnt_zero P0 l α h0α q hq (Prod.mk.inj this).1

/-- (e) with missing colours on pegs 0 and 2 (third peg 1). -/
theorem e1 {a b c α γ : Nat} {l : List Word} (hR : Resolves a b c l) (hα : α < a)
    (h0α : cnt P0 l α = 0) (hγ : γ < c) (h2γ : cnt P2 l γ = 0) : c01 l = 0 ∨ c12 l = 0 := by
  apply Classical.byContradiction; intro h
  obtain ⟨q, hq, h0, h1⟩ := lsum_pos l (fun q => S0 l q ∧ S1 l q) (by unfold c01 at h; omega)
  obtain ⟨q', hq', h1', h2'⟩ := lsum_pos l (fun q => S1 l q ∧ S2 l q) (by unfold c12 at h; omega)
  have lq := hR.1 q hq
  have lq' := hR.1 q' hq'
  have := res_collide hR (legal_mk q.1 q'.2.1 γ lq.1 lq'.2.1 hγ) (legal_mk α q.2.1 q'.2.2 hα lq.2.1 lq'.2.2)
    (fun r hr => by
      have k0 : r.1 = q.1 ↔ r = q := sing_iff P0 l q hq h0 r hr
      have k1 : r.2.1 = q.2.1 ↔ r = q := sing_iff P1 l q hq h1 r hr
      have k1' : r.2.1 = q'.2.1 ↔ r = q' := sing_iff P1 l q' hq' h1' r hr
      have k2' : r.2.2 = q'.2.2 ↔ r = q' := sing_iff P2 l q' hq' h2' r hr
      have nα : r.1 ≠ α := cnt_zero P0 l α h0α r hr
      have nγ : r.2.2 ≠ γ := cnt_zero P2 l γ h2γ r hr
      simp only [score, k0, k1, k1', k2', nα, nγ, ↓reduceIte]
      by_cases x1 : r = q <;> by_cases x2 : r = q' <;> simp [x1, x2] <;> omega)
  exact cnt_zero P0 l α h0α q hq (Prod.mk.inj this).1

/-- (e) with missing colours on pegs 1 and 2 (third peg 0). -/
theorem e0 {a b c β γ : Nat} {l : List Word} (hR : Resolves a b c l) (hβ : β < b)
    (h1β : cnt P1 l β = 0) (hγ : γ < c) (h2γ : cnt P2 l γ = 0) : c01 l = 0 ∨ c02 l = 0 := by
  apply Classical.byContradiction; intro h
  obtain ⟨q, hq, h0, h1⟩ := lsum_pos l (fun q => S0 l q ∧ S1 l q) (by unfold c01 at h; omega)
  obtain ⟨q', hq', h0', h2'⟩ := lsum_pos l (fun q => S0 l q ∧ S2 l q) (by unfold c02 at h; omega)
  have lq := hR.1 q hq
  have lq' := hR.1 q' hq'
  have := res_collide hR (legal_mk q'.1 q.2.1 γ lq'.1 lq.2.1 hγ) (legal_mk q.1 β q'.2.2 lq.1 hβ lq'.2.2)
    (fun r hr => by
      have k0 : r.1 = q.1 ↔ r = q := sing_iff P0 l q hq h0 r hr
      have k1 : r.2.1 = q.2.1 ↔ r = q := sing_iff P1 l q hq h1 r hr
      have k0' : r.1 = q'.1 ↔ r = q' := sing_iff P0 l q' hq' h0' r hr
      have k2' : r.2.2 = q'.2.2 ↔ r = q' := sing_iff P2 l q' hq' h2' r hr
      have nβ : r.2.1 ≠ β := cnt_zero P1 l β h1β r hr
      have nγ : r.2.2 ≠ γ := cnt_zero P2 l γ h2γ r hr
      simp only [score, k0, k1, k0', k2', nβ, nγ, ↓reduceIte]
      by_cases x1 : r = q <;> by_cases x2 : r = q' <;> simp [x1, x2] <;> omega)
  exact cnt_zero P1 l β h1β q hq (Prod.mk.inj (Prod.mk.inj this).2).1


/-! ## Step 1 (counting) and Step 2 (shape) -/

/-- number of singletons carried by `q` -/
def sing (l : List Word) (q : Word) : Nat :=
  (if S0 l q then 1 else 0) + (if S1 l q then 1 else 0) + (if S2 l q then 1 else 0)

theorem tight {a b c mm : Nat} {l : List Word} (hR : Resolves a b c l)
    (ha : 1 ≤ a) (hb : 1 ≤ b) (hc : 1 ≤ c) (hs : a + b + c = 2 * mm + 3) (hL : l.length ≤ mm) :
    (∃ α, α < a ∧ cnt P0 l α = 0) ∧ (∃ β, β < b ∧ cnt P1 l β = 0) ∧
    (∃ γ, γ < c ∧ cnt P2 l γ = 0) ∧ l.length = mm ∧ (∀ q ∈ l, sing l q = 1) ∧
    (∀ v, v < a → cnt P0 l v ≤ 2) ∧ (∀ v, v < b → cnt P1 l v ≤ 2) ∧
    (∀ v, v < c → cnt P2 l v ≤ 2) := by
  have hl0 : ∀ q ∈ l, P0 q < a := fun q hq => (hR.1 q hq).1
  have hl1 : ∀ q ∈ l, P1 q < b := fun q hq => (hR.1 q hq).2.1
  have hl2 : ∀ q ∈ l, P2 q < c := fun q hq => (hR.1 q hq).2.2
  -- column counts
  have f0 := col_ineq P0 l a hl0
  have f1 := col_ineq P1 l b hl1
  have f2 := col_ineq P2 l c hl2
  have o0 := occ_miss P0 l a
  have o1 := occ_miss P1 l b
  have o2 := occ_miss P2 l c
  have m0 := miss0_le hR hb hc
  have m1 := miss1_le hR ha hc
  have m2 := miss2_le hR ha hb
  -- singletons summed over questions
  have s0 : lsum l (fun q => if S0 l q then 1 else 0) = sgl P0 l a := sing_sum P0 l a hl0
  have s1 : lsum l (fun q => if S1 l q then 1 else 0) = sgl P1 l b := sing_sum P1 l b hl1
  have s2 : lsum l (fun q => if S2 l q then 1 else 0) = sgl P2 l c := sing_sum P2 l c hl2
  have hsum : lsum l (sing l) = sgl P0 l a + sgl P1 l b + sgl P2 l c := by
    unfold sing; rw [lsum_add, lsum_add, s0, s1, s2]
  -- excess
  have hex : lsum l (sing l) ≤ l.length + c01 l + c02 l + c12 l := by
    have := lsum_le l (sing l) (fun q => ((1 + (if S0 l q ∧ S1 l q then 1 else 0)) +
        (if S0 l q ∧ S2 l q then 1 else 0)) + (if S1 l q ∧ S2 l q then 1 else 0))
      (fun q _ => by
        unfold sing
        simp only [S0, S1, S2]
        by_cases x0 : cnt P0 l q.1 = 1 <;> by_cases x1 : cnt P1 l q.2.1 = 1 <;>
          by_cases x2 : cnt P2 l q.2.2 = 1 <;> simp [x0, x1, x2])
    rw [lsum_add, lsum_add, lsum_add, lsum_one] at this
    unfold c01 c02 c12; omega
  have b0 := b01 hR hc
  have b1 := b02 hR hb
  have b2 := b12 hR ha
  -- missing colours
  have g0 : miss P0 l a = 0 ∨ ∃ α, α < a ∧ cnt P0 l α = 0 := by
    by_cases h : miss P0 l a = 0
    · exact Or.inl h
    · exact Or.inr (rsum_pos a (fun v => cnt P0 l v = 0) (by unfold miss at h; omega))
  have g1 : miss P1 l b = 0 ∨ ∃ β, β < b ∧ cnt P1 l β = 0 := by
    by_cases h : miss P1 l b = 0
    · exact Or.inl h
    · exact Or.inr (rsum_pos b (fun v => cnt P1 l v = 0) (by unfold miss at h; omega))
  have g2 : miss P2 l c = 0 ∨ ∃ γ, γ < c ∧ cnt P2 l γ = 0 := by
    by_cases h : miss P2 l c = 0
    · exact Or.inl h
    · exact Or.inr (rsum_pos c (fun v => cnt P2 l v = 0) (by unfold miss at h; omega))
  have D01 : miss P0 l a = 0 ∨ miss P1 l b = 0 ∨ c01 l = 0 := by
    rcases g0 with h | ⟨α, hα, h0α⟩
    · exact Or.inl h
    rcases g1 with h | ⟨β, hβ, h1β⟩
    · exact Or.inr (Or.inl h)
    exact Or.inr (Or.inr (d01 hR hα h0α hβ h1β hc))
  have D02 : miss P0 l a = 0 ∨ miss P2 l c = 0 ∨ c02 l = 0 := by
    rcases g0 with h | ⟨α, hα, h0α⟩
    · exact Or.inl h
    rcases g2 with h | ⟨γ, hγ, h2γ⟩
    · exact Or.inr (Or.inl h)
    exact Or.inr (Or.inr (d02 hR hα h0α hγ h2γ hb))
  have D12 : miss P1 l b = 0 ∨ miss P2 l c = 0 ∨ c12 l = 0 := by
    rcases g1 with h | ⟨β, hβ, h1β⟩
    · exact Or.inl h
    rcases g2 with h | ⟨γ, hγ, h2γ⟩
    · exact Or.inr (Or.inl h)
    exact Or.inr (Or.inr (d12 hR hβ h1β hγ h2γ ha))
  have E2 : miss P0 l a = 0 ∨ miss P1 l b = 0 ∨ c02 l = 0 ∨ c12 l = 0 := by
    rcases g0 with h | ⟨α, hα, h0α⟩
    · exact Or.inl h
    rcases g1 with h | ⟨β, hβ, h1β⟩
    · exact Or.inr (Or.inl h)
    exact Or.inr (Or.inr (e2 hR hα h0α hβ h1β))
  have E1 : miss P0 l a = 0 ∨ miss P2 l c = 0 ∨ c01 l = 0 ∨ c12 l = 0 := by
    rcases g0 with h | ⟨α, hα, h0α⟩
    · exact Or.inl h
    rcases g2 with h | ⟨γ, hγ, h2γ⟩
    · exact Or.inr (Or.inl h)
    exact Or.inr (Or.inr (e1 hR hα h0α hγ h2γ))
  have E0 : miss P1 l b = 0 ∨ miss P2 l c = 0 ∨ c01 l = 0 ∨ c02 l = 0 := by
    rcases g1 with h | ⟨β, hβ, h1β⟩
    · exact Or.inl h
    rcases g2 with h | ⟨γ, hγ, h2γ⟩
    · exact Or.inr (Or.inl h)
    exact Or.inr (Or.inr (e0 hR hβ h1β hγ h2γ))
  -- the count: everything is tight
  have t0 : miss P0 l a = 1 := by omega
  have t1 : miss P1 l b = 1 := by omega
  have t2 : miss P2 l c = 1 := by omega
  have tc01 : c01 l = 0 := by omega
  have tc02 : c02 l = 0 := by omega
  have tc12 : c12 l = 0 := by omega
  have tL : l.length = mm := by omega
  have tx : lsum l (sing l) = l.length := by omega
  have tk0 : 2 * occ P0 l a = l.length + sgl P0 l a := by omega
  have tk1 : 2 * occ P1 l b = l.length + sgl P1 l b := by omega
  have tk2 : 2 * occ P2 l c = l.length + sgl P2 l c := by omega
  refine ⟨?_, ?_, ?_, tL, ?_, col_tight P0 l a hl0 tk0, col_tight P1 l b hl1 tk1,
    col_tight P2 l c hl2 tk2⟩
  · exact rsum_pos a (fun v => cnt P0 l v = 0) (by unfold miss at t0; omega)
  · exact rsum_pos b (fun v => cnt P1 l v = 0) (by unfold miss at t1; omega)
  · exact rsum_pos c (fun v => cnt P2 l v = 0) (by unfold miss at t2; omega)
  · have hle : ∀ q ∈ l, sing l q ≤ 1 := by
      intro q hq
      have n01 := lsum_zero l (fun q => S0 l q ∧ S1 l q) tc01 q hq
      have n02 := lsum_zero l (fun q => S0 l q ∧ S2 l q) tc02 q hq
      have n12 := lsum_zero l (fun q => S1 l q ∧ S2 l q) tc12 q hq
      unfold sing
      simp only [S0, S1, S2] at n01 n02 n12 ⊢
      by_cases x0 : cnt P0 l q.1 = 1 <;> by_cases x1 : cnt P1 l q.2.1 = 1 <;>
        by_cases x2 : cnt P2 l q.2.2 = 1 <;> simp [x0, x1, x2] at n01 n02 n12 ⊢
    have := lsum_eq_of_le l (sing l) (fun _ => 1) hle (by rw [lsum_one]; exact tx)
    exact this

/-! ## Step 3 (collision), for a question whose singleton is on peg 0 -/

theorem stepA {a b c α β γ : Nat} {l : List Word} (hR : Resolves a b c l)
    (hα : α < a) (h0α : cnt P0 l α = 0) (hβ : β < b) (h1β : cnt P1 l β = 0)
    (hγ : γ < c) (h2γ : cnt P2 l γ = 0) (hsing : ∀ q ∈ l, sing l q = 1)
    (hc1 : ∀ v, v < b → cnt P1 l v ≤ 2) (hc2 : ∀ v, v < c → cnt P2 l v ≤ 2)
    (q : Word) (hq : q ∈ l) (hS : S0 l q) : False := by
  have lq := hR.1 q hq
  have hs := hsing q hq
  have nS1 : ¬ S1 l q := by
    intro h; unfold sing at hs; simp only [S0, S1, S2] at hS h hs
    simp only [hS, h, ↓reduceIte] at hs; split at hs <;> omega
  have nS2 : ¬ S2 l q := by
    intro h; unfold sing at hs; simp only [S0, S1, S2] at hS h hs
    simp only [hS, h, ↓reduceIte] at hs; split at hs <;> omega
  have y2 : cnt P1 l q.2.1 = 2 := by
    have : 1 ≤ cnt P1 l q.2.1 := cnt_mem P1 l q hq
    have := hc1 q.2.1 lq.2.1
    unfold S1 at nS1; omega
  have d2 : cnt P2 l q.2.2 = 2 := by
    have : 1 ≤ cnt P2 l q.2.2 := cnt_mem P2 l q hq
    have := hc2 q.2.2 lq.2.2
    unfold S2 at nS2; omega
  have hdup : lsum l (fun r => if r = q then 1 else 0) ≤ 1 := by
    have : lsum l (fun r => if r = q then 1 else 0) ≤ cnt P0 l q.1 := cnt_dup P0 l q
    unfold S0 at hS; omega
  obtain ⟨q1, hq1, hne1, hy1, hu1⟩ := exists_other P1 l q hq hdup y2
  obtain ⟨q2, hq2, hne2, hd2, hu2⟩ := exists_other P2 l q hq hdup d2
  have ky : ∀ r ∈ l, (r.2.1 = q.2.1 ↔ r = q ∨ r = q1) := fun r hr =>
    ⟨hu1 r hr, fun h => h.elim (fun h => by rw [h]) (fun h => by rw [h]; exact hy1)⟩
  have kd : ∀ r ∈ l, (r.2.2 = q.2.2 ↔ r = q ∨ r = q2) := fun r hr =>
    ⟨hu2 r hr, fun h => h.elim (fun h => by rw [h]) (fun h => by rw [h]; exact hd2)⟩
  have ku : ∀ r ∈ l, (r.1 = q.1 ↔ r = q) := fun r hr => sing_iff P0 l q hq hS r hr
  have nα : ∀ r ∈ l, r.1 ≠ α := fun r hr => cnt_zero P0 l α h0α r hr
  have nβ : ∀ r ∈ l, r.2.1 ≠ β := fun r hr => cnt_zero P1 l β h1β r hr
  have nγ : ∀ r ∈ l, r.2.2 ≠ γ := fun r hr => cnt_zero P2 l γ h2γ r hr
  have lq1 := hR.1 q1 hq1
  have lq2 := hR.1 q2 hq2
  have nS1q1 : ¬ S1 l q1 := by
    unfold S1; have : q1.2.1 = q.2.1 := hy1; rw [this, y2]; decide
  have nS2q2 : ¬ S2 l q2 := by
    unfold S2; have : q2.2.2 = q.2.2 := hd2; rw [this, d2]; decide
  by_cases hC : S2 l q1
  · -- q1 of type C: (u, β, σ) and (α, y, γ)
    have kσ : ∀ r ∈ l, (r.2.2 = q1.2.2 ↔ r = q1) := fun r hr => sing_iff P2 l q1 hq1 hC r hr
    have := res_collide hR (legal_mk q.1 β q1.2.2 lq.1 hβ lq1.2.2)
      (legal_mk α q.2.1 γ hα lq.2.1 hγ) (fun r hr => by
        simp only [score, ku r hr, ky r hr, kσ r hr, nα r hr, nβ r hr, nγ r hr, ↓reduceIte]
        by_cases x1 : r = q <;> by_cases x2 : r = q1 <;> simp [x1, x2, hne1, Ne.symm hne1] <;> omega)
    exact nα q hq (Prod.mk.inj this).1
  have hA1 : S0 l q1 := by
    apply Classical.byContradiction; intro h
    have := hsing q1 hq1; unfold sing at this; simp [h, nS1q1, hC] at this
  by_cases hB : S1 l q2
  · -- q2 of type B: (u, t, γ) and (α, β, d)
    have kt : ∀ r ∈ l, (r.2.1 = q2.2.1 ↔ r = q2) := fun r hr => sing_iff P1 l q2 hq2 hB r hr
    have := res_collide hR (legal_mk q.1 q2.2.1 γ lq.1 lq2.2.1 hγ)
      (legal_mk α β q.2.2 hα hβ lq.2.2) (fun r hr => by
        simp only [score, ku r hr, kt r hr, kd r hr, nα r hr, nβ r hr, nγ r hr, ↓reduceIte]
        by_cases x1 : r = q <;> by_cases x2 : r = q2 <;> simp [x1, x2, hne2, Ne.symm hne2] <;> omega)
    exact nα q hq (Prod.mk.inj this).1
  have hA2 : S0 l q2 := by
    apply Classical.byContradiction; intro h
    have := hsing q2 hq2; unfold sing at this; simp [h, hB, nS2q2] at this
  by_cases h12 : q1 = q2
  · -- q1 = q2 of type A: (α, y, γ) and (α, β, d)
    subst h12
    have := res_collide hR (legal_mk α q.2.1 γ hα lq.2.1 hγ)
      (legal_mk α β q.2.2 hα hβ lq.2.2) (fun r hr => by
        simp only [score, ky r hr, kd r hr, nα r hr, nβ r hr, nγ r hr, ↓reduceIte]
        by_cases x1 : r = q <;> by_cases x2 : r = q1 <;> simp [x1, x2])
    exact nβ q hq (Prod.mk.inj (Prod.mk.inj this).2).1
  · -- q1 ≠ q2, both of type A: (u'', y, γ) and (u', β, d)
    have k1 : ∀ r ∈ l, (r.1 = q1.1 ↔ r = q1) := fun r hr => sing_iff P0 l q1 hq1 hA1 r hr
    have k2 : ∀ r ∈ l, (r.1 = q2.1 ↔ r = q2) := fun r hr => sing_iff P0 l q2 hq2 hA2 r hr
    have := res_collide hR (legal_mk q2.1 q.2.1 γ lq2.1 lq.2.1 hγ)
      (legal_mk q1.1 β q.2.2 lq1.1 hβ lq.2.2) (fun r hr => by
        simp only [score, k1 r hr, k2 r hr, ky r hr, kd r hr, nβ r hr, nγ r hr, ↓reduceIte]
        by_cases x1 : r = q <;> by_cases x2 : r = q1 <;> by_cases x3 : r = q2 <;>
          simp_all <;> omega)
    exact nβ q hq (Prod.mk.inj (Prod.mk.inj this).2).1


/-! ## Symmetry: rotating the pegs -/

def rot (q : Word) : Word := (q.2.1, q.2.2, q.1)
def unrot (x : Word) : Word := (x.2.2, x.1, x.2.1)

theorem score_rot (r x : Word) : score (rot r) x = score r (unrot x) := by
  show (if r.2.1 = x.1 then 1 else 0) + (if r.2.2 = x.2.1 then 1 else 0) +
      (if r.1 = x.2.2 then 1 else 0) =
    (if r.1 = x.2.2 then 1 else 0) + (if r.2.1 = x.1 then 1 else 0) +
      (if r.2.2 = x.2.1 then 1 else 0)
  omega

theorem answers_rot (l : List Word) (x : Word) :
    answers (l.map rot) x = answers l (unrot x) := by
  induction l with
  | nil => rfl
  | cons q t ih =>
    simp only [answers, List.map_cons] at *
    rw [score_rot, ih]

theorem resolves_rot {a b c : Nat} {l : List Word} (hR : Resolves a b c l) :
    Resolves b c a (l.map rot) := by
  refine ⟨?_, ?_⟩
  · intro q hq
    obtain ⟨r, hr, rfl⟩ := List.mem_map.mp hq
    have := hR.1 r hr
    exact ⟨this.2.1, this.2.2, this.1⟩
  · intro x y hx hy h
    rw [answers_rot, answers_rot] at h
    have := hR.2 (unrot x) (unrot y) ⟨hx.2.2, hx.1, hx.2.1⟩ ⟨hy.2.2, hy.1, hy.2.1⟩ h
    simp only [unrot, Prod.mk.injEq] at this
    obtain ⟨h1, h2, h3⟩ := this
    exact Prod.ext h2 (Prod.ext h3 h1)

theorem lsum_map (l : List Word) (g : Word → Word) (f : Word → Nat) :
    lsum (l.map g) f = lsum l (fun q => f (g q)) := by
  induction l with
  | nil => rfl
  | cons q t ih => simp only [List.map_cons, lsum_cons, ih]

theorem cnt_rot0 (l : List Word) (v : Nat) : cnt P0 (l.map rot) v = cnt P1 l v := by
  unfold cnt; rw [lsum_map]; rfl

theorem cnt_rot1 (l : List Word) (v : Nat) : cnt P1 (l.map rot) v = cnt P2 l v := by
  unfold cnt; rw [lsum_map]; rfl

/-- No question of a tight resolving list carries its singleton on peg 0. -/
theorem noA {a b c mm : Nat} {l : List Word} (hR : Resolves a b c l)
    (ha : 1 ≤ a) (hb : 1 ≤ b) (hc : 1 ≤ c) (hs : a + b + c = 2 * mm + 3) (hL : l.length ≤ mm) :
    ∀ q ∈ l, ¬ S0 l q := by
  obtain ⟨⟨α, hα, h0α⟩, ⟨β, hβ, h1β⟩, ⟨γ, hγ, h2γ⟩, _, hsing, _, hc1, hc2⟩ :=
    tight hR ha hb hc hs hL
  intro q hq hS
  exact stepA hR hα h0α hβ h1β hγ h2γ hsing hc1 hc2 q hq hS

/-! ## Theorem 2 -/

/-- **Theorem 2.** For positive `a, b, c` with `s = a + b + c` odd and `s ≥ 5`, every resolving
    list of questions for `K_a □ K_b □ K_c` has length at least `s / 2 = ⌊s/2⌋`. -/
theorem odd_lower (a b c : Nat) (ha : 1 ≤ a) (hb : 1 ≤ b) (hc : 1 ≤ c)
    (hodd : (a + b + c) % 2 = 1) (h5 : 5 ≤ a + b + c) (l : List Word)
    (hR : Resolves a b c l) : (a + b + c) / 2 ≤ l.length := by
  apply Nat.le_of_not_lt; intro hlt
  have hs : a + b + c = 2 * ((a + b + c - 3) / 2) + 3 := by omega
  have hL : l.length ≤ (a + b + c - 3) / 2 := by omega
  obtain ⟨_, _, _, tL, hsing, _⟩ := tight hR ha hb hc hs hL
  obtain ⟨q, hq⟩ : ∃ q, q ∈ l := by
    cases l with
    | nil => simp at tL; omega
    | cons q t => exact ⟨q, List.mem_cons_self ..⟩
  have nA := noA hR ha hb hc hs hL q hq
  have nB : ¬ S1 l q := by
    intro h1
    have hR' := resolves_rot hR
    have := noA (mm := (a + b + c - 3) / 2) hR' hb hc ha (by omega) (by rw [List.length_map]; exact hL) (rot q)
      (List.mem_map.mpr ⟨q, hq, rfl⟩)
    apply this
    show cnt P0 (l.map rot) (rot q).1 = 1
    rw [cnt_rot0]; exact h1
  have nC : ¬ S2 l q := by
    intro h2
    have hR'' := resolves_rot (resolves_rot hR)
    have := noA (mm := (a + b + c - 3) / 2) hR'' hc ha hb (by omega) (by rw [List.length_map, List.length_map]; exact hL)
      (rot (rot q)) (List.mem_map.mpr ⟨rot q, List.mem_map.mpr ⟨q, hq, rfl⟩, rfl⟩)
    apply this
    show cnt P0 ((l.map rot).map rot) (rot (rot q)).1 = 1
    rw [cnt_rot0, cnt_rot1]; exact h2
  have hsq := hsing q hq
  unfold sing at hsq
  simp only [S0, S1, S2] at nA nB nC hsq
  simp [nA, nB, nC] at hsq

/-- The same statement in the language of `HasResolvingList`. -/
theorem no_short_resolving_list (a b c : Nat) (ha : 1 ≤ a) (hb : 1 ≤ b) (hc : 1 ≤ c)
    (hodd : (a + b + c) % 2 = 1) (h5 : 5 ≤ a + b + c) :
    ¬ HasResolvingList a b c ((a + b + c) / 2 - 1) := by
  rintro ⟨l, hlen, hR⟩
  have := odd_lower a b c ha hb hc hodd h5 l hR
  omega

end OddFull
end GJReview

#print axioms GJReview.OddFull.odd_lower
#print axioms GJReview.OddFull.no_short_resolving_list
