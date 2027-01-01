# Changelog

## 1.0.4 (2026-12-13)
- Added Theorem 4 (Exclusive Case Elimination) in Section 5: proves `|E(t)| <= max(A+B+C, H) = A+B+C` via Corollary 2 exclusivity, yielding `F_new(n,L) = D(A+B+C) + H < F(n,L) < T(n,L)` with leading coefficient `n*2^{2n-1} + n*(2n-1)*2^n` for `n >= 3` (removing `n^2`) and `F_new(2,L) = 52L + 28`, explicitly separated from the historical Lean 4 checks.
- Added Theorem 5 (Projective Infinity Facet Bound) in Appendix A.3: replaces the `12L^2 - 6` 3D truncation bound with `E <= 3V <= 3L^2` (and `E <= V + 1 <= L + 1` in 2D) via projective compactification `f(x) = x / (1 + sum x_i)` and Euler's planar graph bound.
- Clarified in Section 1 that midpoint-irreducibility in Theorem 1 is relative to `G`.
- Extended `verification/verify_gomory_edges_4n.py` with checks #10 (`F_new < F < T`, `A+B+C >= H`, `(2n-3)`-th finite differences) and #11 (1,000 exact rational barycentric compactification identities and 2D `E <= V+1 <= L+1`), keeping pure-integer AST compliance (`divs=0, asserts=0, floats=0`).

## preliminary 1.0.3 (2026-12-13)
- Added Proposition 1 in Section 5 giving the exact leading coefficient of `L^{2n-3}` in `F(n,L)`, namely `(n/2)*4^n + n*(2n-1)*2^n + n^2` for all `n >= 3` (with `F(2,L) = 57L + 29`), and proving the strict ratio bound `< (1/2)*(2/3)^{n-1}` for all `n >= 3`.
- Upgraded `verification/verify_gomory_edges_4n.py` to pure-integer AST compliance (`int_comb`, `os.path.join`, zero `ast.Div` / `float` / `assert` / `math`), added check #9 for the exact leading coefficient and ratio bound, and replaced internal control labels with `positive3d` / `boundary_checks`.
- Aligned metadata (`pdfauthor`, `pdftitle`, 4 common keywords, `.com`/`.org` websites, `CITATION.cff` `date-released: ""`). Lean 4.35.0 module `verification/GomoryCornerEdges4N.lean` is preserved byte-for-byte (not re-run in this container).

## 1.0.2 — 2026-12-09
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.1.

## 1.0.0 — 2026-12-03
- First public release.
