# Formal Mapping Audit (`FRAME_STEWART_P5`)

STATUS: COMPLETE

| Claim | Mathematical / Empirical Content | Lean 4 Symbol / Checker Scope | Status |
| :--- | :--- | :--- | :--- |
| **C1** (Quotient & Lower-Bound Theorems) | Multi-peg move symmetry (`legalMove_symm`), $S_{p-2}$ peg-permutation invariance (`perm_preserves_legal_step`, `perm_preserves_valid_path`), bidirectional ball-disjointness lower bound (`bidirectional_disjoint_balls_lb`), and structural Frame–Stewart recurrence tables (`fs_p5_table_1_to_15`, `fs_p6_table_1_to_14`) | Formalized cleanly in [verification/FrameStewartSoundness.lean](../verification/FrameStewartSoundness.lean) (`0 sorryAx`) and cross-checked with [verification/verify_frame_stewart.py](../verification/verify_frame_stewart.py) | **FORMALIZED** |
| **C2** (`p=5,6` Exact Optimality `n=1..14`) | Exact bidirectional $S_{p-2}$-quotient BFS optimality `D(n, 5) == F(n, 5)` (`1..63`, `5^{14} = 6.10B` states) and `D(n, 6) == F(n, 6)` (`1..45`, `6^{14} = 78.36B` states), concrete 28/28 move witnesses replayed, `13/13` full-graph `POSCTRL`, `3/3` `NEGCTRL` | Witnessed in [witnesses/hanoi_quotient_certs.json](../witnesses/hanoi_quotient_certs.json) and verified independently by [verification/verify_frame_stewart.py](../verification/verify_frame_stewart.py) | **WITNESS_VERIFIED** |

## Scope Boundaries
- `C1` proves full distance preservation of peg-automorphisms and the general bidirectional ball-disjointness lower bound for all $(n, p)$.
- `C2` applies strictly to `p = 5, n = 1..14` and `p = 6, n = 1..14`; `C3` records the general all-$n$ analytical conjecture for $p \ge 5$ as `OPEN`.
