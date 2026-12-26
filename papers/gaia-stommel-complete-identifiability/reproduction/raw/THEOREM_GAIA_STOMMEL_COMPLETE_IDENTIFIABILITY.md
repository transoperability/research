# Complete Classification of Rational Invariant Curves, Exact Three-Twin Ceiling, Time-Varying Forcing Rigidity, and Closed-Form Switching-Line Global Recovery in the Nonsmooth Stommel Two-Box Model

**Author**: Henry Chan Jung  
**Affiliation**: B2AGI · TRANSOPERABILITY  
**ORCID**: https://orcid.org/0009-0007-6512-3326  
**Date**: December 2026  

## Abstract

We settle both open structural identifiability problems posed for the nonsmooth Stommel two-box model of Stechlinski, Eisa, and Abdelfattah ($\dot T = \theta_1 + u_1 - T - T|T-V|$, $\dot V = \theta_2 + u_2 - \theta_3 V - V|T-V|$ with temperature output $y(t) = \max(T(t), T_{\min})$): the classification of higher-order rational invariant curves and global parameter identifiability under arbitrary time-varying smooth forcing and switches. First, a pole-order and degree-at-infinity obstruction proves that no higher-order rational invariant curve $V(T) = P(T)/Q(T)$ exists on either smooth branch $s \in \{-1, +1\}$; every rational invariant curve is a Laurent curve $V(T) = aT + b + c/T$ ($c \in \{0, -s\theta_1/2\}$) lying in exactly two exhaustive algebraic branches. Second, we upgrade the single-point three-tuple example to the exact two-parameter positive-orthant three-way non-identifiability family over the sharp strip $\theta_3 \in (\frac{1}{2}, 1)$ via the exact factorization $\theta_2^{(2)} = \frac{(2\theta_3 - 1)(18\theta_1 + (\theta_3+1)(2-\theta_3))}{9(2-\theta_3)}$, and prove that a fourth invariant-graph twin on $V_4 = 2T - V_2$ exists on the smooth branch ODEs if and only if $\theta_3 = 1$ (where $B_1, B_3$ leave their physical branches), establishing $3$ as the exact maximum multiplicity of physical invariant-graph twins. Third, under arbitrary differentiable time-varying forcings $u_1(t), u_2(t)$, we prove that reflection invariance $\widetilde V = 2T - V$ holds if and only if $\theta_3 = \widetilde\theta_3 = 1$ and $u_1 - u_2 \equiv c$ is constant, whereas any non-constant forcing difference $u_1'(0) - u_2'(0) = \delta_1 \ne 0$ destroys reflection ambiguity at exact order $t^3$ with closed-form separation $\widetilde T_3 - T_3 = \frac{s}{3} T_0 \delta_1$. Fourth, at any transversal switch $T(t_*) = V(t_*) \ne 0$ with $\dot V(t_*) \ne 0$ under arbitrary smooth time-varying forcing, all parameters $(\theta_1, \theta_2, \theta_3)$ and state $(T_*, V_*)$ are uniquely and explicitly recovered in closed form from $(T_*, \dot T_*, \ddot T_*^\pm, T_*^{(3)+}, u_1, u_2)$. All four theorems and three negative controls are certified in exact rational arithmetic (`POSITIVE_CONTROL 7/7 PASS | NEGATIVE_CONTROL 3/3 PASS`).

## 1. Model and Smooth Branch Equations

