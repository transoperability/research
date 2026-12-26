# Lean–Python–Proof Mapping (`MATHEMATICA_BERLEKAMP_R13` v8)

STATUS: COMPLETE

## Artifact Set

- Lean 4.35.0 (`Init`-only): `BerlekampConstant_v8.lean`
- Pure-stdlib Python verifier (`-I -B -O`): `verify_berlekamp_v8.py`
- Replayable Exact Integer Farkas Certificate Bundle: `farkas_certs_v6.json.gz`
- Proof specification: `berlekamp_constant_proof_v8.md`

## 1-to-1 Component Mapping

| Proof Section / Claim | Lean Theorem / Definition | Python Verifier Function |
|---|---|---|
| §1 Global Bound `101^3 * G^2 <= 1023^2 * n^3` (`1023/101^{3/2} ~ 1.00784460`) | `UnifiedHold_v8`, `unified_1023_101_bound` | `main` (`101**3 * g**2 <= 1023**2 * n**3`) |
| §2 Minors `A_21=93` (`R_21>=174`), `A_22=98` (`R_22>=193`) + `1<=n<=22` | `R_known_v8`, `G_bound_v8`, `small_1023_101` | `verify_minors_21_22` (`85379c77...`, `f4c6df62...`) |
| §3 Mid Range `23<=n<=188` (Theorem I peak `n=101<=1023`) | `G_ub_mid_v8`, `mid_23_188_1023_101` | `check_v8_global_table` (`max_n == 101`) |
| §4 Tail `189<=n<=664` (`n=189` parity CS `<=2617`, `n=190` CS, `191..664` CS) & `n>=665` | `n189_parity_cs_1023_101`, `n190_cs_1023_101`, `mid_ge191_1023_101`, `high_1023_101` | `check_v8_global_table` (`dec_gub(189..664)` max `n=221` + `NEGCTRLs`) |
