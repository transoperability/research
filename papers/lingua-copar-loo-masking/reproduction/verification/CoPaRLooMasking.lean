-- Pure Lean 4.35.0 Formalization (Init only; zero Mathlib, zero external axioms)
-- Target: LINGUA-cognate-correspondence-regularity (Blum & List, arXiv:2602.02221v1 §3.2-3.3, §5 Limitations)
-- Formalizes the exact correspondence-pattern conflict cover equivalence,
-- proves single-word LOO completeness for |E| <= 1 vs absolute masking failure for |E| >= 2,
-- proves exact multi-site hitting-set equivalence for subset MILP recovery,
-- and exhibits exact finite symmetric pair non-identifiability.

/-- A reflex observation agrees with pattern p whenever neither is missing (`none`) they are equal. -/
def reflexMatch (a b : Option Nat) : Prop :=
  ∀ x y : Nat, a = some x → b = some y → x = y

def siteCompatible {N : Nat} (obs pat : Fin N → Option Nat) : Prop :=
  ∀ l : Fin N, reflexMatch (obs l) (pat l)

def maskObs {N : Nat} (obs : Fin N → Option Nat) (drop : Fin N → Bool) : Fin N → Option Nat :=
  fun l => if drop l then none else obs l

def conflict {N : Nat} (obs pat : Fin N → Option Nat) (l : Fin N) : Prop :=
  ∃ x y : Nat, obs l = some x ∧ pat l = some y ∧ x ≠ y

def singletonDrop {N : Nat} (w : Fin N) : Fin N → Bool :=
  fun l => decide (l = w)

def pairDrop {N : Nat} (w1 w2 : Fin N) : Fin N → Bool :=
  fun l => decide (l = w1 ∨ l = w2)

/-- Theorem 1 (Exact Conflict-Cover Characterization):
    Dropping subset `drop` makes `obs` compatible with pattern `pat` if and only if
    `drop` covers every conflicting language `l` where `obs l` disagrees with `pat l`. -/
theorem mask_compat_iff_cover {N : Nat} (obs pat : Fin N → Option Nat) (drop : Fin N → Bool) :
    siteCompatible (maskObs obs drop) pat ↔ ∀ l : Fin N, conflict obs pat l → drop l = true := by
  constructor
  · intro hcomp l ⟨x, y, hx, hy, hne⟩
    have hm := hcomp l
    dsimp [maskObs, reflexMatch] at hm
    cases hdl : drop l with
    | true => rfl
    | false =>
        simp [hdl] at hm
        exact False.elim (hne (hm x y hx hy))
  · intro hcov l x y hx hy
    dsimp [maskObs] at hx
    cases hdl : drop l with
    | true =>
        simp [hdl] at hx
    | false =>
        simp [hdl] at hx
        by_cases heq : x = y
        · exact heq
        · have hfalse : drop l = true := hcov l ⟨x, y, hx, hy, heq⟩
          rw [hdl] at hfalse
          cases hfalse

/-- Theorem 2a (LOO Completeness when |conflict| <= 1):
    If every conflict of `obs` against `pat` lies in `{w}`, then single-word LOO dropping `w`
    restores compatibility with `pat`. -/
theorem loo_succeeds_if_at_most_one_conflict {N : Nat} (obs pat : Fin N → Option Nat) (w : Fin N)
    (hle1 : ∀ l : Fin N, conflict obs pat l → l = w) :
    siteCompatible (maskObs obs (singletonDrop w)) pat := by
  apply (mask_compat_iff_cover obs pat (singletonDrop w)).mpr
  intro l hcon
  have hlw := hle1 l hcon
  subst hlw
  simp [singletonDrop]

/-- Theorem 2b (Exact Masking Barrier for k >= 2, Blum & List §5 Limitations):
    If two distinct languages l1 != l2 both conflict with pattern `pat` at site `obs`,
    then EVERY single-word LOO deletion `w : Fin N` leaves `maskObs` incompatible with `pat`.
    Consequently, across ANY regular pattern dictionary D where every P in D has >= 2 conflicts,
    LOO achieves zero compatibility restoration on that site. -/
theorem loo_fails_on_two_conflicts {N : Nat} (obs pat : Fin N → Option Nat) (l1 l2 : Fin N)
    (hne : l1 ≠ l2) (hc1 : conflict obs pat l1) (hc2 : conflict obs pat l2) :
    ∀ w : Fin N, ¬ siteCompatible (maskObs obs (singletonDrop w)) pat := by
  intro w hcomp
  have hcov := (mask_compat_iff_cover obs pat (singletonDrop w)).mp hcomp
  have hw1 := hcov l1 hc1
  have hw2 := hcov l2 hc2
  simp [singletonDrop] at hw1 hw2
  exact hne (hw1.trans hw2.symm)