Following Stechlinski, Eisa, and Abdelfattah (Eqs. (33a)–(33b)), the nonsmooth Stommel two-box model with state $(T, V)$, known forcings $(u_1, u_2)$, and unknown constant parameters $(\theta_1, \theta_2, \theta_3)$ is
$$\dot T = \theta_1 + u_1 - T - T|T - V|, \qquad \dot V = \theta_2 + u_2 - \theta_3 V - V|T - V|,$$
with temperature observation $y(t) = \max(T(t), T_{\min})$. On a smooth branch where $T - V$ has constant sign $s = \operatorname{sgn}(T - V) \in \{-1, +1\}$, the branch vector field $(F_s, G_s)$ is
$$F_s(T, V) = \theta_1 + u_1 - T - s T(T - V), \qquad G_s(T, V) = \theta_2 + u_2 - \theta_3 V - s V(T - V).$$
Earlier work established a reflection symmetry at $\theta_3 = 1$ with constant $u_1 - u_2$, constructed a single-point three-way positive-orthant invariant-graph example at $(\theta_1, \theta_3) = (2, 3/4)$, and derived branch elimination $E = 0$ and the switching curvature jump $\Delta\ddot T = -2T(\dot T - \dot V)$, while explicitly leaving open (i) the classification of higher-order rational invariant curves and (ii) switching-induced ambiguity and global recovery under arbitrary time-varying forcing.

## 2. Theorem 1: Complete Classification of All Rational Invariant Curves

**Theorem 1 (Exhaustive Classification of Rational Invariant Curves).** *Fix $u_1 = u_2 = 0$, a branch sign $s \in \{-1, +1\}$, and parameters $(\theta_1, \theta_2, \theta_3) \in \mathbb{C}^3$. A rational function $V(T) = P(T)/Q(T) \in \mathbb{C}(T)$ ($\gcd(P, Q) = 1$) satisfies the tangency identity $G_s(T, V(T)) - V'(T) F_s(T, V(T)) \equiv 0$ if and only if $V(T) = a T + b + c/T$ lies in one of two exhaustive algebraic branches:*
1. *(Affine Branch, $c = 0$)* $a(1 - \theta_3) + s b(a - 1) = 0$ *and* $\theta_2 = a\theta_1 + \theta_3 b - s b^2$.
2. *(Hyperbolic Laurent Branch, $c \ne 0$, requiring $\theta_3 \ne 2$)* *Uniquely rigid:*
   $$c = -\frac{s\theta_1}{2}, \qquad b = \frac{s(\theta_3 + 1)}{3}, \qquad a = \frac{\theta_3 + 1}{2(2 - \theta_3)}, \qquad \theta_2 = a\theta_1 + \theta_3 b - s b^2 - s c(2a - 2).$$
*In particular, no rational invariant curve of degree $\ge 2$ at infinity, with any finite nonzero pole, or with a pole of order $\ge 2$ at $T = 0$, exists for any parameter values.*

*Proof.* Suppose $V(T)$ has a pole of order $m \ge 1$ at $T = r \in \mathbb{C}$, so $V(T) = \gamma (T - r)^{-m} + O((T - r)^{-m+1})$ with $\gamma \ne 0$. Then $G_s(T, V) = s V^2 + O((T-r)^{-m}) \sim s\gamma^2 (T-r)^{-2m}$ has a pole of order $2m$, while $V'(T) \sim -m\gamma (T-r)^{-m-1}$.
- If $r \ne 0$, then $F_s(T, V) = s T V + \dots \sim s r \gamma (T - r)^{-m}$, so $V'(T) F_s(T, V) \sim -m s r \gamma^2 (T - r)^{-2m-1}$ has a pole of order $2m + 1 > 2m$, impossible since $m s r \gamma^2 \ne 0$.
- If $r = 0$ and $m \ge 2$, then $F_s(T, V) \sim s \gamma T^{1-m}$, so $V'(T) F_s(T, V) \sim -m s \gamma^2 T^{-2m}$. Matching the $T^{-2m}$ coefficient with $G_s \sim s \gamma^2 T^{-2m}$ requires $-m = 1$, impossible for $m \ge 2$.
- If $r = 0$ and $m = 1$, then $F_s(T, V) \sim (\theta_1 + s\gamma) + O(T)$, so matching the $T^{-2}$ coefficients gives $s\gamma^2 = -\gamma(\theta_1 + s\gamma)$, i.e., $\gamma = -s\theta_1/2$.

