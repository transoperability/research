# Prediction record — minimum seed spaces for rectangular binary Toeplitz hashing
Recorded 2026-12-05, before the computation.

Setting: n input bits, m output bits, L = n + m - 1, d0 = max(n,m), h = min(n,m).
Consider all W ⊂ F2[z]_{<L} with dim W = h - 1 that contain no D·Q with deg D < n, deg Q < m, both nonzero.

Established fact (sufficient and necessary within the f-multiple form): if W = f·F2[z]_{<h-1} with
deg f = d0, then W is equidistributed if and only if every irreducible factor of f has degree at least h.

Prediction: for every cell with 2 <= h < d0 and d0 + h <= 18, the optimal W is of the f-multiple form
(no non-multiple counterexample). The count equals the number of degree-d0 polynomials all of whose
irreducible factors have degree at least h.

Falsification condition: any cell in which a W that is not an f-multiple occurs.
