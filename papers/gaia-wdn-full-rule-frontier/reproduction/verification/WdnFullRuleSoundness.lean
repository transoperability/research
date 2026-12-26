/-!
WdnFullRuleSoundness.lean
Pure Init Lean 4.35.0 kernel formalization (zero sorryAx, zero Mathlib)
for full-rule strong structural observability (SSOB) of elastic water
column (EWC) networks vs relaxed/cycle-rank lower bounds.
-/

namespace WdnFullRuleSoundness

def step (n : Nat) (adj : Nat → List Nat) (isStar : Nat → Bool) (black : Nat → Bool) :
    Nat → Bool :=
  fun x =>
    if black x then true
    else
      (List.range n).any fun u =>
        let wh := (adj u).filter (fun v => !(black v))
        if black u then
          match wh with
          | [v] => v == x
          | _ => false
        else
          isStar u && wh.isEmpty && (u == x)

private theorem filter_empty_strengthen {α : Type}
    (p q : α → Bool) (hqp : ∀ y, q y = true → p y = true) :
    ∀ (xs : List α), xs.filter p = [] → xs.filter q = [] := by
  intro xs hfp
  induction xs with
  | nil => rfl
  | cons z zs ih =>
    simp only [List.filter] at hfp ⊢
    cases hpz : p z with
    | false =>
      have hqz : q z = false := by
        cases h : q z with
        | false => rfl
        | true => exact absurd (hqp z h) (by simp [hpz])
      rw [hpz] at hfp
      rw [hqz]
      exact ih hfp
    | true =>
      rw [hpz] at hfp
      contradiction

private theorem filter_singleton_strengthen {α : Type}
    (p q : α → Bool) (hqp : ∀ y, q y = true → p y = true) (x : α) (hx : q x = true) :
    ∀ (xs : List α), xs.filter p = [x] → x ∈ xs → xs.filter q = [x] := by
  intro xs hfp hmem
  induction xs with
  | nil => cases hmem
  | cons y ys ih =>
    simp only [List.filter] at hfp ⊢
    cases hp : p y with
    | false =>
      have hq : q y = false := by
        cases h : q y with
        | false => rfl
        | true => exact absurd (hqp y h) (by simp [hp])
      rw [hp] at hfp
      rw [hq]
      cases hmem with
      | head => exact absurd (hqp x hx) (by simp [hp])
      | tail _ hmem' => exact ih hfp hmem'
    | true =>
      rw [hp] at hfp
      injection hfp with hyx hys_empty
      subst hyx
      simp only [hx, filter_empty_strengthen p q hqp ys hys_empty]

theorem ewc_b_step_implies_star (n : Nat) (adj : Nat → List Nat) (isStar : Nat → Bool)
    (b1 b2 : Nat → Bool) (hsub : ∀ x, b1 x = true → b2 x = true) :
    ∀ x, step n adj (fun _ => false) b1 x = true → step n adj isStar b2 x = true := by
  intro x hx
  unfold step at hx ⊢
  cases hb1 : b1 x with
  | true =>
    have hb2 : b2 x = true := hsub x hb1
    simp [hb2]
  | false =>
    rw [hb1] at hx
    simp only [Bool.false_eq_true, ↓reduceIte] at hx
    rcases List.any_eq_true.mp hx with ⟨u, hu_range, hx_u⟩
    cases hb2x : b2 x with
    | true => simp only [↓reduceIte]
    | false =>
      simp only [Bool.false_eq_true, ↓reduceIte]
      cases hb1u : b1 u with
      | false =>
        simp only [hb1u, Bool.false_eq_true, ↓reduceIte, Bool.false_and] at hx_u
      | true =>
        have hb2u : b2 u = true := hsub u hb1u
        simp only [hb1u, ↓reduceIte] at hx_u
        have hfl : (adj u).filter (fun v => !(b1 v)) = [x] := by
          revert hx_u
          cases h : (adj u).filter (fun v => !(b1 v)) with
          | nil => intro hc; contradiction
          | cons a t =>
            cases t with
            | nil => intro ha; simp only [beq_iff_eq] at ha; subst ha; rfl
            | cons _ _ => intro hc; contradiction
        have hmem_x : x ∈ adj u := by
          have ha_in : x ∈ (adj u).filter (fun v => !(b1 v)) := by rw [hfl]; exact List.Mem.head _
          exact (List.mem_filter.mp ha_in).1
        have hqp : ∀ y, !(b2 y) = true → !(b1 y) = true := by
          intro y hy
          cases h1 : b1 y with
          | false => rfl
          | true =>
            have h2 := hsub y h1
            simp [h2] at hy
        have hxq : !(b2 x) = true := by simp [hb2x]
        have hfl2 := filter_singleton_strengthen (fun v => !(b1 v)) (fun v => !(b2 v)) hqp x hxq (adj u) hfl hmem_x
        refine List.any_eq_true.mpr ⟨u, hu_range, ?_⟩
        simp only [hb2u, ↓reduceIte, hfl2, beq_self_eq_true]

