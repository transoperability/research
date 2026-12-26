# Clique-Minimizing Binary Models on Four Colors

## 1. Introduction

Let $G=(V,E)$ be a finite simple graph and let $M$ be a symmetric nonnegative $q\times q$ matrix. Its homomorphism partition function is
$$\mathrm{hom}(G,M)=\sum_{f:V\to\{1,\ldots,q\}}\prod_{\{u,v\}\in E}M_{f(u),f(v)}.$$
For binary $M$, this counts the homomorphisms to the graph represented by $M$, in which diagonal entries encode loops. We call $M$ **clique-minimizing** if every such $G$ satisfies
$$\mathrm{hom}(G, M) \;\ge\; \prod_{v \in V(G)} \mathrm{hom}(K_{d_v + 1}, M)^{1/(d_v + 1)},$$
where $d_v$ denotes the degree of $v$ in $G$. Lee and Seo (`arXiv:2608.17920v1`, Theorems 1.1–1.2) proved that every **antiferromagnetic** model (having at most one positive eigenvalue, $\lambda_2(M) \le 0$) is clique-minimizing, including in the vertex-inhomogeneous setting with arbitrary nonnegative vertex fugacities, and asked in **Problem 6.1** to characterize which non-antiferromagnetic models ($\lambda_2(M) > 0$) are also clique-minimizing.

The complete classification below concerns four colors. The structural results apply in arbitrary dimension:
1. **Four general arbitrary-dimension structural theorems** (Section 2 & Theorem 6): loopless triangle-free universality, tensor-product closure, a clique-corona refutation criterion, and a weighted universal join threshold theorem ($\mu \ge 1/2$) via reduction to a $3$-spin antiferromagnetic model.
2. **Two distinct infinite non-antiferromagnetic clique-minimizing families realizing an arbitrary number of positive eigenvalues** (Section 3): the $k$-layer nested family $H(m; r_0, \dots, r_{k-1})$ (with multivariate vertex-weight extension and exact cluster-graph equality dichotomy) and the disjoint-neighborhood corona family $D_m$ (with a $14$-color binary $P_4$ counterexample showing that unbalanced corona weights break clique-minimization).
3. **Complete classification of all $1{,}024 / 1{,}024$ ($90 / 90$ $S_4$-orbits, $100\%$) of $4\times 4$ binary symmetric matrices** (Section 4): exactly $319$ matrices in $34$ orbits ($136$ antiferromagnetic and $183$ non-antiferromagnetic) are clique-minimizing for all finite simple graphs, and all remaining $705$ matrices fail on explicit finite counterexamples.

---

## 2. General Arbitrary-Dimension Structural Theorems

Section 6 of Lee–Seo (arXiv:2608.17920v1) gives the clique-number reduction used in Theorem 1, the tensor-product argument for antiferromagnetic factors, and the paw and loopless $P_4$ examples. We record these ingredients with the corresponding statements for the classification below.

### Theorem 1 (Loopless Triangle-Free Universality)
*Let $M$ be the adjacency matrix of any finite simple loopless triangle-free graph (of arbitrary size $q$ and arbitrary number of positive eigenvalues). Then $M$ is clique-minimizing for all finite simple graphs $G$.*

*Proof.* Because $M$ has no loops and no triangles, $\mathrm{hom}(K_{d+1}, M) = 0$ for every $d \ge 2$. If $\Delta(G) \ge 2$, the right-hand side vanishes identically and $\mathrm{hom}(G, M) \ge 0$ holds trivially. If $\Delta(G) \le 1$, every connected component of $G$ is $K_1$ or $K_2$, so $G$ is a cluster graph and equality holds by multiplicativity over connected components. $\square$

### Theorem 2 (Tensor Product Closure)
*If $M_1$ and $M_2$ are clique-minimizing symmetric nonnegative matrices, then their Kronecker (tensor) product $M_1 \otimes M_2$ is clique-minimizing.*

*Proof.* For every finite simple graph $G$, $\mathrm{hom}(G, M_1 \otimes M_2) = \mathrm{hom}(G, M_1)\,\mathrm{hom}(G, M_2)$. Multiplying the clique-minimization inequalities for $M_1$ and $M_2$ yields the result immediately. $\square$

