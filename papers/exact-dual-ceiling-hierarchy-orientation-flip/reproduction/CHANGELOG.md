# Changelog

## 1.0.1
- Fixed admissible moment domain lower bound from post-release review: for $L < d \le d_{\mathrm{harm}}(L,M)$, the true lower boundary is $v_{\min}(d;L) = v_L(d;L) = L^2 d/(2L-d)$ (attained uniquely by $\{-L, Ld/(2L-d)\}$), so the strip $d^2 \le v < v_L(d;L)$ is infeasible whenever $d > L$.
- Updated the quadratic root equivalence in Section 3 to $r_+(d,v) \le S \iff (d \le S \text{ and } v \le v_{\mathrm{ceil}}(d;S))$ and corrected Regime 1 for $d > L$ (collapsing to the boundary $v = v_L$ with $r_- = L < r_+ \le M$).
- Updated Theorem 2's admissibility hypothesis to $v_{\min}(d;L) \le v \le v_{\mathrm{hi}}(d;L,M)$, noting that the algebraic identities hold for all $v \in \mathbb{R}$.
- Added Check 6 (`DOMAIN_LOWER_BOUND_FEAS_CHECKS=5/5`, including the counterexample $(d,v,L,M)=(6/5,29/20,1,2)$) to `verify_asym_dual_ceiling.py`, raising the suite to `SUMMARY=6/6`.
