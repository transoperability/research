# Equality for linear universal hash families

Over any finite field $\mathbb{F}_r$ ($r$ a prime power), the minimum size of a linear universal hash family $\mathbb{F}_r^n \to \mathbb{F}_r^m$ ($n > m \ge 1$) at collision threshold $r^{-m}$ is $r^{\max(m, n-m)}$, attained by Woelfel's finite-field construction.

This revision establishes three structural results:
1. **General $\mathbb{F}_r$ characterization (Theorem 1)**: For $n \ge 2m$, the nonzero orthogonal kernels partition $\mathbb{F}_r^n \setminus S$ for a unique $(n-m)$-dimensional hole subspace $S = Z^\perp$; for $n < 2m$, equality is equivalent to pairwise trivial kernel intersection.
2. **Exact rigidity phase transition at $n = 2m$ (Theorem 2)**: While $Z$ is always an $m$-subspace for $n \ge 2m$, for every prime power $r$ and every $m < n < 2m$ an explicit kernel swap yields an optimal family whose zero-collision set $Z'$ is not a subspace.
3. **MRD bijection and non-additive witness (Theorem 3 & Example 1)**: For $n \ge 2m$, optimal families modulo $\mathrm{GL}_m(\mathbb{F}_r)$ correspond bijectively to MRD codes in $\mathbb{F}_r^{(n-m)\times m}$ of minimum rank distance $m$. At $(r,n,m)=(3,4,2)$, the Hall nearfield $\{0\}\cup Q_8$ gives an explicit nine-map optimal family that is not equivalent to any additive (finite-field multiplication) family.
