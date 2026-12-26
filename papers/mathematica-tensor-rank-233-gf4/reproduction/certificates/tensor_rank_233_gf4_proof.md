# Mathematical & Trace-Verified Proof: $\mathbf{R}_{\mathbb{F}_4}(\langle 2, 3, 3 \rangle) = 15$

## 1. Theorem Statement
Over the finite field $\mathbb{F}_4 = \mathbb{F}_2[\omega]/(\omega^2 + \omega + 1)$, the tensor rank (bilinear complexity) of $2\times 3$ by $3\times 3$ matrix multiplication is **exactly $15$**:
$$\mathbf{R}_{\mathbb{F}_4}(\langle 2, 3, 3 \rangle) = 15.$$

This closes the gap $14 \le \mathbf{R}_{\mathbb{F}_4}(\langle 2,3,3\rangle) \le 15$ from Bläser's rectangular bound ($lm+mn+l-m+n-3 = 14$) and Hopcroft–Kerr's upper bound ($15$), confirming Chengu Wang's conjecture (`arXiv:2609.06725v2` §1.2) over $\mathbb{F}_4$, and resolves Wang §5's open verification limitation by supplying complete, independently replayable proof traces for both the $0$-rank-2 (`6,806` nodes) and $\ge 1$-rank-2 (`10,573` nodes) sectors.

## 2. Upper Bound ($\le 15$)
An explicit $15$-term bilinear algorithm over $\mathbb{F}_2 \subseteq \mathbb{F}_4$ (recorded in `witnesses/gf4_15term_witness.json` and formally verified in `proof_files/TensorRank233GF4.lean`, Theorem `hk15_valid_233_gf4`) matches all $6 \times 9 \times 6 = 324$ entries of $\langle 2, 3, 3 \rangle$ over $\mathbb{F}_4$.

## 3. Subspace Lower-Bound Table $L(S)$ over $\mathbb{F}_4^{2\times 3}$
Under $G = \mathrm{PGL}_2(\mathbb{F}_4) \times \mathrm{PGL}_3(\mathbb{F}_4)$ ($|G| = 60 \times 60{,}480 = 3{,}628{,}800$), the $565{,}722$ subspaces of $\mathbb{F}_4^{2\times 3}$ partition into $1+2+7+11+7+2 = 30$ orbits ($29$ nonempty orbits):

| $\dim S$ | Orbits | Total subspaces | Verified $L(S)$ distribution | Method |
|---:|---:|---:|---|---|
| $1$ | $2$ | $1{,}365$ | $3(105),\ 6(1{,}260)$ | Matrix-rank flattening |
| $2$ | $7$ | $93{,}093$ | $6(4{,}326),\ 9(88{,}767)$ | Flattening + Mode-B (`d2_oi4`: $\rho=6, e=2$) |
| $3$ | $11$ | $376{,}805$ | $9(75{,}710),\ 12(301{,}095)$ | Flattening + Mode-B (`6` orbits $\rho=9, e=2$) |
| $4$ | $7$ | $93{,}093$ | $10(21),\ 12(89{,}985),\ 13(3{,}087)$ | Hyperplane + $\mathrm{can\_pack}$ (`d4_oi5` tight $12$ via $4$ rk-1 basis) |
| $5$ | $2$ | $1{,}365$ | $13(1{,}365)$ | Hyperplane (`d5_oi0`, `d5_oi1`) |

**Key structural contrast with $\mathbb{F}_3$:** Over $\mathbb{F}_4$, the $60{,}480$-element orbit `d4_oi5` (e.g. $X = \begin{pmatrix} a & b & c \\ d & a & a+c \end{pmatrix}$) is spanned by the four linearly independent rank-$1$ matrices $\begin{pmatrix} 1 & \omega+1 & \omega \\ \omega & 1 & \omega+1 \end{pmatrix}, E_{01}, E_{02}+E_{12}, E_{10}$ (`d4_oi5_all_basis_rank1` in Lean 4), so $L(\mathrm{d4\_oi5}) = 12$ is exact. Consequently, `d5_oi1` ($\ker U$, $\operatorname{rank} U = 2$) receives $L = 13$ from capacity packing alone, AND rank-$1$ $14$-profiles even survive Wang's Corollary 4.2 (`a(z) = 6, 7`).