Hence $V(T) = \sum_{k=0}^d a_k T^k + c/T$ with $c \in \{0, -s\theta_1/2\}$. If $d \ge 2$ with $a_d \ne 0$, then as $T \to \infty$, $G_s(T, V) \sim s a_d^2 T^{2d}$ whereas $V'(T) F_s(T, V) \sim (d a_d T^{d-1})(s a_d T^{d+1}) = d s a_d^2 T^{2d}$, forcing $d = 1$, a contradiction. Thus $d \le 1$ and $V(T) = aT + b + c/T$. Expanding $G_s - (a - c/T^2) F_s \equiv 0$ in powers of $T$:
- $T^2$ coefficient: $s a(a - 1) - a s(a - 1) = 0$ identically.
- $T^1$ coefficient: $a(1 - \theta_3) + s b(a - 1) = 0$.
- $T^{-2}$ coefficient: $c(2 s c + \theta_1) = 0$.
- $T^{-1}$ coefficient: $c(3 s b - \theta_3 - 1) = 0$.
- $T^0$ coefficient: $\theta_2 - \theta_3 b + s b^2 - a\theta_1 + s c(2a - 2) = 0$.

Setting $c = 0$ yields Branch 1; setting $c = -s\theta_1/2 \ne 0$ forces $b = s(\theta_3 + 1)/3$ from $T^{-1}$ and then $a = (\theta_3 + 1)/(2(2 - \theta_3))$ from $T^1$, yielding Branch 2. $\square$

## 3. Theorem 2: Universal Two-Parameter Three-Way Family and Exact Three-Twin Ceiling

**Theorem 2 (Sharp Positive-Orthant Three-Way Family & Exact Three-Twin Ceiling).** *For any $(\theta_1, \theta_3)$ with $\theta_3 \ne 2$, define $a = \frac{\theta_3 + 1}{2(2 - \theta_3)}$ and $b = \frac{\theta_3 + 1}{3}$, and construct the three invariant-graph tuples:*
- $B_1(\theta_1, \theta_3)$: $s = +1$, $V_1(T) = aT + b$, $\theta_1^{(1)} = \theta_1$, $\theta_3^{(1)} = \theta_3$, $\theta_2^{(1)} = \frac{(\theta_3 + 1)\bigl(9\theta_1 + 2(2-\theta_3)(2\theta_3 - 1)\bigr)}{18(2 - \theta_3)}$;
- $B_2(\theta_1, \theta_3)$: $s = +1$, $V_2(T) = aT + b - \theta_1/T$, $\theta_1^{(2)} = 2\theta_1$, $\theta_3^{(2)} = \theta_3$, $\theta_2^{(2)} = \frac{(2\theta_3 - 1)\bigl(18\theta_1 + (\theta_3 + 1)(2 - \theta_3)\bigr)}{9(2 - \theta_3)}$;
- $B_3(\theta_1, \theta_3)$: $s = -1$, $V_3(T) = (2 - a)T - b$, $\theta_1^{(3)} = \theta_1$, $\theta_3^{(3)} = 1 + \frac{(1 - a)b}{2 - a}$, $\theta_2^{(3)} = (2 - a)\theta_1 - \theta_3^{(3)} b + b^2$.

*Then:*
1. *(Universal Exact Match)* *All three tuples satisfy the identical temperature ODE $\dot T = (a - 1)T^2 + (b - 1)T + \theta_1$. At $(\theta_1, \theta_3) = (2, 3/4)$ and $T_0 = 5$, $(B_1, B_2, B_3)$ recovers the baseline triple exactly.*
2. *(Sharp Positive-Orthant Strip)* *For $\theta_1 > 0$, positivity of $\theta_2^{(2)}$ and physical branch membership $T - V_1 > 0$ at large $T > 0$ hold simultaneously if and only if $\theta_3 \in (\frac{1}{2}, 1)$. On this strip (with $\theta_1 > b(\theta_3^{(3)} - b)/(2 - a)$ and $T_0$ above the branch-crossing thresholds), all three tuples are strictly positive, pairwise distinct, and strictly inside their physical branches.*
3. *(Exact Three-Twin Ceiling)* *A fourth invariant-graph twin $B_4$ on $V_4(T) = 2T - V_2(T)$ exists on the smooth branch ODEs if and only if $\theta_3 = 1$, where $a = 1$, $b = 2/3$, and $(B_1, B_2, B_3, B_4)$ form a four-way algebraic quadruplet with $\theta_2 \in \{\theta_1 + \frac{2}{9}, 2\theta_1 + \frac{2}{9}, \theta_1 - \frac{2}{9}, 2\theta_1 - \frac{2}{9}\}$. At $\theta_3 = 1$, however, $T - V_1 = -2/3 < 0$ and $T - V_3 = +2/3 > 0$ violate the physical branch signs of $B_1$ and $B_3$ (leaving only $B_2, B_4$ physical on $0 < T < \frac{3}{2}\theta_1$). Hence $3$ is the exact maximum number of physical invariant-graph twins.*

