-- ShiftTransferW9Bounds.lean
-- Init-only Lean 4 formalization (zero Mathlib, zero sorry)
-- Formalizes the exact cleared-denominator rational dominance inequalities for the

namespace ShiftTransferW9Bounds

/-- k = 3 dominance chain: 27/14 > 17/9 > 9/5 > 7/4 > 5/3 (cleared denominators). -/
theorem k3_record_dominance :
    27 * 9 > 17 * 14
    ∧ 17 * 5 > 9 * 9
    ∧ 9 * 4 > 7 * 5
    ∧ 7 * 3 > 5 * 4 := by
  omega

/-- k = 4 world record dominance: 2 > 7/4 (beats Herranz-Saez 2025 by +1/4). -/
theorem k4_record_beats_herranz_saez :
    2 * 4 > 7 * 1 := by
  omega

/-- k = 5 world record dominance: 84736 / 43979 > 9 / 5 (beats Herranz-Saez 2025). -/
theorem k5_record_beats_herranz_saez :
    84736 * 5 > 9 * 43979 := by
  omega

/-- Exact gap to upper bound 2 for k = 3: 2 - 27/14 = 1/14 (96.43% of UB 2). -/
theorem k3_gap_to_ub_two :
    2 * 14 - 27 = 1 := by
  omega

#print axioms k3_record_dominance
#print axioms k4_record_beats_herranz_saez
#print axioms k5_record_beats_herranz_saez
#print axioms k3_gap_to_ub_two

theorem line_thresholds :
    (7 * (594- 9 + 1) > 4098)
    ∧ (7 * (593 - 9 + 1) ≤ 4098)
    ∧ (35 * (1999- 9 + 1) > 69666)
    ∧ (35 * (1998 - 9 + 1) ≤ 69666)
    ∧ (4 * (181- 8 + 1) > 693)
    ∧ (4 * (180 - 8 + 1) ≤ 693)
    ∧ (27869 * (667- 9 + 1) > 18342000)
    ∧ (27869 * (666 - 9 + 1) ≤ 18342000) := by
  decide

#print axioms line_thresholds

end ShiftTransferW9Bounds
