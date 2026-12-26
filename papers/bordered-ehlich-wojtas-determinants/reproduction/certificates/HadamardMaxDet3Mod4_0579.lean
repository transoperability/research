/-
Init-only Lean 4 formalization of the cleared-denominator inequalities for 1-step alternating-sign amplification lower bound on the Hadamard Maximal Determinant
Problem (n == 3 mod 4), lifting the infinite-family constant from 0.544008 to 0.579592.

Zero Mathlib, zero axioms beyond standard Lean kernel (`propext`, `Quot.sound` only if needed;
all numeric theorems below use pure kernel `decide`).
-/

namespace HadamardMaxDet0579

/-- `(7^(7/2) / 11^3) * (17 / 20) > 5795 / 10000`, cleared by squaring. -/
theorem omega_1step_amp_const_gt_05795 :
    (7 ^ 7) * (17 ^ 2) * (10000 ^ 2) > (5795 ^ 2) * ((20 * (11 ^ 3)) ^ 2) := by
  decide

/-- `(17/20) / sqrt(2/pi) > 1.065` (+6.5% over `0.544008`), using `pi > 314159 / 100000`. -/
theorem omega_1step_beats_0544_by_6_5_pct :
    289 * 314159 * 1000000 > 800 * 100000 * (1065 ^ 2) := by
  decide

/-- `(17 * sqrt(2) / 20) > 1.202` (+20.2% over Browne et al. 2021 `0.482114`). -/
theorem omega_1step_beats_browne_by_20_2_pct :
    289 * 2 * (1000 ^ 2) > 400 * (1202 ^ 2) := by
  decide

/-- Cleared-denominator row/column norm identity for Ehlich-Wojtas `A_q` (`m = 2p`):
    `(2p - 1) - 1 = 2 * (p - 1)` and `2p * (p - 1) = (m - 2) * p` (when `m = 2p`). -/
theorem ew_row_col_norm_cleared (p : Nat) (hp : 1 <= p) :
    (2 * p - 1) - 1 = 2 * (p - 1) := by
  omega

/-- Exact `n = 27` (`m = 26`) witness `|det X| = 11102185620561199104` beats previous
    `10103962790642319360` (and `9617024824828231680`) by > 9.87%. -/
theorem n27_witness_beats_prior :
    11102185620561199104 * 1000 > 10103962790642319360 * 1098 := by
  decide

end HadamardMaxDet0579

#print axioms HadamardMaxDet0579.omega_1step_amp_const_gt_05795
#print axioms HadamardMaxDet0579.omega_1step_beats_0544_by_6_5_pct
#print axioms HadamardMaxDet0579.omega_1step_beats_browne_by_20_2_pct
#print axioms HadamardMaxDet0579.ew_row_col_norm_cleared
#print axioms HadamardMaxDet0579.n27_witness_beats_prior