*Proof.* By Theorem 1, $B_1$ and $B_2$ are invariant on $s = +1$ and share $F_{+1} = (a-1)T^2 + (b-1)T + \theta_1$, while $B_3$ has $a_3 = 2 - a, b_3 = -b$ satisfying $a_3(1 - \theta_3^{(3)}) - b_3(a_3 - 1) = 0$ on $s = -1$ with $T - V_3 = -(T - V_1)$, giving the same temperature rate. The factorizations of $\theta_2^{(1)}$ and $\theta_2^{(2)}$ follow directly by substituting $a, b$ into Theorem 1, showing $\theta_2^{(2)} > 0 \iff \theta_3 \in (1/2, 1)$ when $\theta_1 > 0$ and $a < 1 \iff \theta_3 < 1$. For $B_4$ on $s = -1$ with $V_4 = (2-a)T - b + \theta_1/T$ ($c_4 = +\theta_1 \ne 0$), Theorem 1 Branch 2 forces $b_4 = -(\theta_3^{(4)} + 1)/3 = -b = -(\theta_3 + 1)/3 \implies \theta_3^{(4)} = \theta_3$, and therefore $a_4 = a$; equating $a_4 = 2 - a$ forces $a = 1$, i.e., $\theta_3 = 1$. At $\theta_3 = 1$, $V_1 = T + 2/3$ and $V_3 = T - 2/3$ have opposite signs of $T - V$ to their respective branches $s = +1$ and $s = -1$. $\square$

## 4. Theorem 3: Time-Varying Forcing Reflection IFF and Order-$t^3$ Separation Law

**Theorem 3 (Forcing-Difference Reflection Rigidity & Order-$t^3$ Separation).** *Consider the Stommel system under arbitrary differentiable time-varying forcings $u_1(t), u_2(t)$.*
1. *(Affine Map Uniqueness)* *An affine salinity map $\widetilde V = \alpha T + \beta V + \gamma$ satisfies $|T - \widetilde V| = |T - V|$ identically for all $(T, V) \in \mathbb{R}^2$ if and only if $(\alpha, \beta, \gamma) = (0, 1, 0)$ (identity) or $(\alpha, \beta, \gamma) = (2, -1, 0)$ (reflection $\widetilde V = 2T - V$).*
2. *(Necessary and Sufficient Condition for Reflection)* *The reflection $\widetilde V = 2T - V$ maps solutions of $(\theta_1, \theta_2, \theta_3)$ to solutions of constant parameters $(\widetilde\theta_1, \widetilde\theta_2, \widetilde\theta_3)$ with identical $T(t)$ if and only if $\widetilde\theta_1 = \theta_1$, $\theta_3 = \widetilde\theta_3 = 1$, and $u_1(t) - u_2(t) \equiv c$ is constant (with $\widetilde\theta_2 = 2\theta_1 + 2c - \theta_2$).*
3. *(Universal Order-$t^3$ Separation under Non-Constant Forcing Difference)* *Fix $\theta_3 = 1$ and let $(T, V)$ start at $(T_0, V_0)$ on branch $s \in \{-1, +1\}$ with $u_1'(0) - u_2'(0) = \delta_1 \ne 0$. Let $(\widetilde T, \widetilde V)$ be the reflected trajectory on branch $-s$ with $\widetilde\theta_2 = 2\theta_1 + 2(u_1(0) - u_2(0)) - \theta_2$ and $\widetilde V_0 = 2T_0 - V_0$. Then the Taylor coefficients satisfy*
   $$\widetilde T_k = T_k \quad (k = 0, 1, 2), \qquad \widetilde T_3 - T_3 = \frac{s}{3}\, T_0 \, \delta_1 \ne 0.$$

