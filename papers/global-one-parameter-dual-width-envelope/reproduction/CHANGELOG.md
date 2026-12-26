# Changelog

## 1.0.3 — 2026-12-24
- Fixed the side-condition Remark after Proposition 1: clarified that $\pm B_{\mathrm{rad}}$ are the third moments of the two orientations of the centered two-point law with MAD $d$ and variance $v$, which both fit in $[-L,R]$ (spanning width $2B_{\mathrm{rad}}$) exactly when $d \le m = \min(L,R)$ and $v \le m^2 d/(2m-d)$, and in any case $2B_{\mathrm{rad}}$ is not an upper bound for $\mu_3^{\max}-\mu_3^{\min}$.
- Added exact attainment statement in Corollary 1: for $R^2 d/(2R-d) \le v \le d/2$, $U_{\mathrm{kc}}(L,d,v)$ is attained by the three-point law on $\{-a,0,R\}$ ($a=2v/d-R$), so for $v \ge \max\{L^2 d/(2L-d), R^2 d/(2R-d)\}$ the exact width is $(2v/d)(d-2v)$; corrected branch count from "up to four-branch" to "at most three branches at fixed $L$".
- Refined Table 1 and Section 1 wording: defined $v_{2\mathrm{pt}}^R = R^2 d/(2R-d)$ on first use; changed floor-collapse row to $23/23$ floor pairs ($d \le \min(L,R)$); documented grid multiplicity ($1{,}150$ distinct points across $30\times 41$ indices, two degenerate intervals at $L=3/5, d\in\{2/5, 11/25\}$); removed the absent counterexample reference from Table 1 caption; added admissible-split phrasing to Open Questions.

## 1.0.3 — 2026-12-23
- Post-release review alignment: updated header, `README.md`, `RUN_RECORD.txt`, and `CITATION.cff` to `Version 1.0.3, 23 December 2026` and record DOI `10.5281/zenodo.25552722` (noting previous version `10.5281/zenodo.25424785`).
- Added external classical lineage in Section 1 and References: Bhatia and Davis (2000, `doi:10.1080/00029890.2000.12005203`), Sharma, Gupta, and Kapoor (2010, `doi:10.7153/jmi-04-32`), and Meer and Weeks (2024, `doi:10.1371/journal.pone.0297862`), contrasting Sharma's variance-skewness bound with our MAD-constrained mean-free width envelope, plus a descriptive-label note for companion Zenodo records `[4]–[17]`.
- Scoped "mean-free law" explicitly to $v \ge \frac{d}{4}\max(L,R)$ in the abstract, Corollary 1 title, and Figure 1 caption; quantified non-sharpness at counterexample 1 ($W_{\mathrm{kc}} = 35/648 \approx 1.458 \times 1/27$); stated the exact 6-ratio grid rule in Section 3; deduplicated the repeated `2B_rad` numerical-comparison caveat.
- Fixed the duplicated website URL in the header (`transoperability.com` and `transoperability.org`), removed branding keywords from `pdfkeywords`, body Keywords, and `CITATION.cff`, adopted the four-part `Open Questions` structure (`Settled.`, `Open.`, `Decisive step.`, `Start here.`), and standardized `Acknowledgments.` and `Use of AI tools.` wording.
## 1.0.2 — 2026-12-22
- Tightened Open Question 1, Introduction, Corollary 1, Table 1, and Discussion following post-release review: clarified that `W_kc` is a non-sharp piecewise-algebraic upper bound, that `v=d/4` maximizes the closed form over `v` without always lying in `T_L`, that the 30 upper-wall pairs (`v=d/2`) are extra points outside the 1,230 grid, and that the slack check tests 5 sample points per interval while the all-`y` claim rests on the algebraic proof of Theorem 1.
- Added the second exact three-point counterexample (`L=R=1/2`, `d=11/120`, `v=17/1440`, support `{-1/12, 1/12, 1/2}` with masses `{11/20, 43/100, 1/50}` and its mirror: `mu_3 = +/-7/2880`, width `>= 7/1440 > 2*B_rad`) as check 12 in `verify_mmv_width_envelope.py`.
- Removed internal notice tags from text and verifier comments, removed the bare acronym from metadata/keywords, and updated `CITATION.cff` (`type: article`, omitted the release date field).

## 1.0.1 — 2026-12-20
- Clarified in the Abstract, Table 1, Figure 1 caption, and Discussion that `2*B_rad(d,v)` is a numerical comparison with the two-point radical expression and does not establish a bound on the width over all feasible laws (following post-release review).
- Added the exact three-point counterexample (`L=R=1/2`, support `{-1/6, 1/6, 1/2}` with masses `{2/3, 1/6, 1/6}` and its mirror: `d=2/9`, `v=7/108`, third moments `+/-1/54`, width `>= 1/27`, squared width `1728/1259712 > 1715/1259712 = (2*B_rad)^2`).
- Added Proposition 2 giving the valid closed-form Cauchy-Schwarz width cap `min(W_kc, 2*(M+d)*sqrt(v*(v-d^2)))` (`M = max(L,R)`), vanishing on feasible portions of both `v=d^2` and `v=d/2`, and revised Open Question 1 accordingly.
- Added the version note referencing companion publication `doi:10.5281/zenodo.25423677` (Theorem 1) for the 626 upper-band endpoints.
- Extended `verify_mmv_width_envelope.py` from 9 to 11 exact rational checks (dual-mode identical, negative control exit 2).

## 1.0.0 — 2026-12-20
- Proved the global one-parameter piecewise-quadratic dual upper bound `U_kc(L, d, v)` across the entire feasible trapezoid `T_L`.
- Established the universal mean-free width law `W_kc(L, d, v) = (2v/d)(d - 2v) <= d/4` for `v >= max(L, R)d/4` (`1,133/1,230` benchmark points), collapsing to `0` on all `30/30` upper-wall pairs.
- Proved the exact two-point radical identity `mu_3^2 = 4v^3(v - d^2)/d^2` and verified the comparison split (`2B_rad <= W_kc`: 815; `W_kc < 2B_rad`: 415).
