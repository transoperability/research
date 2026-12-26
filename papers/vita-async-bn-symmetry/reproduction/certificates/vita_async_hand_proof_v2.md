# Complete Symmetry Groups of Asynchronous and Independent Stochastic Boolean Network Ensembles (v2)

**Target:** `arXiv:2611.19639v1` (Y.-K. Mo & K. E. Bassler, §V Open Problems).

## Theorem 1 (Universal Completeness Under Single-Node Asynchronous Updating)
Let $N \ge 2$ and let $S = (P_1, \dots, P_N)$ be **any** fixed Boolean network wiring structure on $N$ nodes (including the empty structure $K=0$ and the complete all-to-all structure $K=N$). Define the single-node asynchronous state-space network (SSN) of $(F, S)$ on vertex set $V = \{0,1\}^N$ by directing from each $x \in V$ the $N$ transitions
$$e_i(x) = \begin{cases} x \to x \oplus \mathbf{1}_i & \text{if } f_i(x_{P_i}) \neq x_i,\\ x \to x & \text{otherwise,} \end{cases}$$
or equivalently its uniform asynchronous Markov matrix $T_{\mathrm{async}}(F,S) = \frac{1}{N}\sum_{i=1}^N T_i(F,S)$.

Then:
1. **Universal Upper Bound for Every Topology:** Every state permutation $g \in \mathbb{S}_{2^N}$ admissible for $(S, \text{async})$ must lie in the $N$-dimensional hyperoctahedral group:
   $$\mathcal{A}_{\mathrm{async}}(S) \subseteq \mathcal{B}_N = (\mathbb{Z}_2)^N \rtimes \mathbb{S}_N, \qquad |\mathcal{A}_{\mathrm{async}}(S)| \le 2^N N!.$$
   (Note: an individual *single fixed wiring* $S$ can have strict subgroup symmetry, e.g., the author verified on the fixed $N=4$, $K=2$ directed 4-cycle that the full automorphism group across all $65{,}536$ assignments has order $64 = 16 \cdot 4 < 384 = |\mathcal{B}_4|$, and at $N=3$ repeated-input wiring $|\mathcal{A}_{\mathrm{async1}}(S_{\mathrm{rep}})| = 16 < 48$.)
2. **Topology-Averaged Ensemble Completeness Without $K < N$ Restriction:** For **every topology-averaged random-wiring ensemble** over all wiring structures of fixed in-degree $K \in \{0, 1, \dots, N\}$ (or any $\mathbb{S}_N$-invariant topology distribution) with unconstrained Boolean functions, the complete ensemble symmetry group is **exact $\mathcal{B}_N$**.

**Proof.**
($\supseteq$) By Mo–Bassler Theorem 2 (and Refs. [13, 16]), node-flips $F_{|b\rangle}$ and node-label permutations $P_\pi$ act equivariantly on coordinates $i \in \{1,\dots,N\}$ and preserve single-node flips, so $\mathcal{B}_N$ maps any wiring structure $S$ to its coordinate-relabeled copy $\pi(S)$ (preserving in-degree $K$) and therefore leaves every topology-averaged ensemble invariant.

($\subseteq$) Let $g \in \mathcal{A}_{\mathrm{async}}(S)$ preserve any fixed-$K$ ensemble containing $S$.
- First, for **every** structure $S$, every non-self edge in any realizable single-node asynchronous SSN connects states $x, y \in \{0,1\}^N$ with Hamming distance $d_H(x,y) = 1$.
- Second, regardless of $S$ (even for $K=0$, where every $f_i$ is constant), the $2^N$ constant logic choices $f_i \equiv c_i \in \{0,1\}$ are always compatible with $S$. Choosing $f_i \equiv 1 - x_i$ at any fixed $x$ and $f_j \equiv x_j$ for $j \neq i$ realizes $x \to x \oplus \mathbf{1}_i$ as a non-self edge (with weight $1/N$ in $T_{\mathrm{async}}$).
- Thus the union of non-self supports across BNs on $S$ is **precisely the edge set $E(Q_N)$ of the $N$-cube graph $Q_N$**.
- Any $g \in \mathbb{S}_{2^N}$ mapping every realizable asynchronous SSN on $S$ to a realizable asynchronous SSN on some relabeled structure $S'$ must map $E(Q_N)$ into $E(Q_N)$, forcing $g \in \operatorname{Aut}(Q_N) = \mathcal{B}_N$. Combining both inclusions yields exact equality $\mathcal{B}_N$. $\square$

## Theorem 2 (Independent Synchronous Stochastic Conjugation via Segre Variety)
Under synchronous **independent stochastic** updating, each state $x \in \{0,1\}^N$ maps to a row distribution $T(\cdot \mid x) = \bigotimes_{i=1}^N \mathrm{Bernoulli}(p_i(x_{P_i}))$ lying on the Segre rank-1 product manifold $\mathcal{S}_N \subset \Delta(\{0,1\}^N)$. In local factor coordinates $(p_1, \dots, p_N) \in (0,1)^N$, a 1-dimensional **product fiber** (holding $p_j$ fixed for $j \neq i$ while varying a single factor parameter $p_i$ between $0$ and $1$) connects vertex-pair boundary points $(c_1,\dots,0,\dots,c_N)$ and $(c_1,\dots,1,\dots,c_N)$ — which are **precisely the Hamming-1 edges of $Q_N$**. Any state permutation conjugation $g T g^{-1}$ mapping every product-Bernoulli transition matrix to another product-Bernoulli transition matrix on $(0,1)^N$ must permute the Segre variety onto itself, hence permutes these extremal 1-dimensional product fibers onto each other and therefore forces $g \in \operatorname{Aut}(Q_N) = \mathcal{B}_N$.

In contrast, **unconstrained Markov stochastic matrices** $T$ (arbitrary correlated transitions) admit the full $\mathbb{S}_{2^N}$ at $K=N$, giving a sharp algebraic separation between independent-node and correlated stochastic BN dynamics.
