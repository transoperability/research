# Technical Certificate — `TECHNE_OVERHANG_N5_GLOBAL_BP1` (Complete Real Rows, Duals, Deletion Bound, and Scope)

## 1. Exact $N = 22$ $B'_1$ Dual Expression (`v_1 = 8`) and Real Placement Equations
For a counterweight tower $v = (N - 2k, 0, \dots, 0)$ on top shield $B'_1$ at spine $(x_1, \dots, x_k)$ (`k = 7, v_1 = 8` at $N = 22$):
- Real placement coordinates (`y_1, \dots, y_6`: left edges of shields $B'_1, \dots, B'_6$; `p_1`: common center of tower $T_1$; `X_{B'_0}`: center of bridge $B'_0$; `z_1`: contact point of $B'_0$ on $B'_1$).
- **Exact ZZC balance & torque substitutions (`arXiv:2611.37113v1` Eqs. (61)–(64)):**
  1. $B'_0$ force/torque: $X_{B'_0} = u_1 z_1 + \omega_1 x_1$, $u_1 = 1 - \omega_1$.
  2. Shield torque balance at $B'_1 \dots B'_6$ (`v_r = 0` for $r \ge 2$):
     $$\tau_1 := v_1 p_1 + u_1 z_1 = \left(-3 + \sum_{j=2}^7 \omega_j x_j\right) - \sum_{j=1}^6 y_j \implies 8 p_1 + X_{B'_0} = M_1 - \sum_{j=1}^6 y_j + \omega_1 x_1,$$
     where $M_1 = -3 + \sum_{j=2}^7 \omega_j x_j$, and for $r \in \{5, 6\}$, $\tau_r = C_r - \sum_{j=r}^6 y_j$ with $C_5 = -1 + \omega_6 x_6 + \omega_7 x_7$, $C_6 = -\frac12 + \omega_7 x_7$.
- **Valid real contact inequalities ($\le 0$ form) & exact multipliers:**
  1. $T_1 \to B'_1$: $8(y_1 - p_1) \le 0$ (`v_1 = 8`)
  2. $B'_0 \to B_1$: $(x_1 - \tfrac12 - X_{B'_0}) \le 0$ (`\times 1`)
  3. $B'_1 \to B_2$: $9(x_2 - 1 - y_1) \le 0$ (`\times (v_1 + 1) = 9`)
  4. $B'_j \to B_{j+1}$ ($j = 2, 3, 4$): $(x_{j+1} - 1 - y_j) \le 0$ (`\times 1`)
  5. $B'_4 \to B'_5$, $B'_5 \to B'_6$: $a_5(\tau_5 - u_5(y_5 + 1)) \le 0$, $a_6(\tau_6 - u_6(y_6 + 1)) \le 0$ with $a_5 = \frac{1}{u_5+1} > 0$ and $a_6 = \frac{1-a_5}{u_6+1} > 0$.
