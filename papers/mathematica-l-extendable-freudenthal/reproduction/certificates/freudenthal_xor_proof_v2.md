# Pairwise-XOR Characterization of Discordant Freudenthal Compatibility and Finite Separations for Integer-Lattice $L$-Extendability (v2)

**Target:** Ken Yokoyama, Yuni Iwamasa, Kei Kimura, *"A Characterization of Functions on the Integer Lattice That Are L-Extendable through Local Convex Extensions"* (`arXiv:2610.38287v1`, 2026-10-28, Theorem 4 & §5 Open Questions `L9790–9807`).

## 1. Theorem (Pairwise-XOR Characterization of Compatible Reflecting Sets, all $n \ge 2$)
Let $(T_z)_{z \in \mathbb{Z}^n}$ be a family of reflecting subsets $T_z \subseteq [n]$, with characteristic vectors $\chi_z \in \mathbb{F}_2^n$. For any two unit hypercubes $z + [0,1]^n$ and $w + [0,1]^n$ having nonempty intersection ($\|z - w\|_\infty \le 1$), let $F(z, w) := \{i \in [n] : z_i = w_i\}$ denote the set of free coordinates of their common face $C = (z+[0,1]^n) \cap (w+[0,1]^n)$.

**Claim.** $(T_z)_{z \in \mathbb{Z}^n}$ is compatible (determines a discordant Freudenthal simplicial division of $\mathbb{R}^n$) **if and only if**:
1. For every pair $z, w \in \mathbb{Z}^n$ with $\|z - w\|_\infty \le 1$ and $|F(z,w)| \ge 2$,
   $$(T_z)_i \oplus (T_z)_j = (T_w)_i \oplus (T_w)_j \qquad \forall\, i, j \in F(z, w),$$
   equivalently $\chi_z|_{F(z,w)} \oplus \chi_w|_{F(z,w)} \in \{\mathbf{0}, \mathbf{1}_{F(z,w)}\}$.
2. Equivalently, on $\mathbb{Z}^n$ (or any rectangular cube box $B \subset \mathbb{Z}^n$), compatibility across all shared faces holds **if and only if** every $(n-1)$-facet-adjacent pair $z, z + e_k \in B$ satisfies $(T_z)_i \oplus (T_z)_j = (T_{z+e_k})_i \oplus (T_{z+e_k})_j$ for all $i, j \in [n] \setminus \{k\}$.

### Proof
- In local coordinates $u \in [0,1]^n$ of $z + [0,1]^n$, the $T_z$-reflected coordinates are $\tilde{u}_i = 1 - u_i$ if $i \in T_z$ and $\tilde{u}_i = u_i$ otherwise. Maximal simplices correspond to permutations $\pi \in S_n$ defining $0 \le \tilde{u}_{\pi(1)} \le \dots \le \tilde{u}_{\pi(n)} \le 1$.
- On any common face $C$ ($\|z-w\|_\infty \le 1$), coordinates $k \notin F(z,w)$ take constant boundary values $u_k \in \{0,1\}$, so $\tilde{u}_k \in \{0,1\}$ is fixed on $C$. Placing coordinates with $\tilde{u}_k = 0$ before and $\tilde{u}_k = 1$ after the free coordinates $F(z,w)$ shows that the maximal simplices of $C$ are precisely the $T_z \cap F(z,w)$-reflected Freudenthal triangulation of $C \cong [0,1]^{|F(z,w)|}$.
- For $|F(z,w)| \le 1$, a 0-point or 1-interval admits a unique trivial triangulation. For $|F(z,w)| \ge 2$:
  - ($\Leftarrow$) If $\chi_z|_F = \chi_w|_F$, the reflected coordinate systems coincide identically on $C$. If $\chi_z|_F = \mathbf{1}_F \oplus \chi_w|_F$, then $\tilde{u}^{(w)}_i = 1 - \tilde{u}^{(z)}_i$ for all $i \in F$, reversing each permutation order $\pi \mapsto \pi^{\mathrm{rev}}$ and generating the exact same set of vertex chains (`{v_0, ..., v_{|F|}}`).
  - ($\Rightarrow$) Conversely, for any 2-element subset $\{i, j\} \subseteq F(z,w)$ (fixing all other coordinates in $F \setminus \{i, j\}$ to $0$), the induced triangulation on the 2-face $\{i, j\}$ uses diagonal $\{(0,0),(1,1)\}$ iff $(T_z)_i \oplus (T_z)_j = 0$ and $\{(0,1),(1,0)\}$ iff $(T_z)_i \oplus (T_z)_j = 1$. Equal triangulations must share identical 1-skeleta, forcing $(T_z)_i \oplus (T_z)_j = (T_w)_i \oplus (T_w)_j$.
- For facet reduction (2): if $z, w \in B$ share face $F(z,w)$ inside a rectangular cube box $B$, any coordinate-monotone path from $z$ to $w$ changing only coordinates outside $F(z,w)$ traverses adjacent $(n-1)$-facets all containing $F(z,w)$, propagating equality by transitivity. $\square$

### Algorithmic & Structural Consequences
- **Compatibility test:** Checking whether a given choice $(T_z)_{z \in B}$ forms a discordant Freudenthal division takes $O(|B| \cdot n^2)$ XOR operations over $\mathbb{F}_2$.
- **Specialization to $n = 3$:** Since complementation $T \leftrightarrow [3]\setminus T$ leaves $D$-convexity and all pairwise XORs invariant, every unit cube has $4$ parity classes indexed by $(p_0, p_1, p_2) = (T_1 \oplus T_2,\; T_0 \oplus T_2,\; T_0 \oplus T_1) \in \{(0,0,0), (0,1,1), (1,0,1), (1,1,0)\}$, matching across shared axis-$k$ facets iff $p_k(z) = p_k(z+e_k)$. Over `{0,1,2}^3` (`8` cubes), direct enumeration of $4^8$ class-tuples yields `32` compatible parity-class tuples and $32 \times 2^8 = 8{,}192$ compatible reflecting-set families.

## 2. Two Finite Integer Separations in $\mathbb{Z}^3$
1. **Minimal 2-Cube Box Witness Separating Theorem 4 from Global $D$-Convexity (`2B`, 12 integer points):** On $B = \{0,1\}^2 \times \{0,1,2\}$ (with $+\infty$ outside $B$), `f12` in `witnesses/l_extendable_witnesses.json` has values in $[-1, 3]$, is integrally convex on $\mathbb{Z}^3$, has every unit-cube restriction $D$-convex (hence is $L$-extendable through $\tilde{f}$ by Theorem 4), yet forces $p_2(0,0,0) = 1$ ($T \in \{1,6\}$) on the bottom cube and $p_2(0,0,1) = 0$ ($T \in \{0,7\}$) on the top cube, making global $D$-convexity impossible.
2. **Full $\{0,1,2\}^3$ Finite Function Separating General $L$-Extendability from Theorem 4 (`2A`, 27 integer points / 125 half-integer points):** `g125` in `witnesses/l_extendable_witnesses.json` (integer values in $[-1, 18]$ on $\{0, 0.5, 1, 1.5, 2\}^3$, $+\infty$ outside $[0,2]^3$) satisfies exact $\frac{1}{2}\mathrm{UJ}$-convexity globally on $(\frac{1}{2}\mathbb{Z})^3$ (since $[u]_{1/2}, [u]_1 \in [0,2]$ for all $u \in [0,2] \cap \frac{1}{4}\mathbb{Z}$), while $f = g|_{\{0,1,2\}^3}$ fails $D$-convexity on cube $(0,0,0)$ for all $8$ reflecting sets $T \subseteq [3]$.
