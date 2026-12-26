import Lean

namespace RMRA

abbrev Sensors := Nat → Prop

def PairAt (s : Sensors) (L m a : Nat) : Prop :=
  a + m ≤ L ∧ s a ∧ s (a + m)

def Robust (s : Sensors) (L : Nat) : Prop :=
  s 0 ∧ s L ∧
  (∀ m, 0 < m → m ≤ L → ∃ a, PairAt s L m a) ∧
  (∀ n m, 0 < n → n < L → s n → 0 < m → m < L →
    ∃ a, PairAt s L m a ∧ a ≠ n ∧ a + m ≠ n)

/-- The two adjacent-to-end positions are forced by lag L − 1. -/
theorem innerEndpoints {s : Sensors} {L : Nat} (hL : 2 ≤ L) (h : Robust s L) :
    s 1 ∧ s (L - 1) := by
  obtain ⟨_, _, holes, deletes⟩ := h
  obtain ⟨a, ha, hsel, hright⟩ := holes (L - 1) (by omega) (by omega)
  have nlt : L - 1 < L := by omega
  have npos : 0 < L - 1 := by omega
  have aCases : a = 0 ∨ a = 1 := by omega
  rcases aCases with rfl | rfl
  · have hd : s (L - 1) := by simpa using hright
    obtain ⟨b, hb, hne, hne'⟩ := deletes (L - 1) (L - 1) npos nlt hd npos nlt
    have b_eq : b = 1 := by unfold PairAt at hb; omega
    exact ⟨b_eq ▸ hb.2.1, hd⟩
  · obtain ⟨b, hb, hne, _⟩ := deletes 1 (L - 1) (by omega) (by omega) hsel npos nlt
    have b_eq : b = 0 := by unfold PairAt at hb; omega
    exact ⟨hsel, by have t := hb.2.2; simpa [b_eq] using t⟩

/-- The coordinate of a high-lag pair and its right offset sum to r. -/
theorem highLagGeometry {L h r a : Nat} (hr : r ≤ h) (hrL : r ≤ L)
    (ha : a + (L - r) ≤ L) :
    a ≤ h ∧ L - (a + (L - r)) ≤ h ∧ a + (L - (a + (L - r))) = r := by
  omega

def Reflection (s : Sensors) (L : Nat) (p : Nat) : Prop :=
  p ≤ L ∧ s (L - p)

private theorem reflectPair {s : Sensors} {L m a : Nat} (h : PairAt s L m a) :
    PairAt (Reflection s L) L m (L - (a + m)) := by
  obtain ⟨hb, hleft, hright⟩ := h
  have left_eq : L - (L - (a + m)) = a + m := by omega
  have right_eq : L - (L - (a + m) + m) = a := by omega
  exact ⟨by omega, ⟨by omega, by rw [left_eq]; exact hright⟩,
      ⟨by omega, by rw [right_eq]; exact hleft⟩⟩

theorem reflectionPreserves {s : Sensors} {L : Nat} (h : Robust s L) :
    Robust (Reflection s L) L := by
  obtain ⟨h0, hL, holes, deletes⟩ := h
  refine ⟨⟨Nat.zero_le _, by simpa using hL⟩, ⟨Nat.le_refl _, by simpa using h0⟩, ?_, ?_⟩
  · intro m hm hml
    obtain ⟨a, ha⟩ := holes m hm hml
    exact ⟨_, reflectPair ha⟩
  · intro n m hn hnL hsel hm hmL
    obtain ⟨a, ha, hne, hne'⟩ := deletes (L-n) m (by omega) (by omega) hsel.2 hm hmL
    have hb := ha.1
    exact ⟨_, reflectPair ha, by omega, by omega⟩

/-- The pair-variable implications, coverage clauses and deletion clauses
    admit a common assignment for every robust array. -/
theorem pairClausesExtend {s : Sensors} {L : Nat} (h : Robust s L) :
    ∃ y : Nat → Nat → Prop,
      (∀ a m, y a m → s a ∧ s (a+m)) ∧
      (∀ m, 0 < m → m ≤ L → ∃ a, a+m ≤ L ∧ y a m) ∧
      (∀ n m, 0 < n → n < L → s n → 0 < m → m < L →
        ∃ a, a+m ≤ L ∧ a ≠ n ∧ a+m ≠ n ∧ y a m) := by
  obtain ⟨_, _, holes, deletes⟩ := h
  refine ⟨fun a m => PairAt s L m a, fun _ _ hy => hy.2, ?_, ?_⟩
  · intro m hm hmL
    obtain ⟨a, ha⟩ := holes m hm hmL
    exact ⟨a, ha.1, ha⟩
  · intro n m hn hnL hsel hm hmL
    obtain ⟨a, ha, hn', hm'⟩ := deletes n m hn hnL hsel hm hmL
    exact ⟨a, ha.1, hn', hm', ha⟩


