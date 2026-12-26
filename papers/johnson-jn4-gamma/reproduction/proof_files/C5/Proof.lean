-- CLAIM: "C5" (WITNESS_VERIFIED): gamma(J(11,4)) <= 19 and gamma(J(12,4)) <= 26.
-- PROVES: The supplied lists contain 19 and 26 distinct valid four-sets,
-- respectively. Every vertex of each Johnson graph belongs to the corresponding
-- list or is adjacent to a vertex in it, giving the claimed upper bounds.
-- DOES NOT PROVE: Optimality of either bound or bounds for other values of n.

noncomputable section

namespace C5

set_option maxRecDepth 4096
set_option maxHeartbeats 2000000

def witness11 : List (List Nat) :=
  [
    [0, 1, 3, 5],
    [0, 1, 7, 10],
    [0, 2, 4, 6],
    [0, 2, 7, 8],
    [0, 3, 9, 10],
    [0, 4, 5, 8],
    [0, 6, 7, 9],
    [1, 2, 3, 7],
    [1, 2, 8, 9],
    [1, 4, 5, 10],
    [1, 4, 6, 9],
    [1, 6, 7, 8],
    [2, 3, 5, 9],
    [2, 4, 7, 10],
    [2, 5, 6, 10],
    [3, 4, 5, 7],
    [3, 4, 8, 9],
    [3, 6, 8, 10],
    [5, 7, 8, 9]
  ]

def witness12 : List (List Nat) :=
  [
    [7, 8, 10, 11],
    [3, 4, 9, 10],
    [2, 4, 6, 8],
    [2, 3, 5, 7],
    [0, 1, 8, 9],
    [1, 5, 6, 10],
    [1, 4, 7, 11],
    [0, 3, 6, 11],
    [0, 2, 7, 9],
    [1, 2, 10, 11],
    [3, 5, 8, 11],
    [1, 3, 7, 8],
    [6, 7, 9, 10],
    [1, 2, 5, 9],
    [0, 1, 3, 4],
    [0, 5, 6, 7],
    [0, 2, 8, 10],
    [4, 5, 8, 9],
    [3, 4, 6, 9],
    [1, 2, 6, 11],
    [0, 4, 7, 10],
    [0, 5, 9, 11],
    [4, 8, 10, 11],
    [3, 8, 9, 11],
    [2, 4, 5, 11],
    [0, 3, 6, 10]
  ]

-- For a < b, row a and column b - (a + 1) give zero-based witness indices
-- that can certify a triple whose two smallest elements are a and b.
def certificate11 : List (List (List Nat)) :=
  [
    [[0, 1], [2, 3], [0, 4], [2, 5], [5], [6], [1, 3, 6], [], [4]],
    [[7, 8], [0, 7], [9, 10], [9], [10, 11], [1, 11], [8], []],
    [[7, 12], [2, 13], [12, 14], [14], [3, 13], [8], []],
    [[15, 16], [12, 15], [17], [], [16, 17], [4]],
    [[5, 9, 15], [10], [13], [16], []],
    [[14], [18], [18], []],
    [[6, 11], [17], []],
    [[18], []],
    [[]]
  ]

def certificate12 : List (List (List Nat)) :=
  [
    [[4, 14], [8, 16], [7, 14, 25], [20], [15, 21], [7, 15, 25],
      [8, 20], [4, 16], [21], []],
    [[9, 13, 19], [11, 14], [6], [5, 13], [5, 19], [6, 11], [4], [], [9]],
    [[3], [2, 24], [3, 13, 24], [2, 19], [8], [16], [], [9]],
    [[1, 18], [3, 10], [7, 18, 25], [11], [10, 23], [1, 23], []],
    [[17, 24], [2, 18], [6, 20], [17, 22], [1], [22]],
    [[5, 15], [], [10, 17], [21], []],
    [[12], [], [12], []],
    [[0], [12], [0]],
    [[23], [0, 22]],
    [[]]
  ]

def validBlock (n : Nat) : List Nat → Bool
  | [a, b, c, d] =>
      decide (a < b) && decide (b < c) && decide (c < d) && decide (d < n)
  | _ => false

def distinctBlocks : List (List Nat) → Bool
  | [] => true
  | block :: rest => Bool.not (rest.contains block) && distinctBlocks rest

def thirdsInBlock (a b : Nat) : List Nat → List Nat
  | [p, q, r, s] =>
      if a == p && b == q then [r, s]
      else if (a == p || a == q) && b == r then [s]
      else []
  | _ => []

