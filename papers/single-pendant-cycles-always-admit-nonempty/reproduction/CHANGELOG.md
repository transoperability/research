# Changelog

## 1.0.1 (2026-12-17)
- Addressed document/procedure fixes from the v1.0.0 audit: aligned `RUN_RECORD.md` with the exact `pdflatex` command, `SOURCE_DATE_EPOCH=1797312000`, and resulting PDF SHA-256; set the cover date line to `Version 1.0.1 · 17 December 2026` with `doi:10.5281/zenodo.25313562`; inserted the explicit `deg_S(x) = 0` subcase in Lemma 1 Case 1 (and clarified `S = B_0` in Case 2); corrected the `verify_pendant_cycles_avg_eq.py` docstring note about integer `divmod`; and added Section 3 (`Open Questions`).

## 1.0.0-rc3 (2026-12-17)
- Added `Acknowledgements` section specifying the `avg-EQ` payoff formulation and cycle emptiness / $3$- and $4$-vertex arc-decomposition theorems of Jung (2026, `doi:10.5281/zenodo.24984697`) and what they made possible here; no other mathematical or structural changes.

## 1.0.0-rc2 (2026-12-16)
- Repaired Proposition 1 (`prop:path-blocks`, Path-Block Stability) proof: replaced the false $2N - 2 \le (5N - 4)/3$ claim with the exact endpoint-utility bound for connected subpaths $S \subseteq P_{m-3}$ of size $s \ge 5$ ($u_S(x_i) \le (3N - 5)/2 < 3(N-1)/2$), eliminating $[4,\dots,4]$, $[1,4,\dots,4]$, and $[4,\dots,4,3]$, and resolved $[1,4,\dots,4,1]$ ($S = P_{m-3}$, $s \ge 6$) via the second-vertex bound $(5N - 3s + 8)/3 = (2s + 28)/3 < 3(s+3)/2$ ($5s > 29$), alongside explicit $s \le 4$ case analysis.
- Expanded `verification/verify_pendant_cycles_avg_eq.py` to 407 algebraic checks and added an explicit check for $m=9, N=10, S=\{2,3,4,5,6\}$.

## 1.0.0-rc1 (2026-12-15)
- Proved Theorem 1 (`thm:pendant-all-m`): every single-pendant cycle $C_m + e_{\mathrm{pend}}$ ($m \ge 3$) admits a nonempty strict core in `avg-EQ`, via Lemma 1 (claw sealing of $B_0 = \{0, 1, m-1, m\}$ for all $m \ge 5$) and Proposition 1 (path-block decomposition of $P_{m-3}$).
- Added pure-integer / `Fraction` verifier `verification/verify_pendant_cycles_avg_eq.py` covering exhaustive all-partition checks ($m=3,4,9$), exhaustive subset checks ($m=3,\dots,14$), $220$ rational inequality checks ($N=6,\dots,49$), and $3$ counter-checks.