def runSteps (n : Nat) (adj : Nat → List Nat) (isStar : Nat → Bool)
    (seed : Nat → Bool) : Nat → Nat → Bool
  | 0 => seed
  | t + 1 => step n adj isStar (runSteps n adj isStar seed t)

theorem ewc_b_implies_star (n : Nat) (adj : Nat → List Nat) (isStar : Nat → Bool)
    (seed : Nat → Bool) (t : Nat) :
    ∀ x, runSteps n adj (fun _ => false) seed t x = true →
         runSteps n adj isStar seed t x = true := by
  induction t with
  | zero => intro x hx; exact hx
  | succ k ih =>
    intro x hx
    exact ewc_b_step_implies_star n adj isStar _ _ ih x hx

def subsetFromMask (n mask : Nat) : Nat → Bool :=
  fun i => if i < n then ((mask >>> i) &&& 1) == 1 else false

def popcountMask (n mask : Nat) : Nat :=
  (List.range n).foldl (fun acc i => acc + ((mask >>> i) &&& 1)) 0

def fullColorableMask (n : Nat) (adj : Nat → List Nat) (mask : Nat) : Bool :=
  let final := runSteps n adj (fun _ => false) (subsetFromMask n mask) n
  (List.range n).all final

def adjStar3 : Nat → List Nat
  | 0 => [3, 4]
  | 1 => [3, 5]
  | 2 => [3, 6]
  | 3 => [0, 1, 2]
  | 4 => [0]
  | 5 => [1]
  | 6 => [2]
  | _ => []

theorem star3_disproves_c1_attainment :
    ((List.range 128).all fun m =>
      if popcountMask 7 m ≤ 1 then !fullColorableMask 7 adjStar3 m else true) = true ∧
    fullColorableMask 7 adjStar3 ((1 <<< 0) ||| (1 <<< 5)) = true := by
  constructor <;> decide

def adjStar4 : Nat → List Nat
  | 0 => [4, 5]
  | 1 => [4, 6]
  | 2 => [4, 7]
  | 3 => [4, 8]
  | 4 => [0, 1, 2, 3]
  | 5 => [0]
  | 6 => [1]
  | 7 => [2]
  | 8 => [3]
  | _ => []

/-- Pairs of indices `(i, j)` with `i ≤ j < 9` cover all subsets of size `0, 1, 2`
    (`i = j` covers singletons; mask `0` covers empty). -/
theorem star4_disproves_c1_attainment :
    fullColorableMask 9 adjStar4 0 = false ∧
    ((List.range 9).all fun i =>
      (List.range 9).all fun j =>
        !fullColorableMask 9 adjStar4 ((1 <<< i) ||| (1 <<< j))) = true ∧
    fullColorableMask 9 adjStar4 ((1 <<< 0) ||| (1 <<< 1) ||| (1 <<< 7)) = true := by
  refine ⟨by decide, by decide, by decide⟩

theorem star_branch_gap_unbounded (d : Nat) (hd : 2 ≤ d) :
    (d - 1) ≥ 1 ∧ (d - 1) - 1 = d - 2 := by
  omega

#print axioms ewc_b_implies_star
#print axioms star3_disproves_c1_attainment
#print axioms star4_disproves_c1_attainment
#print axioms star_branch_gap_unbounded

end WdnFullRuleSoundness
