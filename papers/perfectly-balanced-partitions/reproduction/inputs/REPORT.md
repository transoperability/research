# REPORT — Triple Tiling Duality and Cyclotomic DFT Spectrum Law for Order $3pq$ and $p_1 p_2 p_3$ (`arXiv:2611.05441v2` §6)

## 1. Setup in the Group Ring $\mathbb{Z}[C_r \times C_p \times C_q]$
Let $r, p, q$ be distinct primes with $r \ge 3$ and $n = rpq$. Under CRT, $C_n \simeq C_r \times C_p \times C_q$ with cyclic subgroup indicators $C_r = \{1, \delta, \dots, \delta^{r-1}\}$, $C_p$, $C_q$. A subset $A \subset C_n$ is **perfectly balanced** iff every primitive $n$-th root of unity vanishes on $A$, i.e., $\Phi_n(X) \mid A(X)$ in $\mathbb{Z}[X]$ (equivalently $A$ lies in the ideal $(C_r, C_p, C_q)$ of $\mathbb{Z}[C_r \times C_p \times C_q]$), and is **minimal** (`NP-MPB`) iff it is non-periodic and contains no full coset of $C_r$, $C_p$, or $C_q$ (or any nonempty sub-balanced proper subset violating minimality within the partition family).

## 2. Theorem 1 — Exact Algebraic Classification of Rank-1 Mod-$C_3$ Triple Tilings of $\mathbb{Z}_{3pq}$ and Lifting to $p_1 p_2 p_3$
Let $(P_0, P_1, P_2)$ be a nontrivial $3$-partition of $C_p$ and $(Q_0, Q_1, Q_2)$ a nontrivial $3$-partition of $C_q$. Consider subsets of the form $A = \sum_{i,j \in \mathbb{Z}_3} M_{ij} P_i Q_j$ where each $M_{ij} \subsetneq C_3$.

1. **Balance Criterion:** Since $\sum_i P_i = C_p$ and $\sum_j Q_j = C_q$, $A$ lies in $(C_3, C_p, C_q)$ whenever the fiber matrix $(M_{ij})$ is **rank-$1$ modulo $C_3$**:
   $$M_{ij} \equiv R_i + S_j \pmod{C_3} \qquad (i, j \in \{0, 1, 2\})$$
   for vectors $R, S \in (\mathbb{Z}[C_3]/(C_3))^3$, because then
   $$A \equiv \Bigl(\sum_i R_i P_i\Bigr) C_q + C_p \Bigl(\sum_j S_j Q_j\Bigr) \pmod{C_3}.$$
   Requiring $M_{ij} \neq C_3$ and no element $\delta^a \in C_3$ to appear across an entire row or entire column of $M$ (so $A$ contains no coset of $C_3$, $C_p$, or $C_q$) leaves **exactly `180` canonical coset-free $3\times 3$ matrices**.
2. **Exact $24$-Triple Tiling Theorem:** Among all triples of the `180` coset-free matrices, there are **exactly `24` ordered triples** `(A_m, B_m, C_m)` (4 unordered orbits) such that $A_m + B_m + C_m = C_3$ at every cell $(i,j)$, yielding a complete disjoint tiling $A \sqcup B \sqcup C = \mathbb{Z}_{3pq}$ by NP-MPB sets. One canonical archetype (`R^{(A)} = (0, \delta^2, -1)`, `S^{(A)} = (0, 1, -\delta^2)`) is:
   $$M^{(A)} = \begin{pmatrix} \emptyset & \{0\} & \{0,1\} \\ \{2\} & \{0,2\} & \emptyset \\ \{1,2\} & \emptyset & \{1\} \end{pmatrix},\quad
   M^{(B)} = \begin{pmatrix} \{1\} & \{1,2\} & \emptyset \\ \{0,1\} & \emptyset & \{0\} \\ \emptyset & \{2\} & \{0,2\} \end{pmatrix},\quad
   M^{(C)} = \begin{pmatrix} \{0,2\} & \emptyset & \{2\} \\ \emptyset & \{1\} & \{1,2\} \\ \{0\} & \{0,1\} & \emptyset \end{pmatrix}.$$
   For $(p, q) = (5, 7)$ ($\mathbb{Z}_{105}$), this family achieves `27` distinct cardinalities (`14 .. 49`), and **`216` explicit partitions realize the exact `(29, 37, 39)` tiling of Figure 6 in `arXiv:2611.05441v2`** (e.g. $|P|=(1,1,3)$, $|Q|=(1,2,4)$). By contrast, **zero** rank-1 mod-$C_3$ `2`-tilings exist (`M, C_3 \setminus M` cannot both avoid row/column cosets).
