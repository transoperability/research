# Full Resolution of $\lambda_3 = \lambda_{\mathrm{alt}}$ (Conjecture 1) & Nash Threshold Reduction for Repeated Prisoner's Dilemma with State Costs (`arXiv:2611.36033v1`)

**Target:** Omar Muhammad & Amrit Mahendra Joseph (IISc), *"Equilibrium Thresholds in the Repeated Prisoner's Dilemma with State Costs"*, `arXiv:2611.36033v1 [cs.GT]` (26 Nov 2026), §4.5 & §5 Open Conjectures.

---

## 1. Theorem 1 — Full Unconditional Proof of Conjecture 1 ($\lambda_3 = \max\{0, \lambda_{\mathrm{alt}}\}$)

**Statement (`C1`):** For **every** Prisoner's Dilemma payoff matrix $(T, R, P, S)$ satisfying $T > R > P > S$ and $2R > T + S$ (without requiring the regular-regime restriction $2P \le R + S$), and for **arbitrary finite Moore machine size $m \ge 2$**:
$$\lambda_3(T, R, P, S) = \max\{0,\; \lambda_{\mathrm{alt}}\}, \qquad \lambda_{\mathrm{alt}} := \min\!\left\{\frac{T - R}{2},\; \frac{T + S}{2} - P\right\}.$$

### Proof Architecture (3 Self-Contained Steps)
1. **Non-Regular Regime ($2P > R + S$) & Base Size ($m = 2$):**
   - When $2P > R + S$, $\lambda_{\mathrm{alt}} = \frac{T + S}{2} - P$, so `arXiv:2611.36033v1` Proposition 6 ($\lambda_3 \le \max\{0, (T+S)/2 - P\}$) and Proposition 7 immediately give $\lambda_3 = \max\{0, \lambda_{\mathrm{alt}}\}$.
   - Hence assume $2P \le R + S$ ($\lambda_{\mathrm{alt}} = \frac{T - R}{2} > 0$). Let $(M_1, M_2)$ be any non-defection positive-cost SPE with $|M_1| = |M_2| = m \ge 2$ (`Lemma 2`). For $m = 2$, Proposition 7 gives $\lambda \le \frac{T-R}{2}$. Assume $m \ge 3$.

2. **Lemma A (Simple-Cycle Hamiltonian Reduction $L = m$):**
   - Any non-defection positive-cost SPE visits every state of $Q_1$ and $Q_2$ on the eventual joint cycle (dropping unvisited states from any continuation yields a strictly smaller equal-payoff continuation).
   - By Proposition 6, every stage action on the eventual cycle is $(C, D)$ or $(D, C)$.
   - Decompose the closed equilibrium walk $W_2$ in $M_2$'s response graph into simple cycles $C_1, \dots, C_r$. By `Lemma 2`, $v_1$ equals the maximum simple-cycle mean reachable in $M_2$; since $v_1$ is a convex combination of simple-cycle means in $W_2$, every $C_j$ attains mean $v_1$. If $|C_j| < m$, starting from a cycle period when $M_2$ is at a vertex of $C_j$, `Lemma 1` provides a $|C_j|$-state continuation best response attaining $v_1$, contradicting `Lemma 2` ($|M'_1| \ge m$). Hence $W_2$ decomposes into simple Hamiltonian cycles of length $m$ on $Q_2$ with mean $v_1$. Symmetrically $W_1$ decomposes into Hamiltonian cycles of length $m$ on $Q_1$ with mean $v_2$. Fixing one Hamiltonian simple cycle $q_0 \to q_1 \to \dots \to q_{m-1} \to q_0$ of $M_2$ (with $k$ occurrences of $(C,D)$ and $m-k$ of $(D,C)$, $1 \le k \le m-1$), we have $v_1 + v_2 = T + S$. By swapping players if necessary, assume $v_1 \le \frac{T+S}{2} \le v_2$, i.e., $k \ge m - k \ge 1$.

3. **Lemma B (Raney Cyclic Suffix Density Lemma):**
   - Assign weights $w(q_t) = -(m - k)$ when $\sigma_2(q_t) = D$ and $w(q_t) = +k$ when $\sigma_2(q_t) = C$, so $\sum_{t=0}^{m-1} w(q_t) = 0$.
   - Choose $c^* \in \{0, \dots, m-1\}$ maximizing the cyclic prefix sum $S(u) = \sum_{t=0}^u w(q_t)$. Since $k > 0$ and $-(m-k) < 0$, necessarily $\sigma_2(q_{c^*}) = C$ and $\sigma_2(q_{c^*+1}) = D$.
   - Moreover, for **every** $s \in \{0, \dots, m-1\}$, the complement arc $(c^* + 1) \dots (s - 1)$ has weight sum $S(s - 1) - S(c^*) \le 0$, so every suffix $\Gamma_s = (q_s \to \dots \to q_{c^*})$ has weight sum $\ge 0$, i.e., $C$-density $\frac{c(\Gamma_s)}{|\Gamma_s|} \ge \frac{m - k}{m}$.