/-- Each interior lag has two different witnessing pairs. -/
theorem twoInteriorPairs {s : Sensors} {L m : Nat} (h : Robust s L)
    (hm : 0 < m) (hmL : m < L) :
    ∃ a b, a ≠ b ∧ PairAt s L m a ∧ PairAt s L m b := by
  obtain ⟨_, _, holes, deletes⟩ := h
  obtain ⟨a, ha⟩ := holes m hm (by omega)
  by_cases a0 : a = 0
  · have hRight : s m := by simpa [a0] using ha.2.2
    obtain ⟨b, hb, _, avoids⟩ := deletes m m hm hmL hRight hm hmL
    exact ⟨a, b, by omega, ha, hb⟩
  · have aL := ha.1
    obtain ⟨b, hb, avoids, _⟩ := deletes a m (by omega) (by omega) ha.2.1 hm hmL
    exact ⟨a, b, by omega, ha, hb⟩

/-- A high-lag witness is exactly one term in the boundary convolution. -/
theorem highLagMatchesBoundary {s : Sensors} {L h r a : Nat}
    (hr : r ≤ h) (hrL : r ≤ L) :
    PairAt s L (L-r) a ↔
      ∃ j, a ≤ h ∧ j ≤ h ∧ a+j = r ∧ j ≤ L ∧ s a ∧ s (L-j) := by
  constructor
  · intro hpair
    obtain ⟨hb, hleft, hright⟩ := hpair
    obtain ⟨ha, hj, hsum⟩ := highLagGeometry hr hrL hb
    refine ⟨L - (a+(L-r)), ha, hj, hsum, by omega, hleft, ?_⟩
    have : L - (L - (a+(L-r))) = a+(L-r) := by omega
    rw [this]
    exact hright
  · rintro ⟨j, _, _, hsum, hjL, hleft, hright⟩
    have heq : a+(L-r) = L-j := by omega
    exact ⟨by omega, hleft, heq ▸ hright⟩

/-- The positive excess seen at one boundary lag cannot exceed real excess. -/
theorem lagSurplus {needed boundary actual : Nat} (hle : boundary ≤ actual) :
    boundary - needed ≤ actual - needed := by omega

structure LagWeights where
  needed : Nat
  boundary : Nat
  actual : Nat

def sumSurplus (rows : List LagWeights) (which : LagWeights → Nat) : Nat :=
  (rows.map fun row => which row - row.needed).sum

/-- Summing the local lower bounds gives a lower bound on total real excess. -/
theorem sumSurplusLe (rows : List LagWeights)
    (hle : ∀ row ∈ rows, row.boundary ≤ row.actual) :
    sumSurplus rows LagWeights.boundary ≤ sumSurplus rows LagWeights.actual := by
  induction rows with
  | nil => simp [sumSurplus]
  | cons head tail ih =>
    have hHead := lagSurplus (needed := head.needed) (hle head (by simp))
    have hTail := ih (fun row h => hle row (List.mem_cons_of_mem head h))
    simp [sumSurplus] at hTail ⊢
    omega

/-- When every actual weight meets its required weight, the total surplus
    is the difference between the total pair counts and total requirements. -/
theorem totalActualSurplus (rows : List LagWeights)
    (hle : ∀ row ∈ rows, row.needed ≤ row.actual) :
    sumSurplus rows LagWeights.actual + (rows.map LagWeights.needed).sum =
      (rows.map LagWeights.actual).sum := by
  induction rows with
  | nil => simp [sumSurplus]
  | cons head tail ih =>
    have hHead := hle head (by simp)
    have hTail := ih (fun row h => hle row (List.mem_cons_of_mem head h))
    simp [sumSurplus] at hTail ⊢
    omega

#print axioms twoInteriorPairs
#print axioms highLagMatchesBoundary
#print axioms sumSurplusLe
#print axioms totalActualSurplus

#print axioms innerEndpoints
#print axioms highLagGeometry
#print axioms reflectionPreserves
#print axioms pairClausesExtend
end RMRA
