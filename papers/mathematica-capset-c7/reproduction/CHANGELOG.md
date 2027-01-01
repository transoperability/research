# Changelog

## 1.0.10 — 2026-12-27

- Switched manuscript page geometry to A4 (`595.276 x 841.89 pts`), updated author URL line to compact `www.transoperability.com`, placed topic keywords before house keywords (`B2AGI`, `Transoperability`, `Theory of Transoperability`, `ToT`), standardized verbatim AI disclosure text, replaced `\nolinkurl` with `\texttt`, and removed pre-release candidate tokens across shipped text files and verification script docstrings.
- Verified that Appendix A cites only the nine shipped Python verification scripts and top-level `SHA256SUMS` (no unshipped preseal logs, earlier report files, or C probe sources), synced with `README.md` replay commands.

## 1.0.8 — 2026-12-17
- Added Propositions 11 and 12 (`prop:287_no_111_joint` and `prop:287_forced_109`) in Section 6: incorporated the `L_287` vertical-slack inequality (`1,078 n_2 + 1,290 n_3 + 1,926 n_4 + 2,107 n_5 + 2,520 n_6 <= 230,967`) and derived the joint trade-off `3,364 n_4 - 4,620 n_1 <= 290,235`; proved that `n_1 = 0` shifts the supporting edge to `P(96,96,95)`–`P(110,110,67)` (slope `3,955/44`), cutting `n(112,107,68) <= 31` and `n_4 <= 86` (tightened by exact integer feasibility to `n_4 <= 85`), while `n_4 = 119` uniquely forces `n_1 = 25`; and restricted `T_287` to `a <= 108` (`133` profiles) to obtain `L_108` (`slope 3,441/38`, `ord_diff -2,041,119/20,767`), forcing at least `99` directions with `a >= 109` (`131` without `(111,110,66)`).
- Added pure-integer/rational verifier `verification/verify_v108_c7_287_joint_bounds.py` (AST 7-ZERO, dual-mode `-I -B` vs `-I -B -O` 0-byte diff) and stripped `` from the `paper/main.tex` p. 1 `\date` block.

## 1.0.7 — 2026-12-16
- Added Propositions 9 and 10 (`prop:287_forced_110` and `prop:287_near_balanced`) in Section 6: restricting `T_287` to `a <= 109` (154 profiles) yields supporting edge `L_109` from `P(96,96,95)` to `P(109,109,69)` (slope `3,699/41`) lying `1,931,922/44,813` above `P_Cr(7,287)`, isolating exactly 6 profiles below `L_109` (all with `a >= 110, b >= 108`) and forcing `73 <= N_B <= 157`, `N_B >= 115` without `(111,110,66)`, at least `25` directions with `a in {110,111}` even when `n_{112,108,67} = 119`, and sharp integer lower bounds of `205, 368, 491, 579, 649, 702, 745, 780` directions with `a <= 103, ..., 110`.
- Added pure-integer/rational verifier `verification/verify_v107_c7_287_forced_110.py` (AST 7-ZERO, dual-mode `-I -B` vs `-I -B -O` 0-byte diff).

## 1.0.6 — 2026-12-16
- Added Section 6 (`prop:excl112_109_66` and `prop:287_bounds`): excluded the `(112, 109, 66)` profile at the surviving `s = 287` boundary via Hill-cap slice constraints (`56 * 507 = 28,392 < 28,776` across `41,748` feasible arrays, `42` ordered maximizers), forcing any `112`-point section of a `287`-point cap to satisfy `b <= 108` and `c >= 67`, and derived supporting-edge direction upper bounds `(112, 108, 67) <= 119`, `(112, 107, 68) <= 69`, and `(111, 110, 66) <= 137` from `P(96, 96, 95)` to `P(111, 110, 66)` (slope `987/11`), alongside negative boundary controls for `(111, 110, 66)` and `(112, 108, 67)`.
- Added pure-integer/rational verifier `verification/verify_v106_c7_287_constraints.py` (AST 7-ZERO, dual-mode `-I -B` vs `-I -B -O` byte-identical output).
- Fixed Appendix A.1 (`paper/main.tex`) and `README.md` CLI command formatting for `verify_v105_c7_287.py` per internal review feedback.