### Theorem 3 (Clique-Corona Refutation Criterion)
*For integers $a \ge 2$ and $b \ge 1$, let $K_a \circ \overline{K_b}$ denote the graph obtained from the clique $K_a$ by attaching $b$ pendant leaves to each vertex of $K_a$. Let $M$ be a binary symmetric matrix whose maximum looped clique has size $\omega^\circ \ge 1$ and let $\mathcal{C}^\circ$ be the collection of all nonempty cliques consisting of looped vertices. If for some $b \ge 1$,*
$$\max_{C \in \mathcal{C}^\circ} \sum_{c \in C} \deg_M(c)^b \;<\; \omega^\circ \cdot \mathrm{hom}(K_2, M)^{b/2},$$
*then $M$ fails clique-minimization on $K_a \circ \overline{K_b}$ for all sufficiently large $a$, and hence $M$ is not clique-minimizing.*

*Proof.* In any homomorphism $f: K_a \circ \overline{K_b} \to M$, the $a$ clique vertices must map into a clique of $M$, with at most one vertex mapped to each unlooped color. To compute the exponential rate, fix a permitted target support and choose the source positions and colors of the vertices assigned unlooped colors. This costs only a polynomial factor in $a$, since each such color is used at most once. The remaining clique vertices map into one looped clique, each contributing a factor bounded by $\max_{C \in \mathcal{C}^\circ}\sum_{c\in C}\deg_M(c)^b$ after the pendant leaves are summed. Conversely, mapping every clique vertex into a looped clique that attains this maximum gives its $a$th power as a lower bound. Therefore $\mathrm{hom}(K_a \circ \overline{K_b}, M)^{1/a}$ converges to this maximum. Meanwhile, the right-hand side has $a$ vertices of degree $a - 1 + b$ and $ab$ leaves of degree $1$, so its $a$-th root converges to $\omega^\circ \cdot \mathrm{hom}(K_2, M)^{b/2}$ since $\mathrm{hom}(K_{d+1}, M)^{1/(d+1)} \to \omega^\circ$. Under the hypothesis, the left-hand side is strictly smaller for all sufficiently large $a$. $\square$

---

## 3. Infinite Non-Antiferromagnetic Families

### Theorem 4 ($k$-Layer Nested Family and Cluster-Graph Equality Dichotomy)
*Fix $m \ge 2$ and integers $1 \le r_0 < r_1 < \cdots < r_{k-1} < m$. Let $H(m; r_0, \dots, r_{k-1})$ be the $(k + m) \times (k + m)$ binary symmetric matrix consisting of an $m$-vertex looped clique $C$ and $k$ unlooped vertices $s_0, \dots, s_{k-1}$ where $s_i$ is adjacent to the last $r_i$ vertices of $C$ (and no edges among $\{s_i\}$). Then:*
1. *$H(m; r_0, \dots, r_{k-1})$ has $k + 1$ positive eigenvalues (realizing an arbitrary number of positive eigenvalues).*
2. *For every finite simple graph $G$, allow each color $s_i$ at $v$ to have positive fugacity $\mu_{v,i}$ and each core color to have fugacity $1$. The weighted partition function is at least the product of the local clique partition functions to powers $1/(d_v+1)$, with the fugacities at $v$ used at every vertex of its comparison clique. In particular the unweighted model is clique-minimizing.*
3. *Equality holds in the unweighted inequality if and only if $G$ is a cluster graph (a disjoint union of cliques).*

*Proof.* Write $H=H(m;r_0,\ldots,r_{k-1})$ and let $I$ be the independent set mapped to the special colors. Fix their colors first. If a core vertex is adjacent to several vertices of $I$, the permitted core colors form the intersection of the corresponding neighborhoods. These neighborhoods are nested, so the fraction of allowed core colors is the smallest of their relative sizes $r_i/m$. This minimum is at least the product of those relative sizes. Multiplying over core vertices, then summing over special-color assignments, gives

$$
\begin{aligned}
\mathrm{hom}(G,H)
&\ge m^{v(G)}\sum_{I\in\mathcal I(G)}
        \prod_{v\in I}\left(\frac{1}{m}
            \sum_{i=0}^{k-1}\left(\frac{r_i}{m}\right)^{d_v}\right)\\
&=m^{v(G)}Z_G(\boldsymbol\lambda),
\qquad
\lambda_v=\frac{1}{m}\sum_{i=0}^{k-1}\left(\frac{r_i}{m}\right)^{d_v}.
\end{aligned}
$$

Lee–Seo (arXiv:2602.02450v2, Theorem 1.1) gives