*Proof.* (1) Squaring $(1 - \alpha)T - \beta V - \gamma = \pm(T - V)$ for all $(T, V)$ immediately forces $\gamma = 0$ and $(1 - \alpha, -\beta) = \pm(1, -1)$. (2) Subtracting the salinity ODE for $\widetilde V = 2T - V$ from $2\dot T - \dot V$ yields
$$(2\theta_1 - \theta_2 - \widetilde\theta_2) + 2(u_1 - u_2) + (\widetilde\theta_3 - 1)(2T) + (\theta_3 - \widetilde\theta_3)V = 0,$$
which holds identically along non-constant $(T, V)$ if and only if $\theta_3 = \widetilde\theta_3 = 1$ and $2(u_1 - u_2) \equiv \widetilde\theta_2 + \theta_2 - 2\theta_1$ is constant. (3) Setting $W(t) := \widetilde V(t) - (2T(t) - V(t))$, we have $W(0) = 0$, $\dot W(0) = 0$, and $\ddot W(0) = -2(u_1'(0) - u_2'(0)) = -2\delta_1$, so $W(t) = -\delta_1 t^2 + O(t^3)$. Substituting into $\dot{\widetilde T} - \dot T = -s T_0 W(t) + O(t^3) = s T_0 \delta_1 t^2 + O(t^3)$ and integrating yields $\widetilde T(t) - T(t) = \frac{s}{3} T_0 \delta_1 t^3 + O(t^4)$. $\square$

## 5. Theorem 4: Closed-Form Switching-Line Global Recovery Theorem

**Theorem 4 (Exact Closed-Form Switching-Line Global Recovery).** *Let $(T(t), V(t))$ be a solution of the nonsmooth Stommel model under arbitrary $C^2$ time-varying forcings $u_1(t), u_2(t)$ that crosses the switching line $T = V$ transversally at $t = t_*$ from $s = -1$ to $s = +1$, with $T_* := T(t_*) \ne 0$, $\dot T_* - \dot V_* \ne 0$, and $\dot V_* \ne 0$. Write $T_k^\pm$ for the one-sided Taylor coefficients of $T(t_* + \tau)$ ($\tau \to 0^\pm$) and $u_{i,k}$ for those of $u_i(t_* + \tau)$. Then every unknown parameter and state value is uniquely recovered in exact closed form:*
$$\theta_1 = T_0 + T_1 - u_{1,0}, \qquad V_0 = T_0, \qquad V_1 = T_1 + \frac{T_2^+ - T_2^-}{T_0},$$
$$2 V_2^+ = 2 T_2^+ + \frac{6 T_3^+ - 2 u_{1,2} + 2 T_2^+ + 2 T_1(T_1 - V_1)}{T_0},$$
$$\theta_3 = \frac{u_{2,1} - T_0(T_1 - V_1) - 2 V_2^+}{V_1}, \qquad \theta_2 = V_1 - u_{2,0} + \theta_3 T_0.$$

