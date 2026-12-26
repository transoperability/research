/-
  CompactAFN9Sem.lean — Pure Init Lean 4.35.0 formalization for COMPACT_AF_N9_SEM.
  Zero Mathlib, zero sorryAx.

  Proves:
  1. Compactness & AF semantics foundations (`0` axioms):
     - `compact_loopless`, `stb_is_adm`, `sem_eq_stb_of_nonempty`, `stg_eq_stb_of_nonempty`
     - `sem_compact_implies_adm_compact`
  2. Bijection invariance for cycle + S_{n-k} symmetry normalization (`0` axioms):
     - `relabel_preserves_cf`, `relabel_preserves_adm`, `relabel_preserves_stb_iff`,
       `relabel_preserves_admCompact`.
  3. General finite Richardson (1953) Kernel Theorem & simple odd-cycle extraction:
     - `closedOdd_has_simple`, `richardson_kernel_list`, `richardson_odd_cycle`
     - `admCompact_no_stb_odd_cycle_n9`: every adm-compact (hence sem/prf-compact) AF
       on 9 arguments with empty stb contains a simple directed odd cycle of length 3, 5, 7, or 9.
  4. Lean kernel `by decide` witness verification at order n = 9:
     - `F_prf9` (lifted `F_prf7` + isolated arguments 7, 8): `prf`-compact, `stb != empty`, `prf != stb`
     - `F_na9` (lifted `F_na8` + isolated argument 8): `stb = sem = prf = stg` compact, non-analytic.
-/

namespace CompactAFN9Sem

def isCF (n : Nat) (R : Nat → Nat → Bool) (S : Nat → Bool) : Prop :=
  ∀ u v, u < n → v < n → S u = true → S v = true → R u v = false

def isRangeFull (n : Nat) (R : Nat → Nat → Bool) (S : Nat → Bool) : Prop :=
  ∀ b, b < n → S b = true ∨ ∃ a, a < n ∧ S a = true ∧ R a b = true

def isAdm (n : Nat) (R : Nat → Nat → Bool) (S : Nat → Bool) : Prop :=
  isCF n R S ∧ ∀ a b, a < n → b < n → S a = true → R b a = true →
    ∃ c, c < n ∧ S c = true ∧ R c b = true

def isStb (n : Nat) (R : Nat → Nat → Bool) (S : Nat → Bool) : Prop :=
  isCF n R S ∧ isRangeFull n R S

def inRange (n : Nat) (R : Nat → Nat → Bool) (S : Nat → Bool) (b : Nat) : Prop :=
  S b = true ∨ ∃ a, a < n ∧ S a = true ∧ R a b = true

def isSem (n : Nat) (R : Nat → Nat → Bool) (S : Nat → Bool) : Prop :=
  isAdm n R S ∧ ∀ T, isAdm n R T →
    (∀ b, b < n → inRange n R S b → inRange n R T b) →
    (∀ b, b < n → inRange n R T b → inRange n R S b)

def isStg (n : Nat) (R : Nat → Nat → Bool) (S : Nat → Bool) : Prop :=
  isCF n R S ∧ ∀ T, isCF n R T →
    (∀ b, b < n → inRange n R S b → inRange n R T b) →
    (∀ b, b < n → inRange n R T b → inRange n R S b)

def admCompact (n : Nat) (R : Nat → Nat → Bool) : Prop :=
  ∀ u, u < n → ∃ S, isAdm n R S ∧ S u = true

theorem compact_loopless (n : Nat) (R : Nat → Nat → Bool) (sig : (Nat → Bool) → Prop)
    (hsub : ∀ S, sig S → isCF n R S)
    (hcomp : ∀ u, u < n → ∃ S, sig S ∧ S u = true) :
    ∀ u, u < n → R u u = false := by
  intro u hu
  rcases hcomp u hu with ⟨S, hsig, hSu⟩
  exact hsub S hsig u u hu hu hSu hSu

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

theorem sem_compact_implies_adm_compact (n : Nat) (R : Nat → Nat → Bool)
    (h : ∀ u, u < n → ∃ S, isSem n R S ∧ S u = true) :
    admCompact n R := by
  intro u hu
  rcases h u hu with ⟨S, hsem, hSu⟩
  exact ⟨S, hsem.1, hSu⟩

-- Bijection invariance for finite relabeling (cycle + S_{n-k} lex symmetry breaking)
def relabelRel (R : Nat → Nat → Bool) (inv : Nat → Nat) (u v : Nat) : Bool :=
  R (inv u) (inv v)

theorem relabel_preserves_cf (n : Nat) (R : Nat → Nat → Bool) (inv : Nat → Nat)
    (hib : ∀ u, u < n → inv u < n)
    (S : Nat → Bool) (hcf : isCF n R S) :
    isCF n (relabelRel R inv) (fun u => S (inv u)) := by
  intro u v hu hv hSu hSv
  exact hcf (inv u) (inv v) (hib u hu) (hib v hv) hSu hSv

theorem relabel_preserves_adm (n : Nat) (R : Nat → Nat → Bool) (perm inv : Nat → Nat)
    (hib : ∀ u, u < n → inv u < n)
    (hip : ∀ u, u < n → inv (perm u) = u)
    (hpb : ∀ u, u < n → perm u < n)
    (S : Nat → Bool) (hadm : isAdm n R S) :
    isAdm n (relabelRel R inv) (fun u => S (inv u)) := by
  refine ⟨?_, ?_⟩
  · intro u v hu hv hSu hSv
    exact hadm.1 (inv u) (inv v) (hib u hu) (hib v hv) hSu hSv
  · intro a b ha hb hSa hRba
    rcases hadm.2 (inv a) (inv b) (hib a ha) (hib b hb) hSa hRba with ⟨c, hc, hSc, hRcb⟩
    refine ⟨perm c, hpb c hc, ?_, ?_⟩
    · simp only [hip c hc]; exact hSc
    · unfold relabelRel; simp only [hip c hc]; exact hRcb

theorem relabel_preserves_stb_iff (n : Nat) (R : Nat → Nat → Bool) (perm inv : Nat → Nat)
    (hpb : ∀ u, u < n → perm u < n)
    (hib : ∀ u, u < n → inv u < n)
    (hpinv : ∀ u, u < n → perm (inv u) = u)
    (hip : ∀ u, u < n → inv (perm u) = u) :
    (∃ S, isStb n (relabelRel R inv) S) ↔ (∃ S, isStb n R S) := by
  constructor
  · rintro ⟨S, hcf, hfull⟩
    refine ⟨fun x => S (perm x), ?_, ?_⟩
    · intro u v hu hv hSu hSv
      have := hcf (perm u) (perm v) (hpb u hu) (hpb v hv) hSu hSv
      unfold relabelRel at this
      rw [hip u hu, hip v hv] at this
      exact this
    · intro b hb
      rcases hfull (perm b) (hpb b hb) with hSb | ⟨a, ha, hSa, hRab⟩
      · exact Or.inl hSb
      · refine Or.inr ⟨inv a, hib a ha, ?_, ?_⟩
        · simp only [hpinv a ha]; exact hSa
        · unfold relabelRel at hRab; rw [hip b hb] at hRab; exact hRab
  · rintro ⟨S, hcf, hfull⟩
    refine ⟨fun u => S (inv u), ?_, ?_⟩
    · intro u v hu hv hSu hSv
      exact hcf (inv u) (inv v) (hib u hu) (hib v hv) hSu hSv
    · intro b hb
      rcases hfull (inv b) (hib b hb) with hSb | ⟨a, ha, hSa, hRab⟩
      · exact Or.inl hSb
      · refine Or.inr ⟨perm a, hpb a ha, ?_, ?_⟩
        · simp only [hip a ha]; exact hSa
        · unfold relabelRel; simp only [hip a ha]; exact hRab

