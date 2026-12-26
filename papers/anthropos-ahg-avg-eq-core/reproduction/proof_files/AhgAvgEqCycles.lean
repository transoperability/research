/-
  AhgAvgEqCycles.lean — Pure Init Lean 4 formalization for ANTHROPOS_AHG_AVG_EQ_CORE.
  Zero Mathlib, zero sorryAx.

  Proves:
  1. `component_avgEQ_dominates`: General all-n, all-graph Component Dominance Theorem in `avg-EQ`
     (`avgEQDen B i = avgEQDen K i` and `avgEQNum K i >= avgEQNum B i` whenever `K <= B` has no cross-edges).
  2. `arcFrac_matches_c9`, `arcFrac_matches_c10`: Kernel check of closed-form path payoffs on `C_9`, `C_{10}`.
  3. `c9_all_arc_partitions_weakly_blocked` (`512` cut-edge masks) &
     `c10_all_arc_partitions_strongly_blocked` (`1,024` cut-edge masks).
  4. Positive controls `c8_4plus4_no_short_arc_weak_block` and `c11_4plus4plus3_no_short_arc_weak_block`.
-/

namespace AhgAvgEqCycles

def hasBit (m u : Nat) : Bool := m.testBit u

def popcountMask (n m : Nat) : Nat :=
  (List.range n).foldl (fun acc u => if hasBit m u then acc + 1 else acc) 0

def valCoal (n : Nat) (adj : Nat → Nat) (B i : Nat) : Int :=
  let fc : Nat := popcountMask n (adj i &&& B)
  let cs : Nat := popcountMask n B
  (n : Int) * (fc : Int) - ((cs : Int) - 1 - (fc : Int))

def avgEQNum (n : Nat) (adj : Nat → Nat) (B i : Nat) : Int :=
  let fplus := (adj i &&& B) ||| (1 <<< i)
  (List.range n).foldl (fun acc c => if hasBit fplus c then acc + valCoal n adj B c else acc) 0

def avgEQDen (n : Nat) (adj : Nat → Nat) (B i : Nat) : Nat :=
  popcountMask n ((adj i &&& B) ||| (1 <<< i))

def fracGe (aNum : Int) (aDen : Nat) (bNum : Int) (bDen : Nat) : Bool :=
  aNum * (bDen : Int) >= bNum * (aDen : Int)

def fracGt (aNum : Int) (aDen : Nat) (bNum : Int) (bDen : Nat) : Bool :=
  aNum * (bDen : Int) > bNum * (aDen : Int)

def fracEq (aNum : Int) (aDen : Nat) (bNum : Int) (bDen : Nat) : Bool :=
  aNum * (bDen : Int) == bNum * (aDen : Int)

private theorem hasBit_and_right (a b c : Nat) :
    hasBit (a &&& b) c = (hasBit a c && hasBit b c) :=
  Nat.testBit_and a b c

private theorem hasBit_or (a b c : Nat) :
    hasBit (a ||| b) c = (hasBit a c || hasBit b c) :=
  Nat.testBit_or a b c

private theorem hasBit_one_shift_eq (i c : Nat) (h : hasBit (1 <<< i) c = true) : c = i := by
  simp only [hasBit, Nat.testBit_shiftLeft] at h
  have h1 := (Bool.and_eq_true _ _ |>.mp h)
  have hle : i ≤ c := decide_eq_true_eq.mp h1.1
  have hbit : Nat.testBit 1 (c - i) = true := h1.2
  have hzero : c - i = 0 := by
    by_cases hz : c - i = 0
    · exact hz
    · have hk : ∃ k, c - i = k + 1 := ⟨c - i - 1, by omega⟩
      rcases hk with ⟨k, hk⟩
      rw [hk] at hbit
      simp [Nat.testBit_succ] at hbit
  omega

private theorem foldl_sum_nonneg (xs : List Nat) (p : Nat → Bool) (f g : Nat → Int) (z1 z2 : Int)
    (hz : z1 ≥ z2) (hle : ∀ x ∈ xs, p x = true → f x ≥ g x) :
    xs.foldl (fun acc x => if p x then acc + f x else acc) z1 ≥
    xs.foldl (fun acc x => if p x then acc + g x else acc) z2 := by
  induction xs generalizing z1 z2 with
  | nil => exact hz
  | cons a t ih =>
    simp only [List.foldl_cons]
    by_cases hpa : p a = true
    · simp only [hpa]
      have ha := hle a List.mem_cons_self hpa
      exact ih (z1 + f a) (z2 + g a) (by omega) (fun x hx hp => hle x (List.mem_cons_of_mem _ hx) hp)
    · simp only [Bool.not_eq_true] at hpa
      simp only [hpa]
      exact ih z1 z2 hz (fun x hx hp => hle x (List.mem_cons_of_mem _ hx) hp)

