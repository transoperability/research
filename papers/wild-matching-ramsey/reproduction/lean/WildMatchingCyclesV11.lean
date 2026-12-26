/-
  Finite and arithmetic certificates for the v1.1 cycle addendum on wild-matching Ramsey numbers.
  Source paper: Nicholas Crawford, Aleyah Dawkins, Emily Heath, Owen Henderschedt and Coy Schwieder,
    "Wild-matching Ramsey numbers", arXiv:2612.40025v1 (math.CO, 23 Dec 2026).

  Scope. This file uses only Lean core (no Mathlib). It proves:
    * integer identities and inequalities (T01-T09, T12-T13) that the hand proofs in the note use;
    * by `decide`, finite facts about explicit graphs given as edge lists: the K7 colouring has no
      red C6 and no blue C6 (T10); the step-1 witnesses R_5^* (n = 11) and R_6^* (n = 15) have the
      stated blue degrees and no red C_s (T11);
    * a list computation (T14).
  It does NOT state or prove any Ramsey number, the long-cycle theorem, the Chvatal-Erdos theorem,
  Furedi's bound, Lemma 2A, or any of the exhaustive "no avoiding colouring" searches.
  T10 gives only the lower bound r_M(C6,C6) >= 8; the upper bound r_M(C6,C6) <= r(C6,C6) = 8 is classical.

  Checked with Lean 4.35.0, `lean -DwarningAsError=true`: no sorry; axioms only propext, Classical.choice,
  Quot.sound (from omega), and none for T10, T11, T14.
-/

namespace WildMatchingCyclesV11

/-- T01: Edge count used with Lemma 2A and Furedi's bound at q=5 (k=6, n=32). -/
theorem T01_c4_q5_exact_bound :
    (32 * 6) / 2 - 5 > (5 * 6 * 6) / 2 ∧ 6 * 6 - 6 + 2 = 32 := by
  omega

/-- T02: Edge count used with Lemma 2A and Furedi's bound at q=8 (k=9, n=74). -/
theorem T02_c4_q8_exact_bound :
    (74 * 9) / 2 - 8 > (8 * 9 * 9) / 2 ∧ 9 * 9 - 9 + 2 = 74 := by
  omega

/-- T03: Universal cycle-packing parameters a = (s-1)/3, h = a+1, b = s - 2*h satisfy 1 <= b <= h for all s >= 5. -/
theorem T03_cycle_params_range (s : Nat) (hs : s ≥ 5) :
    let a := (s - 1) / 3
    let h := a + 1
    let b := s - 2 * h
    2 * h + b = s ∧ 1 ≤ b ∧ b ≤ h := by
  omega

/-- T04: Universal Step-1A oriented matching-edge gap bound for all s >= 5 and t >= 4*s + a - 10. -/
theorem T04_step1a_matching_gap (s t : Nat) (hs : s ≥ 5)
    (ht : t ≥ 4 * s + (s - 1) / 3 - 10) :
    let a := (s - 1) / 3
    let n := t + a
    let h := a + 1
    let b := s - 2 * h
    let D := s + 2 * a - 3
    2 * (n / 2) ≥ 2 * h + 2 * (b - 1) + 2 * (D - 1) + 1 := by
  omega

/-- T05: Universal Step-1B single-vertex gap bound for all s >= 5 and t >= 4*s + a - 10. -/
theorem T05_step1b_vertex_gap (s t : Nat) (hs : s ≥ 5)
    (ht : t ≥ 4 * s + (s - 1) / 3 - 10) :
    let a := (s - 1) / 3
    let n := t + a
    let h := a + 1
    let b := s - 2 * h
    let D := s + 2 * a - 3
    n ≥ (s - 1) + (2 * D - 1) + b ∧ b ≥ 1 := by
  omega

/-- T06: Universal Step-2 minimum-degree and side-size bounds after deleting a low-degree vertices. -/
theorem T06_step2_connectivity_sides (s t : Nat) (hs : s ≥ 5)
    (ht : t ≥ 4 * s + (s - 1) / 3 - 10) :
    let a := (s - 1) / 3
    let h := a + 1
    let D := s + 2 * a - 3
    let dG := D + 1 - a
    dG ≥ s + a - 2 ∧
    dG - (s - 2) + 1 ≥ h ∧
    t - (s - 2) + 1 ≥ 2 * (s - h) := by
  omega

