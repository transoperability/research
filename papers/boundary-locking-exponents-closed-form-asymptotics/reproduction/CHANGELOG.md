# Changelog

## 1.0.4 — 2026-12-24
- Added Lemma 3 (`Monotonicity Boundary Slope and Exact gamma_{mono,2}`): complete proof of `c''(2) = -26 ln^2 2 + 32 ln 2 - 39/4`, unique positive root identity `D_gamma(2) * d/dm ln B_{d,gamma}(2) = gamma*(gamma - gamma_{mono,2})/16`, positivity `D_gamma(2) > 0` for all `gamma >= 1`, and strict interiority `m_{mono}^*(gamma) > 2` for `1 <= gamma < gamma_{mono,2}`.
- Clarified hypothesis (L) quantification and positivity of `B_{d,gamma}` (including `E_gamma < 0` on `[2, inf)` for `gamma >= gamma_{mono,2}`) and updated Abstract `beta_{mono}^*(gamma)` infimum domain to `{m >= 2 : E_gamma(m) < 0}`.
- Fixed Abstract cross-reference `Question 2` -> `Question 1` and replaced the unbacked `checked numerically on 2 <= m <= 60` remark with `(global monotonicity is open, Question 1)`.
- Upgraded `verify_boundary_locking_exponent.py` to interval-certify `c''(2)` and `gamma_{mono,2}` in addition to `c'(2)` and `gamma_{over,2}`, added exact integer 4th-root bisection for `m = 9/4` witnesses (`B_{3/2}(2) > B_{3/2}(9/4)` and `B_{d,2}(2) > B_{d,2}(9/4)`), printed chain margins, enforced CLI exit code `2` on unknown flags, and clearly separated interval-certified `m = 2` results from midpoint-evaluated witness checks.
- Updated Table 1 and Figure 1 captions with critical exponent labels, numerical method/grid disclosure (`m in [2, 20]`, 1200 points; `gamma in [1.0, 4.5]`, 140 points for Fig. 1), and hypothesis (L) scope.
- Added 3-line proof of uniqueness of `theta_m^*` and `c(m) < 1`, clarified imported background vs. KN1977/Schm2017, added Schmüdgen DOI `10.1007/978-3-319-64546-9`, and closed attainment (`E_gamma -> 0^-`) and MVT (`1 - g > 0` for large `m`) details.
- Added `h(m) := 2*sqrt(m)*c'(m)/(c(m)*(1-c(m))) <= gamma_{over,2}` reduction in Open Questions `Start here.` and cleaned `pdfkeywords` and `CITATION.cff` keywords.

## 1.0.3 — 2026-12-23
- Post-release review fix: replaced numerical root `2.1022037407` with exact closed-form `gamma_{mono,2} = sqrt(2)*(8*c'(2) - 1/2 - 2*c''(2)/c'(2)) ≈ 2.1022039990`, unique positive root; updated `raw/make_fig1.py`; retained hypothesis (L) in Section 5 closing sentence.

## 1.0.2 (2026-12-22)
- Post-release review fixes: corrected boundary-derivative wording in Abstract and Lemma 2 item 2; aligned verifier docstring; standardized page-1 author block and 4-part Open Questions lead-in.

## 1.0.1 (2026-12-22)
- Post-release review fixes: corrected defect asymptotic in eq. (1) to include `sqrt(m)`; scoped global boundary locking under hypothesis (L).

## 1.0.0
- Initial release of the boundary-locking exponent classification and closed-form ratio theorem.
