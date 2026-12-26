# Lean–Python–Proof Mapping (`MATHEMATICA_BERLEKAMP_R13` v7)

STATUS: COMPLETE

## Artifact Set

- Lean 4.35.0 (`Init`-only): `BerlekampConstant_v7.lean`
- Pure-stdlib Python verifier (`-I -B -O`): `verify_berlekamp_v7.py`
- Replayable Exact Integer Farkas Certificate Bundle: `farkas_certs_v6.json.gz`
- Proof specification: `berlekamp_constant_proof_v7.md`

## 1-to-1 Component Mapping

| Proof Section / Claim | Lean Theorem / Definition | Python Verifier Function |
|---|---|---|
| §1 Global Bound `21^3 * G^2 <= 97^2 * n^3` (`97/21^{3/2} ~ 1.0079588`) | `UnifiedHold_v7`, `unified_97_21_bound` | `main()` (`21**3 * g**2 <= 97**2 * n**3`) |
| §2.1 Square Defect `n=169 <= 2213` + `W(43)=H172` | `square_defect_169`, `square_defect_general`, `G_ub_mid_d7(169)=2213` | `verify_w43_and_square_defect` (`1473e433...`) |
| §2.2 Residue-Budget `n=129 <= 1475` on `Paley-I(131)` | `G_ub_mid_c7(129)=1475` | `verify_n129_residue_budget` (`357,890` consistent, `pass=0`) |
| §3 `1 <= n <= 21` + `22 <= n <= 188` + Theorem J (`45,47,49,57,65,73,93,97`) | `small_97_21`, `mid_22_188_97_21`, `farkas_01_sound_v7` | `R_known`, `g_map`, `verify_farkas_bundle` (`farkas_certs_v6.json.gz`) |
| §3 Tails `189 <= n <= 664` and `n >= 665` | `mid_ge189_97_21`, `high_97_21` | Exact threshold assertions + `NEGATIVE_CONTROL` checks |
