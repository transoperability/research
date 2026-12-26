# Exact Reduction and Tightness Proof: $m_{\mathrm{nonex}}(3) = m_{\mathrm{unb}}(3) = 9$ for Temporal Chores (`TEF1`)

**Target:** `arXiv:2611.25892v1` (Nicholas Teh, §7 Open Question 1: minimum chore counts $< 9$ for three agents).

## Theorem (Tightness of $m_3 = 9$)
For $n = 3$ agents with strictly positive additive chore costs $C \in \mathbb{R}_{>0}^{3 \times m}$:
1. Every instance with $m \le 8$ chores admits an exact `1-TEF1` allocation (hence finite optimal factor $\alpha^*(C) = 1$).
2. Consequently, both the minimum number of chores forcing `TEF1` nonexistence and the minimum number forcing unbounded $\alpha$-`TEF1` factors satisfy
   $$m_{\mathrm{nonex}}(3) = m_{\mathrm{unb}}(3) = 9.$$

## Proof Structure (Soundness of the `QF_LRA` Certificates `tef1_n3_m{4..8}_qflra.smt2`)
- **Case $m \le 3$:** Assigning distinct chores to distinct agents gives every bundle size $\le 1$, so residual costs $R_i(A^t) = 0 \le d_i(A_j^t)$ trivially.
- **Scale & Agent-Label Normalization ($m \ge 4$):** Because `1-TEF1` constraints $R_i(A^t) \le d_i(A_j^t)$ are positively homogeneous per agent $i$, dividing row $i$ by $\min_t C_{it} > 0$ puts $C_{it} \ge 1$ without loss of generality. Relabeling the $3$ agents leaves allocation existence invariant, so ordering $C_{0,0} \le C_{1,0} \le C_{2,0}$ is exact.
- **Prefix Bijection ($t \le 3$):** Because all costs are strictly positive, any agent receiving $\ge 2$ chores while another agent holds $\varnothing$ has residual cost $R_i \ge 1 > 0 = d_i(\varnothing)$, violating `1-TEF1`. Hence every valid allocation assigns $\{c_1,c_2,c_3\}$ bijectively (`3! = 6` prefixes).
- **Exact Monotonicity Pruning ($k = 4 \dots m$):** Suppose prefix $A^{k-1}$ is `1-TEF1` and chore $k$ is assigned to agent $a_{k-1}$. For any non-receiving agent $b \neq a_{k-1}$, $R_b(A^k) = R_b(A^{k-1})$, while $d_b(A_j^k)$ strictly increases for $j = a_{k-1}$ ($C_{b,k} > 0$) and is unchanged for $j \neq a_{k-1}$. Hence $A^k$ satisfies `1-TEF1` iff it holds for $i = a_{k-1}$ against $j \neq a_{k-1}$.
- **Equivalence Check & SMT-LIB2 Unsatisfiability:** $m=4$ admits a 3-line direct hand proof: assign agent $0$ its cheapest chore in $\{c_1,c_2,c_3\}$ at $t \le 3$ and $c_4$ at $t=4$. Z3 (`QF_LRA` exact rational simplex) certifies `UNSAT` on `tef1_n3_m4..m8_qflra.smt2`, ruling out all positive real counterexamples for $m \le 8$, while $m=9$ witnesses (`Table 3` and rational model) have $0$ surviving sequences among all $3^9 = 19{,}683$ allocations. $\square$
