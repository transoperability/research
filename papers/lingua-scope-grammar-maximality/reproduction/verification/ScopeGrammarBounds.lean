/-
ScopeGrammarBounds.lean
Formal verification (Lean 4.35.0 Init only, zero sorryAx) for:
  arXiv:2611.01825v1 (The Scope Grammar of Natural-Language Rules)
1. Exact two-label normal-form recurrence (Theorem 7.2) over binary words `List Bool`,
   defined via pure structural recursion on fuel (`evalT`).
2. Proof of `countR_eq_sum_comp_prod`: for every non-empty word `w`,
   `|R(w)| = sum_{k < m} p_{!(w[k])}(w.take k) * |R(w.drop (k+1))|`.
3. Proof of `component_bound_implies_maximality`:
   If `T false u <= U(u.length + 1)`, `T true u <= U(u.length + 1)`, and `countR u <= A(u.length + 1)`
   for all shorter words `u`, and `sum_{k < m} U(k+1) * A(m-k) = A(m+1)`, then `countR w <= A(m+1)`.
4. Kernel-verified `U * A = A` alternating identity, Table 1 / Section 7 non-monotonicity
   witness `(4,4)=70` vs `(3,1,4)=20`, and `demorgan_scope_collision` at `n = 3`.
-/

namespace ScopeGrammar

def sumRange (n : Nat) (f : Nat → Nat) : Nat :=
  match n with
  | 0 => 0
  | m + 1 => sumRange m f + f m

theorem sumRange_mono (n : Nat) (f g : Nat → Nat)
    (h : ∀ k, k < n → f k ≤ g k) : sumRange n f ≤ sumRange n g := by
  induction n with
  | zero => simp [sumRange]
  | succ m ih =>
    simp only [sumRange]
    have h1 : sumRange m f ≤ sumRange m g := ih (fun k hk => h k (Nat.lt_succ_of_lt hk))
    have h2 : f m ≤ g m := h m (Nat.lt_succ_self m)
    omega

theorem sumRange_add (n : Nat) (f g : Nat → Nat) :
    sumRange n (fun k => f k + g k) = sumRange n f + sumRange n g := by
  induction n with
  | zero => simp [sumRange]
  | succ m ih =>
    simp only [sumRange, ih]
    omega

