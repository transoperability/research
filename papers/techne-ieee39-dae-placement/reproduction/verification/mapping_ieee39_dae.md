# Mapping: arXiv:2611.28305v1 (`Case 3`, IEEE 39-Bus) <-> INTAKE Verification

STATUS: COMPLETE

- **Primary Source & Equations:** Kandivalasa & Netto (`arXiv:2611.28305v1`, §V `Case 3`, `inputs/case3_ieee39_symbolic.m`, `inputs/case39.m`).
- **Lean 4 <-> Python Correspondence:**
  - `proof_files/Ieee39DaeStructural.lean` proves `universal_full_dae_gap_identity` (`vars - eqs = 7*N_g - 2*(q+1)*(2*g+u)`), `universal_necessary_pmu_weight`, `ieee39_size_le_4_impossible`, `ieee39_nongen_le_8_impossible`, and `ieee39_exact_dimensions_check` (`fullDaeVars 39 10 3 ...`, matching `758/688`, `542/616`, `638/648`, `650/652` in `verification/verify_ieee39_dae_v1.py`).
- **Dual-Prime Exact Generic Rank Verification (`verification/verify_ieee39_dae_v1.py`):**
  - Verifies rationalized MATPOWER `case39.m` `Ybus` (`inputs/case39.m`) modulo `P1 = 2147483647` and `P2 = 2147483629`: `Case 3` (`257/257`), `Case 3B` stator (`267/272`, defect `5`) vs full DAE (`542/542`, defect `0`), empty `S={}` (`688/758`, defect `70`), min-defect gen-4 sample `(30,31,32,33)` (`defect = 10`), all `72` size-5 generator witnesses stored in `witnesses/ieee39_dae_observability.json` (`defect = 0`), and irreducibility of the size-9 pure non-generator witness `(12,13,19,20,22,24,27,28,29)` (all `9` size-8 drop-one subsets fail with `defect > 0`). Optional `--full-sweep` re-enumerates all `210` `C(10,4)` and `252` `C(10,5)` subsets (`0/210`, `72/252`).
- **Scoped Boundaries:** Generic algebraic observability at generic algebraic parameters assuming known `(TM, Vref)`; nongeneric numerical power-flow degeneracy loci remain `C3 OPEN`.