$$
\begin{aligned}
\mathrm{hom}(G,H)
&\ge m^{v(G)}\prod_{v\in V(G)}
     \big(1+(d_v+1)\lambda_v\big)^{1/(d_v+1)}\\
&=\prod_{v\in V(G)}\mathrm{hom}(K_{d_v+1},H)^{1/(d_v+1)} .
\end{aligned}
$$

For the weighted inequality, the same proof replaces $\lambda_v$ by $m^{-1}\sum_i \mu_{v,i}(r_i/m)^{d_v}$. The clique formula holds with those same local fugacities because a clique uses the unlooped set at most once. The counting argument works also for tied neighborhoods. If $G$ is not a cluster graph, choose an induced $P_3$ and take its two endpoints as $I$. For any special colors at these endpoints the common neighbor contributes $\min(r_i/m,r_j/m)>(r_i/m)(r_j/m)$, since both fractions lie in $(0,1)$. This term has positive weight, so the first lower bound is strict. A clique attains equality by the clique formula, and disjoint unions of cliques do so by factorization.

For the inertia, write $H=\left(\begin{smallmatrix}0&B\\B^{\mathsf T}&J_m\end{smallmatrix}\right)$, where the strictly nested, strictly increasing indicator rows of $B$ are linearly independent. The off-diagonal matrix with $J_m$ replaced by zero has $k$ positive and $k$ negative eigenvalues by the singular-value decomposition. Adding the positive rank-one block $J_m$ increases its positive index by at most one. A core coordinate outside the largest neighborhood gives a vector in the kernel of the off-diagonal matrix on which the rank-one form is positive. The span of this vector and the off-diagonal matrix's positive eigenspace is positive definite for $H$. Thus $H$ has exactly $k+1$ positive eigenvalues. $\square$

### Theorem 5 (Disjoint Corona Family $D_m$ and a 14-Color Counterexample)
*For every $m \ge 2$, let $D_m = \begin{pmatrix} 0_m & I_m \\ I_m & J_m \end{pmatrix}$ be the $2m \times 2m$ binary symmetric matrix obtained by attaching one unlooped pendant leaf to each vertex of a looped $m$-clique.*
1. *$D_m$ has exactly $m$ positive eigenvalues.*
2. *$D_m$ is clique-minimizing for every finite simple graph $G$.*
3. *Unbalanced binary block-corona variants fail clique-minimization: for the $2$-block corona with leaf block sizes $(1, 3)$ and core block sizes $(9, 1)$ ($14$ colors total),*
   $$\mathrm{hom}(K_2, M_{14}) = 124, \quad \mathrm{hom}(K_3, M_{14}) = 1{,}252, \quad \mathrm{hom}(P_4, M_{14}) = 14{,}404,$$
   *giving $\mathrm{hom}(K_2, M_{14})^3 \mathrm{hom}(K_3, M_{14})^2 - \mathrm{hom}(P_4, M_{14})^3 = 167{,}735{,}232 > 0$.*

*Proof.* Let $I = f^{-1}(\{0, \dots, m-1\}) \in \mathcal{I}(G)$ and let $k(I)$ be the number of connected components of the overlap graph on $I$ ($u \sim v$ iff $N(u) \cap N(v) \neq \emptyset$). There are $m^{k(I)}$ valid colorings of $I$, and the bipartite incidence graph on $I\cup N(I)$ has $k(I)$ components and $\sum_{v\in I}d_v$ edges. Its spanning forest therefore gives $|N(I)| \le \sum_{v \in I} d_v - (|I| - k(I))$. Hence $m^{v(G) - |I| - |N(I)| + k(I)} \ge m^{v(G)} \prod_{v \in I} m^{-d_v}$. Summing over $I \in \mathcal{I}(G)$ gives $\mathrm{hom}(G, D_m) \ge m^{v(G)} Z_G(m^{-d_v})$, and Lee–Seo (`arXiv:2602.02450v2`) Theorem 1.1 concludes the proof. The eigenvalues of $D_m$ are $\frac{m \pm \sqrt{m^2+4}}{2}$ and $\pm 1$ (multiplicity $m-1$ each), giving $m$ positive eigenvalues. Part (3) is verified by exact integer arithmetic. $\square$

