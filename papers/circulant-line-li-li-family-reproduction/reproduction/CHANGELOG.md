# Changelog

## 1.0.1 (2026-12-25)
- **Bound-minimum scoping:** Scoped the `m = 7` (`22/23`) optimum claim in the title, theorem, verifier docstring, and verifier summary line (`GLOBAL_MIN_UPPER_BOUND`) to the minimum of the certified upper bound `P(m)/S(m)`, noting that exact tightness for `m >= 8` remains open.
- **Coding-range scoping:** Scoped the coding result in the introduction and verifier docstring to the verified parameter ranges (`m = 3..12` over `F_3`, `m = 5, 6, 7` over `F_4`), stating `C(G_m) = 1` for all `m >= 3` as a conjecture.
- **Fixed-code minimality & `N = 15` scan:** Added the explicit definition of `M_ZLL`, its coordinate-swap symmetry `P M_ZLL P = M_ZLL`, the exhaustive `N = 15` scan (`1,092` ordered triples, unique hit `(1, 6, 4)`), strict unknown-flag CLI rejection, and Table 2 listing all six `4 <= N <= 14` hits plus the unique `N = 15` hit.
- **Proof, frame formula, and bibliography refinements:** Added the signed-step walk argument in Section 3 and renamed total distance `D(m)` to `S(m)`; added the finite-frame rate formula `2B/(2B+6m-2)` with minimal `B = 379, 379, 441` checks; corrected Allerton 2004 pages to `11--19`, expanded `Xindan Zhang`, removed the pending DOI notice from page 1, listed both `www.transoperability.com` and `www.transoperability.org`, paraphrased the minimality remark from `arXiv:2612.32008v1` indirectly, and ordered topical keywords first.

## 1.0.0 (2026-12-23)
- Initial candidate lifting the 15-vertex Li--Li counterexample of Zhang, Li, and Li (`arXiv:2612.32008v1`) into the infinite circulant-line family $G_m$ ($N = 3m$, $D_m = (1, m-1, m+1)$, $m \ge 3$).
- Proved the closed-form routing upper bound $r_{\mathrm{route}}(G_m) \le (4m^2 - 9m - 1)/(4m^2 - 7m - 9) < 1$ for all $m \ge 5$ and the unique global bound minimum identity $23P(m) - 22S(m) = (m-7)(4m-25)$ at $m = 7$ ($22/23$).
- Included exact pure-integer path-flow tightness certificates for $m = 3, 4, 5, 6, 7$ and the exhaustive `3,003`-triple scan over $4 \le N \le 14$.
- Cited the prior disproofs (`arXiv:2610.10108v1`, `arXiv:2610.09367v2`) and the sibling planar family (`arXiv:2612.32026v1`) separately, and noted general graphs with $N < 15$ and the 24-vertex six-terminal instance as open.
