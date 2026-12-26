# Mapping v2: arXiv:2508.13604v2 Strong Structural Observability <-> INTAKE Verification

STATUS: COMPLETE

1. **System matrices `M`, `Mbar`** (`verification/wdn_verify_all.py:parse_wdn`, `verification/check_gaia_witnesses_v2.py`):
   - Unknowns: `m` pipe flows and `n` junction/reservoir/tank heads (`N = m + n` total state variables).
   - For each link `k = (u, v)` (`[PIPES]`, `[PUMPS]`, `[VALVES]`), linearised momentum balance involves `(q_k, h_u, h_v)` — hence `nbrs_M[k] = {k, u, v}` (diagonal entry present for link `k`) and `nbrs_Mbar[k] = {u, v}` (missing diagonal entry in `Mbar`).
   - Mass balance at node `i` involves incident link flows `nbrs[i] = incident_links(i)`.
2. **Color Change Rule (Algorithm 1, arXiv:2508.13604v2 §III)**:
   - Sensors start black; if an equation `i` has exactly one white neighbor `w`, force `w` black (`FORCE(i, w)`). Network is strongly structurally observable iff all `N` state variables become black under BOTH `M` and `Mbar`.
   - `verification/{Hanoi,AnyTown,Net3,DTown}BTree.lean` and `LTownFast.lean` encode explicit forcing rank orders `(rankM, drvM, rankMb, drvMb)` and verify forcing conditions across all `N` vertices via pure Lean 4 `by decide`.
3. **Scoped Optimality & Certificates**:
   - `Hanoi` (`k = 4`, `N = 66`): Lower bound `k = 3` UNSAT encoded in `certificates/hanoi_k3.cnf` and independently certified UNSAT by `cake_lpr` using `certificates/hanoi_k3.lrat` (`s VERIFIED UNSAT`), combined with `verification/HanoiBTree.lean` (`CERTIFIED`).
   - `D-Town` (`k = 54`, `N = 866`): Sufficiency formalized in `verification/DTownBTree.lean`; 4-worker OR-Tools CP-SAT optimality (`OPTIMAL, k=54, best_bound=54.0`) recorded in `raw/dtown_solver_v2.log` (`SOLVER_OPTIMAL`, without claiming a standalone DRAT/LRAT certificate for `k = 53`).
   - `AnyTown` (`k = 23`), `Net3` (`k = 24`), `L-Town` (`k = 126`): Existence witnesses checked jointly under `M` and `Mbar` by `verification/check_gaia_witnesses_v2.py` (`WITNESS_VERIFIED`, without claiming uncertified lower-bound closure for `k - 1`).