theorem relabel_preserves_admCompact (n : Nat) (R : Nat → Nat → Bool) (perm inv : Nat → Nat)
    (hpb : ∀ u, u < n → perm u < n)
    (hib : ∀ u, u < n → inv u < n)
    (hip : ∀ u, u < n → inv (perm u) = u)
    (hcomp : admCompact n R) :
    admCompact n (relabelRel R inv) := by
  intro u hu
  rcases hcomp (inv u) (hib u hu) with ⟨S, hadm, hSu⟩
  exact ⟨fun x => S (inv x), relabel_preserves_adm n R perm inv hib hip hpb S hadm, hSu⟩

-- Directed walks, simple odd cycles, and Richardson (1953) Kernel Theorem
def isCFList (R : Nat → Nat → Bool) (K : List Nat) : Prop :=
  ∀ u ∈ K, ∀ v ∈ K, R u v = false

def isDomList (V : List Nat) (R : Nat → Nat → Bool) (K : List Nat) : Prop :=
  ∀ v ∈ V, v ∈ K ∨ ∃ u ∈ K, R u v = true

def isStbList (V : List Nat) (R : Nat → Nat → Bool) (K : List Nat) : Prop :=
  (∀ u ∈ K, u ∈ V) ∧ isCFList R K ∧ isDomList V R K

def isWalkOn (V : List Nat) (R : Nat → Nat → Bool) : List Nat → Prop
  | [] => False
  | [x] => x ∈ V
  | x :: y :: xs => x ∈ V ∧ R x y = true ∧ isWalkOn V R (y :: xs)

def walkLast : List Nat → Nat
  | [] => 0
  | [x] => x
  | _ :: xs => walkLast xs

def walkHead : List Nat → Nat
  | [] => 0
  | x :: _ => x

def isClosedOddWalk (V : List Nat) (R : Nat → Nat → Bool) (w : List Nat) : Prop :=
  isWalkOn V R w ∧ w.length % 2 = 1 ∧ R (walkLast w) (walkHead w) = true

def isSimpleOddCycle (V : List Nat) (R : Nat → Nat → Bool) (w : List Nat) : Prop :=
  isClosedOddWalk V R w ∧ w.Nodup ∧ 3 ≤ w.length

theorem walkOn_all_mem (V : List Nat) (R : Nat → Nat → Bool) :
    ∀ w, isWalkOn V R w → ∀ z ∈ w, z ∈ V
  | [], h => False.elim h
  | [_], h => by intro z hz; simp at hz; subst hz; exact h
  | x :: y :: xs, ⟨hx, _, h2⟩ => by
      intro z hz
      simp only [List.mem_cons] at hz
      rcases hz with rfl | hz
      · exact hx
      · exact walkOn_all_mem V R (y :: xs) h2 z (by simpa [List.mem_cons] using hz)

theorem walkLast_cons_nonnil (x : Nat) : ∀ {l : List Nat}, l ≠ [] → walkLast (x :: l) = walkLast l
  | [], h => False.elim (h rfl)
  | _ :: _, _ => rfl

theorem isWalk_snoc {V R} : ∀ {w : List Nat} {z}, isWalkOn V R w → z ∈ V → R (walkLast w) z = true →
    isWalkOn V R (w ++ [z]) ∧ walkLast (w ++ [z]) = z
  | [], _, hw, _, _ => False.elim hw
  | [x], z, hx, hz, hrxz => ⟨⟨hx, hrxz, hz⟩, rfl⟩
  | x :: y :: xs, z, ⟨hx, hxy, h2⟩, hz, hr => by
      have ih := isWalk_snoc h2 hz hr
      refine ⟨⟨hx, hxy, ih.1⟩, ?_⟩
      change walkLast (x :: (y :: xs ++ [z])) = z
      rw [walkLast_cons_nonnil x (by simp)]
      exact ih.2

theorem walkLast_mem {V R} : ∀ {w}, isWalkOn V R w → walkLast w ∈ V
  | [], h => False.elim h
  | [_], h => h
  | _ :: y :: xs, ⟨_, _, h2⟩ => walkLast_mem (V := V) (R := R) (w := y :: xs) h2

theorem isClosed_rot {V R} {x : Nat} {xs : List Nat}
    (hc : isClosedOddWalk V R (x :: xs)) :
    isClosedOddWalk V R (xs ++ [x]) ∨ xs = [] := by
  cases xs with
  | nil => exact Or.inr rfl
  | cons _ _ =>
      rcases hc with ⟨⟨hx, hxy, hy⟩, hlen, hlast⟩
      have hsn := isWalk_snoc hy hx hlast
      refine Or.inl ⟨hsn.1, ?_, ?_⟩
      · simp only [List.length_cons, List.length_append] at hlen ⊢; omega
      · rw [hsn.2]; simp only [walkHead]; exact hxy

theorem mem_split {α : Type} [DecidableEq α] {a : α} :
    ∀ {l : List α}, a ∈ l → ∃ p q, l = p ++ a :: q
  | [], h => by simp at h
  | x :: xs, h => by
      by_cases hx : x = a
      · subst hx; exact ⟨[], xs, rfl⟩
      · have hxs : a ∈ xs := by
          simp only [List.mem_cons] at h
          rcases h with rfl | h'
          · exact False.elim (hx rfl)
          · exact h'
        rcases mem_split hxs with ⟨p, q, rfl⟩
        exact ⟨x :: p, q, rfl⟩

theorem walk_split_mid {V R} {a : Nat} :
    ∀ {p q : List Nat} {u : Nat}, isWalkOn V R (u :: (p ++ a :: q)) →
    R (walkLast (u :: (p ++ a :: q))) a = true →
    (isWalkOn V R (u :: p) ∧ R (walkLast (u :: p)) a = true) ∧
    (isWalkOn V R (a :: q) ∧ R (walkLast (a :: q)) a = true)
  | [], q, u, hw, hlast => by
      rcases hw with ⟨hu, hua, hq⟩
      refine ⟨⟨hu, hua⟩, hq, ?_⟩
      simpa [walkLast] using hlast
  | x :: xs, q, u, ⟨hu, hux, hrest⟩, hlast => by
      have h1 : walkLast (u :: x :: (xs ++ a :: q)) = walkLast (x :: (xs ++ a :: q)) :=
        walkLast_cons_nonnil u (by simp)
      have hlast' : R (walkLast (x :: (xs ++ a :: q))) a = true := h1 ▸ hlast
      have ih := walk_split_mid (V := V) (R := R) (a := a) (p := xs) (q := q) (u := x) hrest hlast'
      refine ⟨⟨⟨hu, hux, ih.1.1⟩, ?_⟩, ih.2⟩
      cases xs with
      | nil => exact ih.1.2
      | cons _ _ => exact ih.1.2