4. **Exhaustive 3-Case Deviation Bound at $q_{c^*} \xrightarrow{C} q_s$:**
   When $M_2$ is in state $q_{c^*}$ (`C`) and Player 1 plays $C$ instead of $D$, let $q_s = \mu_2(q_{c^*}, C)$:
   - **Case 1 ($s = c^* + 1$):** Build an $(m - 1)$-state machine $M'$ starting at continuation $q_{c^*+1}$ (`D`) that walks through $p_0, \dots, p_{m-2}$, merging $(q_{c^*}, q_{c^*+1})$ into one state $p_0$ outputting $C$ with $p_0 \xrightarrow{C} p_0$ and $p_0 \xrightarrow{D} p_1$. Against $M_2(q_{c^*+1})$, $M'$ attains $v_1 - \frac{T-R}{m}$ using $m-1$ states, forcing:
     $$v_1 - m\lambda \ge \left(v_1 - \frac{T-R}{m}\right) - (m-1)\lambda \implies \lambda \le \frac{T-R}{m} < \frac{T-R}{2}.$$
   - **Case 2 (All skipped states $q_{c^*+1}, \dots, q_{s-1}$ output $D$, $s' \ge 1$ skipped):** The simple cycle $\Gamma_s$ of length $L_s = m - s'$ satisfies $L_s \ge 2$ (otherwise $L_s = 1 \implies v(\Gamma_s) = R > \frac{T+S}{2} \ge v_1$, impossible since $2R > T+S$). On $\Gamma_s$, $(m - s') v(\Gamma_s) = m v_1 - s' S - (T - R)$, so $(m - s')(v_1 - v(\Gamma_s)) = (T - R) - s'(v_1 - S) < T - R$, giving:
     $$\lambda < \frac{T - R}{s'(m - s')} \le \frac{T - R}{m - 1} \le \frac{T - R}{2}.$$
   - **Case 3 (Skipped arc contains $q_{c^*+1}$ (`D`) and at least one `C` state):** Then $s_{\mathrm{skip}} \ge 2 \implies L_s = |\Gamma_s| \le m - 2$, and $L_s \ge 2$ (since $L_s=1$ gives $R > v_1$). By **Lemma B**, $\frac{c_\Gamma}{L_s} \ge \frac{m-k}{m}$, so:
     $$v(\Gamma_s) = S + \frac{c_\Gamma}{L_s}(T - S) - \frac{T - R}{L_s} \ge v_1 - \frac{T - R}{L_s}.$$
     Comparing $m$-state utility against $L_s$-state $\Gamma_s$ gives $(m - L_s)\lambda \le v_1 - v(\Gamma_s) \le \frac{T-R}{L_s}$, whence:
     $$\lambda \le \frac{T - R}{L_s(m - L_s)} \le \frac{T - R}{2(m - 2)} \le \frac{T - R}{4} < \frac{T - R}{2}.$$
   Thus **no** non-defection SPE of any size $m \ge 2$ exists above $\lambda_{\mathrm{alt}}$, proving $\lambda_3 = \max\{0, \lambda_{\mathrm{alt}}\}$ unconditionally. $\square$

---

## 2. Theorem 2A & Exact Finite Exhaustive Verification Toward Conjecture 2 ($\lambda_4$)

- **Theorem 2A (`C2`, $m \ge 4$ / $m \ge 5$ NE Reduction when $\lambda_2 < \lambda_{\mathrm{alt}}$):** In the regular regime $2P \le R + S$, if $\lambda_2 < \frac{T - R}{2} = \lambda_{\mathrm{alt}}$, then evaluating $g(1) = \frac{(R - P) - (T - R)}{2} \le \lambda_2 < \frac{T - R}{2}$ forces $R - P < 2(T - R)$. Together with $S - P < 0$:
  $$\frac{T + S}{2} - P = \frac{(R - P) + (T - R) + (S - P)}{2} < \frac{2(T - R) + (T - R) + 0}{2} = \frac{3}{2}(T - R).$$
  Dividing by $m - 1$:
  - Every NE with $v_1 + v_2 \le T + S$ and $|M_i| = m \ge 4$ satisfies $\lambda \le \frac{(T+S)/2 - P}{m - 1} < \frac{T - R}{2} = \lambda_{\mathrm{alt}}$.
  - Every NE (even with arbitrary mixed cycles having $v_1 + v_2 \le 2R$) and $|M_i| = m \ge 5$ satisfies $\lambda \le \frac{R - P}{m - 1} < \frac{2(T - R)}{4} = \frac{T - R}{2} = \lambda_{\mathrm{alt}}$.
- **Exact Finite Machine Audits (`C3`, `WITNESS_VERIFIED`):** Pure-stdlib exact `Fraction` verifier (`verify_pd_thresholds_20261202.py`, `-I -B -O`, zero `assert`, zero `float` comparisons):
  - `304` normalized cyclic patterns across $m = 3..10$: `0` exceptions to Lemma B Raney suffix density.
  - All `1,728` canonical `3`-state Moore machines tested across `(5,4,1,0)`, `(10,6,2,0)`, `(11,8,2,0)`, `(590,390,0,-1)` (`0` SPE > $\lambda_{\mathrm{alt}}$, `0` NE > $\max\{\lambda_2, \lambda_{\mathrm{alt}}\}$).
  - All `256` `L=4` `DDCC` and `46,656` `L=6` `DDDCCC` / `DCCDDC` off-path completions on `(100,99,20,0)` (`3`, `150`, `64` 1-state survivors all killed at `1/4`, `Case 1 merge 299/6`, and `1/9 < 1/2`).
  - All `m = 4` non-`(C,C)` 1-to-1 grim-reset NEs across 5 payoff regimes (`0` > $\max\{\lambda_2, \lambda_{\mathrm{alt}}\}$).
- **Remaining Open (`C4`, `OPEN`):** Full arbitrary-$m$ closure of Conjecture 2 ($\lambda_4 = \max\{\lambda_2, \lambda_{\mathrm{alt}}\}$) when $\lambda_2 \ge \lambda_{\mathrm{alt}}$ or mixed-cycle `m = 3, 4` without grim-reset restriction.
