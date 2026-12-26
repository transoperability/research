# Mapping: arXiv:2508.13604v2 Strong Structural Observability <-> INTAKE Verification

1. **System matrices M, Mbar** (`verification/wdn_verify_all.py:parse_wdn`):
   - Unknowns: `m` pipe flows and `n` junction/reservoir/tank heads (`N = m + n` total state variables).
   - For each pipe `k = (u, v)`, linearised momentum balance involves `(q_k, h_u, h_v)` — hence `nbrs_M[k] = {k, u, v}` (diagonal entry present for pipe `k`) and `nbrs_Mbar[k] = {u, v}` (missing diagonal entry in `Mbar`).
   - Mass balance at node `i` involves incident pipe flows `nbrs[i] = incident_pipes(i)`.
2. **Color Change Rule (Algorithm 1, arXiv:2508.13604v2 §III)**:
   - Sensors start black; if an equation `i` has exactly one white neighbor `w`, force `w` black (`FORCE(i, w)`). Network is strongly structurally observable iff all `N` nodes become black under BOTH `M` and `Mbar`.
   - `verification/{Hanoi,AnyTown,Net3,DTown}BTree.lean` and `LTownFast.lean` encode explicit forcing rank orders `(rankM, drvM, rankMb, drvMb)` and verify forcing conditions across all `N` vertices via Lean 4 `by decide`.
3. **Optimality & Certificates**:
   - `Hanoi` (`k = 4`): Lower bound `k = 3` UNSAT encoded in `certificates/hanoi_k3.cnf` and independently certified UNSAT by `cake_lpr` using `certificates/hanoi_k3.lrat` (`s VERIFIED UNSAT`).
   - `AnyTown` (`k = 23`), `Net3` (`k = 24`), `D-Town` (`k = 54`): Lower bounds come from OR-Tools CP-SAT (`OPTIMAL`), hence graded `SOLVER_OPTIMAL` (not `CERTIFIED` because no standalone UNSAT certificate is enclosed for `k-1`).
   - `L-Town` (`k = 126`): Sufficiency formalized in `LTownFast.lean`; CP-SAT dual bound is `124 <= OPT <= 126` (`WITNESS_VERIFIED`).
