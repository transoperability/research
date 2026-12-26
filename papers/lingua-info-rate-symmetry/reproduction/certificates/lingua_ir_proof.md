# Formal & Empirical Proof Certificate (`LINGUA_INFO_RATE_SYMMETRY`)

## 1. Exact Mathematical Lattice of Word-Boundary Conditional Entropy
Let $(Y_{t-1}, Y_t)$ denote consecutive linguistic units and $B_t \in \{0, 1\}$ indicate whether $Y_t$ is word-initial. Coupé et al. (2019, Eq. 4) condition on
$$X_{\text{within},t} = \begin{cases} \varnothing & \text{if } B_t = 1, \\ Y_{t-1} & \text{if } B_t = 0. \end{cases}$$
Because $\sigma(X_{\text{within},t}) = \sigma(B_t, (1 - B_t) Y_{t-1})$, we have two exact non-negative mutual-information identities relative to the common refinement $(Y_{t-1}, B_t)$:
$$H(Y_t \mid X_{\text{within},t}) - H(Y_t \mid Y_{t-1}, B_t) = p_{\text{init}}\, I(Y_t ; Y_{t-1} \mid B_t = 1) \ge 0,$$
$$H(Y_t \mid Y_{t-1}) - H(Y_t \mid Y_{t-1}, B_t) = I(Y_t ; B_t \mid Y_{t-1}) \ge 0.$$
Neither $H(Y_t \mid X_{\text{within},t})$ nor $H(Y_t \mid Y_{t-1})$ uniformly upper-bounds the other: on the explicit 8-symbol cyclic sequence `"01 10 01 10"` (word length $2$), $H(Y_t \mid Y_{t-1}, B_t) = 0$, $H(Y_t \mid X_{\text{within},t}) = 1/2$, and $H(Y_t \mid Y_{t-1}) = 1$.

## 2. Discrete Dispersion Invariance & Non-Uniform Reversal
For any positive finite list $x = (x_1, \dots, x_n)$, integer variance numerator $V(x) = n \sum x_i^2 - (\sum x_i)^2 \ge 0$ (`cauchy_schwarz_nat`) and mean-square numerator $M(x) = (\sum x_i)^2$ obey exact scaling invariance `V(c*x) * M(x) = V(x) * M(c*x)` (`cv_sq_scale_invariant`).
For rates $(1,2,4)$ and weights $(3,6,4)$, the products are $(3,12,16)$. The covariance numerator is $3\cdot31-7\cdot13=2>0$, but the squared population coefficient decreases from $14/49$ to $266/961$. The theorem `cv_sq_contraction_with_positive_covariance` checks the two strict inequalities. A common weight preserves CV, and the sign of the covariance alone cannot explain the changes in the observed corpus subsets.

For the opposite entropy ordering, use a cycle of two one-letter words `0 1`. Every position is an onset and the predecessor determines the next bit, so $H(Y_t\mid X_{\text{within},t})=1$ and $H(Y_t\mid Y_{t-1})=0$.
