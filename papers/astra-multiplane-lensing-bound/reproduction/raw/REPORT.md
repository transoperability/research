# Transfer recurrence and the proposed mixed-volume bound

## 1. Setup and Eliminated vs. Uneliminated Formulation
Consider a `K`-plane point-mass gravitational lens (`K >= 1`) with `g_j >= 1` point masses at distinct locations `xi_{j,l} in C` (`1 <= l <= g_j`), positive weights `m_{j,l} > 0`, cosmological coupling constants `eps_2, ..., eps_K in R` (`eps_1 = 0`), and source `y in C` (`arXiv:2302.11735v1` Eq. (3.9)). Writing `w_j = conj(x_j)` as independent variables on `(x, w) in C^{2K}` and clearing the single-plane denominators `D_j(w_j) = prod_{l=1}^{g_j} (w_j - conj(xi_{j,l}))` (`deg D_j = g_j`) yields the `2K` polynomial equations (with `x_0 := 0, x_{K+1} := y, w_{K+1} := conj(y)`):
- `F_j(x, w_j) := (x_{j+1} - (1 + eps_j) x_j + eps_j x_{j-1}) D_j(w_j) + N_j(w_j) = 0` (`1 <= j <= K`),
- `G_j(w, x_j) := (w_{j+1} - (1 + eps_j) w_j + eps_j w_{j-1}) D_j^*(x_j) + N_j^*(x_j) = 0` (`1 <= j <= K`),
where `deg N_j <= g_j - 1` and `deg D_j^* = g_j`.

The paper retains intermediate positions in the cleared equations. The comparison with Perry's general formula is arithmetic.

## Jacobian reduction

Away from lens poles, each physical image has a unique lifted position and conjugate tuple. At a nondegenerate image the complex Jacobian of the cleared system is nonsingular. With the variable and row orders fixed in the paper, the intermediate equations eliminate by a triangular Schur complement. At the root, denominator clearing scales the paired rows by the denominators and their conjugates. The multiplier on the determinant is the product of their squared moduli. The exact arithmetic checker evaluates this identity at the specialization described in the paper.

## Transfer values

The Lean file proves that the three-state recurrence reduces to the two coordinates
`(u_j,v_j) = ((1+g_j^2)u_{j-1}+g_j v_{j-1}, 2g_j u_{j-1}+v_{j-1})` starting at `(1,0)`.
The checker enumerates the weighted subset pairs on 52 finite profiles and compares them with the recurrence. At two planes `u_2=(1+g_1^2)(1+g_2^2)+2g_1g_2`, with value 33 at masses (2,2) compared with Perry's 41. At unit masses the transfer gives `2 * 3^(K-1)`. The Lean comparison with the Perry and Petters expressions is a comparison of numbers.

## Support question

The adjacent-plane envelope has mixed volume 25 at (2,2), whereas the transfer gives 33. A general bound from this approach requires support containment for the cleared equations and a mixed-volume calculation for suitable supports. The resultant checks compute degrees after the specified factor removal. Root counts additionally require the separation and squarefreeness conditions discussed in the paper.