theorem walk_split_at_mid {V R} {a : Nat} {p q : List Nat}
    (hw : isWalkOn V R (a :: (p ++ a :: q)))
    (hlast : R (walkLast (a :: (p ++ a :: q))) a = true) :
    (isWalkOn V R (a :: p) ∧ R (walkLast (a :: p)) a = true) ∧
    (isWalkOn V R (a :: q) ∧ R (walkLast (a :: q)) a = true) :=
  walk_split_mid hw hlast

theorem not_nodup_split {α : Type} [DecidableEq α] :
    ∀ {l : List α}, ¬ l.Nodup → ∃ a p q r, l = p ++ a :: q ++ a :: r
  | [], h => False.elim (h List.nodup_nil)
  | x :: xs, h => by
      rw [List.nodup_cons] at h
      by_cases hx : x ∈ xs
      · rcases mem_split hx with ⟨q, r, rfl⟩
        exact ⟨x, [], q, r, rfl⟩
      · have hns : ¬ xs.Nodup := fun h1 => h ⟨hx, h1⟩
        rcases not_nodup_split hns with ⟨a, p, q, r, rfl⟩
        exact ⟨a, x :: p, q, r, rfl⟩

theorem closed_rot_prefix {V R} :
    ∀ p : List Nat, ∀ t : List Nat, t ≠ [] → isClosedOddWalk V R (p ++ t) →
    isClosedOddWalk V R (t ++ p)
  | [], t, _, hc => by simpa using hc
  | x :: xs, t, hne, hc => by
      have hne2 : xs ++ t ≠ [] := by cases xs <;> simp [hne]
      have hrot := isClosed_rot (V := V) (R := R) (x := x) (xs := xs ++ t) hc
      rcases hrot with h1 | h2
      · have ih := closed_rot_prefix xs (t ++ [x]) (by simp) (by simpa [List.append_assoc] using h1)
        simpa [List.append_assoc] using ih
      · exact False.elim (hne2 h2)

theorem closedOdd_has_simple {V : List Nat} {R : Nat → Nat → Bool}
    (hlo : ∀ u ∈ V, R u u = false) :
    ∀ k : Nat, ∀ w : List Nat, w.length ≤ k → isClosedOddWalk V R w →
    ∃ c : List Nat, isSimpleOddCycle V R c
  | 0, w, hk, ⟨hw, _, _⟩ => by cases w with | nil => cases hw | cons _ _ => simp at hk
  | k + 1, w, _, hc => by
      have hge3 : 3 ≤ w.length := by
        rcases hc with ⟨hw, hlen, hlast⟩
        cases w with
        | nil => cases hw
        | cons x xs =>
            cases xs with
            | nil =>
                have := hlo x hw
                simp [walkLast, walkHead] at hlast
                rw [this] at hlast; contradiction
            | cons _ _ =>
                simp only [List.length_cons] at hlen ⊢
                omega
      by_cases hnd : w.Nodup
      · exact ⟨w, hc, hnd, hge3⟩
      · rcases not_nodup_split hnd with ⟨a, p, q, r, rfl⟩
        have hrot := closed_rot_prefix p (a :: q ++ a :: r) (by simp) (by simpa [List.append_assoc] using hc)
        have hrot' : isClosedOddWalk V R (a :: (q ++ a :: (r ++ p))) := by
          simpa [List.append_assoc] using hrot
        rcases hrot' with ⟨hw', hlen', hlast'⟩
        simp only [walkHead] at hlast'
        have hsp := walk_split_at_mid (p := q) (q := r ++ p) hw' hlast'
        have hsum : (a :: q).length + (a :: (r ++ p)).length = (p ++ a :: q ++ a :: r).length := by
          simp only [List.length_append, List.length_cons]; omega
        have hsum2 : (a :: q).length + (a :: (r ++ p)).length = (a :: (q ++ a :: (r ++ p))).length := by
          simp only [List.length_append, List.length_cons]; omega
        by_cases hqodd : (a :: q).length % 2 = 1
        · apply closedOdd_has_simple hlo k (a :: q)
          · have : (a :: (r ++ p)).length ≥ 1 := by simp
            omega
          · exact ⟨hsp.1.1, hqodd, by simpa [walkHead] using hsp.1.2⟩
        · apply closedOdd_has_simple hlo k (a :: (r ++ p))
          · have : (a :: q).length ≥ 1 := by simp
            omega
          · refine ⟨hsp.2.1, ?_, ?_⟩
            · omega
            · simpa [walkHead] using hsp.2.2

theorem walk_append {V : List Nat} {R : Nat → Nat → Bool} :
    ∀ {w1 w2 : List Nat}, isWalkOn V R w1 → isWalkOn V R w2 → walkLast w1 = walkHead w2 →
    isWalkOn V R (w1 ++ w2.tail) ∧
    (w1 ++ w2.tail).length = w1.length + w2.length - 1 ∧
    walkHead (w1 ++ w2.tail) = walkHead w1 ∧
    walkLast (w1 ++ w2.tail) = walkLast w2
  | [], _, h1, _, _ => False.elim h1
  | [_], w2, _, h2, hj => by
      simp only [walkLast] at hj
      cases w2 with
      | nil => cases h2
      | cons _ _ =>
          simp only [walkHead] at hj
          subst hj
          exact ⟨h2, by simp, rfl, rfl⟩
  | a :: b :: t1, w2, ⟨ha, hab, hbt⟩, h2, hj => by
      have ih := walk_append hbt h2 hj
      refine ⟨⟨ha, hab, ih.1⟩, ?_, rfl, ?_⟩
      · have := ih.2.1; simp only [List.cons_append, List.length_cons] at this ⊢; omega
      · change walkLast (a :: (b :: t1 ++ w2.tail)) = walkLast w2
        rw [walkLast_cons_nonnil a (by simp)]
        exact ih.2.2.2

theorem walk_mono {V W : List Nat} {R : Nat → Nat → Bool} (hsub : ∀ z ∈ V, z ∈ W) :
    ∀ {w}, isWalkOn V R w → isWalkOn W R w
  | [], h => False.elim h
  | [_], h => hsub _ h
  | x :: _ :: _, ⟨hx, hr, h2⟩ => ⟨hsub x hx, hr, walk_mono hsub h2⟩

