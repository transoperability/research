# Changelog

## 1.0.1 — 2026-12-24
- Added self-contained §1 definitions of formal variable $\sigma$, quartic Hensel factorization $(X^2 - P X + R)(X^2 + p_0 X + r_0) = X^4 + c_3 X^3 + c_2 X^2 + c_1 X + c_0$ with explicit $c_0,\dots,c_3$, $\rho^2 = R$, $S(\sigma)$, $T_k$, $Q(\sigma)$, $u_3/u_9$, and $Q_3/Q_9$; explicitly noted external origin of `c0..c3`, `m=122`, and tower offsets `12395, 71444`.
- Fixed Abstract exponent typo `3^{66-63} = 9` → `3^{66-64} = 9`.
- Downgraded $B = 3^{14}$ evaluator claims from `"certified exact through 3^{69} / strictly exact"` to `"sanity-checked at k in {70, 85, 119}; conditional on the shifted-factorial truncation bound"`; explicitly noted the `2*3^70 mod 3^72` ceiling congruence is not re-checked by the bundled script (`MOD_CHK = 3^69`).
- Upgraded `verification/verify_mod30903154382632612361920641803529_henicosic.py` from 60 to 67 checks (adding `quartic_factorization_mod_3p66`, `rho_sq_eq_R_mod_3p66`, `T_div_27_exact`, `c21_div_3p61_exact`, `y_minus_gamma_div_27_exact`, `B14_BS1_minus_B2e2_mod_3p69`, and `fast_eval_exact_divisibility`). Added `--core` (< 2 s, 48 checks), `--mutate {1,2,3}` / `--negative [{1,2,3}]` (exit `1`), and invalid-flag rejection (exit `2`).
- Added one-line proof $v_3(T_k) \ge k - 1 \ge 66$ for $k \ge 67$, the $j \ge 2$ vanishing clause ($6^j \equiv 0 \pmod{9}$) in §3, and corrected attributions (Rosen 2013 scope, Alter–Kubota 1973 / Deutsch–Sagan 2006 / Stanley 1999 cited in §2; removed unused `knuth1997`).
- Added `Version 1.0.1`, Concept DOI, Prior version DOI, and `https://www.transoperability.org/` to Page 1 (zero `-rc` on Page 1), cleaned `pdfkeywords` and `CITATION.cff` keywords, structured 4-part Open Questions, and reconciled `README.md`, `RUN_RECORD.md`, and `CITATION.cff` with measured runtimes and exact hashes.

## 1.0.0 — 2026-12-21
- Initial complete release resolving the second level of the henicosic window ($m = 21$, mod $9$) modulo $3^{66} = 30903154382632612361920641803529$.