### Theorem 6 (Weighted Universal Join Threshold / Antiferromagnetic Reward Lift)
*Let $m \ge 2$ core colors form a looped complete graph $J_m$, let $a$ be an unlooped special color with nonnegative cross-weight vector $b = (b_1, \dots, b_m)$ to the core, and let $j$ be an unlooped universal color with cross-weight $1$ to every core color and to $a$. Set $\mu := \frac{1}{m}\sum_{i=1}^m b_i$. If $\mu \ge 1/2$, then the resulting $(m+2) \times (m+2)$ symmetric model $M(m, b)$ is clique-minimizing for every finite simple graph $G$. Moreover, if $b$ is nonconstant, equality holds if and only if $G$ is a cluster graph.*

*Proof.* Condition on the disjoint independent sets $I = f^{-1}(a)$ and $J = f^{-1}(j)$. Each vertex $u \notin I \cup J$ with $r_u := |N(u) \cap I|$ neighbors in $I$ contributes $\sum_{i=1}^m b_i^{r_u} = m M_{r_u}$, where $M_r := \frac{1}{m}\sum_{i=1}^m b_i^r$ ($M_0 = 1$). By Jensen's inequality, $M_{r_u} \ge \mu^{r_u}$, and since $\sum_{u \notin I \cup J} r_u = \sum_{v \in I} d_v - e(I, J)$,
$$\mathrm{hom}\big(G, M(m, b)\big) \;\ge\; m^{v(G)} \sum_{\substack{I, J \in \mathcal{I}(G) \\ I \cap J = \emptyset}} \left(\prod_{v \in I} \frac{\mu^{d_v}}{m}\right) \left(\prod_{v \in J} \frac{1}{m}\right) \mu^{-e(I, J)} = m^{v(G)} Z_G\big(T_\mu;\, \boldsymbol{\lambda}\big),$$
where $T_\mu := \begin{pmatrix} 0 & \mu^{-1} & 1 \\ \mu^{-1} & 0 & 1 \\ 1 & 1 & 1 \end{pmatrix}$ and $\lambda^{(v)} = (\mu^{d_v}/m,\, 1/m,\, 1)$. Setting $r := \mu^{-1} \in (0, 2]$, the antisymmetric vector $(1, -1, 0)$ is an eigenvector of $T_\mu$ with eigenvalue $-r < 0$, while on the orthogonal symmetric subspace $\mathrm{span}\{(1,1,0)/\sqrt{2}, (0,0,1)\}$ the $2\times 2$ block $\begin{pmatrix} r & \sqrt{2} \\ \sqrt{2} & 1 \end{pmatrix}$ has positive trace $r + 1$ and determinant $r - 2 \le 0$. Thus $T_\mu$ has **exactly one positive eigenvalue** and is **antiferromagnetic**.

Applying Lee–Seo (`arXiv:2608.17920v1`) Theorem 1.2 and equation (1.2) to $T_\mu$ with vertex fugacities $\lambda^{(v)}$ uses, for the factor at $v$, the same vector $\lambda^{(v)}$ at every vertex of its comparison clique. For $k = d_v + 1$,
$$m^k Z_{K_k}\big(T_\mu;\, \lambda^{(v)}\big) = m^k + k m^{k-1} + k (m\mu)^{k-1} + k(k-1)(m\mu)^{k-2} = \mathrm{hom}\big(K_k, M(m, b)\big)$$
(with the last term absent when $k = 1$), since a clique uses at most one $a$ and at most one $j$, so every remaining vertex has $r_u \le 1$ where $M_1 = \mu$ is exact. Multiplying over $v \in V(G)$ and cancelling $m^{v(G)}$ proves clique-minimization for all finite simple graphs $G$. When $b$ is nonconstant and $G$ is not a cluster graph, picking the endpoints of an induced $P_3$ as $I$ with $J = \emptyset$ gives their common neighbor $r_u = 2$, where $M_2 > \mu^2$ strictly by Cauchy–Schwarz, yielding strict inequality before Theorem 1.2 is even applied. $\square$

**Corollary (Closure of $M_{15} = H_B \vee K_1$).** *Setting $m = 2$ and $b = (1, 0)$ gives $\mu = 1/2$, $T_{1/2} = \begin{pmatrix} 0 & 2 & 1 \\ 2 & 0 & 1 \\ 1 & 1 & 1 \end{pmatrix}$ (exact eigenvalues $3, 0, -2$), and $M(2, (1, 0)) \cong M_{15}$. Thus $M_{15}$ is clique-minimizing for all finite simple graphs $G$, with equality if and only if $G$ is a cluster graph.* $\square$

---

\newpage