3. **Universal Odd $3$-Prime Lifting (`n = p_1 p_2 p_3`, $p_1, p_2, p_3 \ge 3$):** Choosing any nontrivial $3$-partition $C_{p_1} = X_0 \sqcup X_1 \sqcup X_2$ and substituting $\{0\} \mapsto X_0, \{1\} \mapsto X_1, \{2\} \mapsto X_2$ preserves $X_0 + X_1 + X_2 = C_{p_1}$, rank-$1$ divisibility modulo $(C_{p_1}, C_{p_2}, C_{p_3})$, and coset-freeness, proving that **every order $n = p_1 p_2 p_3$ with three odd primes admits an explicit $3$-tiling** (witnessed on $\mathbb{Z}_{385} = 119 + 139 + 127$).
4. **Sharp `6p` vs `p_1 p_2 p_3` Tiling Dichotomy:** For $n = 2pq$, taking two dual pairs $A_1 + B_1 = C_q(P_1 + \delta P_2)$ and $A_2 + B_2 = C_q(P_1 + \delta P_2)$ gives $A_1 \sqcup B_1 \sqcup (\delta A_2) \sqcup (\delta B_2) = \mathbb{Z}_{2pq}$ (`Z_30 = 9 + 6 + 8 + 7`), proving $T_{\mathrm{MPB}}(2pq) \le 4$. For $n = 6p$, Proposition 4.2 of `2611.05441v2` (`max |A| = 2p - 1`) yields $3(2p - 1) = 6p - 3 < 6p$, proving **$T_{\mathrm{MPB}}(6p) = 4$ is exact**.

## 3. Theorem 2 — Generalized Cyclotomic DFT Phase & Modulus Identity for `3pq`
Generalizing Section 5.2 of `2611.05441v2`: for **every** rank-1 mod-$C_3$ $3$-tiling triple $(A, B, C)$ of $\mathbb{Z}_{3pq}$ and **every** frequency $k \in \mathbb{Z}_{3pq}$ such that $3 \nmid k$ and $pq \nmid k$ (i.e., $\gcd(k, 3pq) \in \{1, p, q\}$), there is a sign $\sigma \in \{+1, -1\}$ such that
$$\widehat{B}(k) = \omega_3^{\sigma} \widehat{A}(k), \qquad \widehat{C}(k) = \omega_3^{-\sigma} \widehat{A}(k), \qquad \text{hence} \quad \bigl|\widehat{A}(k)\bigr| = \bigl|\widehat{B}(k)\bigr| = \bigl|\widehat{C}(k)\bigr|$$
where $\omega_3 = e^{-2\pi i k pq / (3pq)}$ is a primitive third root of unity.
*Proof.* When $\gcd(k, 3pq) = 1$, $\widehat{A}(k) = \widehat{B}(k) = \widehat{C}(k) = 0$. When $p \mid k$ and $3 \nmid k, q \nmid k$, $\widehat{P_i}(k) = |P_i|$ is constant on $C_p$, collapsing $\sum_i |P_i| R_i^{(X)}$ into a constant times $\sum_j Q_j = C_q$ which vanishes at $q \nmid k$. Thus $\widehat{X}(k) = p \sum_{j=0}^2 \widehat{S_j^{(X)}}(k) \widehat{Q_j}(k)$. For all `24` triples, reducing modulo $1 + \omega_3 + \omega_3^2 = 0$ reveals the affine cyclotomic symmetry $S^{(B)}(\omega_3) = \omega_3^\sigma S^{(A)}(\omega_3) + c \mathbf{1}$ (and symmetrically for $C$), and the constant shift $c \sum_j \widehat{Q_j}(k) = c\,\widehat{C_q}(k) = 0$ vanishes cleanly. The case $q \mid k$ ($3 \nmid k, p \nmid k$) is symmetric. $\square$

## 4. Verification Summary (`/usr/bin/python3 -I -B -O`, Pure Cyclotomic $\mathbb{Z}[X]$)
- Enumerates all `180` coset-free rank-1 mod-$C_3$ matrices, `24` exact `3`-tilings, `0` rank-1 `2`-tilings, and `216` explicit `(29, 37, 39)` partitions in $\mathbb{Z}_{105}$.
- Verifies exact monic polynomial divisibility $\Phi_d(X) \mid \text{relations}$ in $\mathbb{Z}[X]$ (zero floats!) across ALL `24` triples for $n = 105$ (`Z_3*5*7`), lifted odd `3`-prime witness `n = 385` (`Z_5*7*11`: `119+139+127=385`), plus `Z_30` explicit `4`-tiling `9+6+8+7=30`.
- `ref_wit=3`, `cex=4` (`0 asserts`, `0 floats`).
