# Changelog

## Version 1.0.3 (24 December 2026)

- Must-fix proof and citation updates (previous public version DOI `10.5281/zenodo.25543535`, Concept DOI `10.5281/zenodo.25397773`):
  - **Theorem 2 statement & proof**: restored the explicit condition `2v > Rd` alongside `p_1 + p_L <= 1` (resolving the `2v < Rd` negative-`p_L` side-condition gap, e.g., `(1/2, 1/5, 9/200)`); added the converse `only if` proof for `v >= R^2 d / (2R - d)`.
  - **Theorem 2 proof (sign conditions & existence)**: proved strict positivity of the denominator `Rp(S) - d/2 > 0`, bounds `0 <= b < R` via `E[(R - t_+)^2 1_E]`, nonnegativity of atomic weights `p_1 >= 0` (from Cauchy--Schwarz `p(S)S >= d^2/4`) and `p_b > 0`, and existence of a maximizer `S*` by continuity on the compact feasible set of `S`.
  - **Theorem 1 statement & proof**: noted `t_R <= R` follows automatically from feasibility (`L_SV <= E[t_+^2] <= Rd/2`); added the algebraic nonnegativity check for the part-1 middle weight (`v >= L^2 d / (2L - d)`), the `s_- <= L` derivation for part 2, and explicit expectation evaluations `E[q(Y)] = 2 L_SV^2 / d` in both parts.
  - **Section 1 & Theorem 3**: added the definition of unimodality on `[0,1]` and citations to Khintchine (1938) and Dharmadhikari & Joag-Dev (1988, Theorem 1.3).
  - **Metadata**: updated house block to Version 1.0.3 with both `transoperability.com` and `transoperability.org` URLs and previous public DOI `10.5281/zenodo.25543535` (no placeholder DOI). External repository metadata title must read `2× / 9/2×` (matching manuscript title; flagging `7/9` typo for repository metadata update).

## Version 1.0.2 (22 December 2026)

- Post-release review fixes:
  - Theorem 2 (and proof): replaced the incomplete side conditions `2v >= Rd` and `s_L <= L` with the exact necessary and sufficient condition `v >= R^2 d / (2R - d)` (equivalently `p_1 + p_L <= 1`, which also guarantees `2v - Rd > 0`), and added the exact one-variable maximum formula `max_{S in [L_SV, S_+]} {R S - (Rd/2 - S)^2 / (R p(S) - d/2)}` with proof and 3-atom attainment law for `v < R^2 d / (2R - d)`.
  - Abstract: scoped the closed-form upper envelope accurately so the first term is attained iff `v >= R^2 d / (2R - d)` and the sharp value below that threshold is the Theorem 2 one-variable maximum; clarified that dual certificates are checked on a 201-point grid while the general proofs are analytic.
  - Table 1 (rows `(1/3, 1/5, 1/15)` and `(1/4, 1/5, 3/40)` and caption): replaced the inactive `R^2 d / 2` upper bounds (`2/45`, `9/160`) with the active Theorem 2 minimum `R U_SV` (`(5+sqrt(10))/225 ≈ 0.03628`, `3(15+sqrt(105))/1600 ≈ 0.04734`) with numerical sharp values noted, labeled `R U_SV (not attained)`.
  - Theorem 1 item 2 (and proof): wrote `q_SV` explicitly for `v > d^2` (`a = s_-`, `b = t_R`, `c = -b^2 / (a^2 - b^2)`) and handled the boundary `v = d^2` directly (`Y = mu ± d` w.p. `1/2`, `kappa_+^3 = d^3/2`, no exact piecewise-quadratic certificate when `d < L`).
  - Section 1 (and Abstract): removed the false reflection reduction `Y -> 1 - Y` and the unnecessary restriction `mu <= 1/2` / `R >= L`; stated Theorems 1 and 2 for all `mu in (0, 1)`.
  - Non-blocking cleanups: fixed `(y-mu)^2 - L t_- <= t_+^2` in Theorem 1 proof; cited reference `[1]` in Section 1; removed duplicate conflicting v1.0.2/concept DOI lines from the header; standardized the house block, 4-part `Open Questions`, `Acknowledgements.`, and `Use of AI tools.`.
  - Verifier (`verify_mmv_upside_cubic_envelopes.py`): removed assertions (`ASSERTS=0`, `FLOATS=0`), added dual-mode `-I -B` / `-O -I -B` parity and `--negative`, and added exact checks for `q_SV`, the `(1/2, 1/4, 7/100)` side-condition counterexample, the `v = d^2` boundary, and the `mu > 1/2` reflection counterexample (`SUMMARY=7/7`).

## Version 1.0.1 (22 December 2026)

- Post-release review fix:
  - Corrected Table 1, row `(1/3, 1/5, 1/15)`, column `U_cub` from `<= 4/135` to `<= 2/45` (`R^2 d / 2 = (4/9)(1/5)/2 = 2/45`).
  - Clarified in the Table 1 caption that `2/45` and `9/160` are Theorem 2 upper bounds `R^2 d / 2` (not claimed sharp).
  - Extended `verify_mmv_upside_cubic_envelopes.py` to check `ub2 == 2/45`, `ub3 == 9/160`, and the feasible witness law with `kappa_+^3 = 37/1125 <= 2/45`.
  - Added `CITATION.cff`, `CHANGELOG.md`, `README.md`, `RUN_RECORD.txt`, `out_norm.txt`, and `out_opt.txt`; standardized the verbatim AI disclosure statement.

## Version 1.0.0 (17 December 2026)

- Initial release.