/-- **Theorem 1 (General All-Graph, All-`n` `avg-EQ` Component Dominance):**
    If `K` is a subcoalition of `B` (`|K| ≤ |B|`) with no edges between `K` and `B \ K`
    (`∀ c < n, hasBit K c = true → (adj c &&& B) = (adj c &&& K)`),
    then for every `i < n` with `i ∈ K`:
    `avgEQDen B i = avgEQDen K i` AND `avgEQNum K i ≥ avgEQNum B i`,
    hence `util_i^{avg-EQ}(K) ≥ util_i^{avg-EQ}(B)` identically across all graphs and all `n`! -/
theorem component_avgEQ_dominates (n : Nat) (adj : Nat → Nat) (B K i : Nat)
    (hi : i < n) (hiK : hasBit K i = true)
    (hKsubB : popcountMask n K ≤ popcountMask n B)
    (hNoCross : ∀ c, c < n → hasBit K c = true → (adj c &&& B) = (adj c &&& K)) :
    avgEQDen n adj B i = avgEQDen n adj K i ∧
    avgEQNum n adj K i ≥ avgEQNum n adj B i := by
  have hi_eq : (adj i &&& B) = (adj i &&& K) := hNoCross i hi hiK
  have hfplus : ((adj i &&& B) ||| (1 <<< i)) = ((adj i &&& K) ||| (1 <<< i)) := by rw [hi_eq]
  refine ⟨by simp [avgEQDen, hfplus], ?_⟩
  simp only [avgEQNum, hfplus]
  apply foldl_sum_nonneg
  · omega
  · intro c hc hmem
    have hc_lt : c < n := List.mem_range.mp hc
    rw [hasBit_or] at hmem
    have hcK : hasBit K c = true := by
      rcases Bool.or_eq_true _ _ |>.mp hmem with h1 | h2
      · rw [hasBit_and_right] at h1
        exact (Bool.and_eq_true _ _ |>.mp h1).2
      · have hci := hasBit_one_shift_eq i c h2
        subst hci
        exact hiK
    have hc_eq : (adj c &&& B) = (adj c &&& K) := hNoCross c hc_lt hcK
    simp only [valCoal, hc_eq]
    omega

def cycAdj (n u : Nat) : Nat :=
  (1 <<< ((u + 1) % n)) ||| (1 <<< ((u + n - 1) % n))

def arcMask (n s k : Nat) : Nat :=
  (List.range k).foldl (fun acc j => acc ||| (1 <<< ((s + j) % n))) 0

def arcFrac (n k pos : Nat) : Int × Nat :=
  if k == n then ((n : Int) + 3, 1)
  else if k == 1 then (0, 1)
  else if k == 2 then ((n : Int), 1)
  else if pos == 0 || pos == k - 1 then (3 * (n : Int) + 5 - 2 * (k : Int), 2)
  else if k == 3 then (4 * (n : Int) - 2, 3)
  else if pos == 1 || pos == k - 2 then (5 * (n : Int) + 8 - 3 * (k : Int), 3)
  else (2 * (n : Int) + 3 - (k : Int), 1)

theorem arcFrac_matches_c9 :
    (List.range 9).all (fun k1 =>
      let k := k1 + 1
      let B := arcMask 9 0 k
      (List.range k).all fun pos =>
        let p := arcFrac 9 k pos
        fracEq p.1 p.2 (avgEQNum 9 (cycAdj 9) B pos) (avgEQDen 9 (cycAdj 9) B pos)) = true := by
  decide

theorem arcFrac_matches_c10 :
    (List.range 10).all (fun k1 =>
      let k := k1 + 1
      let B := arcMask 10 0 k
      (List.range k).all fun pos =>
        let p := arcFrac 10 k pos
        fracEq p.1 p.2 (avgEQNum 10 (cycAdj 10) B pos) (avgEQDen 10 (cycAdj 10) B pos)) = true := by
  decide

def arcLenPos (n cuts u : Nat) : Nat × Nat :=
  if cuts % (1 <<< n) == 0 then (n, 0)
  else
    let rec goFwd (cur steps len : Nat) : Nat :=
      match steps with
      | 0 => len
      | s + 1 => if hasBit cuts cur then len else goFwd ((cur + 1) % n) s (len + 1)
    let rec goBwd (cur steps dist : Nat) : Nat :=
      match steps with
      | 0 => dist
      | s + 1 =>
        let prev := (cur + n - 1) % n
        if hasBit cuts prev then dist else goBwd prev s (dist + 1)
    let pos := goBwd u n 0
    let fwd := goFwd u n 1
    (pos + fwd, pos)

def partitionFracs (n cuts : Nat) : List (Int × Nat) :=
  (List.range n).map fun u =>
    let kp := arcLenPos n cuts u
    arcFrac n kp.1 kp.2

