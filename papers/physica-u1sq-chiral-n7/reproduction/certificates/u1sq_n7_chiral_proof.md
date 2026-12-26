# Explicit Infinite Chiral Solution Families & Minimum Height for $U(1)^2$ Anomaly Cancellation with $n = 7$ Weyl Fermions

Gripaios and Le Nguyen Nguyen, *Anomaly cancellation for two U(1) factors* ([arXiv:2607.09879v1](https://arxiv.org/abs/2607.09879v1), §5, Eq. 39), discuss rational lines for seven fermions. Here all seven charge columns must be nonzero, with no opposite or parallel pair.

We give **two explicit polynomial $\mathbb{P}^1$-families** (`Branch 1` and `Branch 2`) of **strictly non-degenerate** chiral $U(1)^2$ solutions with $n = 7$ fermions (zero vanishing $(q_i^{(1)}, q_i^{(2)})$ columns, zero vector-like pairs $v_i + v_j = (0,0)$, and all $\binom{7}{2} = 21$ fermion pairs linearly independent / non-parallel), proving infinitely many $GL(2,\mathbb{Q}) \times S_7 \times \mathbb{Q}^\times$-inequivalent solutions exist, and establishing the exact minimum $L_\infty$ charge height $H_{\min} = 3$.

---

## 1. Anomaly Equations & Non-Degeneracy Formulation

For $n = 7$ Weyl fermions with $U(1)^2$ integer charge vectors $v_i = (A_i, B_i) \in \mathbb{Z}^2$ ($i = 0, \dots, 6$), Gripaios–Le Nguyen Nguyen §2 Eqs. (2)–(3) require the **2 linear** and **4 cubic** sums to vanish identically:
$$\sum_{i=0}^6 A_i = 0, \qquad \sum_{i=0}^6 B_i = 0,$$
$$\sum_{i=0}^6 A_i^3 = 0, \qquad \sum_{i=0}^6 A_i^2 B_i = 0, \qquad \sum_{i=0}^6 A_i B_i^2 = 0, \qquad \sum_{i=0}^6 B_i^3 = 0.$$
A solution is **non-degenerate chiral** (strictly genuinely $U(1)^2$, irreducible to $n \le 6$ or vector-like sub-pairs) iff:
1. No uncharged fermion: $(A_i, B_i) \neq (0, 0)$ for all $i \in \{0, \dots, 6\}$.
2. No vector-like pair: $(A_i, B_i) + (A_j, B_j) \neq (0, 0)$ for all $i < j$.
3. Pairwise non-parallel columns (hence rank $2$): $\det \begin{pmatrix} A_i & A_j \\ B_i & B_j \end{pmatrix} = A_i B_j - A_j B_i \neq 0$ for all $i < j$.

Note that $(1)$ and $(3)$ imply $(2)$, because $v_i + v_j = (0,0) \implies A_i B_j - A_j B_i = 0$.

---

## 2. Two Infinite $\mathbb{P}^1$-Families (`Branch 1` and `Branch 2`)

Set the shared first-charge vector parameterized by homogeneous coordinates $(p, q) \in \mathbb{Z}^2$:
$$A(p, q) = \bigl[-(p+q),\; -p,\; -q,\; 0,\; q,\; p,\; p+q\bigr].$$
Geometrically, $A(p,q)$ parametrizes a secant direction between opposite $3$-planes on the Clebsch–Segre cubic fourfold $X_7: \sum x_i = \sum x_i^3 = 0 \subset \mathbb{P}^6$, along which the `(3,3)`-secant quadratic discriminant $\Delta(p+q, p, q) = 4 q^4 (p+q)^4$ factors into an exact polynomial square. Solving the resulting quadratic factor yields two polynomial $B$-branches:

### Branch 1 (`degree 1`)
$$B^{(1)}(p, q) = \bigl[-2(p+q),\; -p,\; p,\; -(p+2q),\; 0,\; 2(p+q),\; p+2q\bigr].$$

### Branch 2 (`degree 2`)
$$B^{(2)}(p, q) = \bigl[-2p(p+q),\; -(p^2-pq-q^2),\; p^2-pq-q^2,\; -(p^2+pq+q^2),\; 0,\; 2p(p+q),\; p^2+pq+q^2\bigr].$$

### Theorem 1 (Exact Polynomial Anomaly Cancellation)
For all $(p, q) \in \mathbb{Z}^2$, both $\bigl(A(p,q), B^{(1)}(p,q)\bigr)$ and $\bigl(A(p,q), B^{(2)}(p,q)\bigr)$ satisfy all 6 anomaly cancellation equations identically in $\mathbb{Z}[p,q]$.
*Machine-checked in pure Lean 4.35.0 (`U1SqChiralN7.lean`, theorems `branch1_anomaly_cancelled`, `branch2_anomaly_cancelled`; zero external axioms).*

### Theorem 2 (Exact Non-Degeneracy)
- **Branch 1:** For all integers $p \ge 1, q \ge 1$, every column $(A_i, B^{(1)}_i) \neq (0,0)$ and all 21 pairwise determinants $A_i B^{(1)}_j - A_j B^{(1)}_i$ are nonzero products of factors from $\{\pm 2,\; \pm p,\; \pm q,\; \pm(p+q),\; \pm(p+2q),\; \pm(p^2+2pq+2q^2)\}$.
- **Branch 2:** For all integers $q \ge 1, p \ge 2q$, every column $(A_i, B^{(2)}_i) \neq (0,0)$ and all 21 pairwise determinants are nonzero products of factors from $\{\pm 2,\; \pm p,\; \pm q,\; \pm(p+q),\; \pm(p^2+pq+q^2),\; \pm(p^2+3pq+q^2),\; \pm(p^2+pq-q^2),\; \pm(p^2-pq-q^2)\}$. (In fact over $\mathbb{Z}^2 \setminus \{(0,0)\}$, $p^2 \pm pq - q^2 = 0$ has no integer solutions since $\sqrt{5} \notin \mathbb{Q}$.)
*Machine-checked in pure Lean 4.35.0 (`branch1_nonDegenerate`, `branch2_nonDegenerate`).*

### Theorem 3 (Infinitely Many Projectively Inequivalent Lines)
Under row change-of-basis $GL(2,\mathbb{Q})$, column permutation $S_7$, and overall charge scaling $\mathbb{Q}^\times$, all 21 determinant absolute values $\{|A_i B_j - A_j B_i|\}_{0 \le i < j < 7}$ transform by a common nonzero scalar $|\det M|\,\lambda^2$. Thus the projective determinant ratio $\max |D_{ij}| / \min |D_{ij}|$ is an exact $GL(2,\mathbb{Q}) \times S_7 \times \mathbb{Q}^\times$-invariant.
For Branch 1 at $q = 1, p \ge 2$:
$$\min_{i<j}|D_{ij}| = p, \qquad \max_{i<j}|D_{ij}| = (p+1)(p+2), \qquad \frac{\max |D_{ij}|}{\min |D_{ij}|} = \frac{(p+1)(p+2)}{p}.$$
For any $2 \le p_1 < p_2$, $(p_1+1)(p_1+2)p_2 < (p_2+1)(p_2+2)p_1$ (`branch1_ratio_strictly_increasing` in Lean 4), proving that **every integer $p \ge 2$ gives a pairwise inequivalent rational line** in $F_1(X_7)/S_7$. Furthermore, Branch 2 solutions give distinct normalized determinant multisets (checked directly for $p \in \{2,\dots,9\}, q=1$ with zero overlap against Branch 1).

---

## 3. Global Minimum $L_\infty$ Height $H_{\min} = 3$

By exact meet-in-the-middle enumeration over $[-H, H]^{2 \times 7}$ (`verify_u1sq_n7_v1.py` for $H \le 2$; the Python listing in the paper for $H \le 6$):
- $H = 1$: **0** solutions.
- $H = 2$: **0** solutions (globally impossible for non-degenerate rank-2 chiral solutions).
- $H = 3$: **24** canonical non-degenerate rank-2 solutions, all $24/24$ pairwise non-parallel. Thus **$H_{\min} = 3$**.

The minimal $H = 3$ witness is achieved directly by $\bigl(A(2,1),\; \frac{1}{2} B^{(1)}(2,1)\bigr)$:
$$A_{\min} = [-3,\; -2,\; -1,\; 0,\; 1,\; 2,\; 3], \qquad B_{\min} = [-3,\; -1,\; 1,\; -2,\; 0,\; 3,\; 2].$$
(Under the rationally invertible, non-unimodular integer transformation $M = \begin{pmatrix}-2 & 1 \\ -1 & 3\end{pmatrix}$ of determinant $-5$, all 14 individual entries become nonzero: row 1 $= [3, 3, 3, -2, -2, -1, -4]$, row 2 $= [-6, -1, 4, -6, -1, 7, 3]$.)
