# Changelog

## 1.0.4 (25 December 2026)
- **Concept DOI:** `10.5281/zenodo.25441546` | **Previous version:** `10.5281/zenodo.25601665` (v1.0.3)
- Fixed Table 1 definition of `T_k` to match the verifier (`T_0 = T_1 = 0`, `T_k = (3^{k-1} S_k * 2^{-1}) mod 3^{43}` for `k >= 2`, yielding `y(sigma)^2 = 1 + sigma/2 + sum_{k>=2} T_k sigma^k`); added explicit `Q(sigma)` row and unified `q_k = (T_k / 54) mod 3^{40}` in Section 1.
- Added Legendre/Kummer valuation attribution for `v_3(C_{m-1})` in Section 1 and cited companion window `10.5281/zenodo.25511280` via `\bibitem{companion42}`.
- Added direct series summation to `N = 400` in the verifier independently certifying `y_366`, `y_367`, and `y_368`; unified `m_base = 122` and defined `d_42` at first use in Section 3.
- Added explicit `BS1_minus_B2e2_mod_3p45` check (`0 mod 3^{45}`) in the verifier; added missing `B^3 e_3 + ...` and prime-modulus caveats to Open Question 3.
- Added strict CLI handling to the verifier (`[]` or `["--negative"]`, exit `2` on invalid arguments; `--negative` mutates `c14_u3`, `tridecic_only_mismatches`, and `y_366` and exits `1`); total checks now `79/79`.
- Scoped Section 5 into **Settled (finite certificate)** vs **Computed, not proved**.
- Standardized page-1 author block (both `transoperability.com` and `transoperability.org`), removed legacy URL-wrapping macro and non-topical `pdfkeywords`, and updated `README.md`, `CITATION.cff`, and `RUN_RECORD.md`.

## Version 1.0.3 — 2026-12-24
- **Concept DOI:** `10.5281/zenodo.25441546` | **Previous version:** `10.5281/zenodo.25544577` (v1.0.2)
- Added explicit object definitions Table 1 (`c_3..c_0`, `P,R,rho,S`, `gamma,T_k`, `q_k,d_k`, `k_1,k_2`) and `P_B, S_1, e_2` definitions in Section 3; corrected Suleymanov attribution.
- Scoped Theorem 1 strictly to finite certificate `0 <= k < 120` and added exact mod-27 divisibility checks for `T_k` and `y_k - gamma_k` in the verifier (`75/75` checks).
- Marked twin-repunit tower Table entries as outputs of the packaged fast evaluator (no formal proof of the evaluator included).

## 1.0.2 (22 December 2026)
- Post-release review fix in Abstract and Section 1: corrected the unit part of `c_14 / 3^39` from `u_3 = u_9 = u_27 = 1` to `u == 1 (mod 3)`, `u == 7 (mod 9)`, `u == 25 (mod 27)` (`c_14 = -3^39 * C_13 / 2^13`).
- Fixed the vacuous `c14_u9` and `c14_u27` checks in `verification/verify_mod328256967394537077627_tetradecic.py` by reducing the exact fraction modulo `3^42` before dividing by `3^39` and checking residues `1`, `7`, and `25`.
- Clarified in the Abstract and end of Section 3 that the simultaneous zero at `m = 31` reflects truncation modulo `3^43` (the alternation continues at higher moduli).
- Standardized the page-1 house block, 4-part `Open Questions` lead-in, and `Use of AI tools.` heading.

## 1.0.1 (22 December 2026)
- Post-release review revision: corrected the printed modulus in the definition of `q_k` in Section 1 from `3^{k-3}` to `3^{40}` (`MOD_D = 3^{40}`), matching Table 1 and the verifier.
- Clarified the Catalan weight normalization in Section 1 (`c_m` carries `3^{3m-3}` after dividing by `27`, matching `d_k = (y_k - gamma_k)/27`).
- Updated package metadata (`CITATION.cff`, `README.md`, `pdfkeywords`, and verbatim AI Disclosure). All theorem statements, table entries, figures, and verifier outputs are unchanged.

## 1.0.0
- Opened the pure-tetradecic window (3^43--3^45) at modulus 3^43 = 328,256,967,394,537,077,627 (difference modulus 3^40).
- Certified c_14 = 1 * 3^39 (mod 3^40) activation, 0/120 tetradecic vs 47/120 tridecic-only mismatches (21/13/13), and 21-term Q_3^14 support on [28, 56].
- Cross-checked B = 3^10 Wolstenholme shift modulo 3^45, certified base block m = 122, and extended the twin repunit re-convergence streak to 13 consecutive levels (h = 31..43, m = 30 at 2 * 3^42).
- Added dual-mode pure-stdlib verifier (73/73 PASS, 3/3 mutation tests exit 1) and two-panel vector figure.