## 4. Complete $4\times 4$ Classification ($1{,}024 / 1{,}024$ Matrices, $90 / 90$ Orbits)

Exhaustive enumeration of all $2^{10} = 1{,}024$ binary symmetric $4\times 4$ matrices partitions them into $90$ $S_4$-orbits:

| Category | Matrices | Orbits | Justification |
|---|---:|---:|---|
| Antiferromagnetic ($\lambda_2 \le 0$) | 136 | 22 | Lee–Seo (`arXiv:2608.17920v1`) Theorem 1.1 |
| Refuted by $\{P_3, K_{1,3}, \mathrm{Paw}_4, P_4, C_5, K_{1,4}\}$ | 639 | 51 | Exact finite counterexamples |
| Refuted by $K_{1,6}$ (`[11],[12],[14]`) | 30 | 3 | Exact integer star refutation |
| Refuted by Clique-Corona (`[08]`, `[13]`) | 36 | 2 | Direct exact comparisons: $K_4\circ\overline{K_2}$ ($\mathrm{hom}=79{,}461$), $K_9\circ\overline{K_1}$ ($\mathrm{hom}=17{,}155{,}584$) |
| **Proved Non-AF Clique-Minimizing** | **183** | **12** | Complete proofs below |
| **Total** | **1,024** | **90** | **319 clique-minimizing / 705 non-clique-minimizing** |

The enumeration takes the lexicographically least upper-triangular bit string among all color permutations, including the diagonal. On each representative, it counts positive roots of the real-rooted characteristic polynomial and checks the six displayed small source graphs in order. Five additional representatives have the star or corona witnesses shown above. The remaining twelve representatives are listed below. The accompanying orbit table records each representative, orbit size, positive eigenvalue count, and certificate.

For an exact counterexample test with degree sequence $(d_v)$, put $L=\operatorname{lcm}_{v}(d_v+1)$ and compare the two integers
$$\mathrm{hom}(G,M)^L\qquad\text{and}\qquad
  \prod_{v\in V(G)}\mathrm{hom}(K_{d_v+1},M)^{L/(d_v+1)}.$$
Each comparison in the finite classification is made on these integers.