/-- Pure structural recursion on `fuel`: returns `(T_false, T_true)` when `w.length <= fuel`. -/
def evalT : Nat → List Bool → Nat × Nat
  | 0, _ => (0, 0)
  | fuel + 1, w =>
    let m := w.length
    if m = 0 then (0, 0)
    else
      let term := fun (l : Bool) (k : Nat) =>
        if hk : k < m then
          if (w[k]'hk) == l then
            let pref := w.take k
            let suff := w.drop (k + 1)
            let p_pref :=
              if pref.length = 0 then 1
              else
                let pr := evalT fuel pref
                if l then pr.1 else pr.2
            let m_suff :=
              if suff.length = 0 then 1
              else
                let sr := evalT fuel suff
                sr.1 + sr.2
            p_pref * m_suff
          else 0
        else 0
      (sumRange m (term false), sumRange m (term true))

theorem evalT_succ (fuel : Nat) (w : List Bool) :
    evalT (fuel + 1) w =
      let m := w.length
      if m = 0 then (0, 0)
      else
        let term := fun (l : Bool) (k : Nat) =>
          if hk : k < m then
            if (w[k]'hk) == l then
              (if (w.take k).length = 0 then 1
               else if l then (evalT fuel (w.take k)).1 else (evalT fuel (w.take k)).2) *
              (if (w.drop (k + 1)).length = 0 then 1
               else (evalT fuel (w.drop (k + 1))).1 + (evalT fuel (w.drop (k + 1))).2)
            else 0
          else 0
        (sumRange m (term false), sumRange m (term true)) := rfl

theorem evalT_extra_fuel (fuel : Nat) :
    ∀ w : List Bool, w.length ≤ fuel → evalT (fuel + 1) w = evalT fuel w := by
  induction fuel with
  | zero =>
    intro w hw
    have hw0 : w.length = 0 := Nat.le_zero.mp hw
    simp [evalT, hw0]
  | succ f ih =>
    intro w hw
    by_cases hw0 : w.length = 0
    · simp [evalT, hw0]
    · rw [evalT_succ (f + 1) w, evalT_succ f w]
      simp only [hw0, ↓reduceIte]
      have hterm : ∀ (l : Bool) (k : Nat),
          (if hk : k < w.length then
            if (w[k]'hk) == l then
              (if (w.take k).length = 0 then 1
               else if l then (evalT (f + 1) (w.take k)).1 else (evalT (f + 1) (w.take k)).2) *
              (if (w.drop (k + 1)).length = 0 then 1
               else (evalT (f + 1) (w.drop (k + 1))).1 + (evalT (f + 1) (w.drop (k + 1))).2)
            else 0
          else 0) =
          (if hk : k < w.length then
            if (w[k]'hk) == l then
              (if (w.take k).length = 0 then 1
               else if l then (evalT f (w.take k)).1 else (evalT f (w.take k)).2) *
              (if (w.drop (k + 1)).length = 0 then 1
               else (evalT f (w.drop (k + 1))).1 + (evalT f (w.drop (k + 1))).2)
            else 0
          else 0) := by
        intro l k
        by_cases hk : k < w.length
        · simp only [hk, ↓reduceDIte]
          have hplen : (w.take k).length ≤ f := by simp only [List.length_take]; omega
          have hslen : (w.drop (k + 1)).length ≤ f := by simp only [List.length_drop]; omega
          rw [ih (w.take k) hplen, ih (w.drop (k + 1)) hslen]
        · simp [hk]
      congr 1
      · congr 1; funext k; exact hterm false k
      · congr 1; funext k; exact hterm true k

def T (l : Bool) (w : List Bool) : Nat :=
  let res := evalT w.length w
  if l then res.2 else res.1

def pPart (l : Bool) (w : List Bool) : Nat :=
  if w.length = 0 then 1 else T l w

def countR (w : List Bool) : Nat :=
  if w.length = 0 then 1 else T false w + T true w

theorem evalT_unfold (w : List Bool) (hm : 0 < w.length) :
    let m := w.length
    (evalT m w).1 = sumRange m (fun k =>
      if hk : k < m then
        if (w[k]'hk) == false then pPart true (w.take k) * countR (w.drop (k + 1)) else 0
      else 0) ∧
    (evalT m w).2 = sumRange m (fun k =>
      if hk : k < m then
        if (w[k]'hk) == true then pPart false (w.take k) * countR (w.drop (k + 1)) else 0
      else 0) := by
  have hm_nz : w.length ≠ 0 := Nat.ne_of_gt hm
  have hlen_pred : ∃ f, w.length = f + 1 := Nat.exists_eq_succ_of_ne_zero hm_nz
  obtain ⟨f, hf⟩ := hlen_pred
  have lift_eval : ∀ (u : List Bool) (a b : Nat), u.length ≤ a → a ≤ b → evalT b u = evalT a u := by
    intro u a b ha hab
    induction hab with
    | refl => rfl
    | @step c hbc ihc => exact (evalT_extra_fuel c u (Nat.le_trans ha hbc)).trans ihc
  have hstep : ∀ (l : Bool) (k : Nat),
      (if hk : k < w.length then
        if (w[k]'hk) == l then
          (if (w.take k).length = 0 then 1
           else if l then (evalT f (w.take k)).1 else (evalT f (w.take k)).2) *
          (if (w.drop (k + 1)).length = 0 then 1
           else (evalT f (w.drop (k + 1))).1 + (evalT f (w.drop (k + 1))).2)
        else 0
      else 0) =
      (if hk : k < w.length then
        if (w[k]'hk) == l then pPart (!l) (w.take k) * countR (w.drop (k + 1)) else 0
      else 0) := by
    intro l k
    by_cases hk : k < w.length
    · simp only [hk, ↓reduceDIte]
      have hplen : (w.take k).length ≤ f := by simp only [List.length_take]; omega
      have hslen : (w.drop (k + 1)).length ≤ f := by simp only [List.length_drop]; omega
      rw [lift_eval (w.take k) (w.take k).length f (Nat.le_refl _) hplen,
          lift_eval (w.drop (k + 1)) (w.drop (k + 1)).length f (Nat.le_refl _) hslen]
      cases l <;> simp [pPart, countR, T]
    · simp [hk]
  constructor
  · have hroot : evalT w.length w = evalT (f + 1) w := by rw [hf]
    rw [hroot, evalT_succ f w]
    simp only [hm_nz, ↓reduceIte]
    congr 1; funext k; exact hstep false k
  · have hroot : evalT w.length w = evalT (f + 1) w := by rw [hf]
    rw [hroot, evalT_succ f w]
    simp only [hm_nz, ↓reduceIte]
    congr 1; funext k; exact hstep true k

theorem countR_eq_sum_comp_prod (w : List Bool) (hm : 0 < w.length) :
    countR w = sumRange w.length (fun k =>
      if hk : k < w.length then
        pPart (!(w[k]'hk)) (w.take k) * countR (w.drop (k + 1))
      else 0) := by
  have hunf := evalT_unfold w hm
  have hne : w.length ≠ 0 := Nat.ne_of_gt hm
  simp only [countR, hne, ↓reduceIte, T, Bool.false_eq_true]
  rw [hunf.1, hunf.2, ← sumRange_add]
  congr 1; funext k
  by_cases hk : k < w.length
  · simp only [hk, ↓reduceDIte]
    cases hwk : w[k]'hk <;> simp [countR, T]
  · simp [hk]

/-- Conditional Maximality Reduction:
    If `T false u <= U(u.length + 1)`, `T true u <= U(u.length + 1)`, and `countR u <= A(u.length + 1)`
    for all shorter words `u`, and `sumRange m (fun k => U(k+1) * A(m-k)) = A(m+1)`,
    then `countR w <= A(w.length + 1)`. -/
theorem component_bound_implies_maximality
    (U A : Nat → Nat) (w : List Bool) (hm : 0 < w.length)
    (hU1 : 1 ≤ U 1)
    (hT : ∀ u : List Bool, u.length < w.length →
      T false u ≤ U (u.length + 1) ∧ T true u ≤ U (u.length + 1))
    (hR : ∀ u : List Bool, u.length < w.length → countR u ≤ A (u.length + 1))
    (hA1 : 1 ≤ A 1)
    (hid : sumRange w.length (fun k => U (k + 1) * A (w.length - k)) = A (w.length + 1)) :
    countR w ≤ A (w.length + 1) := by
  rw [countR_eq_sum_comp_prod w hm, ← hid]
  apply sumRange_mono
  intro k hk
  simp only [hk, ↓reduceDIte]
  have hpref_len : (w.take k).length = k := by
    simp [List.length_take]; omega
  have hsuff_len : (w.drop (k + 1)).length = w.length - (k + 1) := by
    simp [List.length_drop]
  have hpref_lt : (w.take k).length < w.length := by omega
  have hsuff_lt : (w.drop (k + 1)).length < w.length := by omega
  have hp_le : pPart (!(w[k]'hk)) (w.take k) ≤ U (k + 1) := by
    by_cases hk0 : k = 0
    · subst hk0; simp [pPart, hU1]
    · have hlen_nz : (w.take k).length ≠ 0 := by omega
      simp only [pPart, hlen_nz, ↓reduceIte]
      have htb := hT (w.take k) hpref_lt
      rw [hpref_len] at htb
      cases !(w[k]'hk)
      · exact htb.1
      · exact htb.2
  have hr_le : countR (w.drop (k + 1)) ≤ A (w.length - k) := by
    by_cases hlast : k + 1 = w.length
    · have hs0 : (w.drop (k + 1)).length = 0 := by omega
      have hwl : w.length - k = 1 := by omega
      rw [hwl]
      simp only [countR, hs0, ↓reduceIte]; exact hA1
    · have hrc := hR (w.drop (k + 1)) hsuff_lt
      have heq : (w.drop (k + 1)).length + 1 = w.length - k := by omega
      rw [heq] at hrc
      exact hrc
  exact Nat.mul_le_mul hp_le hr_le

def altWord : Nat → List Bool
  | 0 => []
  | m + 1 => altWord m ++ [m % 2 == 1]

def altCount (n : Nat) : Nat :=
  if n = 0 then 0 else countR (altWord (n - 1))

def altU (n : Nat) : Nat :=
  if n ≤ 1 then 1
  else
    let w := altWord (n - 1)
    let a := T false w
    let b := T true w
    if a ≥ b then a else b

theorem alt_small_values :
    [altCount 1, altCount 2, altCount 3, altCount 4, altCount 5, altCount 6] =
    [1, 1, 2, 4, 10, 24] := by
  decide

theorem section7_nonmono_witness :
    countR [false, false, false, false, true, true, true, true] = 70 ∧
    countR [false, false, false, true, false, false, false, false] = 20 := by
  decide

theorem u_conv_a_verified_to_8 :
    (List.range 7).all (fun i =>
      let n := i + 2
      sumRange (n - 1) (fun k => altU (k + 1) * altCount (n - 1 - k)) == altCount n) = true := by
  decide

/-- Minimal two-negation De Morgan scope-cancellation witness (arXiv:2611.01825v1 Sec. 8):
    For `¬a ∧ ¬b ∨ c`, the two distinct scope bracketings
    `¬(a ∧ ¬b) ∨ c` and `¬(a ∧ ¬(b ∨ c))` are logically identical (`= ¬a ∨ b ∨ c`). -/
theorem demorgan_scope_collision :
    ∀ a b c : Bool,
      ((!(a && !b)) || c) = (!(a && !(b || c))) ∧
      ((!(a && !b)) || c) = ((!a) || b || c) := by
  decide

end ScopeGrammar

#print axioms ScopeGrammar.countR_eq_sum_comp_prod
#print axioms ScopeGrammar.component_bound_implies_maximality
#print axioms ScopeGrammar.alt_small_values
#print axioms ScopeGrammar.section7_nonmono_witness
#print axioms ScopeGrammar.u_conv_a_verified_to_8
#print axioms ScopeGrammar.demorgan_scope_collision