-- Each returned element comes from a witness block in which the pair
-- (a, b) was checked directly.
def certifiedThirds
    (witness : List (List Nat)) (certificate : List (List (List Nat)))
    (a b : Nat) : List Nat :=
  let row := (certificate[a]?).getD []
  let indices := (row[b - (a + 1)]?).getD []
  indices.flatMap fun i =>
    match witness[i]? with
    | some block => thirdsInBlock a b block
    | none => []

def rangeFrom (lo hi : Nat) : List Nat :=
  (List.range (hi - lo)).map fun offset => lo + offset

-- A certified triple (a, b, c) covers every extension by d. Otherwise
-- each d must form a certified triple with one of (a, b), (a, c), or (b, c).
def coversFrom
    (n : Nat) (witness : List (List Nat))
    (certificate : List (List (List Nat))) (a : Nat) : Bool :=
  (rangeFrom (a + 1) (n - 2)).all fun b =>
    let ab := certifiedThirds witness certificate a b
    (rangeFrom (b + 1) (n - 1)).all fun c =>
      if ab.contains c then true
      else
        let ac := certifiedThirds witness certificate a c
        let bc := certifiedThirds witness certificate b c
        (rangeFrom (c + 1) n).all fun d =>
          ab.contains d || ac.contains d || bc.contains d

def checkWitness
    (n k : Nat) (witness : List (List Nat))
    (certificate : List (List (List Nat))) : Bool :=
  (witness.length == k) &&
    witness.all (validBlock n) &&
    distinctBlocks witness &&
    (List.range (n - 3)).all (coversFrom n witness certificate)

theorem n11Verified : checkWitness 11 19 witness11 certificate11 = true := by
  decide +kernel

theorem n12Verified : checkWitness 12 26 witness12 certificate12 = true := by
  decide +kernel

-- Strictly increasing lists give one representative for each four-set.
def IsJohnsonVertex (n : Nat) (v : List Nat) : Prop :=
  ∃ a b c d : Nat, v = [a, b, c, d] ∧ a < b ∧ b < c ∧ c < d ∧ d < n

def oneElementDeletions : List Nat → List (List Nat)
  | [a, b, c, d] => [[a, b, c], [a, b, d], [a, c, d], [b, c, d]]
  | _ => []

-- On canonical vertices, a Johnson edge replaces one element. Deleting
-- the replaced element from each endpoint gives the same increasing triple.
def JohnsonAdjacent (u v : List Nat) : Prop :=
  u ≠ v ∧ ∃ triple, triple ∈ oneElementDeletions u ∧
    triple ∈ oneElementDeletions v

def JohnsonDominates (n : Nat) (witness : List (List Nat)) : Prop :=
  (∀ w, w ∈ witness → IsJohnsonVertex n w) ∧
  ∀ v, IsJohnsonVertex n v →
    ∃ w, w ∈ witness ∧ (v = w ∨ JohnsonAdjacent v w)

def JohnsonGammaLE (n k : Nat) : Prop :=
  ∃ witness : List (List Nat), witness.length ≤ k ∧ JohnsonDominates n witness

theorem validBlockSound {n : Nat} {block : List Nat}
    (h : validBlock n block = true) : IsJohnsonVertex n block := by
  rcases block with _ | ⟨a, _ | ⟨b, _ | ⟨c, _ | ⟨d, _ | ⟨e, rest⟩⟩⟩⟩⟩ <;>
    simp [validBlock, Bool.and_eq_true, and_assoc] at h
  exact ⟨a, b, c, d, rfl, h⟩

theorem allAt {α : Type} {xs : List α} {p : α → Bool} {x : α}
    (h : xs.all p = true) (hx : x ∈ xs) : p x = true := by
  induction xs with
  | nil => cases hx
  | cons y ys ih =>
    have hy : p y = true ∧ ys.all p = true := by
      simpa only [List.all_cons, Bool.and_eq_true] using h
    rcases List.mem_cons.mp hx with he | ht
    · subst x
      exact hy.1
    · exact ih hy.2 ht

theorem memOfContains {xs : List Nat} {x : Nat}
    (h : xs.contains x = true) : x ∈ xs := by
  first
  | exact List.contains_iff_mem.mp h
  | simpa using h

