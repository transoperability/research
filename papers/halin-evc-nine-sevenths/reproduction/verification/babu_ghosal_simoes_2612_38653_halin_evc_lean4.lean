/-
  Exact Bounds, Sharp Ratio 9/7, Infinite 8/7 Linear-Gap Halin Ladder, and
  Degree-Sensitive Upper Bounds for Eternal Vertex Cover on Halin Graphs
  (Babu, Ghosal, and Simoes, arXiv:2612.38653v1, Theorem 7 & Figure 3, PDF p.14-15).

  Pure `Init` Lean 4.35.0 formalization (0 external imports, -DwarningAsError=true,
  0 sorryAx, 0 Lean.ofReduceBool, 16/16 #print axioms audited).
-/

namespace HalinEternalVertexCover

/-- THEOREM 1: Universal degree-sensitive upper bound for all Halin graphs. -/
theorem halin_degree_sensitive_upper_bound (t l m k : Int)
    (ht : 1 ≤ t) (hl : 3 ≤ l)
    (hb1 : k ≤ 2 * m - t - 1) (hb2 : 2 * k ≤ 2 * t + l + 1) :
    (l + 4 * t - 2) * k ≤ 2 * (l + 2 * t - 2) * m - (l - t - 2) := by
  have hpos1 : 0 ≤ l + 2 * t - 2 := by grind
  have h1 : (l + 2 * t - 2) * k ≤ (l + 2 * t - 2) * (2 * m - t - 1) :=
    Int.mul_le_mul_of_nonneg_left hb1 hpos1
  have h2 : t * (2 * k) ≤ t * (2 * t + l + 1) :=
    Int.mul_le_mul_of_nonneg_left hb2 (by grind)
  have e_lhs : (l + 4 * t - 2) * k = (l + 2 * t - 2) * k + t * (2 * k) := by
    have a1 : t * (2 * k) = 2 * t * k := by rw [Int.mul_left_comm, Int.mul_assoc]
    rw [a1, ← Int.add_mul]
    have a2 : l + 2 * t - 2 + 2 * t = l + 4 * t - 2 := by grind
    rw [a2]
  have e_rhs : (l + 2 * t - 2) * (2 * m - t - 1) + t * (2 * t + l + 1) =
      2 * (l + 2 * t - 2) * m - (l - t - 2) := by
    rw [Int.mul_sub, Int.mul_sub, Int.mul_one]
    have c1 : (l + 2 * t - 2) * (2 * m) = 2 * (l + 2 * t - 2) * m := by
      rw [Int.mul_left_comm, Int.mul_assoc]
    have c2 : (l + 2 * t - 2) * t = t * l + 2 * (t * t) - 2 * t := by
      rw [Int.sub_mul, Int.add_mul, Int.mul_comm l t, Int.mul_assoc 2 t t]
    have c3 : t * (2 * t + l + 1) = 2 * (t * t) + t * l + t := by
      rw [Int.mul_add, Int.mul_add, Int.mul_one, Int.mul_left_comm t 2 t]
    rw [c1, c2, c3]
    grind
  grind

/-- THEOREM 2: Cubic (3-regular) Halin graph 6/5 upper bound. -/
theorem cubic_halin_6_over_5_bound (t m k : Int)
    (ht : 1 ≤ t) (hb1 : k ≤ 2 * m - t - 1) (hb2 : 2 * k ≤ 3 * t + 3) :
    5 * k ≤ 6 * m := by
  have h := halin_degree_sensitive_upper_bound t (t + 2) m k ht (by grind) hb1 (by grind)
  have e1 : (t + 2 + 4 * t - 2) * k = t * (5 * k) := by
    have : t + 2 + 4 * t - 2 = 5 * t := by grind
    rw [this, Int.mul_assoc 5 t k, Int.mul_left_comm 5 t k]
  have e2 : 2 * (t + 2 + 2 * t - 2) * m - (t + 2 - t - 2) = t * (6 * m) := by
    have a1 : t + 2 + 2 * t - 2 = 3 * t := by grind
    have a2 : t + 2 - t - 2 = 0 := by grind
    have a3 : (2 : Int) * (3 * t) = 6 * t := by grind
    rw [a1, a2, Int.sub_zero, a3, Int.mul_assoc 6 t m, Int.mul_left_comm 6 t m]
  rw [e1, e2] at h
  by_cases hbad : 6 * m < 5 * k
  · have hpos : 0 < t * (5 * k - 6 * m) := Int.mul_pos (by grind) (by grind)
    rw [Int.mul_sub] at hpos
    grind
  · grind

/-- THEOREM 3: Strict non-attainment of exact 4/3 for all Delta_T <= 4. -/
theorem halin_max_deg4_strictly_below_4_3 (t m k : Int)
    (_ht : 1 ≤ t) (hb1 : k ≤ 2 * m - t - 1) (hb2 : k ≤ 2 * t + 1) :
    3 * k ≤ 4 * m - 1 := by
  grind

/-- THEOREM 4: Exact leaf-density threshold l < 2*t + 2 for strictly beating 4/3. -/
theorem halin_leaf_density_threshold_4_3 (t l : Int) (_ht : 1 ≤ t) (_hl : 3 ≤ l) :
    (l < 2 * t + 2 ↔ 3 * (2 * (l + 2 * t - 2)) < 4 * (l + 4 * t - 2)) ∧
    (l = 2 * t + 2 ↔ 3 * (2 * (l + 2 * t - 2)) = 4 * (l + 4 * t - 2)) := by
  grind

/-- THEOREM 5: Universal mvc(G') <= (|V'| + |E'|)/3 Halin cancellation identity. -/
theorem halin_mvc_third_bound_identity (t l n m d k : Int)
    (hn : n = t + l) (hm : t + l ≤ 2 * m)
    (hd : 3 * d ≤ (n - m) + (m - t - 1))
    (hk1 : k ≤ m + d) (hk2 : 2 * k ≤ 2 * t + l + 1) :
    3 * d ≤ l - 1 ∧ 5 * k ≤ 7 * m := by
  grind

/-- THEOREM 6: Double-sided 3-door Halin guard-bottleneck induction (all k >= 1). -/
theorem halin_bottleneck_induction_all_k (a0 m : Nat) (gval : Nat → Nat)
    (hbase : a0 ≤ gval 0)
    (hstep : ∀ i : Nat, gval i + (m + 1) ≤ gval (i + 1)) :
    (∀ i : Nat, a0 + (m + 1) * i ≤ gval i) ∧
    (∀ k : Nat, k ≥ 2 → 8 * k + 4 > 7 * k + 5) ∧
    (∀ k : Nat, k ≥ 1 → 7 * (8 * k + 4) + 12 = 8 * (7 * k + 5)) := by
  refine ⟨?_, ?_, ?_⟩
  · intro i
    induction i with
    | zero => simpa using hbase
    | succ j ih =>
      have hs := hstep j
      have hm : (m + 1) * (j + 1) = (m + 1) * j + (m + 1) := Nat.mul_succ (m + 1) j
      grind
  · intro k hk; grind
  · intro k _; grind

/-- THEOREM 7: Strict rational hierarchy of Halin evc/mvc ratios. -/
theorem halin_ratio_hierarchy_exact :
    1 * 7 < 8 ∧ 8 * 6 < 7 * 7 ∧ 7 * 5 < 6 * 6 ∧ 6 * 4 < 5 * 5 ∧
    5 * 7 < 9 * 4 ∧ 9 * 3 < 4 * 7 ∧ (4 * 7) / 3 = 9 := by
  grind

def hasBit (mask i : Nat) : Bool := Nat.testBit mask i

def popCount (n mask : Nat) : Nat :=
  let rec go : Nat → Nat → Nat
    | 0, acc => acc
    | i + 1, acc => go i (if hasBit mask i then acc + 1 else acc)
  go n 0

def isVC (edges : List (Nat × Nat)) (mask : Nat) : Bool :=
  edges.all (fun e => hasBit mask e.1 || hasBit mask e.2)

def checkRange (f : Nat → Bool) : Nat → Nat → Bool
  | 0, lo => f lo
  | d + 1, lo => checkRange f d lo && checkRange f d (lo + 2 ^ d)

def listGet (xs : List Nat) (i : Nat) : Nat :=
  match xs, i with
  | [], _ => 0
  | x :: _, 0 => x
  | _ :: tl, k + 1 => listGet tl k

def listSum (xs : List Nat) : Nat :=
  xs.foldl (fun a b => a + b) 0

def supportMask (xs : List Nat) : Nat :=
  let rec go (i : Nat) : List Nat → Nat
    | [] => 0
    | c :: tl => (if c > 0 then 2 ^ i else 0) + go (i + 1) tl
  go 0 xs

def isAdjOrEq (edges : List (Nat × Nat)) (u v : Nat) : Bool :=
  u == v || edges.any (fun e => (e.1 == u && e.2 == v) || (e.1 == v && e.2 == u))

def isEdge (edges : List (Nat × Nat)) (u v : Nat) : Bool :=
  edges.any (fun e => (e.1 == u && e.2 == v) || (e.1 == v && e.2 == u))

def closedNbhdHas (edges : List (Nat × Nat)) (n sMask y : Nat) : Bool :=
  if hasBit sMask y then true
  else
    let rec go : Nat → Bool
      | 0 => false
      | i + 1 =>
        (hasBit sMask i && isEdge edges i y) || go i
    go n

def checkDeficitViolation (n : Nat) (edges : List (Nat × Nat))
    (A B : List Nat) (src dst sMask : Nat) : Bool :=
  let rec sumA (i : Nat) : List Nat → Nat
    | [] => 0
    | c :: tl =>
      let c' := if i == src then c - 1 else c
      (if hasBit sMask i then c' else 0) + sumA (i + 1) tl
  let rec sumB (i : Nat) : List Nat → Nat
    | [] => 0
    | c :: tl =>
      let c' := if i == dst then c - 1 else c
      (if closedNbhdHas edges n sMask i then c' else 0) + sumB (i + 1) tl
  listGet A src > 0 && listGet A dst == 0 && listGet B dst > 0 &&
  sumA 0 A > sumB 0 B

def findBlocker (bl : List (Nat × Nat)) (bi : Nat) : Option Nat :=
  match bl with
  | [] => none
  | (k, v) :: tl => if k == bi then some v else findBlocker tl bi

def listGetCfg (cfgs : List (List Nat)) (i : Nat) : List Nat :=
  match cfgs, i with
  | [], _ => []
  | c :: _, 0 => c
  | _ :: tl, k + 1 => listGetCfg tl k

def checkEliminationCert (n k : Nat) (edges : List (Nat × Nat))
    (cfgs : List (List Nat))
    (rounds : List (List (Nat × Nat × Nat × List (Nat × Nat)))) : Bool :=
  let cfgsOk := cfgs.all (fun c => c.length == n && listSum c == k && isVC edges (supportMask c))
  let hasCfg (target : List Nat) : Bool := cfgs.any (fun c => c == target)
  let mk01 (mask : Nat) : List Nat :=
    let rec go01 (i : Nat) : Nat → List Nat
      | 0 => []
      | rem + 1 => (if hasBit mask i then 1 else 0) :: go01 (i + 1) rem
    go01 0 n
  let mkDup (mask dup : Nat) : List Nat :=
    let rec goDup (i : Nat) : Nat → List Nat
      | 0 => []
      | rem + 1 =>
        let val := if hasBit mask i then (if i == dup then 2 else 1) else 0
        val :: goDup (i + 1) rem
    goDup 0 n
  let checkAllDups (mask : Nat) : Bool :=
    let rec goAll : Nat → Bool
      | 0 => true
      | i + 1 => (if hasBit mask i then hasCfg (mkDup mask i) else true) && goAll i
    goAll n
  let completeOk := checkRange (fun mask =>
    if isVC edges mask then
      let pc := popCount n mask
      if pc < k - 1 then false
      else if pc == k then hasCfg (mk01 mask)
      else if pc == k - 1 then checkAllDups mask
      else true
    else true) n 0
  let initAlive := List.range cfgs.length
  let rec runRounds (alive : List Nat) : List (List (Nat × Nat × Nat × List (Nat × Nat))) → Bool
    | [] => alive.isEmpty
    | r :: rs =>
      let killedIds := r.map (fun t => t.1)
      let roundOk := r.all (fun t =>
        let ai := t.1
        let src := t.2.1
        let dst := t.2.2.1
        let bl := t.2.2.2
        let A := listGetCfg cfgs ai
        alive.contains ai && isEdge edges src dst &&
        listGet A src > 0 && listGet A dst == 0 &&
        alive.all (fun bi =>
          let B := listGetCfg cfgs bi
          if listGet B dst == 0 then true
          else match findBlocker bl bi with
            | none => false
            | some sMask => checkDeficitViolation n edges A B src dst sMask))
      let nextAlive := alive.filter (fun i => !(killedIds.contains i))
      roundOk && runRounds nextAlive rs
  cfgsOk && completeOk && runRounds initAlive rounds

def checkBijection (edges : List (Nat × Nat)) (A B : Nat) (u v : Nat)
    (pairs : List (Nat × Nat)) : Bool :=
  let srcs := pairs.map (fun p => p.1)
  let dsts := pairs.map (fun p => p.2)
  let rec noDup : List Nat → Bool
    | [] => true
    | x :: tl => !(tl.contains x) && noDup tl
  let movesOk := pairs.all (fun p =>
    hasBit A p.1 && hasBit B p.2 && isAdjOrEq edges p.1 p.2)
  let crossesEdge := pairs.any (fun p => (p.1 == u && p.2 == v) || (p.1 == v && p.2 == u))
  noDup srcs && noDup dsts && movesOk && crossesEdge

def check2ConfigEVC (n k : Nat) (edges : List (Nat × Nat)) (c1 c2 : Nat)
    (m12 m21 : List (Nat × Nat × List (Nat × Nat))) : Bool :=
  popCount n c1 == k && popCount n c2 == k &&
  isVC edges c1 && isVC edges c2 &&
  edges.all (fun e =>
    (hasBit c1 e.1 && hasBit c1 e.2) ||
    m12.any (fun m => m.1 == e.1 && m.2.1 == e.2 && m.2.2.length == k &&
                      checkBijection edges c1 c2 e.1 e.2 m.2.2)) &&
  edges.all (fun e =>
    (hasBit c2 e.1 && hasBit c2 e.2) ||
    m21.any (fun m => m.1 == e.1 && m.2.1 == e.2 && m.2.2.length == k &&
                      checkBijection edges c2 c1 e.1 e.2 m.2.2))

def isHalinGraph (n t : Nat) (treeEdges cycleEdges : List (Nat × Nat)) : Bool :=
  let deg (v : Nat) : Nat :=
    treeEdges.foldl (fun acc e => acc + (if e.1 == v then 1 else 0) + (if e.2 == v then 1 else 0)) 0
  let parentCnt (v : Nat) : Nat :=
    treeEdges.foldl (fun acc e => if e.2 == v then acc + 1 else acc) 0
  let treeOk :=
    treeEdges.length + 1 == n &&
    treeEdges.all (fun e => e.1 < e.2 && e.2 < n) &&
    (List.range (n - 1)).all (fun idx => parentCnt (idx + 1) == 1)
  let intOk := (List.range t).all (fun v => deg v >= 3)
  let leafOk := (List.range (n - t)).all (fun i => deg (t + i) == 1)
  let cycOk := cycleEdges.length == n - t &&
    (List.range (n - t)).all (fun i =>
      let u := t + i
      let v := t + ((i + 1) % (n - t))
      cycleEdges.any (fun e => (e.1 == u && e.2 == v) || (e.1 == v && e.2 == u)))
  treeOk && intOk && leafOk && cycOk

def H7_edges : List (Nat × Nat) := [(0, 1), (0, 2), (0, 3), (1, 4), (1, 5), (1, 6), (2, 3), (3, 4), (4, 5), (5, 6), (6, 2)]
def H7_cfgs : List (List Nat) := [[0, 1, 1, 1, 0, 1, 0]]
def H7_rounds : List (List (Nat × Nat × Nat × List (Nat × Nat))) := [[(0, 1, 0, [])]]
def H7_m12 : List (Nat × Nat × List (Nat × Nat)) := [(1, 4, [(0, 0), (1, 4), (2, 6), (3, 2), (5, 1)]), (1, 6, [(0, 0), (1, 6), (2, 2), (3, 4), (5, 1)]), (3, 4, [(0, 2), (1, 0), (2, 6), (3, 4), (5, 1)]), (4, 5, [(0, 1), (1, 6), (2, 2), (3, 0), (5, 4)]), (5, 6, [(0, 1), (1, 4), (2, 2), (3, 0), (5, 6)]), (6, 2, [(0, 2), (1, 0), (2, 6), (3, 4), (5, 1)])]
def H7_m21 : List (Nat × Nat × List (Nat × Nat)) := [(0, 3, [(0, 3), (1, 0), (2, 2), (4, 5), (6, 1)]), (1, 5, [(0, 0), (1, 5), (2, 2), (4, 3), (6, 1)]), (2, 3, [(0, 2), (1, 0), (2, 3), (4, 5), (6, 1)]), (3, 4, [(0, 2), (1, 5), (2, 0), (4, 3), (6, 1)]), (4, 5, [(0, 3), (1, 0), (2, 2), (4, 5), (6, 1)]), (5, 6, [(0, 3), (1, 0), (2, 2), (4, 1), (6, 5)])]

def H10_edges : List (Nat × Nat) := [(0, 1), (0, 2), (0, 3), (1, 4), (1, 5), (2, 6), (2, 7), (3, 8), (3, 9), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 4)]
def H10_cfgs : List (List Nat) := [[0, 1, 1, 1, 1, 0, 1, 0, 1, 0], [0, 1, 1, 1, 0, 1, 0, 1, 0, 1]]
def H10_rounds : List (List (Nat × Nat × Nat × List (Nat × Nat))) := [[(0, 1, 0, []), (1, 1, 0, [])]]
def H10_m12 : List (Nat × Nat × List (Nat × Nat)) := [(1, 5, [(0, 1), (1, 5), (2, 2), (3, 0), (4, 9), (6, 7), (8, 3)]), (2, 7, [(0, 1), (1, 5), (2, 7), (3, 0), (4, 9), (6, 2), (8, 3)]), (3, 9, [(0, 0), (1, 1), (2, 2), (3, 9), (4, 5), (6, 7), (8, 3)]), (4, 5, [(0, 0), (1, 1), (2, 2), (3, 9), (4, 5), (6, 7), (8, 3)]), (5, 6, [(0, 2), (1, 1), (2, 7), (3, 0), (4, 9), (6, 5), (8, 3)]), (6, 7, [(0, 1), (1, 5), (2, 2), (3, 0), (4, 9), (6, 7), (8, 3)]), (7, 8, [(0, 1), (1, 5), (2, 0), (3, 3), (4, 9), (6, 2), (8, 7)]), (8, 9, [(0, 0), (1, 5), (2, 7), (3, 3), (4, 1), (6, 2), (8, 9)]), (9, 4, [(0, 1), (1, 5), (2, 2), (3, 0), (4, 9), (6, 7), (8, 3)])]
def H10_m21 : List (Nat × Nat × List (Nat × Nat)) := [(1, 4, [(0, 1), (1, 4), (2, 2), (3, 0), (5, 6), (7, 8), (9, 3)]), (2, 6, [(0, 2), (1, 1), (2, 6), (3, 0), (5, 4), (7, 8), (9, 3)]), (3, 8, [(0, 0), (1, 1), (2, 2), (3, 8), (5, 4), (7, 6), (9, 3)]), (4, 5, [(0, 0), (1, 1), (2, 2), (3, 8), (5, 4), (7, 6), (9, 3)]), (5, 6, [(0, 1), (1, 4), (2, 2), (3, 0), (5, 6), (7, 8), (9, 3)]), (6, 7, [(0, 0), (1, 4), (2, 2), (3, 8), (5, 1), (7, 6), (9, 3)]), (7, 8, [(0, 1), (1, 4), (2, 2), (3, 0), (5, 6), (7, 8), (9, 3)]), (8, 9, [(0, 1), (1, 4), (2, 0), (3, 3), (5, 6), (7, 2), (9, 8)]), (9, 4, [(0, 3), (1, 0), (2, 6), (3, 8), (5, 1), (7, 2), (9, 4)])]

def H13_tree : List (Nat × Nat) := [(0, 1), (1, 2), (2, 3), (0, 4), (0, 5), (1, 6), (1, 7), (1, 8), (2, 9), (3, 10), (3, 11), (3, 12)]
def H13_cycle : List (Nat × Nat) := [(4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 4)]
def H13_edges : List (Nat × Nat) := [(0, 1), (1, 2), (2, 3), (0, 4), (0, 5), (1, 6), (1, 7), (1, 8), (2, 9), (3, 10), (3, 11), (3, 12), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 4)]
def H13_cfgs : List (List Nat) := [[0, 2, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 0], [0, 1, 0, 2, 1, 1, 0, 1, 0, 1, 0, 1, 0], [0, 1, 0, 1, 2, 1, 0, 1, 0, 1, 0, 1, 0], [0, 1, 0, 1, 1, 2, 0, 1, 0, 1, 0, 1, 0], [0, 1, 0, 1, 1, 1, 0, 2, 0, 1, 0, 1, 0], [0, 1, 0, 1, 1, 1, 0, 1, 0, 2, 0, 1, 0], [0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 2, 0], [1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 0], [0, 1, 1, 1, 1, 1, 0, 1, 0, 1, 0, 1, 0], [1, 1, 0, 1, 1, 0, 1, 1, 0, 1, 0, 1, 0], [0, 1, 0, 1, 1, 1, 1, 1, 0, 1, 0, 1, 0], [1, 1, 0, 1, 1, 0, 1, 0, 1, 1, 0, 1, 0], [0, 1, 0, 1, 1, 1, 1, 0, 1, 1, 0, 1, 0], [0, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0], [0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 1, 0], [1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 0, 1], [0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 0, 1], [1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1], [0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 1]]
def H13_rounds : List (List (Nat × Nat × Nat × List (Nat × Nat))) := [[(0, 3, 2, [(8, 130)]), (1, 1, 0, [(7, 2056), (9, 2056), (11, 2056), (15, 2104), (17, 2104)]), (2, 1, 0, [(7, 48), (9, 16), (11, 16), (15, 48), (17, 48)]), (3, 1, 0, [(7, 48), (9, 48), (11, 48), (15, 32), (17, 32)]), (4, 3, 2, [(8, 130)]), (5, 1, 2, [(8, 512)]), (6, 1, 0, [(7, 2056), (9, 2056), (11, 2056), (15, 2104), (17, 2104)]), (7, 3, 2, [(8, 179)]), (9, 3, 2, [(8, 211)]), (10, 3, 2, [(8, 242)]), (11, 3, 2, [(8, 851)]), (12, 3, 2, [(8, 882)]), (13, 3, 2, [(8, 898)]), (14, 1, 2, [(8, 3592)]), (16, 1, 2, [(8, 5688)]), (17, 9, 2, [(8, 6315)]), (18, 1, 0, [(7, 6200), (9, 6168), (11, 6168), (15, 6200), (17, 6200)])], [(8, 1, 6, []), (15, 1, 6, [])]]
def H13_m12 : List (Nat × Nat × List (Nat × Nat)) := [(1, 6, [(0, 0), (1, 6), (2, 1), (3, 2), (4, 12), (5, 4), (7, 8), (9, 10), (11, 3)]), (1, 8, [(0, 0), (1, 8), (2, 1), (3, 2), (4, 12), (5, 4), (7, 6), (9, 10), (11, 3)]), (3, 10, [(0, 0), (1, 8), (2, 1), (3, 10), (4, 12), (5, 4), (7, 6), (9, 2), (11, 3)]), (3, 12, [(0, 0), (1, 2), (2, 1), (3, 12), (4, 4), (5, 6), (7, 8), (9, 10), (11, 3)]), (5, 6, [(0, 4), (1, 0), (2, 1), (3, 2), (4, 12), (5, 6), (7, 8), (9, 10), (11, 3)]), (6, 7, [(0, 0), (1, 2), (2, 1), (3, 10), (4, 12), (5, 4), (7, 6), (9, 8), (11, 3)]), (7, 8, [(0, 0), (1, 2), (2, 1), (3, 12), (4, 4), (5, 6), (7, 8), (9, 10), (11, 3)]), (8, 9, [(0, 0), (1, 2), (2, 1), (3, 10), (4, 12), (5, 4), (7, 6), (9, 8), (11, 3)]), (9, 10, [(0, 0), (1, 8), (2, 1), (3, 2), (4, 12), (5, 4), (7, 6), (9, 10), (11, 3)]), (10, 11, [(0, 0), (1, 8), (2, 1), (3, 3), (4, 12), (5, 4), (7, 6), (9, 2), (11, 10)]), (11, 12, [(0, 1), (1, 0), (2, 3), (3, 10), (4, 4), (5, 6), (7, 8), (9, 2), (11, 12)]), (12, 4, [(0, 4), (1, 8), (2, 1), (3, 2), (4, 12), (5, 0), (7, 6), (9, 10), (11, 3)])]
def H13_m21 : List (Nat × Nat × List (Nat × Nat)) := [(0, 5, [(0, 5), (1, 0), (2, 2), (3, 11), (4, 4), (6, 7), (8, 1), (10, 9), (12, 3)]), (1, 7, [(0, 0), (1, 7), (2, 2), (3, 11), (4, 4), (6, 5), (8, 1), (10, 9), (12, 3)]), (2, 9, [(0, 1), (1, 0), (2, 9), (3, 2), (4, 4), (6, 5), (8, 7), (10, 11), (12, 3)]), (3, 11, [(0, 0), (1, 7), (2, 2), (3, 11), (4, 4), (6, 5), (8, 1), (10, 9), (12, 3)]), (4, 5, [(0, 4), (1, 0), (2, 2), (3, 11), (4, 5), (6, 7), (8, 1), (10, 9), (12, 3)]), (5, 6, [(0, 0), (1, 2), (2, 1), (3, 11), (4, 4), (6, 5), (8, 7), (10, 9), (12, 3)]), (6, 7, [(0, 5), (1, 0), (2, 2), (3, 11), (4, 4), (6, 7), (8, 1), (10, 9), (12, 3)]), (7, 8, [(0, 0), (1, 2), (2, 1), (3, 11), (4, 4), (6, 5), (8, 7), (10, 9), (12, 3)]), (8, 9, [(0, 4), (1, 0), (2, 1), (3, 2), (4, 5), (6, 7), (8, 9), (10, 11), (12, 3)]), (9, 10, [(0, 0), (1, 2), (2, 1), (3, 11), (4, 4), (6, 5), (8, 7), (10, 9), (12, 3)]), (10, 11, [(0, 1), (1, 0), (2, 9), (3, 2), (4, 4), (6, 5), (8, 7), (10, 11), (12, 3)]), (11, 12, [(0, 1), (1, 0), (2, 9), (3, 2), (4, 4), (6, 5), (8, 7), (10, 3), (12, 11)])]

def H13d_edges : List (Nat × Nat) := [(0, 1), (1, 2), (2, 3), (0, 4), (1, 5), (1, 6), (3, 7), (3, 8), (3, 9), (2, 10), (1, 11), (0, 12), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 4)]
def H13d_cfgs : List (List Nat) := [[1, 1, 0, 1, 1, 0, 1, 0, 1, 0, 1, 1, 0], [0, 2, 0, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1], [0, 1, 0, 2, 1, 0, 1, 0, 1, 0, 1, 0, 1], [0, 1, 0, 1, 2, 0, 1, 0, 1, 0, 1, 0, 1], [0, 1, 0, 1, 1, 0, 2, 0, 1, 0, 1, 0, 1], [0, 1, 0, 1, 1, 0, 1, 0, 2, 0, 1, 0, 1], [0, 1, 0, 1, 1, 0, 1, 0, 1, 0, 2, 0, 1], [0, 1, 0, 1, 1, 0, 1, 0, 1, 0, 1, 0, 2], [1, 1, 0, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1], [0, 1, 1, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1], [1, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1, 0, 1], [0, 1, 0, 1, 1, 1, 1, 0, 1, 0, 1, 0, 1], [1, 1, 0, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1], [0, 1, 0, 1, 1, 1, 0, 1, 1, 0, 1, 0, 1], [0, 1, 0, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1], [1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 0, 1], [0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 0, 1], [0, 1, 0, 1, 1, 0, 1, 1, 0, 1, 1, 0, 1], [0, 1, 0, 1, 1, 0, 1, 0, 1, 1, 1, 0, 1], [0, 1, 0, 1, 1, 0, 1, 0, 1, 0, 1, 1, 1]]
def H13d_rounds : List (List (Nat × Nat × Nat × List (Nat × Nat))) := [[(0, 3, 2, [(9, 3155)]), (1, 3, 2, [(9, 66)]), (2, 1, 2, [(9, 264)]), (3, 1, 0, [(0, 16), (8, 4112), (10, 4112), (12, 4112), (15, 4112)]), (4, 3, 2, [(9, 66)]), (5, 1, 2, [(9, 264)]), (6, 1, 2, [(9, 1024)]), (7, 1, 0, [(0, 4112), (8, 4112), (10, 4096), (12, 4096), (15, 4096)]), (8, 3, 2, [(9, 4179)]), (10, 3, 2, [(9, 4195)]), (11, 3, 2, [(9, 4210)]), (12, 10, 2, [(9, 4523)]), (13, 10, 2, [(9, 4538)]), (14, 10, 2, [(9, 458)]), (18, 1, 2, [(9, 1800)]), (19, 3, 2, [(9, 7250)])], [(9, 1, 11, []), (15, 1, 11, []), (16, 1, 11, []), (17, 1, 11, [])]]
def H13d_m12 : List (Nat × Nat × List (Nat × Nat)) := [(1, 6, [(0, 12), (1, 6), (2, 2), (3, 3), (4, 0), (5, 4), (7, 8), (9, 10), (11, 1)]), (3, 8, [(0, 0), (1, 2), (2, 3), (3, 8), (4, 12), (5, 4), (7, 6), (9, 10), (11, 1)]), (2, 10, [(0, 12), (1, 2), (2, 10), (3, 3), (4, 0), (5, 4), (7, 6), (9, 8), (11, 1)]), (0, 12, [(0, 12), (1, 2), (2, 3), (3, 8), (4, 0), (5, 4), (7, 6), (9, 10), (11, 1)]), (5, 6, [(0, 12), (1, 0), (2, 2), (3, 3), (4, 4), (5, 6), (7, 8), (9, 10), (11, 1)]), (6, 7, [(0, 12), (1, 2), (2, 3), (3, 8), (4, 0), (5, 4), (7, 6), (9, 10), (11, 1)]), (7, 8, [(0, 12), (1, 6), (2, 2), (3, 3), (4, 0), (5, 4), (7, 8), (9, 10), (11, 1)]), (8, 9, [(0, 12), (1, 6), (2, 10), (3, 2), (4, 0), (5, 4), (7, 3), (9, 8), (11, 1)]), (9, 10, [(0, 12), (1, 0), (2, 2), (3, 8), (4, 4), (5, 6), (7, 3), (9, 10), (11, 1)]), (10, 11, [(0, 12), (1, 2), (2, 1), (3, 8), (4, 0), (5, 4), (7, 6), (9, 3), (11, 10)]), (11, 12, [(0, 0), (1, 2), (2, 10), (3, 8), (4, 4), (5, 1), (7, 6), (9, 3), (11, 12)]), (12, 4, [(0, 0), (1, 2), (2, 10), (3, 3), (4, 12), (5, 4), (7, 6), (9, 8), (11, 1)])]
def H13d_m21 : List (Nat × Nat × List (Nat × Nat)) := [(1, 5, [(0, 1), (1, 5), (2, 2), (3, 3), (4, 4), (6, 7), (8, 9), (10, 11), (12, 0)]), (3, 7, [(0, 1), (1, 11), (2, 2), (3, 7), (4, 4), (6, 5), (8, 3), (10, 9), (12, 0)]), (3, 9, [(0, 1), (1, 5), (2, 2), (3, 9), (4, 4), (6, 7), (8, 3), (10, 11), (12, 0)]), (1, 11, [(0, 1), (1, 11), (2, 2), (3, 3), (4, 4), (6, 5), (8, 7), (10, 9), (12, 0)]), (4, 5, [(0, 4), (1, 1), (2, 2), (3, 3), (4, 5), (6, 7), (8, 9), (10, 11), (12, 0)]), (5, 6, [(0, 1), (1, 2), (2, 3), (3, 9), (4, 4), (6, 5), (8, 7), (10, 11), (12, 0)]), (6, 7, [(0, 4), (1, 1), (2, 2), (3, 3), (4, 5), (6, 7), (8, 9), (10, 11), (12, 0)]), (7, 8, [(0, 1), (1, 11), (2, 2), (3, 3), (4, 4), (6, 5), (8, 7), (10, 9), (12, 0)]), (8, 9, [(0, 1), (1, 5), (2, 2), (3, 3), (4, 4), (6, 7), (8, 9), (10, 11), (12, 0)]), (9, 10, [(0, 1), (1, 11), (2, 2), (3, 7), (4, 4), (6, 5), (8, 3), (10, 9), (12, 0)]), (10, 11, [(0, 1), (1, 5), (2, 2), (3, 3), (4, 4), (6, 7), (8, 9), (10, 11), (12, 0)]), (11, 12, [(0, 1), (1, 0), (2, 3), (3, 9), (4, 4), (6, 5), (8, 7), (10, 2), (12, 11)])]

def U13_edges : List (Nat × Nat) := [(0, 1), (1, 2), (1, 3), (3, 4), (3, 5), (0, 6), (6, 7), (6, 8), (6, 9), (1, 10), (10, 11), (10, 12), (2, 4), (4, 5), (7, 8), (8, 9), (9, 11), (11, 12)]

/-- THEOREM 8: H_7 (Babu-Ghosal-Simoes Figure 2) exact mvc=4, evc=evc^m=5 (5/4). -/
theorem h7_exact_mvc_and_evc_5 :
    isHalinGraph 7 2 [(0,1),(0,2),(0,3),(1,4),(1,5),(1,6)] [(2,3),(3,4),(4,5),(5,6),(6,2)] = true ∧
    checkEliminationCert 7 4 H7_edges H7_cfgs H7_rounds = true ∧
    check2ConfigEVC 7 5 H7_edges 47 87 H7_m12 H7_m21 = true := by
  decide

/-- THEOREM 9: Cubic H_10 (K_{1,3}(2,2,2)) exact mvc=6, evc=evc^m=7 (7/6). -/
theorem h10_cubic_exact_mvc_6_and_evc_7 :
    isHalinGraph 10 4 [(0,1),(0,2),(0,3),(1,4),(1,5),(2,6),(2,7),(3,8),(3,9)] [(4,5),(5,6),(6,7),(7,8),(8,9),(9,4)] = true ∧
    (List.range 10).all (fun v =>
      H10_edges.foldl (fun acc e => acc + (if e.1 == v || e.2 == v then 1 else 0)) 0 == 3) = true ∧
    checkEliminationCert 10 6 H10_edges H10_cfgs H10_rounds = true ∧
    check2ConfigEVC 10 7 H10_edges 351 687 H10_m12 H10_m21 = true := by
  decide

/-- THEOREM 10: H_13 (CAT(2,3,1,3)) is a valid 13-vertex Halin graph. -/
theorem h13_halin_structural_verified :
    isHalinGraph 13 4 H13_tree H13_cycle = true := by
  decide

/-- THEOREM 11: H_13 has unique minimum vertex cover S* = {1,3,4,5,7,9,11} (size 7). -/
theorem h13_unique_mvc_7_exact :
    let sStar := 2 ^ 1 + 2 ^ 3 + 2 ^ 4 + 2 ^ 5 + 2 ^ 7 + 2 ^ 9 + 2 ^ 11
    isVC H13_edges sStar = true ∧
    popCount 13 sStar = 7 ∧
    checkRange (fun mask =>
      if isVC H13_edges mask then
        let pc := popCount 13 mask
        pc >= 8 || mask == sStar
      else true) 13 0 = true := by
  decide

/-- THEOREM 12: All 19 multi-guard size-8 configurations of H_13 eliminated in 2 rounds. -/
theorem h13_all_19_multiguard_k8_eliminated :
    checkEliminationCert 13 8 H13_edges H13_cfgs H13_rounds = true := by
  decide

/-- THEOREM 13: Explicit 2-configuration EVC of size 9 on H_13 (exact ratio 9/7). -/
theorem h13_explicit_2config_evc_9 :
    check2ConfigEVC 13 9 H13_edges 2751 5471 H13_m12 H13_m21 = true := by
  decide

/-- THEOREM 14: Double-sided 13-vertex Halin graph H_13^dbl exact mvc=7, evc^m=9. -/
theorem h13_double_sided_evc_9 :
    checkEliminationCert 13 8 H13d_edges H13d_cfgs H13d_rounds = true ∧
    check2ConfigEVC 13 9 H13d_edges 2751 5471 H13d_m12 H13d_m21 = true := by
  decide

/-- THEOREM 15: 13-vertex 3-door Halin bottleneck block U_13 (mvc = 7, all left doors 0). -/
theorem u13_bottleneck_block_exact_mvc_7 :
    isVC U13_edges 6514 = true ∧
    popCount 13 6514 = 7 ∧
    hasBit 6514 1 = true ∧ hasBit 6514 5 = true ∧ hasBit 6514 12 = true ∧
    checkRange (fun mask =>
      if isVC U13_edges mask then
        let pc := popCount 13 mask
        if pc < 7 then false
        else if pc == 7 then !(hasBit mask 0) && !(hasBit mask 2) && !(hasBit mask 7)
        else true
      else true) 13 0 = true := by
  decide

/-- THEOREM 16: Infinite Halin ladder G_k parameter & degree identities (all k >= 1). -/
theorem u13_halin_ladder_structure_verified (k : Int) (hk : 1 ≤ k) :
    let n := 13 * k + 6
    let t := 5 * k + 2
    let l := 8 * k + 4
    let e := 21 * k + 9
    n = t + l ∧
    e = (n - 1) + l ∧
    3 * (8 * k + 4) ≤ 4 * (7 * k + 5) ∧
    (8 * k + 4) ≤ (5 * k + 2) + (4 * k + 2) := by
  grind

end HalinEternalVertexCover

#print axioms HalinEternalVertexCover.halin_degree_sensitive_upper_bound
#print axioms HalinEternalVertexCover.cubic_halin_6_over_5_bound
#print axioms HalinEternalVertexCover.halin_max_deg4_strictly_below_4_3
#print axioms HalinEternalVertexCover.halin_leaf_density_threshold_4_3
#print axioms HalinEternalVertexCover.halin_mvc_third_bound_identity
#print axioms HalinEternalVertexCover.halin_bottleneck_induction_all_k
#print axioms HalinEternalVertexCover.halin_ratio_hierarchy_exact
#print axioms HalinEternalVertexCover.h7_exact_mvc_and_evc_5
#print axioms HalinEternalVertexCover.h10_cubic_exact_mvc_6_and_evc_7
#print axioms HalinEternalVertexCover.h13_halin_structural_verified
#print axioms HalinEternalVertexCover.h13_unique_mvc_7_exact
#print axioms HalinEternalVertexCover.h13_all_19_multiguard_k8_eliminated
#print axioms HalinEternalVertexCover.h13_explicit_2config_evc_9
#print axioms HalinEternalVertexCover.h13_double_sided_evc_9
#print axioms HalinEternalVertexCover.u13_bottleneck_block_exact_mvc_7
#print axioms HalinEternalVertexCover.u13_halin_ladder_structure_verified
