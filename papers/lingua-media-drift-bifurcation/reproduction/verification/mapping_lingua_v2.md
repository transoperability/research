# Mapping Document — `LINGUA_MEDIA_DRIFT_BIFURCATION`

STATUS: COMPLETE

## Correspondence to `arXiv:2606.28318v2`
- **C1 (Eq. 12 vs Eq. 14):**
  - Source fixed point: $x^* = M\tanh(\beta x^*/2)$ ($\beta=5$) vs. claimed Eq. (14) $x_{\mathrm{eq14}} = \frac{4}{5}\operatorname{acosh}(\sqrt{5M/2})$.
  - Lean theorem `eq14_double_angle_cleared` verifies the exact scaled algebraic identity from substituting $M = \frac{2}{5}s^2$ and $\tanh(2a) = \frac{2s t}{2s^2-1}$ ($t=\sqrt{s^2-1}$), reducing Eq. (12) satisfaction to $s^3\sqrt{s^2-1}/(2s^2-1) = \operatorname{acosh}(s)$.
  - `verification/verify_lingua_v2.py` numerically verifies the unique isolated crossing $M_0 \approx 0.640498925$, overestimation below $M_0$ ($M=0.41$), underestimation above $M_0$ ($M=1.0$, discrepancy $0.160249$), and nonzero residuals across `32` grid values of $M > 0.4$.
- **C2 (Asymmetric Saddle-Node Manifold):**
  - Lean theorems `asymmetric_cusp_linear_iff` and `fold_sum_am_gm_bound` prove exact unique inversion of $(f=0, f'=0)$ into the parametric cusp $(M_+(p), M_-(p))$ and the unconditional fold bound $M_+ + M_- \ge 4/\beta$.
  - `verification/verify_lingua_v2.py` independently checks all `10` witness points and a `4 x 19` $(\beta, p)$ grid to residual `< 1e-14`.
- **C3 (Effective 2-Block SBM Linearized Splitting Threshold):**
  - Lean theorems `sbm_split_threshold_iff` and `sbm_split_supercritical_pos` operate on scaled positive integers `(qM, q_pM, q_rho)` over `Nat` (`qM = 10*M`, `q_pM = 100*p_M`, `q_rho = 100*rho` in the checked witness regime) and prove the exact cleared-denominator equivalence (under positive denominators `q_pM > 0`) between zero anti-symmetric Jacobian eigenvalue and `M_split = 0.4 + 1.6*((1-p_M)/p_M)*rho`, plus supercritical sign positivity above `M_split`.
  - `verification/verify_lingua_v2.py` checks `16` `(p_M, rho)` configurations for exact zero eigenvalue and strict sign flip across `M_split +/- 0.05`.
