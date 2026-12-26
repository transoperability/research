# Observability vs. the Lattice Property in Bayesian Matching with Transfers

**Target:** Xiyu Li, *"Lone Wolves and Lattices in Bayesian Matching with Transfers"* (`arXiv:2611.34524v1`, §7 Concluding remarks: *"Whether the lattice results hold under observability without a restriction on values is open"*).

## Summary of Complete Resolution
Without additive separability or comonotonicity on matching values $(a, b)$, **observability within matched pairs alone is NOT sufficient to preserve the lattice property**, even under a uniform independent prior, full support on $T = \times_i T_i$, and outcomes leaving the exact same set of agents unmatched. Instead, lattice restoration is governed by whether the common-knowledge cell $K_\Pi(t)$ has **product structure across cycle workers**:

### 1. Counterexample Under Observability (3x3, Uniform Prior, Same Unmatched Set)
Set $I = \{w_0, w_1, w_2\}$, $J = \{f_0, f_1, f_2\}$, $T = \{0,1\}^2 \times \{0\}$ with uniform prior $\beta \equiv 1/4$ and partitions:
$$\Pi_{f_0} = \Pi_{f_1} = \bigl\{\{(t_0,t_1)\}\bigr\}, \qquad \Pi_{f_2} = \bigl\{\{(0,0),(1,1)\},\{(0,1)\},\{(1,0)\}\bigr\}.$$
Observability holds strictly in every state (`f_2` employs only singleton-type `w_2`), and $K_\Pi(0,0) = \{(0,0),(1,1)\}$. Take integer private values:
- $w_0$: $(a_{0,\cdot}, b_{0,\cdot})$ at $t_0=0$ is $a=([1,0,10]), b=([0,3,-10])$; at $t_0=1$ is $a=([0,2,7]), b=([3,0,0])$.
- $w_1$: $(a_{1,\cdot}, b_{1,\cdot})$ at $t_1=0$ is $a=([0,1,0]), b=([1,2,0])$; at $t_1=1$ is $a=([2,0,0]), b=([1,2,4])$.
- $w_2$: constant $a_2 = [0,0,4],\; b_2 = [0,2,0]$.

Then:
- $\mu_1 = (w_0\text{-}f_0, w_1\text{-}f_1, w_2\text{-}f_2)$ with wages $p_1 = (0, 0, -4)$ is Bayesian stable on $K_\Pi(0,0)$ with $t=(0,0)$ payoffs $u^{(1)} = (1, 1, 0),\; v^{(1)} = (0, 2, 4)$.
- $\mu_2 = (w_0\text{-}f_1, w_1\text{-}f_0, w_2\text{-}f_2)$ with wages $p_2 = (0, 0, 0)$ is Bayesian stable on $K_\Pi(0,0)$ with $t=(0,0)$ payoffs $u^{(2)} = (0, 0, 4),\; v^{(2)} = (1, 3, 0)$.
- Yet at $t=(0,0)$, the worker-join $u^{\vee} = (1, 1, 4)$ and firm-meet $v^{\wedge} = (0, 2, 0)$ have **no** Bayesian stable realization: every worker must be matched ($u^\vee_i > 0$), observability of $\Pi_{f_2}$ forces $w_2 \leftrightarrow f_2$, leaving only $(0,1,2)$ with $p=(0,0,0)$ (blocked by $(w_0, f_2)$ at $q = -6.999$ via willingness set $D_{0,2}(q)=\{(0,0),(1,1)\}$ giving $\mathbb{E}[b_{0,2}]-q = +1.999 > 0 = v_2$) and $(1,0,2)$ with $p=(1,1,0)$ (violating firm IR $v_1(1,1) = -1 < 0$). Similarly firm-join $v^\vee = (1,3,4)$ exceeds total market surplus $7$ at $t=(0,0)$.

### 2. Product-Cell Observability Restoration Theorem (Zero Value Restrictions)
Suppose observability holds and for any cycle component $C$ of $(\mu, \hat{\mu})$ leaving the same unmatched agents, the projection of $K_\Pi(t)$ onto the types $(t_i)_{i \in C}$ of cycle workers is a Cartesian product $\prod_{i \in C} K_i$ (e.g., $\Pi$ consists of product partitions). Because every firm $j \in C$ observes both $\mu(j)$ and $\hat{\mu}(j)$ across $K_\Pi(t)$, complete-information no-blocking inequalities around $C$ hold at every $t' \in K_\Pi(t)$, forcing equality around the cycle:
$$\hat{u}_i(t') - u_i(t') = d_C(t') \qquad \forall i \in C.$$
Since $a_{ij}(t') = a_{ij}(t'_i)$ depends only on worker $i$'s type, $d_C(t') = (a_{i,\hat{\mu}(i)}(t'_i) - a_{i,\mu(i)}(t'_i)) + (\hat{p}_i - p_i)$ is simultaneously a function of $t'_i$ alone for every $i \in C$. On any cycle with $\ge 2$ distinct workers varying independently across $\prod_{i \in C} K_i$, any function depending simultaneously on $t'_{i_0}$ alone and $t'_{i_1}$ alone must be **constant across all $t' \in K_\Pi(t)$**. Hence `Lemma 7` (`Common differences`), `Proposition 7` (`Joins and meets`), and `Theorem 3` (`Lattice`) hold with **no restriction on values $(a,b)$**. $\square$
