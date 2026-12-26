# Analytical & Algebraic Proof: Universal Non-Kron DAE Prolongation Counting Law and IEEE 39-Bus Observability

## 1. Universal Prolongation Counting Law (`N_b, N_g, q, g, u`)

Consider any non-Kron balanced 3-phase power grid with $N_b$ buses ($N_g$ generator buses carrying 4th-order two-axis synchronous machines with IEEE Type-1 exciters, and $N_b - N_g$ non-generator buses) prolonged to derivative order $q \ge 0$ with constant $(T_{M,i}, V_{\mathrm{ref},i})$:

1. **Unknowns (`cols`):**
   - Generator machine base + differential states (`17` per generator): $17 N_g$.
   - Each **unmeasured bus** ($N_b - (g+u)$ buses) carries $(V_b, S_{\theta,b}, C_{\theta,b})$ and their derivatives up to order $q$: $3(q+1)(N_b - g - u)$.
   - Each **unmeasured generator stator current** ($N_g - g$ generators) carries $(I_g, S_{\phi,g}, C_{\phi,g})$ and their derivatives up to order $q$: $3(q+1)(N_g - g)$.
   $$\mathrm{vars}(N_b, N_g, q, g, u) = 17 N_g + 3(q+1)(N_b + N_g - 2g - u).$$

2. **Full-DAE Prolonged Equations (`eqs`):**
   - Generator differential-algebraic base equations at $q=0$ (`12` per generator): $12 N_g$.
   - Prolonged stator voltage algebraic equations ($q = 1 \dots q$): $2 N_g q$.
   - Prolonged network real/reactive power balances $(P_b, Q_b)$ at all buses ($q = 0 \dots q$): $2 N_b (q+1)$.
   - Unmeasured bus and generator unit-circle constraints $S^2+C^2=1$ and their $q$ time derivatives: $(N_b + N_g - 2g - u)(q+1)$.
   $$\mathrm{eqs}(N_b, N_g, q, g, u) = 12 N_g + 2 N_g q + 2 N_b(q+1) + (N_b + N_g - 2g - u)(q+1).$$

3. **Exact Cancellation Identity (`Ieee39DaeStructural.lean`):**
   Subtracting $\mathrm{vars} - \mathrm{eqs}$ cancels $N_b$ identically and eliminates the $q$-dependence of $N_g$:
   $$\mathrm{vars} - \mathrm{eqs} = (17 - 12 + 2(q+1) - 2q) N_g + (3 - 2 - 1)(q+1) N_b - 2(q+1)(2g + u) = 7 N_g - 2(q+1)(2g + u).$$
   Therefore, a necessary condition for full algebraic column rank ($\mathrm{eqs} \ge \mathrm{vars}$) at prolongation order $q$ is:
   $$2g + u \ge \left\lceil \frac{7 N_g}{2(q+1)} \right\rceil.$$

## 2. Immediate Consequences for WSCC 9-Bus vs IEEE 39-Bus (`q = 3`)

- **WSCC 9-Bus ($N_g = 3, q = 3$):** $2g + u \ge \lceil 21 / 8 \rceil = 3$. Hence $|S|=1$ ($2g+u \le 2$) always fails; pure non-gen requires $u \ge 3$; mixed $(1,1)$ and pure gen $(2,0)$ achieve $2g+u \ge 3$ and attain `defect = 0` (`Round 29`).
- **IEEE 39-Bus ($N_b = 39, N_g = 10, q = 3$):** $2g + u \ge \lceil 70 / 8 \rceil = 9$.
  - Every subset $|S| = g + u \le 4$ has $2g + u \le 8 < 9$ and leaves $\mathrm{vars} - \mathrm{eqs} \ge 6 > 0$, proving **universal impossibility for all $\sum_{k=0}^4 \binom{39}{k} = 91,391$ subsets of size $\le 4$**.
  - Every pure non-generator subset with $u \le 8$ has $2(0)+u \le 8 < 9$, forcing **$u_{\min} \ge 9$**.
  - Both exact lower bounds ($g=5$, mixed $g=4, u=1$, and $g=0, u=9$) are explicitly witnessed with dual 31-bit finite-field full column rank (`defect = 0`) in `witnesses/ieee39_dae_observability.json`.