def checkArcBlockWeak (n : Nat) (pFracs : List (Int × Nat)) (s k : Nat) : Bool :=
  (List.range k).all (fun pos =>
    let c := arcFrac n k pos
    let p := pFracs.getD ((s + pos) % n) (0, 1)
    fracGe c.1 c.2 p.1 p.2) &&
  (List.range k).any (fun pos =>
    let c := arcFrac n k pos
    let p := pFracs.getD ((s + pos) % n) (0, 1)
    fracGt c.1 c.2 p.1 p.2)

def checkArcBlockStrong (n : Nat) (pFracs : List (Int × Nat)) (s k : Nat) : Bool :=
  (List.range k).all fun pos =>
    let c := arcFrac n k pos
    let p := pFracs.getD ((s + pos) % n) (0, 1)
    fracGt c.1 c.2 p.1 p.2

def isWeakBlockedFast (n cuts : Nat) : Bool :=
  let pf := partitionFracs n cuts
  (List.range n).any fun s =>
    checkArcBlockWeak n pf s 2 || checkArcBlockWeak n pf s 3 || checkArcBlockWeak n pf s 4

def isStrongBlockedFast (n cuts : Nat) : Bool :=
  let pf := partitionFracs n cuts
  (List.range n).any fun s =>
    checkArcBlockStrong n pf s 2 || checkArcBlockStrong n pf s 3 || checkArcBlockStrong n pf s 4

def checkPow2 (d base : Nat) (f : Nat → Bool) : Bool :=
  match d with
  | 0 => f base
  | d + 1 => checkPow2 d base f && checkPow2 d (base + (1 <<< d)) f

theorem checkPow2_sound (d base : Nat) (f : Nat → Bool)
    (h : checkPow2 d base f = true) :
    ∀ k, k < (1 <<< d) → f (base + k) = true := by
  induction d generalizing base with
  | zero =>
    intro k hk
    have hk0 : k = 0 := by simp [Nat.shiftLeft_zero] at hk; exact hk
    subst hk0
    simpa [checkPow2] using h
  | succ d ih =>
    intro k hk
    simp only [checkPow2, Bool.and_eq_true] at h
    have hpow : (1 <<< (d + 1)) = (1 <<< d) + (1 <<< d) := by
      simp [Nat.shiftLeft_eq, Nat.pow_succ]; omega
    by_cases hlt : k < (1 <<< d)
    · exact ih base h.1 k hlt
    · have hk2 : k - (1 <<< d) < (1 <<< d) := by omega
      have hres := ih (base + (1 <<< d)) h.2 (k - (1 <<< d)) hk2
      have heq : base + (1 <<< d) + (k - (1 <<< d)) = base + k := by omega
      rwa [heq] at hres

-- Keep the kernel's closed reductions bounded by combining small mask ranges.
private theorem checkPow2_join (d base : Nat) (f : Nat → Bool)
    (lo : checkPow2 d base f = true)
    (hi : checkPow2 d (base + (1 <<< d)) f = true) :
    checkPow2 (d + 1) base f = true := by
  simp only [checkPow2, lo, hi, Bool.and_self]

theorem c9_all_arc_partitions_weakly_blocked_tree :
    checkPow2 9 0 (isWeakBlockedFast 9) = true := by
  iterate 3 (all_goals apply checkPow2_join)
  all_goals decide +kernel

theorem c10_all_arc_partitions_strongly_blocked_tree :
    checkPow2 10 0 (isStrongBlockedFast 10) = true := by
  iterate 4 (all_goals apply checkPow2_join)
  all_goals decide +kernel

theorem c9_all_arc_partitions_weakly_blocked :
    ∀ cuts, cuts < 512 → isWeakBlockedFast 9 cuts = true := by
  intro cuts hcuts
  simpa using checkPow2_sound 9 0 (isWeakBlockedFast 9) c9_all_arc_partitions_weakly_blocked_tree cuts (by simpa using hcuts)

theorem c10_all_arc_partitions_strongly_blocked :
    ∀ cuts, cuts < 1024 → isStrongBlockedFast 10 cuts = true := by
  intro cuts hcuts
  simpa using checkPow2_sound 10 0 (isStrongBlockedFast 10) c10_all_arc_partitions_strongly_blocked_tree cuts (by simpa using hcuts)

theorem c8_4plus4_no_short_arc_weak_block :
    isWeakBlockedFast 8 ((1 <<< 3) ||| (1 <<< 7)) = false := by
  decide

theorem c11_4plus4plus3_no_short_arc_weak_block :
    isWeakBlockedFast 11 ((1 <<< 3) ||| (1 <<< 7) ||| (1 <<< 10)) = false := by
  decide

#print axioms component_avgEQ_dominates
#print axioms arcFrac_matches_c9
#print axioms arcFrac_matches_c10
#print axioms c9_all_arc_partitions_weakly_blocked
#print axioms c10_all_arc_partitions_strongly_blocked
#print axioms c8_4plus4_no_short_arc_weak_block
#print axioms c11_4plus4plus3_no_short_arc_weak_block

end AhgAvgEqCycles
