# LEAN SCOPE — `OIKOS_CDS_SELECT_INCOMPLETENESS`

STATUS: COMPLETE

- Toolchain: Lean v4.35.0 (`Init`-only, `-DwarningAsError=true`, `0 sorryAx`)
- Proved Theorems (`verification/CdsSelectObstruction.lean`):
  1. `box_stall_exact_e10`: Certifies in exact integer arithmetic that `BOX(1/10)` on `CEx-3bank-E1/10` (`N = [[0, 2/5, 12/5], [4/5, 0, 11/10], [1/2, 14/5, 0]]`, `e_ext = 0`) reaches `P = [19/50, 9/10] x [29/100, 9/10] x [43/100, 9/10]` in Round 1 and stalls identically in Round 2 with `Sat = {0, 1, 2}` and no settlement (`mu_i - lam_i > 2E`).
  2. `cex_e10_c2_witness`: Certifies valid `(I)-1/10` selector `(19/50, 253/500, 9/10) in LP({2})`, proving `F != empty`.
  3. `cex_e10_farkas_all_other_subsets`: Universally (`∀ r0 r1 r2 : Int`) rules out all seven other clip sets in scaled integer coordinates. The paper supplies rational multipliers excluding real solutions.
  4. `select_e10_optimal_witness` & `select_e10_universal_dual_bound`: Proves `opt(Select(empty)) = 81/26000` is attained, and universally (`∀ K >= 1, r, xi >= 0`) proves `sum xi >= 81/26000`, while `xi_0 = 0` forces `sum xi >= 81/24500 > 81/26000` (strict dual gap `243/1274000`). Hence **every** optimal LP solution of `Select(empty)` puts `xi_0 > 0`, irrevocably driving `Select` into `C_1 = {0} not in F`.
  5. `prop_L7_non_union_closure`: Certifies inside `(\alpha, 3 - 2\sqrt{2})` (`Prop L.7`, `E = 17/100`) that `{0, 2} in F` while `{0, 1, 2} not in F` (disproving union-closure of `F`).
  6. `select_branch_invariant`: Checks that at least one child preserves the Boolean set-membership constraints for a fixed compatible set.
- Scope boundary: Certifies the exact finite counterexamples (`CEx-3bank-E1/10` and `Prop L.7` non-union witness) and the Boolean branch-membership invariant; the additional `CEx-3bank-E3/25` and `CEx-4bank-E1/10` instances, `BOX(E)` traces, and Farkas LP sweeps across all 5 cases are verified in pure stdlib `Fraction` arithmetic in `verification/verify_cds_select_20261203.py` (`C2`).
- Axioms: Standard Lean kernel axioms only (`propext`, `Classical.choice`, `Quot.sound`) or zero axioms.