theorem dict_loo_completely_blind {N : Nat} (obs : Fin N → Option Nat) (Dict : Nat → Fin N → Option Nat)
    (h_all_two : ∀ d : Nat, ∃ l1 l2 : Fin N, l1 ≠ l2 ∧ conflict obs (Dict d) l1 ∧ conflict obs (Dict d) l2) :
    ∀ w : Fin N, ∀ d : Nat, ¬ siteCompatible (maskObs obs (singletonDrop w)) (Dict d) := by
  intro w d
  rcases h_all_two d with ⟨l1, l2, hne, hc1, hc2⟩
  exact loo_fails_on_two_conflicts obs (Dict d) l1 l2 hne hc1 hc2 w

/-- Theorem 3 (Exact Minimum Hitting-Set Restoration for k=2):
    Under the same two-conflict hypothesis, if `pat` agrees everywhere outside `{l1, l2}`,
    exact 2-drop subset `pairDrop l1 l2` restores compatibility cleanly. -/
theorem pair_drop_restores_two_conflicts {N : Nat} (obs pat : Fin N → Option Nat) (l1 l2 : Fin N)
    (hrest : ∀ l : Fin N, conflict obs pat l → l = l1 ∨ l = l2) :
    siteCompatible (maskObs obs (pairDrop l1 l2)) pat := by
  apply (mask_compat_iff_cover obs pat (pairDrop l1 l2)).mpr
  intro l hcon
  rcases hrest l hcon with h1 | h2
  · simp [pairDrop, h1]
  · simp [pairDrop, h2]

/-- Theorem 4 (Multi-site Hitting-Set Equivalence):
    Across M sites `obs s` targeting regular patterns `P s`, subset `drop` renders all M sites
    compatible iff `drop` hits every conflict `(s, P s)` simultaneously. -/
theorem multi_site_hitting_set_iff {N M : Nat}
    (obs pat : Fin M → Fin N → Option Nat) (drop : Fin N → Bool) :
    (∀ s : Fin M, siteCompatible (maskObs (obs s) drop) (pat s)) ↔
    (∀ s : Fin M, ∀ l : Fin N, conflict (obs s) (pat s) l → drop l = true) := by
  constructor
  · intro h s l hc
    exact (mask_compat_iff_cover (obs s) (pat s) drop).mp (h s) l hc
  · intro h s
    exact (mask_compat_iff_cover (obs s) (pat s) drop).mpr (h s)

/-- Theorem 5 (Concrete Tied Cover Non-Identifiability Witness, N=4, 2 competing patterns):
    Observed site [some 1, some 1, some 2, some 2] has minimum conflict cover size 2 against
    both uniform pattern P_A = [some 1, 1, 1, 1] (drop {2,3}) and P_B = [some 2, 2, 2, 2] (drop {0,1}).
    No single drop restores either pattern, while BOTH disjoint 2-drops restore full regularity. -/
def symObs : Fin 4 → Option Nat
  | 0 => some 1 | 1 => some 1 | 2 => some 2 | 3 => some 2

def pat1 : Fin 4 → Option Nat := fun _ => some 1
def pat2 : Fin 4 → Option Nat := fun _ => some 2

theorem symObs_loo_blind :
    ∀ w : Fin 4, ¬ siteCompatible (maskObs symObs (singletonDrop w)) pat1 ∧
                 ¬ siteCompatible (maskObs symObs (singletonDrop w)) pat2 := by
  intro w
  constructor
  · exact loo_fails_on_two_conflicts symObs pat1 2 3 (by decide)
      ⟨2, 1, rfl, rfl, by decide⟩ ⟨2, 1, rfl, rfl, by decide⟩ w
  · exact loo_fails_on_two_conflicts symObs pat2 0 1 (by decide)
      ⟨1, 2, rfl, rfl, by decide⟩ ⟨1, 2, rfl, rfl, by decide⟩ w

theorem symObs_two_disjoint_2covers :
    siteCompatible (maskObs symObs (pairDrop 2 3)) pat1 ∧
    siteCompatible (maskObs symObs (pairDrop 0 1)) pat2 := by
  constructor
  · apply pair_drop_restores_two_conflicts
    intro ⟨l, hl⟩ ⟨x, y, hx, hy, hne⟩
    match l with
    | 0 => simp [symObs, pat1] at hx hy; exact False.elim (hne (hx.symm.trans hy))
    | 1 => simp [symObs, pat1] at hx hy; exact False.elim (hne (hx.symm.trans hy))
    | 2 => left; rfl
    | 3 => right; rfl
  · apply pair_drop_restores_two_conflicts
    intro ⟨l, hl⟩ ⟨x, y, hx, hy, hne⟩
    match l with
    | 0 => left; rfl
    | 1 => right; rfl
    | 2 => simp [symObs, pat2] at hx hy; exact False.elim (hne (hx.symm.trans hy))
    | 3 => simp [symObs, pat2] at hx hy; exact False.elim (hne (hx.symm.trans hy))

#print axioms mask_compat_iff_cover
#print axioms loo_succeeds_if_at_most_one_conflict
#print axioms loo_fails_on_two_conflicts
#print axioms dict_loo_completely_blind
#print axioms pair_drop_restores_two_conflicts
#print axioms multi_site_hitting_set_iff
#print axioms symObs_loo_blind
#print axioms symObs_two_disjoint_2covers