theorem memOfLookup {α : Type} {xs : List α} {i : Nat} {x : α}
    (h : xs[i]? = some x) : x ∈ xs := by
  first
  | exact List.mem_of_getElem? h
  | induction xs generalizing i with
    | nil => simp at h
    | cons y ys ih =>
      cases i with
      | zero =>
        have he : y = x := by simpa using h
        exact List.mem_cons.mpr (Or.inl he.symm)
      | succ i =>
        exact List.mem_cons.mpr (Or.inr (ih (i := i) (by simpa using h)))

theorem memRangeFrom {lo hi x : Nat} (hlo : lo ≤ x) (hhi : x < hi) :
    x ∈ rangeFrom lo hi := by
  have hle : lo ≤ hi := Nat.le_trans hlo (Nat.le_of_lt hhi)
  have hsum : x - lo + lo < hi - lo + lo := by
    simpa only [Nat.sub_add_cancel hlo, Nat.sub_add_cancel hle] using hhi
  unfold rangeFrom
  apply List.mem_map.mpr
  refine ⟨x - lo, List.mem_range.mpr (Nat.lt_of_add_lt_add_right hsum), ?_⟩
  exact (Nat.add_comm lo (x - lo)).trans (Nat.sub_add_cancel hlo)

theorem ltSubOfAddLt {x k n : Nat} (h : x + k < n) : x < n - k := by
  have hk : k ≤ n := Nat.le_trans (Nat.le_add_left k x) (Nat.le_of_lt h)
  have hsum : x + k < n - k + k := by
    simpa only [Nat.sub_add_cancel hk] using h
  exact Nat.lt_of_add_lt_add_right hsum

