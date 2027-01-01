# Changelog

## 1.0.3 — January 2, 2027
Following post-release review of 1.0.2, applied the following delta repairs:
- Section 4, Remark (2): Fixed the factorwise normalised operator-Schmidt inner products (`<A,A'>_L = Tr(A^dagger A')/d_L`, `<B,B'>_R = Tr(B^dagger B')/d_R`, equivalently `sigma_j = s_j(V)/sqrt(d_L d_R)`) and added the realignment singular-value perturbation proof explaining why local terms vanish.
- Theorem 2 proof (`s_alpha < c_1`): Split the proof into `1/2 < alpha < 1` (Bernoulli on `delta = 1 - alpha`) and `alpha > 1` (`delta = alpha - 1`, `1 - u_0^{-2 delta} < 2 delta ln u_0 < 2 delta (u_0 - 1)`), and added `u_0 in (1, 3/2)` test pairs `(5, 4)` and `(3, 2)` to `verify_renyi_area_law.py` Check 2 (now 24 slope checks).
- Theorem 1: Added the `alpha -> 1` von Neumann limit and endpoint limits plus the `Delta_lambda` quadratic law corollary remark; noted that `R = 1` is excluded when `Delta_lambda > 0`.
- Theorem 2 & Theorem 3: Clarified `c_1, c_2` before Theorem 2 and assembled the `B_beta` chain inequalities for Ising and negative-sign swap at the end of Theorem 3's proof.
- Theorem 5: Replaced the `b^T g b = 0` wording with the exact local-shift optimality statement.
- Packaging & metadata: Updated `README.md` full title and removed deposited-PDF CHANGELOG wording; removed page-1 own version DOI line for the release candidate; tightened abstract under 200 words; aligned verifier comment `m <= 12` to `m <= 10` and relabeled Check 4's auxiliary factorial check in Table 1; standardized AI disclosure wording (in the reviewed candidate; the release step adds the version DOI and its release records to the deposited archive).

## 1.0.2 — January 1, 2027
- Post-release review repair: replaced the two previously open questions in Section 4 (the pairwise anticommuting three-qubit crossing case $J_1Z_1Z_2Z_3+J_2X_1X_2X_3+J_3Y_1Y_2Y_3$ and the fixed-system $\beta^{2\alpha}$ constant for $\alpha\in(1/2,1)$) with concise analytical remarks, and updated the `Open.`, `Start here.`, and Key idea `Limit left:` statements accordingly.
- Bumped version metadata to `1.0.2` and refreshed `SHA256SUMS`. Verifier script `verify_renyi_area_law.py` is unchanged from `1.0.1`.

## Version 1.0.1 — January 1, 2027
Following post-release review, five statements and proofs in `paper/main.tex` were repaired and strengthened:

1. **Theorem 1 (`thm:interp`) & Abstract**: Corrected the reversed hypothesis `p_i <= q` to `max_i p_i >= q = x^2` with `1/R <= x < 1`, defined `f_alpha(R, x)` and `Phi_alpha(R, q)` explicitly, and supplied the full proof via Holder's inequality, derivative monotonicity of `h(r)`, and `R`-monotonicity.
2. **Theorem 2 (`thm:ht`) & Abstract**: Replaced the unproved superlinear degree claim for the interpolated bound with the exact closed-form high-temperature linear slope `s_alpha = c_2 (u_0^{2-2alpha} - alpha) / (1 - alpha) < c_1` for all `alpha > 1/2`, `alpha != 1`, and added a Remark noting that the entropy itself can scale as `O(beta^{2alpha})` (e.g., for `H = eta X tensor X`).
3. **Theorem 3 (`thm:ising-swap`)**: Explicitly defined `eta, x, y, rho_0, rho_beta, C_beta, Delta_lambda`, separated the Ising-type coupling `H = eta X tensor X` from the negative-sign swap interaction `H = -eta S`, and added the corresponding eigenvalue proof.
4. **Theorem 5 (`thm:xyz`) proof**: Replaced the invalid all-positive sign-flip reduction with the exact two-sign-flip unitary reduction `J_x >= J_y >= |J_z|`, writing `J_z = sigma c` (`sigma = +-1, c >= 0`) and proving local-shift optimality via Bell-state marginals `I/2`.
5. **Theorem 4 (`thm:quad`) & Abstract**: Explicitly stated and proved `S_inf(Psi_beta) <= D(rho_0 || rho_beta) <= beta^2 Delta^2 / 8` via Petz's affinity bound (`[Lemma 4, Shiu-Huang 2026]`), Golden-Thompson, and Hoeffding's lemma, giving the strict crossover iff `0 < beta Delta < 4`.

## Version 1.0.0 — January 1, 2027
Initial release.