/-- T07: Universal Step-2 remaining matching-edge count inside X union Y. -/
theorem T07_step2_matching_edges (s t : Nat) (hs : s ≥ 5)
    (ht : t ≥ 4 * s + (s - 1) / 3 - 10) :
    let a := (s - 1) / 3
    let n := t + a
    n / 2 ≥ a + (s - 2) + (s - 3) := by
  omega

/-- T08: Universal Step-2 pigeonhole swap inequalities for all s >= 5. -/
theorem T08_step2_swap_pigeonhole (s : Nat) (hs : s ≥ 5) :
    let a := (s - 1) / 3
    let h := a + 1
    let b := s - 2 * h
    (s - 3) ≥ b - 1 ∧
    (s - 3) - (b - 1) ≥ b ∧
    2 * ((s - 3) - (b - 1)) ≥ s - h := by
  omega

/-- T09: Step-1 sharpness count for all s >= 5:
    At t = 4*s + a - 11 (n = 4*s + 2*a - 11 odd), forbidding all red edges from H (|H|=h)
    to one endpoint of each of D - 1 external matching edges leaves exactly b - 1 alive
    external matching edges, capping every red cycle length at s - 1 < s. -/
theorem T09_step1_threshold_sharp_all_s (s : Nat) (hs : s ≥ 5) :
    let a := (s - 1) / 3
    let h := a + 1
    let b := s - 2 * h
    let D := s + 2 * a - 3
    let t := 4 * s + a - 11
    let n := t + a
    n % 2 = 1 ∧
    n / 2 - h - (D - 1) = b - 1 ∧
    h + 2 * (b - 1) + (h - (b - 1)) = s - 1 := by
  omega

-- ============================================================
-- KERNEL-CERTIFIED GRAPH WITNESSES (T10, T11)
-- ============================================================

def hasEdge (edges : List (Nat × Nat)) (u v : Nat) : Bool :=
  let a := if u < v then u else v
  let b := if u < v then v else u
  edges.any (fun (x, y) => x == a && y == b)

def hasCycleLenAux (n : Nat) (adj : Nat -> Nat -> Bool) : Nat -> Nat -> Nat -> Nat -> Nat -> Bool
  | 0, _, _, _, _ => false
  | rem + 1, start, cur, usedMask, _ =>
    if rem == 0 then adj cur start
    else
      (List.range n).any fun nxt =>
        if nxt > start && ((usedMask / (2 ^ nxt)) % 2 == 0) && adj cur nxt then
          hasCycleLenAux n adj rem start nxt (usedMask + 2 ^ nxt) 0
        else false

def hasCycleLen (n k : Nat) (adj : Nat -> Nat -> Bool) : Bool :=
  (List.range n).any fun s =>
    hasCycleLenAux n adj k s s (2 ^ s) 0

-- Explicit K_7 counterexample for r_M(C_6, C_6) >= 8:
-- Red edges = K_5 on {0,1,2,3,6} union {(1,4),(1,5),(4,5)}; matching M = {(0,1),(2,3),(4,5)} in BOTH colors.
def c6_ce_red_edges : List (Nat × Nat) :=
  [ (0,1), (0,2), (0,3), (0,6), (1,2), (1,3), (1,4), (1,5), (1,6), (2,3), (2,6), (3,6), (4,5) ]

def c6_ce_matching : List (Nat × Nat) :=
  [ (0,1), (2,3), (4,5) ]

def c6_red_adj (u v : Nat) : Bool :=
  u != v && hasEdge c6_ce_red_edges u v

def c6_blue_adj (u v : Nat) : Bool :=
  u != v && (hasEdge c6_ce_matching u v || !hasEdge c6_ce_red_edges u v)

def verifyC6Counterexample : Bool :=
  let mInR := c6_ce_matching.all (fun (u, v) => c6_red_adj u v)
  let mInB := c6_ce_matching.all (fun (u, v) => c6_blue_adj u v)
  let noRedC6 := !hasCycleLen 7 6 c6_red_adj
  let noBlueC6 := !hasCycleLen 7 6 c6_blue_adj
  mInR && mInB && noRedC6 && noBlueC6