### The twelve non-antiferromagnetic clique-minimizing orbits
- **$0 \oplus H_B$ (24), $H_{B,3,(2,1,1)}$ (12), $H_{B,3,(1,2,1)}$ (12), $H_{B,3,(1,1,2)}$ (12):** Adding an isolated unlooped color changes only source isolates, contributing the same factor to both sides. Cloning the unlooped color doubles its fugacity. Cloning either looped color adds one core color, with its adjacency to the unlooped color inherited from its original. All three models therefore follow from Theorem 4.
- **$D_2$ (12):** Disjoint corona $m = 2$ (Theorem 5).
- **$2K_2$ (3), loopless $P_4$ (12):** Loopless triangle-free universality (Theorem 1).
- **`C7_like` (12):** Directly isomorphic to $H_{\mathrm{HC}} \otimes H_{\mathrm{HC}}$, where $H_{\mathrm{HC}} = \begin{pmatrix} 0 & 1 \\ 1 & 1 \end{pmatrix}$ is antiferromagnetic (Theorem 2).
- **Half-graph $T_4$ (24):** $(T_4)_{ij} = \mathbf{1}[i + j \ge 3]$. With $I = f^{-1}(\{0,1\}) \in \mathcal{I}(G)$ and $I_0 = f^{-1}(0) \subseteq I$, $|N(I_0)| \le \sum_{v \in I_0} d_v$ gives $\mathrm{hom}(G, T_4) \ge 2^{v(G)} Z_G\big(\frac{1 + 2^{-d_v}}{2}\big)$, which by Lee–Seo (arXiv:2602.02450v2, Theorem 1.1) gives $\prod_v ((d_v + 3)2^{d_v} + d_v + 1)^{1/(d_v+1)} = \prod_v \mathrm{hom}(K_{d_v+1}, T_4)^{1/(d_v+1)}$.
- **`Paw_0loop` (12):** Since $\mathrm{hom}(K_4, M_{06}) = 0$, every graph with $\Delta(G) \ge 3$ holds trivially. For $\Delta(G) \le 2$, every component is $K_1, K_2, P_n$, or $C_n$. Let $A=M_{06}$ and $q=(1,2,2,2)^\mathsf{T}$. Entrywise $A\mathbf1\ge q$ and $Aq\ge2q$, so $\mathrm{hom}(P_n,A)\ge7\cdot2^{n-2}$ for $n\ge2$. At $n=4$ this exceeds $8\cdot6^{(n-2)/3}$, and the ratio increases because $2>6^{1/3}$. At $n=3$ the exact path count is $18$, and $K_1,K_2$ give equality. The triangle in the target yields $\mathrm{hom}(C_n,A)\ge2^n+2(-1)^n\ge2^n-2$. The latter lower bound equals $6$ at $n=3$ and grows by a factor greater than $2$ at each step, proving $\mathrm{hom}(C_n,A)\ge6^{n/3}$ for all $n\ge3$.
- **`P4_1loop` (24):** $\mathrm{hom}(K_1) = 4$, $\mathrm{hom}(K_2) = 7$, and $\mathrm{hom}(K_{d+1}) = 2d + 3$ for all $d \ge 2$. For any connected graph $G$ with $v(G) \ge 3$, partition $V(G) = L \sqcup U$ into leaves $L = \{v : d_v = 1\}$ and internal vertices $U = \{u : d_u \ge 2\}$. Restricting $U$ to $\{0, 2, 3\}$ while allowing leaves $L$ all valid colors in $\{0, 1, 2, 3\}$ yields
  $$\mathrm{hom}(G, M_{04}) \;\ge\; 3^{|L|} \sum_{I \in \mathcal{I}(G[U])} \prod_{u \in I} \left(\left(\frac{2}{3}\right)^{\ell(u)} + \left(\frac{1}{3}\right)^{\ell(u)}\right),$$
  where $\ell(u)$ is the number of leaves attached to $u$ and $d'_u = d_u - \ell(u)$. Applying Lee–Seo (arXiv:2602.02450v2, Theorem 1.1) on $G[U]$ reduces the claim to the local inequality
  $$3^{\ell} \left(1 + (d'+1)\left(\left(\frac{2}{3}\right)^\ell + \left(\frac{1}{3}\right)^\ell\right)\right)^{1/(d'+1)} \;\ge\; 7^{\ell/2}\,(2(d'+\ell)+3)^{1/(d'+\ell+1)}$$
  for all $d' \ge 0, \ell \ge 0$ with $d' + \ell \ge 2$ (with equality at $\ell=0$). For $\ell\ge1$, let $r=3/\sqrt7$, $t=d'+\ell+1$, and $s(t)=(2t+1)^{1/t}$. This positive function is decreasing for $t>0$, as $\log(1+2t)>2t/(1+2t)$. After division by $7^{\ell/2}$ the left side is at least $r^\ell$. If $\ell\ge4$, then $r^\ell\ge81/49>11^{1/5}\ge s(t)$ since $t\ge5$. If $d'\ge33$, then $t\ge34$ and $r^\ell\ge r>69^{1/34}\ge s(t)$. The two strict comparisons follow from $81^5>11\cdot49^5$ and $9^{17}>69\cdot7^{17}$. For the remaining $0\le d'\le32$, $1\le\ell\le3$, $d'+\ell\ge2$, all $98$ pairs pass the exact integer-power test in the accompanying exact checker.
- **`M_15` $= H_B \vee K_1$ (24, `[[0,0,1,1],[0,1,1,1],[1,1,0,1],[1,1,1,1]]`):** Settled for all finite simple graphs $G$ (with cluster-graph equality dichotomy) by the Corollary to Theorem 6 above. $\square$

---

## 5. Reproducibility

The supplement contains the full 90-orbit table and two exact-arithmetic programs. Run:

    python3 -I -B -O verify_classification.py orbits_replay.csv
    python3 -I -B -O verify_structural_checks.py

The first program regenerates the orbit table and checks the explicit finite witnesses and the 98 cases in the path model's local inequality. The second program independently enumerates the binary matrices and reproduces the structural numerical checks, including the three-spin spectrum and the 1,024 five-vertex source graphs for the weighted universal join. The finite checks complement the general proofs in Sections 2–4.

## References

1. Joonkyung Lee and Jaehyeon Seo, *Antiferromagnetic models are clique-minimizing*. [arXiv:2608.17920v1](https://arxiv.org/abs/2608.17920v1), 2026. Theorems 1.1–1.2 and Problem 6.1.
2. Joonkyung Lee and Jaehyeon Seo, *Lower bounds for multivariate independence polynomials and their generalisations*. [arXiv:2602.02450v2](https://arxiv.org/abs/2602.02450v2), 2026. Theorem 1.1.
