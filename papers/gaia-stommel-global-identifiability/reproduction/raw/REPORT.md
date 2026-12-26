# Global Structural Identifiability and Exact Negative L-SERC Separation in the Nonsmooth Stommel Two-Box Climate Model

## 1. Context & Open Challenge (`arXiv:2403.12930v1`)
Stechlinski, Eisa, and Abdelfattah (`arXiv:2403.12930v1`, Eq. (33a)–(33b); TAC 2025) analyzed the nonsmooth Stommel two-box thermohaline circulation ODE
$$\dot{T} = \theta_1 + u_1(t) - T - T|T - V|, \qquad \dot{V} = \theta_2 + u_2(t) - \theta_3 V - V|T - V|, \qquad y(t) = \max(T(t), T_{\min}).$$
They observed full-rank local L-SERC (`natural identifiability`) on non-switching segments, hypothesized structural identifiability, and left both **global nonsmooth structural identifiability** and an explicit **negative L-SERC test** open (`§VI`).

## 2. Main Results
1. **Exact Nonsmooth Differential-Algebraic Elimination & Cubic Algorithmic Negative L-SERC Test:**
   Along any non-saturated smooth branch (`T(t) > T_min`, `s = sgn(T - V) in {+1, -1}`), substituting `R := s*T*(T - V) = theta_1 + u_1 - T - T'` eliminates `V` cleanly via the identity `E(t; theta, s) := T^2*((theta_1 - theta_2) + (theta_3 - 1)*T + u_1 - u_2) - s*(T*R' - R*T' + theta_3*T*R + R^2) = 0`. Since `E` is linear in `(theta_2, theta_3)` with `theta_2`-coefficient `-T^2` independent of `theta_1`, eliminating `(theta_2, theta_3)` from three consecutive jet equations produces a univariate polynomial of degree `<= 3` in `theta_1` for each sign `s in {+1, -1}`, yielding an exact finite algorithmic Negative L-SERC solver (`<= 6` algebraic branches total).
2. **Strict Separation (`Rank-5 L-SERC != Global Identifiability`) via Two Exact Mechanisms:**
   - **(A) Global AMOC Reflection Twin (`theta_3 = 1`, `u_1 - u_2 === c` constant):** `(T, V, theta_1, theta_2, 1)` and `(T, 2T - V, theta_1, 2*theta_1 + 2c - theta_2, 1)` yield bit-identical `T(t)` for all `t >= 0` across arbitrary switchings `T = V`, while `det(J_5) = -2147/28800 != 0` at `(3, 11/10, 1, T_0=2, V_0=1/2)`. Non-constant forcing imbalance `u_1(t) = t` immediately breaks the twin symmetry.
   - **(B) Positive-Orthant 3-Way Darboux Invariant Line Collision (`theta_1' = 2*theta_1`, `s' = +1`, plus `s'' = -1`):** Along the invariant line `V_1(T) = (7/10)*T + 7/12`, three strictly positive parameter triples `(2, 539/360, 3/4)` (`V_0 = 49/12, s = +1`), `(4, 611/360, 3/4)` (`V_0 = 221/60, s = +1`), and `(2, 10663/4680, 59/52)` (`V_0 = 71/12, s = -1`) produce identical `T(t)` to all orders (`40/40` Taylor match) without switchings or saturation, while `det(J_5) = -5274997/414720 != 0` (full L-SERC rank `5`).
3. **Zero-Salinity Decoupling (`V = 0, theta_2 = 0, u_2 = 0`) & Transversal Switching Pinning (`T(t_c) = V(t_c)`):** Any transversal crossing directly pins `theta_1 = T(t_c) + T'(t_c) - u_1(t_c)` with second-derivative jump `T''_+ - T''_- = -2*T(t_c)*|T'(t_c) - V'(t_c)|`.

## 3. Formal & Computational Verification
- `verification/StommelNonsmoothIdentifiability.lean` (`Init`-only Lean v4.35.0, `-DwarningAsError=true`, `0 sorryAx`).
- `verification/verify_stommel_identifiability_20261203.py` (`/usr/bin/python3 -I -B`, `0` asserts, `0` floats, `13/13` checks PASS).
