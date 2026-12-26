# Formal Mapping Audit (`LINGUA_INFO_RATE_SYMMETRY`)

STATUS: COMPLETE

| Claim | Mathematical / Empirical Content | Lean 4 Symbol / Checker Scope | Status |
| :--- | :--- | :--- | :--- |
| **C1** (Lattice & Dispersion Algebra) | `cv_sq_scale_invariant`, `cauchy_schwarz_nat`, non-uniform inflation/contraction witnesses, cyclic dyadic witness `"01 10 01 10"` proving $0 = H(Y_t \mid Y_{t-1}, B_t) < \tfrac{1}{2} = H(Y_t \mid X_{\text{within}}) < 1 = H(Y_t \mid Y_{t-1})$, exact additive boundary-gap identity, and 17-language count/drop invariants | `cv_sq_scale_invariant`, `cv_sq_nonuniform_inflation_witness`, `cv_sq_nonuniform_contraction_witness`, `boundary_truncation_incomparability_exact`, `truncation_gap_additive_identity`, `coupe17_counts_and_drops` in [verification/LinguaInfoRateSymmetry.lean](../verification/LinguaInfoRateSymmetry.lean) | **FORMALIZED** |
| **C2** (`17`-Lang Baseline & Asymmetry) | Exact reproduction on `inputs/InfoRateData.csv` (`2,288` rows vs paper-text `2,265`), `r(ID, ShE - ID) = -0.5097`, and aligned UDHR `p_init` correlations `r = +0.8575` (`ID`) and `-0.7105` (`ShE - ID`) | Checked independently on raw CSV and `witnesses/lingua_ir_symmetry_results.json` by [verification/verify_lingua_ir.py](../verification/verify_lingua_ir.py) | **WITNESS_VERIFIED** |
| **C3** (Corpus & Recording Ablations) | `freq_dict_7` (`n=885`, `IR_CV=0.1277 > SR_CV=0.1172`), `multext_3` (`n=189`, `IR_CV=0.1637 > SR_CV=0.1570`), `running_text_10` (`n=1,403`, `0.1920 -> 0.1273`), and `new_recordings_14` (`n=2,099`, `IR_CV=0.1266`, speaker-mean `0.1165`) | Exact dataset partitioning verified against raw `InfoRateData.csv` by [verification/verify_lingua_ir.py](../verification/verify_lingua_ir.py) | **WITNESS_VERIFIED** |
| **C4** (UDHR Decomposition & Sweep) | `13/13` UDHR character streams show `H(Y_t | Y_{t-1}, B_t) <= H_within < H(Y_t | Y_{t-1})` (`14.2x` boundary MI leakage `VIE` vs `FIN`), while uniform `I_bnd in [0, 2.0]` keeps `IR_CV in [0.1289, 0.1313]` (`39.15 -> 32.69` bits/s) | Aligned text replay with the pinned NLTK ZIP, plus sweep checks by [verification/verify_lingua_ir.py](../verification/verify_lingua_ir.py) | **WITNESS_VERIFIED** |

## Scope Boundaries
- No claim extrapolates character-level UDHR `p_init` or uniform parametric `I_bnd` into full-corpus phonological bigram tables for the `7` frequency-dictionary languages lacking continuous text.
- All discrete Lean 4 proofs formalize exact finite-list dispersion numerators (`Nat`), exact additive truncation gaps (`Nat`), the exact cyclic dyadic Shannon counterexample (`N = 8`), and exact integer `* 100` representations of the 17 published language metrics (`ShE`, `ID`).