theorem thirdsInBlockSound {a b c : Nat} {block : List Nat}
    (h : c ∈ thirdsInBlock a b block) :
    [a, b, c] ∈ oneElementDeletions block := by
  rcases block with _ | ⟨p, _ | ⟨q, _ | ⟨r, _ | ⟨s, _ | ⟨t, rest⟩⟩⟩⟩⟩ <;>
    simp only [thirdsInBlock, List.not_mem_nil] at h
  by_cases hab : (a == p && b == q) = true
  · rw [if_pos hab] at h
    have hpq : a = p ∧ b = q := by
      simpa only [Bool.and_eq_true, beq_iff_eq] using hab
    have hcrs : c = r ∨ c = s := by
      simpa only [List.mem_cons, List.not_mem_nil, or_false] using h
    rcases hcrs with hc | hc <;>
      simp [oneElementDeletions, List.mem_cons, hpq.1, hpq.2, hc]
  · rw [if_neg hab] at h
    by_cases hab' : ((a == p || a == q) && b == r) = true
    · rw [if_pos hab'] at h
      have hpqr : (a = p ∨ a = q) ∧ b = r := by
        simpa only [Bool.and_eq_true, Bool.or_eq_true, beq_iff_eq] using hab'
      have hcs : c = s := by
        simpa only [List.mem_cons, List.not_mem_nil, or_false] using h
      rcases hpqr with ⟨ha, hb⟩
      rcases ha with ha | ha <;>
        simp [oneElementDeletions, List.mem_cons, ha, hb, hcs]
    · rw [if_neg hab'] at h
      cases h

theorem certifiedThirdsSound
    {witness : List (List Nat)} {certificate : List (List (List Nat))}
    {a b c : Nat} (h : c ∈ certifiedThirds witness certificate a b) :
    ∃ w, w ∈ witness ∧ [a, b, c] ∈ oneElementDeletions w := by
  unfold certifiedThirds at h
  obtain ⟨i, _, hi⟩ := List.mem_flatMap.mp h
  cases he : witness[i]? with
  | none => simp [he] at hi
  | some w =>
    refine ⟨w, memOfLookup he, thirdsInBlockSound ?_⟩
    simpa only [he] using hi

theorem coveredByTriple {witness : List (List Nat)} {v triple : List Nat}
    (hv : triple ∈ oneElementDeletions v)
    (hw : ∃ w, w ∈ witness ∧ triple ∈ oneElementDeletions w) :
    ∃ w, w ∈ witness ∧ (v = w ∨ JohnsonAdjacent v w) := by
  obtain ⟨w, hw, ht⟩ := hw
  refine ⟨w, hw, ?_⟩
  by_cases he : v = w
  · exact Or.inl he
  · exact Or.inr ⟨he, ⟨triple, hv, ht⟩⟩

theorem coversQuadruple
    {n a b c d : Nat} {witness : List (List Nat)}
    {certificate : List (List (List Nat))}
    (h : (List.range (n - 3)).all (coversFrom n witness certificate) = true)
    (hab : a < b) (hbc : b < c) (hcd : c < d) (hdn : d < n) :
    ∃ w, w ∈ witness ∧ ([a, b, c, d] = w ∨ JohnsonAdjacent [a, b, c, d] w) := by
  have hcn : c + 1 < n := Nat.lt_of_le_of_lt hcd hdn
  have hbn : b + 2 < n := Nat.lt_of_le_of_lt (Nat.succ_le_succ hbc) hcn
  have han : a + 3 < n :=
    Nat.lt_of_le_of_lt (Nat.succ_le_succ (Nat.succ_le_succ hab)) hbn
  have ha := allAt h (List.mem_range.mpr (ltSubOfAddLt han))
  unfold coversFrom at ha
  have hb := allAt ha (memRangeFrom (lo := a + 1) hab (ltSubOfAddLt hbn))
  have hc := allAt hb (memRangeFrom (lo := b + 1) hbc (ltSubOfAddLt hcn))
  by_cases ht : (certifiedThirds witness certificate a b).contains c = true
  · exact coveredByTriple (v := [a, b, c, d]) (triple := [a, b, c])
      (by simp [oneElementDeletions, List.mem_cons])
      (certifiedThirdsSound (memOfContains ht))
  · have hall : (rangeFrom (c + 1) n).all (fun x =>
        (certifiedThirds witness certificate a b).contains x ||
        (certifiedThirds witness certificate a c).contains x ||
        (certifiedThirds witness certificate b c).contains x) = true := by
      simpa only [if_neg ht] using hc
    have hd := allAt hall (memRangeFrom (lo := c + 1) hcd hdn)
    simp only [Bool.or_eq_true, or_assoc] at hd
    rcases hd with hd | hd | hd
    · exact coveredByTriple (v := [a, b, c, d]) (triple := [a, b, d])
        (by simp [oneElementDeletions, List.mem_cons])
        (certifiedThirdsSound (memOfContains hd))
    · exact coveredByTriple (v := [a, b, c, d]) (triple := [a, c, d])
        (by simp [oneElementDeletions, List.mem_cons])
        (certifiedThirdsSound (memOfContains hd))
    · exact coveredByTriple (v := [a, b, c, d]) (triple := [b, c, d])
        (by simp [oneElementDeletions, List.mem_cons])
        (certifiedThirdsSound (memOfContains hd))

theorem checkWitnessSound
    {n k : Nat} {witness : List (List Nat)} {certificate : List (List (List Nat))}
    (h : checkWitness n k witness certificate = true) :
    witness.length = k ∧ JohnsonDominates n witness := by
  simp only [checkWitness, Bool.and_eq_true, beq_iff_eq, and_assoc] at h
  obtain ⟨hlen, hvalid, _, hcovers⟩ := h
  refine ⟨hlen, ?_⟩
  constructor
  · intro w hw
    exact validBlockSound (allAt hvalid hw)
  · intro v hv
    obtain ⟨a, b, c, d, rfl, hab, hbc, hcd, hdn⟩ := hv
    exact coversQuadruple hcovers hab hbc hcd hdn

theorem gammaJ11_4_le_19 : JohnsonGammaLE 11 19 := by
  obtain ⟨hlen, hdom⟩ := checkWitnessSound n11Verified
  refine ⟨witness11, ?_, hdom⟩
  rw [hlen]
  exact Nat.le_refl _

theorem gammaJ12_4_le_26 : JohnsonGammaLE 12 26 := by
  obtain ⟨hlen, hdom⟩ := checkWitnessSound n12Verified
  refine ⟨witness12, ?_, hdom⟩
  rw [hlen]
  exact Nat.le_refl _

end C5

end

#print axioms C5.n11Verified
#print axioms C5.n12Verified
#print axioms C5.validBlockSound
#print axioms C5.allAt
#print axioms C5.memOfContains
#print axioms C5.memOfLookup
#print axioms C5.memRangeFrom
#print axioms C5.ltSubOfAddLt
#print axioms C5.thirdsInBlockSound
#print axioms C5.certifiedThirdsSound
#print axioms C5.coveredByTriple
#print axioms C5.coversQuadruple
#print axioms C5.checkWitnessSound
#print axioms C5.gammaJ11_4_le_19
#print axioms C5.gammaJ12_4_le_26
