# Lean–Python–Proof Mapping (`EFX_CHORES_3M9`)

STATUS: COMPLETE

## Artifact Set
- Lean 4.35.0 (`Init`-only): `EfxChoresSoundness.lean`
- Pure-stdlib Python verifier (`-I -B -O`): `verify_efx_chores.py`
- Certified Farkas + Core Bundles: `m7_full_63_certs.json.gz`, `m8_m9_regime_certs.json.gz`
- Report: `REPORT.md`

## 1-to-1 Component Mapping
| Claim / Mathematical Component | Lean Theorem / Definition | Python Verifier Function |
|---|---|---|
| `C1`: Exhaustive `63`-regime normalization coverage for `m = 7` | `m7Covered`, `m7_all_distinct_and_shared_covered`, `m7_regime_count_eq_63` | `check_m7_coverage` (`63/63`) |
| `C1`: WLOG `c > 0` (`c >= 1`, `min = 1`) via zero-cost insertion & scaling | `scale_nonneg_le`, `zero_cost_insert_self_ok`, `zero_cost_insert_other_ok` | `build_base_cnf_and_rows` (`base_rows`) |
| `C1`/`C2`: Exact `Fraction` Farkas dual soundness & `DRAT` refutation | `farkas_dot_contradiction` | `verify_farkas_and_drat` (`117,340 + 13,453` duals, `66/66 s VERIFIED`) |
| `C1`: Discriminating controls (`POSCTRL` & `3 NEGCTRLs`) | — | `verify_posctrl_ef_vs_efx` + `main()` (`negctrl=3/3`) |
