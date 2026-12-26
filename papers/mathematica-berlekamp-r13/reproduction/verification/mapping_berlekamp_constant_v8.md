# Lean–Python–Proof Mapping (`MATHEMATICA_BERLEKAMP_R13` v6)

STATUS: COMPLETE

## Artifact Set

- Lean 4.35.0 (`Init`-only): `BerlekampConstant_v6.lean`
- Pure-stdlib Python verifier (`-I -B -O`): `verify_berlekamp_v6.py`
- Replayable Exact Integer Farkas Certificate Bundle: `farkas_certs_v6.json.gz`
- Proof specification: `berlekamp_constant_proof_v6.md`

## 1-to-1 Component Mapping

| Proof Section / Claim | Lean Theorem / Definition | Python Verifier Function |
|---|---|---|
| §1 Global Bound `2197^2 * G^2 <= 2215^2 * n^3` (`C = 2215/2197 ~ 1.008193`) | `UnifiedHold_v6`, `unified_2215_2197_bound` | `main()` (`2197**2 * g**2 <= 2215**2 * n**3`) |
| §2.1 Exact switching numbers `1 <= n <= 21` | `R_known_v6`, `G_bound_v6`, `small_2215_2197` | `R_known` table & bound check |
| §2.2 & §2.3 & §2.5 `22 <= n <= 188` bounds (`W23`, `W29`, `P2(53,61,73,GF81,89)`, `P1(131,139)`, `Thm I`, `dec_gub`/`thm_f`) | `G_ub_mid_v6`, `mid_22_188_2215_2197` | `g_map[22..188]` + `verify_hadamard` + `verify_parity_lock` + `build_thm_i_matrix` |
| §2.4 Theorem J Exact Integer Farkas Sign-Lattice Collision (`45, 47, 49, 57, 65, 73, 93, 97`) | `farkas_01_sound`, `G_ub_mid_v6` entries `{45:303, 47:323, 49:345, 57:433, 65:527, 73:627, 93:903, 97:961}` | `verify_farkas_bundle`, `verify_pure_int_farkas`, `verify_branch_tree` against `farkas_certs_v6.json.gz` |
| §2.6 Cauchy-Schwarz regime `189 <= n <= 664` | `mid_ge189_2215_2197` | Threshold `n=189` (`2197^2 * 192 <= 2215^2 * 189`) |
| §2.7 High-`n` tail `n >= 665` (`H < n + 4*pow2`, `332*pow2 < n`) | `high_2215_2197` | Threshold `84/83` (`2197^2 * 84 <= 2215^2 * 83`) |
| Algebraic & Structural Lemmas (`Thm G/H/I/J`) | `theorem_g_mod4_ineq_v6`, `theorem_h_collision_n57`, `theorem_i_mod8_no_match`, `farkas_01_sound` | `coupled_thm_g_gub`, `thm_i_ub`, `run_negctrls` (`POSCTRL + 3 NEGCTRLs`) |
