import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace ResidualChecks

theorem mixed_period_digits :
    (219168 : ℕ) % (73 ^ 2) = 679 ∧
    (679 : ℕ) = 9 * 73 + 22 ∧
    (679 : ℕ) % 73 = 22 ∧
    (160686 : ℕ) % 97 = 54 ∧
    (6791306 : ℕ) % 193 = 22 ∧
    (22 : ℕ) ≠ 62 ∧ (54 : ℕ) ≠ 16 ∧ (22 : ℕ) ≠ 168 := by
  norm_num

def slotEquation (p bWeight bCut oa ob : ℤ) : Prop :=
  (64 * (oa - 4 * ob) - 9 * bWeight * bCut) % p = 0

theorem raw_slot_comparisons :
    slotEquation 73 28 31 10 37 ∧
    slotEquation 97 25 48 78 44 ∧
    slotEquation 193 152 150 48 91 := by
  norm_num [slotEquation, Int.emod_eq_zero_of_dvd]

def residual (p a d b r rf : ℤ) : ℤ :=
  (a * d * b * (r - rf)) % p

theorem six_residues :
    residual 73 57 50 31 8 19 = 72 ∧
    residual 73 28 50 31 1 19 = 46 ∧
    residual 97 67 43 48 34 77 = 7 ∧
    residual 97 25 43 48 64 77 = 52 ∧
    residual 193 88 191 150 152 41 = 112 ∧
    residual 193 152 191 150 168 41 = 151 := by
  norm_num [residual]

theorem six_residues_nonzero :
    residual 73 57 50 31 8 19 ≠ 0 ∧
    residual 73 28 50 31 1 19 ≠ 0 ∧
    residual 97 67 43 48 34 77 ≠ 0 ∧
    residual 97 25 43 48 64 77 ≠ 0 ∧
    residual 193 88 191 150 152 41 ≠ 0 ∧
    residual 193 152 191 150 168 41 ≠ 0 := by
  norm_num [residual]

#print axioms mixed_period_digits
#print axioms raw_slot_comparisons
#print axioms six_residues
#print axioms six_residues_nonzero

end ResidualChecks