theorem walk_dropLast_to {V R} {t : Nat} :
    ∀ w : List Nat, isWalkOn V R w → 2 ≤ w.length → walkLast w = t →
    isWalkOn V R w.dropLast ∧ w.dropLast.length = w.length - 1 ∧
    walkHead w.dropLast = walkHead w ∧ R (walkLast w.dropLast) t = true
  | [], hw, _, _ => False.elim hw
  | [_], _, h2, _ => by simp at h2
  | [x, _], ⟨hx, hxy, _⟩, _, hj => by
      simp only [walkLast] at hj; subst hj
      exact ⟨hx, rfl, rfl, hxy⟩
  | x :: y :: z :: xs, ⟨hx, hxy, hrest⟩, _, hj => by
      have ih := walk_dropLast_to (y :: z :: xs) hrest (by simp) (by simpa [walkLast] using hj)
      have hne : (y :: z :: xs).dropLast ≠ [] := by
        intro he
        have : (y :: z :: xs).dropLast.length = 0 := by rw [he]; rfl
        rw [ih.2.1] at this; simp at this
      have hhd_eq : walkHead ((y :: z :: xs).dropLast) = y := ih.2.2.1
      have hcons : isWalkOn V R (x :: (y :: z :: xs).dropLast) := by
        cases heq : (y :: z :: xs).dropLast with
        | nil => exact False.elim (hne heq)
        | cons a tl =>
            rw [heq] at hhd_eq ih
            simp only [walkHead] at hhd_eq; subst hhd_eq
            exact ⟨hx, hxy, ih.1⟩
      refine ⟨hcons, ?_, rfl, ?_⟩
      · simp [List.dropLast]
      · change R (walkLast (x :: (y :: z :: xs).dropLast)) t = true
        rw [walkLast_cons_nonnil x hne]
        exact ih.2.2.2

def isInClosed (V : List Nat) (R : Nat → Nat → Bool) (C : List Nat) : Prop :=
  C ≠ [] ∧ C.Nodup ∧ (∀ x ∈ C, x ∈ V) ∧ (∀ x ∈ V, ∀ y ∈ C, R x y = true → x ∈ C)

theorem exists_min_inClosed (V : List Nat) (R : Nat → Nat → Bool) (hne : V ≠ []) (hnd : V.Nodup) :
    ∀ m : Nat, ∀ C : List Nat, C.length ≤ m → isInClosed V R C →
    ∃ Cmin, isInClosed V R Cmin ∧ ∀ D, isInClosed V R D → Cmin.length ≤ D.length
  | 0, C, hm, hC => by
      cases C with
      | nil => exact False.elim (hC.1 rfl)
      | cons _ _ => simp at hm
  | m + 1, C, _, hC => by
      by_cases hmin : ∀ D, isInClosed V R D → C.length ≤ D.length
      · exact ⟨C, hC, hmin⟩
      · have hnot : ∃ D, isInClosed V R D ∧ ¬ (C.length ≤ D.length) := by
          have := Classical.not_forall.mp hmin
          rcases this with ⟨D, hD⟩
          exact ⟨D, Classical.not_imp.mp hD⟩
        rcases hnot with ⟨D, hD, _⟩
        exact exists_min_inClosed V R hne hnd m D (by omega) hD

def reaches (C : List Nat) (R : Nat → Nat → Bool) (x y : Nat) : Prop :=
  ∃ w, isWalkOn C R w ∧ walkHead w = x ∧ walkLast w = y

def reachesPar (C : List Nat) (R : Nat → Nat → Bool) (par x y : Nat) : Prop :=
  ∃ w, isWalkOn C R w ∧ walkHead w = x ∧ walkLast w = y ∧ w.length % 2 = par

theorem reaches_trans {C R x y z}
    (h1 : reaches C R x y) (h2 : reaches C R y z) : reaches C R x z := by
  rcases h1 with ⟨w1, hw1, hh1, hl1⟩
  rcases h2 with ⟨w2, hw2, hh2, hl2⟩
  have ha := walk_append hw1 hw2 (hl1.trans hh2.symm)
  exact ⟨w1 ++ w2.tail, ha.1, ha.2.2.1.trans hh1, ha.2.2.2.trans hl2⟩

theorem reaches_step {C R x y z} (hx : x ∈ C) (hxy : R x y = true) (hyz : reaches C R y z) :
    reaches C R x z := by
  rcases hyz with ⟨w, hw, hh, hl⟩
  cases w with
  | nil => cases hw
  | cons a t =>
      simp only [walkHead] at hh; subst hh
      exact ⟨x :: a :: t, ⟨hx, hxy, hw⟩, rfl, hl⟩

theorem filter_le_length {α : Type} (l : List α) (p q : α → Bool)
    (hsub : ∀ x ∈ l, p x = true → q x = true) :
    (l.filter p).length ≤ (l.filter q).length := by
  induction l with
  | nil => simp
  | cons a xs ih =>
      have ha := hsub a (by simp)
      have ih' := ih (fun x hx => hsub x (by simp [hx]))
      by_cases hpa : p a = true <;> by_cases hqa : q a = true <;> simp [hpa, hqa]
      · omega
      · exact absurd (ha hpa) (by simp [hqa])
      · omega
      · exact ih'

theorem filter_true_eq {α : Type} : ∀ l : List α, l.filter (fun _ => true) = l
  | [] => rfl
  | x :: xs => by simp [List.filter, filter_true_eq xs]

theorem filter_lt_length {α : Type} (C : List α) (hnd : C.Nodup)
    (p q : α → Bool) (hsub : ∀ x ∈ C, p x = true → q x = true)
    (hdiff : ∃ z ∈ C, q z = true ∧ p z = false) :
    (C.filter p).length < (C.filter q).length := by
  induction C with
  | nil => rcases hdiff with ⟨_, hz, _⟩; simp at hz
  | cons a xs ih =>
      rw [List.nodup_cons] at hnd
      rcases hdiff with ⟨z, hz, hqz, hpz⟩
      simp only [List.mem_cons] at hz
      have hsub_xs : ∀ x ∈ xs, p x = true → q x = true := fun x hx => hsub x (by simp [hx])
      rcases hz with rfl | hzx
      · simp [hpz, hqz]
        have hle := filter_le_length xs p q hsub_xs
        omega
      · have ih' := ih hnd.2 hsub_xs ⟨z, hzx, hqz, hpz⟩
        have ha := hsub a (by simp)
        by_cases hpa : p a = true <;> by_cases hqa : q a = true <;> simp [hpa, hqa]
        · omega
        · exact absurd (ha hpa) (by simp [hqa])
        · omega
        · exact ih'

