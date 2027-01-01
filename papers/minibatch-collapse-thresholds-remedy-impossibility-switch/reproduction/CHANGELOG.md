# Changelog

## 1.0.1 — 2027-01-01

- Fixed the infeasible small-$\lambda$ bound in Theorem 2(1) ($0 < \lambda < \frac{1}{N-1}$): replaced $\delta = 1/2$ with the feasible witness $\delta = \frac{N-2}{2(N-1)}$, yielding $1 - L_\lambda \ge \frac{(N-2)(2-N\lambda)}{4(N-1)} > 0$. Corrected the interior $\delta^*$ range to $(0, \frac{N-2}{2(N-1)}]$, replaced "attains the half-dead infimum" with "approaches the half-dead value", and added a complete proof of Theorem 2(1)--(2).
- Added $\alpha, \beta > 0$ condition to the cross-monomial loss $L_{\alpha,\beta}$ in Abstract and Theorem 2(2), and qualified hard-$L_2$ uniqueness as a function of the hard load alone.
- Explicitly credited Liu et al.\ (arXiv:2612.49105v1, Appendix D.2, Proposition D.2) for the fixed-load expected IID minibatch infimum formula, and specified the limiting two-active witness gate and Figure 1 caption ("Witness loss", not always optimal).
- Added formal definitions of $L_{\mathrm{sw}}$, $f_i$, $P_i$, $L_{\mathrm{sw}}^{(T)}$, and $C_K(a,b)$, added Fedus, Zoph, and Shazeer (2022, arXiv:2101.03961) to the bibliography, and restricted Proposition 1's strict Heavy-Anchor dominance to $K < N < N_*(K)$.
- Updated Open Question 1 to note that the two-active witness is not optimal in general (e.g., $(N,T,k)=(3,10,2)$ gives $33/40 < 1 - 289/2160$).
- Aligned the Part 4 comment in `verification/verify_switch_topk.py` with $\delta^* = (1-\lambda)/(2\lambda(N-1))$.
- Removed the unminted own-version DOI line and legacy URL-wrapping macros from page 1, removed the trailing slash from the author website URL, and moved concept and prior DOIs under `identifiers:` in `CITATION.cff` (in the reviewed candidate; the release step adds the version DOI and its release records to the deposited archive).

## 1.0.0 — 2026-12-31

- Initial release of "Minibatch collapse thresholds and remedy impossibility for Switch routing".
- Explicitly credits Kunal Tyagi (hexagonmath.org/2612.07272, December 24, 2026) for the exact Top-K Switch-loss global infimum, crossover N*(K) = 4K^2 - 3K, and benchmark evaluations 4/7 and 8/57 (independent pure-integer re-verification only).
- Presents sharp IID minibatch collapse threshold T(N-1) > N (Theorem 1) and cross-monomial / soft-L2 remedy impossibility vs. hard-L2 uniqueness (Theorem 2).
- Includes standalone pure-integer verifier (verification/verify_switch_topk.py) with zero floats, zero division/modulo operators, zero assert statements, and negative controls 1..4.