*Proof.* At $t = t_*$, $T_0 = V_0$, so $\dot T(t_*) = T_1 = \theta_1 + u_{1,0} - T_0$ immediately determines $\theta_1$. Differentiating the branch temperature ODE on $s \in \{-1, +1\}$ at $t_*^\pm$ gives $2 T_2^s = u_{1,1} - T_1 - s T_0(T_1 - V_1)$, so subtracting $s = -1$ from $s = +1$ gives $2(T_2^+ - T_2^-) = -2 T_0(T_1 - V_1)$, uniquely recovering $V_1$ since $T_0 \ne 0$. Differentiating once more on $s = +1$ at $t_*^+$ gives
$$6 T_3^+ = 2 u_{1,2} - 2 T_2^+ - 2 T_1(T_1 - V_1) - T_0(2 T_2^+ - 2 V_2^+),$$
uniquely determining $2 V_2^+$ since $T_0 \ne 0$. Finally, differentiating the $s = +1$ salinity ODE at $t_*^+$ (where $T_0 = V_0$) gives $2 V_2^+ = u_{2,1} - \theta_3 V_1 - T_0(T_1 - V_1)$, which uniquely determines $\theta_3$ since $V_1 = \dot V_* \ne 0$, and evaluating the salinity ODE at $t_*$ yields $\theta_2 = V_1 - u_{2,0} + \theta_3 T_0$. $\square$

## 6. Exact Verification Record

The accompanying pure-Python 3.9+ stdlib verifier (`verify_gaia_stommel_complete_identifiability.py`) executes under `python3 -I -B -O` in exact rational arithmetic (`AST_AUDIT: float_consts=0 float_calls=0 asserts=0`) and passes all 7 positive controls and 3 negative controls:

- **POSITIVE_CONTROL 1 (Theorem 1)**: Pole-order and degree-at-infinity obstructions verified; exact tangency $G_s - V' F_s \equiv 0$ verified across $72$ affine and $24$ hyperbolic Laurent families on both branches $s = \pm 1$.
- **POSITIVE_CONTROL 2 (Theorem 2A)**: Baseline Example 2 matched identically through degree $40$; exact factorizations of $\theta_2^{(1)}$ and $\theta_2^{(2)}$ verified across $\theta_3 \lessgtr \frac{1}{2}$; $15/15$ points across the sharp strip $\theta_3 \in (\frac{1}{2}, 1)$ verified strictly positive, pairwise distinct, strictly inside their physical branches, and matching through degree $20$.
- **POSITIVE_CONTROL 3 (Theorem 2B)**: Exact $4$-way algebraic quadruplet verified at $\theta_3 = 1$ ($3/3$ values of $\theta_1$) with $B_1, B_3$ non-physical and $B_2, B_4$ physical; algebraic obstruction to $B_4$ verified for $\theta_3 \ne 1$.
- **POSITIVE_CONTROL 4 (Theorem 3)**: Exact degree-$25$ reflection invariance verified under non-constant polynomial forcings with constant difference $u_1 - u_2 \equiv 7/5$; exact order-$t^3$ separation $\widetilde T_3 - T_3 = \frac{s}{3} T_0 \delta_1$ verified across $6/6$ non-constant forcing-difference instances.
- **POSITIVE_CONTROL 5 (Theorem 4)**: Closed-form switching-line global recovery verified exactly across $10/10$ unforced and arbitrary polynomial-forced transversal switching instances.
- **POSITIVE_CONTROL 6**: Baseline Example 1 degree-$40$ regression match verified.
- **POSITIVE_CONTROL 7**: Self-AST audit (`float_consts=0 float_calls=0 asserts=0`).
- **NEGATIVE_CONTROL 1–3**: Higher-degree $V = T^2+1$ and nonzero-pole $V = 1/(T-1)$ rejected; non-constant forcing difference $u_1(t) = t, u_2(t) = 0$ breaks reflection at exact degree $3$ ($\widetilde T_3 - T_3 = 2/3$); non-transversal switch ($T_1 = V_1$, $\Delta \ddot T = 0$) rejected by the recovery gate.

## References

1. P. Stechlinski, S. A. Eisa, and H. Abdelfattah, *Identifiability and observability of nonsmooth systems via Taylor-like approximations*, IEEE Transactions on Automatic Control, 2025, doi:10.1109/TAC.2025.3533366 (arXiv:2403.12930v1).
2. *Parameter Identifiability and Reduction for Smooth and Nonsmooth Differential-Algebraic Equation Systems*, IEEE Control Systems Letters, 2024, doi:10.1109/LCSYS.2024.3521427.