open Classical in
theorem richardson_kernel_list (R : Nat → Nat → Bool)
    (hlo : ∀ u, R u u = false) :
    ∀ k : Nat, ∀ V : List Nat, V.length ≤ k → V.Nodup →
    (¬ ∃ w, isClosedOddWalk V R w) → ∃ K, isStbList V R K
  | 0, V, hk, _, _ => by
      cases V with
      | nil => refine ⟨[], ?_, ?_, ?_⟩ <;> intro _ h <;> cases h
      | cons _ _ => simp at hk
  | k + 1, V, _, hnd, hno => by
      by_cases hne : V = []
      · subst hne
        refine ⟨[], ?_, ?_, ?_⟩ <;> intro _ h <;> cases h
      · rcases exists_min_inClosed V R hne hnd V.length V (Nat.le_refl _)
          ⟨hne, hnd, fun _ h => h, fun _ h _ _ _ => h⟩ with ⟨C, ⟨hCne, hCnd, hCsub, hCinc⟩, hCmin⟩
        cases hC_eq : C with
        | nil => exact False.elim (hCne hC_eq)
        | cons u0 _ =>
            have hu0C : u0 ∈ C := by rw [hC_eq]; exact List.mem_cons_self
            have hu0V : u0 ∈ V := hCsub u0 hu0C
            have hreach_u0 : ∀ y ∈ C, reaches C R y u0 := by
              intro y hy
              apply Classical.byContradiction
              intro hny
              let D := C.filter (fun z => decide (reaches C R z u0))
              have hDC : ∀ z ∈ D, z ∈ C := fun z hz => (List.mem_filter.mp hz).1
              have hDne : D ≠ [] := by
                have hu0D : u0 ∈ D := List.mem_filter.mpr ⟨hu0C, decide_eq_true ⟨[u0], hu0C, rfl, rfl⟩⟩
                intro he; rw [he] at hu0D; cases hu0D
              have hDinc : ∀ x ∈ V, ∀ z ∈ D, R x z = true → x ∈ D := by
                intro x hx z hz hRxz
                have hzC : z ∈ C := hDC z hz
                have hxC : x ∈ C := hCinc x hx z hzC hRxz
                have hzR : reaches C R z u0 := of_decide_eq_true (List.mem_filter.mp hz).2
                exact List.mem_filter.mpr ⟨hxC, decide_eq_true (reaches_step hxC hRxz hzR)⟩
              have hDgood : isInClosed V R D :=
                ⟨hDne, hCnd.filter _, fun z hz => hCsub z (hDC z hz), hDinc⟩
              have hC_le_D := hCmin D hDgood
              have hD_lt_C : D.length < C.length := by
                have h1 := filter_lt_length C hCnd
                  (fun z => decide (reaches C R z u0)) (fun _ => true)
                  (fun _ _ _ => rfl)
                  ⟨y, hy, rfl, decide_eq_false hny⟩
                rw [filter_true_eq] at h1
                exact h1
              omega
            by_cases hisolated : ∀ z ∈ C, R z u0 = false
            · let V' := V.filter (fun x => !(x == u0) && !(R u0 x))
              have hV'sub : ∀ z ∈ V', z ∈ V := fun z hz => (List.mem_filter.mp hz).1
              have hV'lt : V'.length < V.length := by
                have h1 := filter_lt_length V hnd
                  (fun x => !(x == u0) && !(R u0 x)) (fun _ => true)
                  (fun _ _ _ => rfl)
                  ⟨u0, hu0V, rfl, by simp⟩
                rw [filter_true_eq] at h1
                exact h1
              have hV'no : ¬ ∃ w, isClosedOddWalk V' R w := by
                rintro ⟨w, hw, hlen, hlast⟩
                exact hno ⟨w, walk_mono hV'sub hw, hlen, hlast⟩
              rcases richardson_kernel_list R hlo k V' (by omega) (hnd.filter _) hV'no with
                ⟨K', hK'sub, hK'cf, hK'dom⟩
              refine ⟨u0 :: K', ?_, ?_, ?_⟩
              · intro z hz
                simp only [List.mem_cons] at hz
                rcases hz with rfl | hz
                · exact hu0V
                · exact hV'sub z (hK'sub z hz)
              · intro a ha b hb
                simp only [List.mem_cons] at ha hb
                rcases ha with ha | ha <;> rcases hb with hb | hb
                · rw [ha, hb]; exact hlo u0
                · rw [ha]
                  have hbV' := (List.mem_filter.mp (hK'sub b hb)).2
                  simp only [Bool.and_eq_true, Bool.not_eq_true'] at hbV'
                  exact hbV'.2
                · rw [hb]
                  by_cases hRau0 : R a u0 = true
                  · have haC := hCinc a (hV'sub a (hK'sub a ha)) u0 hu0C hRau0
                    have := hisolated a haC; rw [hRau0] at this; contradiction
                  · cases hval : R a u0 <;> simp_all
                · exact hK'cf a ha b hb
              · intro v hv
                by_cases hvu0 : v = u0
                · subst hvu0; exact Or.inl (by simp)
                · by_cases hRuv : R u0 v = true
                  · exact Or.inr ⟨u0, by simp, hRuv⟩
                  · have hvV' : v ∈ V' := by
                      apply List.mem_filter.mpr
                      refine ⟨hv, ?_⟩
                      simp [hvu0, hRuv]
                    rcases hK'dom v hvV' with hvK' | ⟨a, ha, hRav⟩
                    · exact Or.inl (by simp [hvK'])
                    · exact Or.inr ⟨a, by simp [ha], hRav⟩
            · have hfrom_u0 : ∀ y ∈ C, reaches C R u0 y := by
                intro y hy
                apply Classical.byContradiction
                intro hny
                let N := C.filter (fun z => !(decide (reaches C R u0 z)))
                have hNC : ∀ z ∈ N, z ∈ C := fun z hz => (List.mem_filter.mp hz).1
                have hNne : N ≠ [] := by
                  have hyN : y ∈ N := List.mem_filter.mpr ⟨hy, by simp [hny]⟩
                  intro he; rw [he] at hyN; cases hyN
                have hNinc : ∀ x ∈ V, ∀ z ∈ N, R x z = true → x ∈ N := by
                  intro x hx z hz hRxz
                  have hzC := hNC z hz
                  have hxC := hCinc x hx z hzC hRxz
                  have hnz : ¬ reaches C R u0 z := by
                    have := (List.mem_filter.mp hz).2
                    simpa using this
                  have hnx : ¬ reaches C R u0 x := by
                    intro hux
                    exact hnz (reaches_trans hux ⟨[x, z], ⟨hxC, hRxz, hzC⟩, rfl, rfl⟩)
                  exact List.mem_filter.mpr ⟨hxC, by simp [hnx]⟩
                have hNgood : isInClosed V R N :=
                  ⟨hNne, hCnd.filter _, fun z hz => hCsub z (hNC z hz), hNinc⟩
                have hC_le_N := hCmin N hNgood
                have hN_lt_C : N.length < C.length := by
                  have hu0r : reaches C R u0 u0 := ⟨[u0], hu0C, rfl, rfl⟩
                  have h1 := filter_lt_length C hCnd
                    (fun z => !(decide (reaches C R u0 z))) (fun _ => true)
                    (fun _ _ _ => rfl)
                    ⟨u0, hu0C, rfl, by simp [hu0r]⟩
                  rw [filter_true_eq] at h1
                  exact h1
                omega
              have hno_both : ∀ y ∈ C, ¬ (reachesPar C R 1 u0 y ∧ reachesPar C R 0 u0 y) := by
                intro y hy ⟨⟨w1, hw1, hh1, hl1, hp1⟩, ⟨w2, hw2, hh2, hl2, hp2⟩⟩
                rcases hreach_u0 y hy with ⟨wr, hwr, hhr, hlr⟩
                by_cases hpr : wr.length % 2 = 1
                · have ha := walk_append hw2 hwr (hl2.trans hhr.symm)
                  have hge2 : 2 ≤ (w2 ++ wr.tail).length := by
                    have : w2.length ≥ 2 := by
                      cases w2 with | nil => cases hw2 | cons _ t2 => cases t2 with | nil => simp at hp2 | cons _ _ => simp
                    have : wr.length ≥ 1 := by cases wr with | nil => cases hwr | cons _ _ => simp
                    omega
                  have hdl := walk_dropLast_to (w2 ++ wr.tail) ha.1 hge2 (ha.2.2.2.trans hlr)
                  exact hno ⟨_, walk_mono hCsub hdl.1, by omega, by rw [hdl.2.2.1, ha.2.2.1, hh2]; exact hdl.2.2.2⟩
                · have ha := walk_append hw1 hwr (hl1.trans hhr.symm)
                  have hge2 : 2 ≤ (w1 ++ wr.tail).length := by
                    have : wr.length ≥ 2 := by
                      cases wr with | nil => cases hwr | cons _ tr => cases tr with | nil => simp at hpr | cons _ _ => simp
                    have : w1.length ≥ 1 := by cases w1 with | nil => cases hw1 | cons _ _ => simp
                    omega
                  have hdl := walk_dropLast_to (w1 ++ wr.tail) ha.1 hge2 (ha.2.2.2.trans hlr)
                  exact hno ⟨_, walk_mono hCsub hdl.1, by omega, by rw [hdl.2.2.1, ha.2.2.1, hh1]; exact hdl.2.2.2⟩
              let A := C.filter (fun y => decide (reachesPar C R 1 u0 y))
              have hAC : ∀ y ∈ A, y ∈ C := fun y hy => (List.mem_filter.mp hy).1
              have hu0A : u0 ∈ A := List.mem_filter.mpr ⟨hu0C, decide_eq_true ⟨[u0], hu0C, rfl, rfl, rfl⟩⟩
              have hAcf : isCFList R A := by
                intro a ha b hb
                have hpa := of_decide_eq_true (List.mem_filter.mp ha).2
                have hpb := of_decide_eq_true (List.mem_filter.mp hb).2
                apply Classical.byContradiction
                intro _
                have hrab : R a b = true := by cases h : R a b <;> simp_all
                rcases hpa with ⟨wa, hwa, hha, hla, hpa_mod⟩
                have hbC := hAC b hb
                have hwb : reachesPar C R 0 u0 b := by
                  have hstep := isWalk_snoc hwa hbC (by rw [hla]; exact hrab)
                  exact ⟨wa ++ [b], hstep.1, by cases wa with | nil => cases hwa | cons _ _ => exact hha, hstep.2, by simp; omega⟩
                exact hno_both b hbC ⟨hpb, hwb⟩
              have hAdomC : ∀ b ∈ C, b ∈ A ∨ ∃ a ∈ A, R a b = true := by
                intro b hbC
                by_cases hbA : b ∈ A
                · exact Or.inl hbA
                · have hodd_b : reachesPar C R 0 u0 b := by
                    rcases hfrom_u0 b hbC with ⟨wb, hwb, hhb, hlb⟩
                    by_cases hp : wb.length % 2 = 1
                    · exact False.elim (hbA (List.mem_filter.mpr ⟨hbC, decide_eq_true ⟨wb, hwb, hhb, hlb, hp⟩⟩))
                    · exact ⟨wb, hwb, hhb, hlb, by omega⟩
                  rcases hodd_b with ⟨wb, hwb, hhb, hlb, hpb_mod⟩
                  have hge2 : 2 ≤ wb.length := by
                    cases wb with | nil => cases hwb | cons _ tb => cases tb with | nil => simp at hpb_mod | cons _ _ => simp
                  have hdl := walk_dropLast_to wb hwb hge2 hlb
                  let a := walkLast wb.dropLast
                  have haC : a ∈ C := walkLast_mem hdl.1
                  have haA : a ∈ A := List.mem_filter.mpr ⟨haC, decide_eq_true ⟨wb.dropLast, hdl.1, hdl.2.2.1.trans hhb, rfl, by omega⟩⟩
                  exact Or.inr ⟨a, haA, hdl.2.2.2⟩
              let V' := V.filter (fun x => !(A.contains x) && !(A.any fun a => R a x))
              have hV'sub : ∀ z ∈ V', z ∈ V := fun z hz => (List.mem_filter.mp hz).1
              have hV'lt : V'.length < V.length := by
                have h1 := filter_lt_length V hnd
                  (fun x => !(A.contains x) && !(A.any fun a => R a x)) (fun _ => true)
                  (fun _ _ _ => rfl)
                  ⟨u0, hu0V, rfl, by simp [hu0A]⟩
                rw [filter_true_eq] at h1
                exact h1
              have hV'no : ¬ ∃ w, isClosedOddWalk V' R w := by
                rintro ⟨w, hw, hlen, hlast⟩
                exact hno ⟨w, walk_mono hV'sub hw, hlen, hlast⟩
              rcases richardson_kernel_list R hlo k V' (by omega) (hnd.filter _) hV'no with
                ⟨K', hK'sub, hK'cf, hK'dom⟩
              refine ⟨A ++ K', ?_, ?_, ?_⟩
              · intro z hz
                rw [List.mem_append] at hz
                rcases hz with hz | hz
                · exact hCsub z (hAC z hz)
                · exact hV'sub z (hK'sub z hz)
              · intro u hu v hv
                rw [List.mem_append] at hu hv
                rcases hu with hu | hu <;> rcases hv with hv | hv
                · exact hAcf u hu v hv
                · have hvV' := (List.mem_filter.mp (hK'sub v hv)).2
                  simp only [Bool.and_eq_true, Bool.not_eq_true'] at hvV'
                  apply Classical.byContradiction
                  intro _
                  have hruv : R u v = true := by cases h : R u v <;> simp_all
                  have hany : (A.any fun a => R a v) = true := List.any_eq_true.mpr ⟨u, hu, hruv⟩
                  rw [hvV'.2] at hany; contradiction
                · apply Classical.byContradiction
                  intro _
                  have hruv : R u v = true := by cases h : R u v <;> simp_all
                  have huC : u ∈ C := hCinc u (hV'sub u (hK'sub u hu)) v (hAC v hv) hruv
                  rcases hAdomC u huC with huA | ⟨a, haA, hRau⟩
                  · have huV' := (List.mem_filter.mp (hK'sub u hu)).2
                    simp only [Bool.and_eq_true, Bool.not_eq_true'] at huV'
                    have hmem : A.contains u = true := List.contains_iff_mem.mpr huA
                    rw [huV'.1] at hmem; contradiction
                  · have huV' := (List.mem_filter.mp (hK'sub u hu)).2
                    simp only [Bool.and_eq_true, Bool.not_eq_true'] at huV'
                    have hany : (A.any fun a => R a u) = true := List.any_eq_true.mpr ⟨a, haA, hRau⟩
                    rw [huV'.2] at hany; contradiction
                · exact hK'cf u hu v hv
              · intro v hv
                by_cases hvA : v ∈ A
                · exact Or.inl (List.mem_append.mpr (Or.inl hvA))
                · by_cases hvN : ∃ a ∈ A, R a v = true
                  · rcases hvN with ⟨a, haA, hRav⟩
                    exact Or.inr ⟨a, List.mem_append.mpr (Or.inl haA), hRav⟩
                  · have hvV' : v ∈ V' := by
                      apply List.mem_filter.mpr
                      refine ⟨hv, ?_⟩
                      simp only [Bool.and_eq_true, Bool.not_eq_true']
                      refine ⟨?_, ?_⟩
                      · cases h : A.contains v
                        · rfl
                        · exact absurd (List.contains_iff_mem.mp h) hvA
                      · cases h : A.any fun a => R a v
                        · rfl
                        · exact absurd (List.any_eq_true.mp h) hvN
                    rcases hK'dom v hvV' with hvK' | ⟨k', hk'K', hRk'v⟩
                    · exact Or.inl (List.mem_append.mpr (Or.inr hvK'))
                    · exact Or.inr ⟨k', List.mem_append.mpr (Or.inr hk'K'), hRk'v⟩

theorem nodup_sublist_length {α : Type} [DecidableEq α] :
    ∀ {c V : List α}, c.Nodup → (∀ x ∈ c, x ∈ V) → c.length ≤ V.length
  | [], _, _, _ => Nat.zero_le _
  | x :: xs, V, hnd, hsub => by
      rw [List.nodup_cons] at hnd
      rcases mem_split (hsub x (by simp)) with ⟨p, q, hpq⟩
      have hsub_xs : ∀ z ∈ xs, z ∈ p ++ q := by
        intro z hz
        have hzx : z ≠ x := fun he => hnd.1 (he ▸ hz)
        have hmem := hsub z (by simp [hz])
        rw [hpq] at hmem
        simp only [List.mem_append, List.mem_cons] at hmem ⊢
        rcases hmem with hp | hzx' | hq
        · exact Or.inl hp
        · exact False.elim (hzx hzx')
        · exact Or.inr hq
      have ih := nodup_sublist_length hnd.2 hsub_xs
      have hlen : V.length = (p ++ q).length + 1 := by
        rw [hpq]; simp only [List.length_append, List.length_cons]; omega
      simp only [List.length_cons]; omega

open Classical in
theorem richardson_odd_cycle (n : Nat) (R : Nat → Nat → Bool)
    (hlo : ∀ u, R u u = false)
    (hno_stb : ¬ ∃ S, isStb n R S) :
    ∃ c : List Nat, isSimpleOddCycle (List.range n) R c ∧ c.length ≤ n := by
  apply Classical.byContradiction
  intro hnoc
  have hnow : ¬ ∃ w, isClosedOddWalk (List.range n) R w := by
    rintro ⟨w, hw⟩
    rcases closedOdd_has_simple (fun u _ => hlo u) w.length w (Nat.le_refl _) hw with ⟨c, hcyc⟩
    have hsub : ∀ z ∈ c, z ∈ List.range n := walkOn_all_mem (List.range n) R c hcyc.1.1
    have hlen := nodup_sublist_length hcyc.2.1 hsub
    rw [List.length_range] at hlen
    exact hnoc ⟨c, hcyc, hlen⟩
  rcases richardson_kernel_list R hlo n (List.range n) (by simp) List.nodup_range hnow with
    ⟨K, hKsub, hKcf, hKdom⟩
  apply hno_stb
  refine ⟨fun u => K.contains u, ?_, ?_⟩
  · intro u v _ _ hKu hKv
    exact hKcf u (List.contains_iff_mem.mp hKu) v (List.contains_iff_mem.mp hKv)
  · intro b hb
    rcases hKdom b (List.mem_range.mpr hb) with hbK | ⟨a, haK, hRab⟩
    · exact Or.inl (List.contains_iff_mem.mpr hbK)
    · exact Or.inr ⟨a, List.mem_range.mp (hKsub a haK), List.contains_iff_mem.mpr haK, hRab⟩

theorem admCompact_no_stb_odd_cycle_n9 (R : Nat → Nat → Bool)
    (hlo : ∀ u, R u u = false)
    (hno_stb : ¬ ∃ S, isStb 9 R S) :
    ∃ c : List Nat, isSimpleOddCycle (List.range 9) R c ∧
      (c.length = 3 ∨ c.length = 5 ∨ c.length = 7 ∨ c.length = 9) := by
  rcases richardson_odd_cycle 9 R hlo hno_stb with ⟨c, hcyc, hle⟩
  refine ⟨c, hcyc, ?_⟩
  have hge := hcyc.2.2
  have hmod := hcyc.1.2.1
  omega

-- Lean kernel `by decide` witness controls at order n = 9 (`F_prf9`, `F_na9`)
def hasBit (m u : Nat) : Bool := ((m >>> u) &&& 1) == 1

def rangeMaskRows (n : Nat) (rows : List Nat) (m : Nat) : Nat :=
  (List.range n).foldl (fun acc u => if hasBit m u then acc ||| rows.getD u 0 else acc) m

def isCFMaskRows (n : Nat) (rows : List Nat) (m : Nat) : Bool :=
  (List.range n).all fun u => !(hasBit m u) || ((m &&& rows.getD u 0) == 0)

def transposeRows (n : Nat) (rows : List Nat) : List Nat :=
  (List.range n).map fun v =>
    (List.range n).foldl (fun acc u => if hasBit (rows.getD u 0) v then acc ||| (1 <<< u) else acc) 0

def isAdmMaskRows (n : Nat) (rows inRows : List Nat) (m : Nat) : Bool :=
  isCFMaskRows n rows m &&
  let r := rangeMaskRows n rows m
  (List.range n).all fun u => !(hasBit m u) || ((inRows.getD u 0 &&& r) == inRows.getD u 0)

def isStbMaskRows (n : Nat) (rows : List Nat) (powN m : Nat) : Bool :=
  isCFMaskRows n rows m && (rangeMaskRows n rows m == (powN - 1))

def filterPow2 : Nat → Nat → (Nat → Bool) → List Nat
  | 0, lo, p => if p lo then [lo] else []
  | k + 1, lo, p => filterPow2 k lo p ++ filterPow2 k (lo + (1 <<< k)) p

def allStbMasks (n : Nat) (rows : List Nat) (powLog powN : Nat) : List Nat :=
  filterPow2 powLog 0 (isStbMaskRows n rows powN)

def allAdmMasks (n : Nat) (rows : List Nat) (powLog : Nat) : List Nat :=
  let inRows := transposeRows n rows
  filterPow2 powLog 0 (isAdmMaskRows n rows inRows)

def allPrfMasks (n : Nat) (rows : List Nat) (powLog : Nat) : List Nat :=
  let adms := allAdmMasks n rows powLog
  adms.filter fun m => adms.all fun t => (t == m) || !((m &&& t) == m)

def allSemMasks (n : Nat) (rows : List Nat) (powLog : Nat) : List Nat :=
  let adms := allAdmMasks n rows powLog
  let ar := adms.map fun m => (m, rangeMaskRows n rows m)
  (ar.filter fun p => ar.all fun q => !((p.2 &&& q.2) == p.2) || (p.2 == q.2)).map Prod.fst

def isCompactList (n : Nat) (exts : List Nat) : Bool :=
  (List.range n).all fun u => exts.any fun m => hasBit m u

def expandRows (n : Nat) (exts : List Nat) (rows : List Nat) : List Nat :=
  (List.range n).map fun u =>
    (List.range n).foldl (fun acc v =>
      if u == v then if hasBit (rows.getD u 0) v then acc ||| (1 <<< v) else acc
      else if hasBit (rows.getD u 0) v || hasBit (rows.getD v 0) u then
        if hasBit (rows.getD u 0) v then acc ||| (1 <<< v) else acc
      else if exts.any (fun e => hasBit e u && hasBit e v) then acc
      else acc ||| (1 <<< v)) 0

def fPrf9Rows : List Nat := [24, 33, 107, 84, 42, 86, 44, 0, 0]
def prf9StbTarget : List Nat := [394, 404, 417]
def prf9PrfTarget : List Nat := [394, 404, 417, 448]

theorem f_prf9_exact_stb : allStbMasks 9 fPrf9Rows 9 512 = prf9StbTarget := by decide
theorem f_prf9_exact_prf : allPrfMasks 9 fPrf9Rows 9 = prf9PrfTarget := by decide
theorem f_prf9_is_compact_prf : isCompactList 9 prf9PrfTarget = true := by decide
theorem f_prf9_prf_ne_stb : prf9PrfTarget ≠ prf9StbTarget := by decide

def fNa9Rows : List Nat := [190, 33, 129, 17, 233, 195, 170, 85, 0]
def na9Target : List Nat := [278, 300, 321, 394]
def na9ExpandedTarget : List Nat := [270, 278, 300, 321, 394]

theorem f_na9_exact_stb : allStbMasks 9 fNa9Rows 9 512 = na9Target := by decide
theorem f_na9_exact_sem : allSemMasks 9 fNa9Rows 9 = na9Target := by decide
theorem f_na9_is_compact_sem : isCompactList 9 na9Target = true := by decide
theorem f_na9_non_analytic : allStbMasks 9 (expandRows 9 na9Target fNa9Rows) 9 512 = na9ExpandedTarget := by decide

/-- Extend an attack relation by isolated arguments. -/
def padRel (n : Nat) (R : Nat → Nat → Bool) (u v : Nat) : Bool :=
  if u < n ∧ v < n then R u v else false

theorem pad_admCompact (n m : Nat) (R : Nat → Nat → Bool) (hnm : n ≤ m)
    (h : admCompact n R) : admCompact m (padRel n R) := by
  intro u hu
  by_cases old : u < n
  · obtain ⟨S, hS, hSu⟩ := h u old
    refine ⟨S, ⟨?_, ?_⟩, hSu⟩
    · intro a b _ _ ha hb
      by_cases hab : a < n ∧ b < n
      · simpa [padRel, hab] using hS.1 a b hab.1 hab.2 ha hb
      · simp [padRel, hab]
    · intro a b _ _ hSa hRba
      by_cases hba : b < n ∧ a < n
      · have hR : R b a = true := by simpa [padRel, hba] using hRba
        obtain ⟨c, hc, hSc, hRcb⟩ := hS.2 a b hba.2 hba.1 hSa hR
        exact ⟨c, Nat.lt_of_lt_of_le hc hnm, hSc, by
          simpa [padRel, hc, hba.1] using hRcb⟩
      · simp [padRel, hba] at hRba
  · refine ⟨fun v => decide (v = u), ⟨?_, ?_⟩, by simp⟩
    · intro a b _ _ ha hb
      have ha' : a = u := of_decide_eq_true ha
      have hb' : b = u := of_decide_eq_true hb
      simp [padRel, ha', hb', old]
    · intro a b _ _ ha hRba
      have ha' : a = u := of_decide_eq_true ha
      simp [padRel, ha', old] at hRba

theorem restrict_padded_stable (n m : Nat) (hnm : n ≤ m)
    (R : Nat → Nat → Bool) (S : Nat → Bool)
    (h : isStb m (padRel n R) S) : isStb n R S := by
  refine ⟨?_, ?_⟩
  · intro u v hu hv hSu hSv
    simpa [padRel, hu, hv] using
      h.1 u v (Nat.lt_of_lt_of_le hu hnm) (Nat.lt_of_lt_of_le hv hnm) hSu hSv
  · intro b hb
    rcases h.2 b (Nat.lt_of_lt_of_le hb hnm) with hSb | ⟨a, _, hSa, hRab⟩
    · exact Or.inl hSb
    · by_cases ha : a < n
      · exact Or.inr ⟨a, ha, hSa, by simpa [padRel, ha, hb] using hRab⟩
      · simp [padRel, ha] at hRab

theorem adm_stable_of_padding_bound (n m : Nat) (hnm : n ≤ m)
    (atM : ∀ R, admCompact m R → ∃ S, isStb m R S)
    (R : Nat → Nat → Bool) (h : admCompact n R) : ∃ S, isStb n R S := by
  obtain ⟨S, hS⟩ := atM (padRel n R) (pad_admCompact n m R hnm h)
  exact ⟨S, restrict_padded_stable n m hnm R S hS⟩

#print axioms pad_admCompact
#print axioms restrict_padded_stable
#print axioms adm_stable_of_padding_bound
#print axioms sem_compact_implies_adm_compact
#print axioms stg_eq_stb_of_nonempty
#print axioms richardson_kernel_list
#print axioms richardson_odd_cycle
#print axioms closedOdd_has_simple
#print axioms f_prf9_exact_stb
#print axioms f_prf9_exact_prf
#print axioms f_prf9_is_compact_prf
#print axioms f_na9_exact_stb
#print axioms f_na9_exact_sem
#print axioms f_na9_is_compact_sem
#print axioms compact_loopless
#print axioms sem_eq_stb_of_nonempty
#print axioms relabel_preserves_admCompact
#print axioms relabel_preserves_stb_iff
#print axioms admCompact_no_stb_odd_cycle_n9
#print axioms f_prf9_prf_ne_stb
#print axioms f_na9_non_analytic

end CompactAFN9Sem