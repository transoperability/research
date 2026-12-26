# Certificate & Algebraic Proofs — `MATHEMATICA-erdos-szekeres-es7`

## Theorem 1 (Exact 4-Set Parity-XOR Reduction)
Let `q = (a < b < c < d)` be 4 planar points in general position, and consider the 4 cyclic triple orientations `(l0, l1, l2, l3) = (chi(a,b,c), chi(b,c,d), chi(c,d,a), chi(d,a,b)) in {+,-}^4`. By exhaustive evaluation over all `4! = 24` cyclic orders of a convex quadrilateral and a triangle with an interior point:
- The `6` realizable convex patterns `{++++, ----, ++--, --++, -++-, +--+}` are **all** of even Hamming weight (`0, 2, 4`).
- The `8` realizable non-convex patterns are **all** of odd Hamming weight (`1, 3`).
- The remaining `2` even-weight patterns `{+-+-, -+-+}` are **unrealizable** in the plane.

Therefore, introducing `1` indicator `y_q` with `8` clauses per 4-set (`6` length-5 clauses forbidding `y_q = 1` when `q` is any convex even pattern, plus `2` length-4 clauses forbidding `+-+-` and `-+-+`) and replacing `8 * C(k, 4)`-literal k-set clauses with `C(k, 4)`-literal clauses `\bigvee_{q \in \binom{K}{4}} y_q` preserves exact satisfiability while reducing `(n=33, k=7)` variables from `578,336` to `46,376` (`12.47x`) and 4-set clauses from `2,905,320` to `327,360` (`8.88x`).

## Theorem 2 (Signotope `4`-Ternary Convexity Criterion)
For `x`-sorted points `0 < 1 < ... < n-1`, let `(x_1, x_2, x_3, x_4) = (chi(a,b,c), chi(a,b,d), chi(a,c,d), chi(b,c,d))`. Monotonicity (`8` ternary clauses forbidding `010` and `101` in any 3-subsequence) leaves `8` monotone patterns, of which exactly `{----, ++++, --++, ++--}` are convex and `{---+, -+++, +++-, +---}` are non-convex. Hence `q` is non-convex iff `(x_1 != x_4) AND (x_2 == x_3)`, which is blocked on `y_q = 1` by just **`4` ternary clauses**:
`(x_1 v x_4 v -y_q)`, `(-x_1 v -x_4 v -y_q)`, `(-x_2 v x_3 v -y_q)`, `(x_2 v -x_3 v -y_q)`.

## Theorem 3 (Standalone Verified Lower Bounds `ES(5) = 9`, `ES(6) >= 17`, `ES(7) >= 33`)
- Pure-Python `2,287`-step LRAT replay verifies UNSAT of `ES(5) = 9` (`n=9, k=5 sig_12`: `210` vars, `1,638` clauses).
- Explicit general-position integer planar sets `P_8`, `P_16`, `P_32` in `witnesses_es7.json` satisfy `collinear = 0` and `max_convex_k(P_8) = 4`, `max_convex_k(P_16) = 5`, `max_convex_k(P_32) = 6`, establishing `ES(7) >= 33`.