## 4. Contraction Lower Bound: $a(z) \ge 9$ for Every $14$-Term Decomposition
Suppose $T = \langle 2, 3, 3 \rangle = \sum_{s=1}^{14} U_s \otimes V_s \otimes W_s$ over $\mathbb{F}_4$ (allowing **both** rank-$1$ and rank-$2$ matrices $U_s \in \mathbb{F}_4^{2\times 3}$). For any $z \in \mathrm{PG}(2,4)$ ($21$ projective points), restrict the first input to $S_z = \{v z^{\mathsf{T}} : v \in \mathbb{F}_4^2\}$ and let $R_z = \{s : U_s z \ne 0\}$ with $a(z) = |R_z|$. Let $H_z = \{z q^{\mathsf{T}} : q \in \mathbb{F}_4^3\} \subseteq B^*$ and $\pi_z : B^* \to B^*/H_z \cong \mathbb{F}_4^{2\times 3}$, and note $T|_{X, Y \in H_z^\perp} \cong \langle 2, 2, 3 \rangle$.
1. **$a(z) \le 5$ is impossible:** output flattening of $T_{S_z}$ has rank $6$.
2. **$a(z) = 6$ is impossible:** by Wang Lemma 4.1(1), every active $V_s \in H_z$, so restricting $Y$ to $H_z^\perp$ kills all $6$ active terms and leaves $\le 14 - 6 = 8$ terms to compute $\langle 2, 2, 3 \rangle$, contradicting Bläser's lower bound $\mathbf{R}_{\mathbb{F}_4}(\langle 2, 2, 3 \rangle) \ge 10$.
3. **$a(z) = 7$ is impossible:** by Wang Lemma 4.1(2), $\dim\operatorname{span}\{\pi_z(V_s) : s \in R_z\} \le 1$, so restricting $Y \in H_z^\perp$ to a $5$-dimensional subspace $\tilde{H}_5 \subseteq H_z^\perp$ kills all $7$ active terms and leaves $\le 14 - 7 = 7$ terms for $\langle 2, 2, 3 \rangle|_{\tilde{H}_5}$. Exhaustive Mode-B (`r <= 7`) over both $5$-dim orbits of $\mathbb{F}_4^{2\times 3}$ proves $\mathbf{R}_{\mathbb{F}_4}(\langle 2,2,3\rangle|_{\tilde{H}_5}) \ge 8 > 7$.
4. **$a(z) = 8$ is impossible (3-Line Contraction Lemma):** The output factors $\{W_s : s \in R_z\}$ span $C$ ($\dim 6$), so pick a basis $W_{s_1}, \dots, W_{s_6}$ and let $\omega_1, \dots, \omega_6 \in C^*$ be its dual basis with $\omega_j(W_{s_7}) = \alpha_j, \omega_j(W_{s_8}) = \beta_j$. Projecting $\sum_{s\in R_z} (a_s \otimes \pi_z(V_s)) \otimes W_s = 0$ against $\omega_j$ gives
   $$a_{s_j} \otimes \pi_z(V_{s_j}) = -\alpha_j (a_{s_7} \otimes \pi_z(V_{s_7})) - \beta_j (a_{s_8} \otimes \pi_z(V_{s_8})) \qquad (1 \le j \le 6),$$
   forcing $\pi_z(V_s) \in \operatorname{span}\{\pi_z(V_{s_7}), \pi_z(V_{s_8})\}$ for all $s \in R_z$, i.e. $\dim\operatorname{span}\{\pi_z(V_s) : s \in R_z\} \le 2$. Restricting $Y \in H_z^\perp$ to a $4$-dimensional subspace $\tilde{H}_4 \subseteq H_z^\perp$ kills all $8$ active terms and leaves $\le 14 - 8 = 6$ terms for $\langle 2, 2, 3 \rangle|_{\tilde{H}_4}$. Exhaustive Mode-B (`r <= 6`) over all $7$ orbits ($93{,}093$ subspaces) of $4$-dim $\tilde{H}_4 \subseteq \mathbb{F}_4^{2\times 3}$ proves $\mathbf{R}_{\mathbb{F}_4}(\langle 2,2,3\rangle|_{\tilde{H}_4}) \ge 7 > 6$.

Hence every $14$-term decomposition satisfies $a(z) \ge 9$, i.e. $\#\{s : U_s z = 0\} \le 5$ for all $z \in \mathrm{PG}(2,4)$.

## 5. Exhaustive Replayable Trace Exclusion of All $14$-Profiles
Partition all $14$-profiles in $\mathrm{PG}(5,4)$ ($1{,}365$ projective points) under $G = \mathrm{PGL}_2(\mathbb{F}_4) \times \mathrm{PGL}_3(\mathbb{F}_4)$:
1. **$0$ rank-$2$ points** ($105$ rank-$1$ points $\mathrm{PG}(1,4)\times\mathrm{PG}(2,4)$): canonical search enforcing $L(S)$ capacities + $a(z) \ge 9$ exhausts **$6{,}806$ internal nodes** with **$0$ surviving profiles** (`certificates/gf4_trace_rk1.txt.gz`).
2. **$\ge 1$ rank-$2$ point** (all $1{,}365$ points, fixing $U_0 = E_{00} + E_{11}$ by $G$-transitivity on all $1{,}260$ rank-$2$ points): canonical search yields **$5$ depth-$2$ branches** and exhausts **$10{,}573$ nodes** with **$0$ surviving profiles** (`certificates/gf4_trace_rk2.txt.gz`). Independent symmetry-free search from depth $\ge 3$ confirms $0$ surviving profiles after $1{,}566{,}470$ nodes ($31.61\mathrm{s}$).

Thus no $14$-term decomposition exists over $\mathbb{F}_4$, proving $\mathbf{R}_{\mathbb{F}_4}(\langle 2,3,3\rangle) = 15$. $\square$