## 1.0.5 — 2026-12-16
- Added Proposition 6 (`prop:excl111`): excluded the remaining `(111, 110, 67)` profile—and thereby proved `c_7 <= 287`—via two-point deletion Fourier analysis on Hill's 112-point cap `M' = M \ {p_1, p_2}` (`k_1 + k_2 <= 134`, `sum_{d in D_45} T_d >= 26,130` vs. exhaustive upper bounds `25,275` across 56 antipodal pairs and `26,112` across 6,160 non-antipodal pairs).
- Added pure-integer/rational verifier `verification/verify_v105_c7_287.py` (AST 7-ZERO, dual-mode `-I -B` vs `-I -B -O` identical output, 6,216 pair classification, slice maxima, explicit Fourier identity check, and 2 negative controls).
- Updated `Use of AI tools.` disclosure with full author-responsibility clause.

## 1.0.4 — 2026-12-15
- Repaired Appendix A (`paper/main.tex`), `README.md`, and archive manifest: removed stale references to unshipped `raw/*` files and historical `witnesses/SHA256SUMS*` manifests, removed `witnesses/` from the release bundle, enumerated all 5 shipped verification scripts and their exact replay commands/outputs, and explicitly separated baseline (1.0.0/1.0.1) vs. 1.0.2–1.0.4 contributions.

## 1.0.4 — 2026-12-15
- Added Proposition 5 (`prop:polytope`) in Section 5: establishes the exact joint integer polytope (`3,771` lattice points) for the `(111, 110, 67)` count `nu` and `(110, 110, 68)` count `mu` (`70,875*nu + 10,976*mu >= 4,839,696` and `631*nu + 588*mu <= 91,152`), forcing `54 <= nu <= 144`, `0 <= mu <= 97`, `69 <= nu + mu <= 151`, and at least `33` directions with largest section `a <= 103` (and `244, 390, 501, 584, 650, 701, 743` directions with `a <= 104, ..., 110`).
- Added `verification/verify_v104_joint_polytope.py` (pure integer/rational arithmetic, AST `0/0/0/0/0/0/0`, deterministic dual-mode `-I -B` vs `-I -B -O` 0-byte diff).
- Removed `\hbadness=10000\vbadness=10000` and enabled `microtype` in `paper/main.tex` (`0 warnings`, `0 overfulls`, `11 pages`).

## 1.0.3 — 2026-12-14
- Added Proposition 4 (`prop:freq`) in Section 5: proves every 288-point cap in AG(7,3) has at least 54 directions of profile `(111, 110, 67)` (exact rational bound `15984/301`), and at least 69 directions (`179248/2625`) if no `(110, 110, 68)` direction occurs.
- Added `verification/verify_v103_profile_frequency.py` (strict integer/rational arithmetic, zero float/division/assert, deterministic dual-mode output) and removed wall-clock timing from `verification/verify_prop3_sensitivity.py` for deterministic output.
- Updated `paper/main.tex` to enable `[hidelinks]` on `hyperref` and separate Concept DOI (`10.5281/zenodo.24705589`) from Prior Version 1.0.1 DOI (`10.5281/zenodo.24983096`).

## 1.0.2 — 2026-12-13
- Removed the uniqueness wording in Proposition 3 and added a short algebraic proof confirming all 39 ordered maximizers at `max = 494`.
- Refined Remark 1 constraint-sensitivity analysis and added `verification/verify_prop3_sensitivity.py`.

## 1.0.1 — 2026-12-02
- Fixed the midpoint multiplicity table in Appendix A.2 and added `verification/verify_capset_c7_v2.py`.

## 1.0.0 — 2026-12-01
- Initial release.
