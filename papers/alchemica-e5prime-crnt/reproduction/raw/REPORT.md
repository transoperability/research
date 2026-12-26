# Reproduction record for the E5′ periodic-orbit counterexample

- **Primary Reference:** Awildo Gutierrez, Elijah Leake, Caelyn Rivas-Sobie, Jordy Lopez Garcia, & Anne Shiu, *Deficiency of chemical reaction networks: The effect of operations that preserve multistationarity and periodic orbits*, `arXiv:2305.19410v2` (`29 Nov 2024`).
- **Verifier:** `python3 -I -B verification/verify_e5prime_crnt_20261201.py` (pure Python stdlib `fractions`/`math`, zero `numpy`/`scipy`, zero `assert`) $\to$ `ALCHEMICA_E5PRIME_PASS`.

## 1. Triple-Minimal Conservative Hopf Network $N$ (`(s, rk, r) = (3, 2, 3)`, $\delta = 1$)

Consider the 3-species, 3-reaction conservative network on $(A, B, D)$:
$$N = \{\ A \xrightarrow{k_1} D,\quad B + D \xrightarrow{k_2} 2B,\quad 2A + B \xrightarrow{k_3} 3A\ \}.$$
- **Minimality:** Breaking a conservation law via an $E5'$ reaction requires $\Delta\mathrm{rk}(N, N') \ge 1$ inside $X_N$ (since full-rank networks $\mathrm{rk}(N) = s_N$ preserve hyperbolic limit cycles on $\{C = c_0\}$ under small $k_+, k_-$ by regular perturbation), while any positive periodic orbit forces $\mathrm{rk}(N) \ge 2$ and $\dim\ker(\Gamma_N) \ge 1 \implies r_N \ge 3$. Thus $s_N = 3, \mathrm{rk}(N) = 2, r_N = 3$ is **strictly triple-minimal**.
- **Exact Supercritical Hopf & Nondegenerate Limit Cycle:** With conservation law $T = A + B + D$ and $k_1 = k_2 = k_3 = 1$, $(a^*, b^*, d^*) = (1, 1, 1)$ at $T = 3$ has reduced Jacobian $J = \begin{pmatrix} 1 & 1 \\ -3 & -1 \end{pmatrix}$ (`tr = 0`, `det = 2`) and exact Guckenheimer–Holmes first Lyapunov coefficient $16 a = -4 \implies a = -\tfrac{1}{4} < 0$. The Hopf proof gives an attracting local branch for $T>3$ close to $3$. At $T=3.05$, the numerical integration gives a near-return at time `4.461961418337`, with RK4 residual `3.56e-13` and transverse multiplier estimate `0.894300`.

## 2. Theorem A — Constructive Confirmation of Conjecture 1 (`E5'` Fails to Preserve Nondegenerate Periodic Orbits)

Enlarge $N$ by adding $m = 1$ reversible pair and $m + i = 1$ new species $C$ appearing only in the new reaction:
$$N'_- = N \cup \{\ C + A \underset{k_-}{\overset{k_+}{\rightleftarrows}} C + B + D\ \}.$$
- **Exact Membership & Zero-Deficiency Shift:** The added column $(-1, +1, +1, 0)^T$ in coordinates $(A, B, D, C)$ has rank $1 = m$ ($E5'$ holds), while the $C$-row $(0,0,0,0)$ has rank $0 < 1$ (not $E5$). Deficiency remains invariant: $\delta(N'_-) = 8 - 4 - 3 = 1 = \delta(N)$.
- **Global Destruction Across ALL Positive Rates $(k_1, k_2, k_3, k_+, k_-) \in \mathbb{R}_{>0}^5$, $c_0 > 0$:** Define
  $$\Psi(a, b, d) := (k_1 + k_+ c_0)(a + b) + k_1 d.$$
  Direct differentiation yields the exact identity on every compatibility class $\{C = c_0\}$:
  $$\frac{d\Psi}{dt} = c_0 (k_+ k_2 - k_- k_1)\, b\, d.$$
  1. If $k_+ k_2 \ne k_- k_1$, $\Psi$ is **strictly monotone** on $\mathbb{R}_{>0}^3 \times \{c_0\}$ $\implies$ **zero periodic orbits**.
  2. If $k_+ k_2 = k_- k_1$, $\Psi \equiv \text{const}$ forms a rate-dependent linear invariant foliating the 3D class $\{C = c_0\}$ into invariant 2D planes, forcing at least two unit Floquet multipliers ($1, 1$) on any cycle $\implies$ **zero nondegenerate periodic orbits**.

## 3. Numerical near-return for the other enlargement

For the same base, the alternative pair is $C \rightleftarrows B+C$. At the displayed rates $(1,1,1,0.0205,0.02)$ and $c_0=1$, RK4 gives a near-return at time `4.270124515420` with residual `6.89e-13` and transverse multiplier estimates `0.946046` and `0.854962`. These are finite-step numerical estimates. The derivative of the cycle average for the continuation criterion remains open in this example.

## 4. Deficiency controls

The verifier checks seven archived scalar deficiency controls. The control matched to Example 2.18 uses archive counts $(2,1,1)$ and $(5,2,2)$ for complexes, linkage classes and rank, giving $0$ and $1$. The cited example has the same triples. The archive checks these scalar counts.

## 5. Partial flow additions

Under the three hypotheses of Cappelletti, Feliu and Wiuf's Theorem 8, selecting common outflow rate $\varepsilon>0$ and matching the inflows to the outflow-supported conservation values makes the base class invariant. The base Poincaré fixed point continues on that class. The added transverse multipliers equal $\exp(-\varepsilon P)$, where $P$ is the continued period. This is a proof for selected positive flow rates. The B-only flow lacks the support-splitting hypothesis.