- **Exact cancellation:** Summing (1)–(5) and substituting balance equations yields coefficient $0$ identically on $p_1$ ($-8+8=0$), $X_{B'_0}$ ($-1+1=0$), $y_1$ ($8+1-9=0$), $y_2,y_3,y_4$ ($1-1=0$), $y_5$ ($1-a_5(u_5+1)=0$), $y_6$ ($1-a_5-a_6(u_6+1)=0$), leaving the pure spinal expression enclosed below $-0.2402059 < 0$.
- **Root bracket & independent endpoint signs:** For `lo = 92709133410143888133 / 73786976294838206464` and `hi = 741673067281151105107 / 590295810358705651712`, independent exact evaluations verify `t_7(lo) - 22 < 0` and `t_7(hi) - 22 > 0`, which together with continuity and strict monotonicity (`spine_log_deriv_inductive_step`, $L_s > 0$) uniquely encloses the stationary root.

## 2. Witness Inventory Separation (`B'_1` vs `B'_2` in `witness_n20_n22.json`)
- `"20"` stores ZZC's feasible **`B'_1` realization** (`v_vec = [6, 0, 0, 0, 0, 0]`, positive `R_pure > +1.030318`).
- `"22"` stores ZZC's feasible **`B'_2` realization** (`v_vec = [0, 8, 0, 0, 0, 0]`), because `B'_1` is infeasible at $N = 22$; ONLY `roots["7"]` (the spine bracket for $k=7$) is read from `"22"` to evaluate the competing **`B'_1` vector `v_test = [8, 0, 0, 0, 0, 0]`**.

## 3. Equilibrium Derivation of $R_{\mathrm{pure}} \ge 0$ for Any $v = (N - 2k, 0, \dots, 0)$ Placement
For any placement on spine $(x_1, \dots, x_k)$ carrying no blocks on $B'_2 \dots B'_{k-1}$ (`v_2 = ... = v_{k-1} = 0`) with $u_2 = \sum_{j=3}^k (\omega_j - 1) > 0$:
1. From ZZC shield torque recursion (`v_r = 0`, $r \ge 2$), $\tau_2 = M_\omega - \sum_{j=2}^{k-1} y_j$ where $M_\omega = \sum_{j=3}^k \omega_j x_j - \frac{k-2}{2}$.
2. From $B'_1 \to B'_2$ top-edge contact ($P_2 = \tau_2 / u_2 \ge y_1 \iff \tau_2 - u_2 y_1 \ge 0$), $B'_1 \to B_2$ ($y_1 \ge x_2 - 1$), and $B'_j \to B_{j+1}$ ($y_j \ge x_{j+1} - 1$ for $2 \le j \le k-1$):
   $$0 \le \tau_2 - u_2 y_1 \le M_\omega - \sum_{j=2}^{k-1}(x_{j+1} - 1) - u_2(x_2 - 1) = \sum_{j=3}^k \Big[\omega_j(1 - D_j) + D_j - \tfrac12\Big] = R_{\mathrm{pure}}.$$
Thus verifying $u_2 > 0$ and $R_{\mathrm{pure}} < 0$ (checked for all $23 \le N \le 130$) unconditionally rules out any feasible counterweight placement with `v_r = 0` ($r \ge 2$) on that reconstructed spine.

## 4. Unconditional Height Bound $4 k^*(N) \le N$ ($N \ge 128$, Formalized in Lean 4)
Deleting any interior cumulative load $t_i$ ($1 \le i \le k-1$) from a loaded spine preserves $\Delta_{i+1} + \Delta_i \ge 2 \ge 1$ at fixed total load $t_k = N$. Score optimality $\widehat S_k(t) \ge \widehat S_{k-1}(t \setminus \{t_i\})$ yields (`loaded_spine_deletion_ineq`)
$$(2\Delta_i - 1)\Delta_{i+1} \ge t_i.$$
By AM–GM (`loaded_spine_amgm_pair_step`) applied to $(2\Delta_i - 1)$ and $2\Delta_{i+1}$, disjoint consecutive pairs satisfy $t_{2j} \ge j(j+1)/2$, which implies `4 k*(N) <= N` for every $N \ge 128$ (`loaded_spine_4k_le_n`).

## 5. Exact Open-Range Classification & $N = 2{,}481$ Counterexample
- Solver-independent exact global optimality is established here at $N = 5$ (alongside $N \le 4$).
- ZZC Theorem 30 covers $N = 6$ and $8 \le N \le 16$ via floating-point spatial branch-and-bound; **solver-independent optimality** remains open across $6 \le N \le 16$ and $17 \le N < 2481$.
- Strict inequality $z^*(N) > S(N)$ holds already at **`N = 2,481`**: Paterson–Zwick Theorem 4.3 parabolic $16$-stack gives $N = 1 + 16 \cdot 15 \cdot 31/3 = 2481$ and overhang $8$, whereas the sharper loaded-spine bound $S(2481) \le \ln(2481) + \tfrac12 - \ln(3/2) < 8$ follows identically from the exact Taylor inequality $\frac32 \sum_{m=0}^{24} \frac{(15/2)^m}{m!} > 2481$, complementing $N = 4{,}219$ (`19/2 > \ln(4219) + 1`).
- **Conditional Tail Estimate ($N \ge 128, k \ge 7$):** Discharges $4 k^*(N) \le N$ unconditionally (Theorem above), and states $R_{\mathrm{pure}} < 311/20 - N/8 < 0$ **explicitly conditional** on uniform recurrence hypotheses ($\sum_{j=3}^6[\omega_j(1-D_j)+D_j-\tfrac12] < 9/2$, $t_6 < 401/10$, $D_j \ge 3/2, \omega_j \ge 1$ for $7 \le j \le k$), backed at endpoints `t_1 = 124/100` (`D_7 > 1501/1000`, `t_s < 75`, `q_{24} < 1`) and `t_1 = 139/100` (`t_6 < 401/10`) and zero-tolerance `(k+1)`-shift checks at `k in {7, 8, 12}`.