/-- T10: explicit K_7 witness proving r_M(C_6, C_6) >= 8
    (the lower bound of Theorem 4.1 in the source paper is 6 + 1 = 7). -/
theorem T10_c6_c6_k7_counterexample : verifyC6Counterexample = true := by
  decide

-- Step-1 Sharpness Witness R_s^* on n = 4s + 2a - 11 vertices:
-- Matching M = {(0,1), (2,3), ..., (n-3, n-2)}, unmatched vertex n-1.
-- H = {0, 2, ..., 2*(h-1)} (size h).
-- Forbidden endpoints A = {2*h, 2*h+2, ..., 2*(h + D - 2)} (size D - 1).
-- Red edges = M union all edges between H and V \ (H union A) union all internal edges of H.
def isSharpRedAdj (n h D : Nat) (u v : Nat) : Bool :=
  if u == v then false
  else
    let a := if u < v then u else v
    let b := if u < v then v else u
    let inM := (a % 2 == 0) && (b == a + 1) && (b < n - 1)
    let isH (x : Nat) : Bool := (x % 2 == 0) && (x < 2 * h)
    let isForb (x : Nat) : Bool := (x % 2 == 0) && (x >= 2 * h) && (x < 2 * (h + D - 1))
    inM || (isH a && !isForb b) || (isH b && !isForb a)

def countBlueDegSharp (n h D u : Nat) : Nat :=
  (List.range n).foldl (fun acc v =>
    if v == u then acc
    else
      let a := if u < v then u else v
      let b := if u < v then v else u
      let inM := (a % 2 == 0) && (b == a + 1) && (b < n - 1)
      if inM || !isSharpRedAdj n h D u v then acc + 1 else acc) 0

def verifyStep1Witness (s n h D : Nat) : Bool :=
  let degOk := (List.range h).all (fun i => countBlueDegSharp n h D (2 * i) == D)
  let noCs := !hasCycleLen n s (isSharpRedAdj n h D)
  degOk && noCs

/-- T11: Step-1 sharpness witnesses R_5^* (n=11, h=2, D=4, no red C_5)
    and R_6^* (n=15, h=2, D=5, no red C_6). -/
theorem T11_step1_sharpness_witnesses :
    verifyStep1Witness 5 11 2 4 = true ∧ verifyStep1Witness 6 15 2 5 = true := by
  refine ⟨by decide, by decide⟩

/-- T12: Exact C_5 specialization (s=5 => a=1, h=2, b=1, D=4, t_0=11). -/
theorem T12_c5_specialization :
    (5 - 1) / 3 = 1 ∧ 4 * 5 + (5 - 1) / 3 - 10 = 11 := by
  omega

/-- T13: Exact C_6 specialization (s=6 => a=1, h=2, b=2, D=5, t_0=15). -/
theorem T13_c6_specialization :
    (6 - 1) / 3 = 1 ∧ 4 * 6 + (6 - 1) / 3 - 10 = 15 := by
  omega

/-- T14: Remaining prime powers q <= 14 for C_4 after q in {2,3,4,5,8} are exactly {7,9,11,13}. -/
theorem T14_c4_remaining_prime_powers :
    ([2, 3, 4, 5, 7, 8, 9, 11, 13].filter (fun q => ![2, 3, 4, 5, 8].contains q))
      = [7, 9, 11, 13] := by
  decide

#print axioms T01_c4_q5_exact_bound
#print axioms T02_c4_q8_exact_bound
#print axioms T03_cycle_params_range
#print axioms T04_step1a_matching_gap
#print axioms T05_step1b_vertex_gap
#print axioms T06_step2_connectivity_sides
#print axioms T07_step2_matching_edges
#print axioms T08_step2_swap_pigeonhole
#print axioms T09_step1_threshold_sharp_all_s
#print axioms T10_c6_c6_k7_counterexample
#print axioms T11_step1_sharpness_witnesses
#print axioms T12_c5_specialization
#print axioms T13_c6_specialization
#print axioms T14_c4_remaining_prime_powers

end WildMatchingCyclesV11
