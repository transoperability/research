# Real Bapat–Sunder Minimal Rank & Order: Rank-3, Order-27 Integer Counterexample & Structural Reductions

- **Source Anchor:** Logan R. Chalmers (2026), *The Bapat–Sunder eigenvalue conjecture fails over the reals*, `arXiv:2611.23269v1` (`Theorem 1`, `Section 4`, `Section 5 Concluding remarks`).

## 1. Improvement over Chalmers (`rank = 4, n = 32` -> `rank = 3, n = 27`)
Chalmers (2026) resolved Drury's real Bapat–Sunder conjecture negatively using a `4 x 32` integer matrix (`entries in [-10, 10]`, Rayleigh ratio `> 1.000252`, `36 x 36` interferometer with `4` designated output modes) and posed the **minimal rank** (`< 4`, noting rank `2` bears on Drury's remaining conjecture), **minimal order** (`< 32`), and **Ferrers diagram** extent as open questions.

We shrink **both rank and order simultaneously** with a compact integer matrix $V \in [-10, 10]^{3 \times 27}$:
- **Rank 3:** Leading $3 \times 3$ minor of $V$ has determinant `-46 != 0` (`witness_n27_rank3_leading_minor`), hence $\operatorname{rank}(V^{\mathsf{T}} V) = 3$.
- **Strict Violation on $1^\perp$:** With exact zero-sum integer vector $w_c = 27 w_0 - (\sum w_0) \mathbf{1}$ ($\sum w_{c,i} = 0$), exact Bargmann–Fock polynomial arithmetic verifies $w_c^{\mathsf{T}} F_A w_c / (\operatorname{per}(A) w_c^{\mathsf{T}} w_c) > 1.00318$ (over `12x` larger relative excess than Chalmers's `(4, 32)` integer witness). Additional rank-3 witnesses at `n = 28` (`~1.0108`) and `n = 30` (`~1.0159`) are included as positive controls.
- **1-Deletion Minimality (`27/27`):** Exact integer Bareiss evaluation of $C_{123, 125} = 123 \cdot 26 p I - 125 \cdot 26 F + 125 p J$ on all `27` single-column deletions passes `27/27` positive leading principal minors, proving every $26 \times 26$ principal submatrix has competing eigenvalues below `(123/125) per(A') = 0.984 per(A')`.

## 2. Structural & Quantum Consequences
1. **Real Hadamard-Product Counterexample (`n = 27`, ranks `(3, 2)`):** Taking $B = N^2 \mathbf{1}\mathbf{1}^{\mathsf{T}} + w_c w_c^{\mathsf{T}}$ with $N = 10^{35}$ gives an entrywise strictly positive, rank-2 real PSD integer matrix $B$ violating $\operatorname{per}(A \circ B) \le \operatorname{per}(A) \prod_{i=1}^{27} B_{ii}$, certified via exact big-int perturbation bounds.
2. **`30`-Mode Real Orthogonal Interferometer (`3` output modes):** Since $\operatorname{tr}(V V^{\mathsf{T}}) = 2693$, $\gamma = 1/5386$ satisfies $I_3 - \gamma V V^{\mathsf{T}} \succeq \frac{1}{2} I_3 \succ 0$ (Bareiss-verified), embedding $\sqrt{\gamma} V$ into a `30 x 30` real orthogonal matrix where `27` Gaussian-wavepacket photons show anomalous bunching into `3` output modes (`P''(0) > 0`).
3. **Schur Matrix Blocks:** Negative answer to real `Question 1` of Drury (`[3]`) extends down to Ferrers diagrams containing `(26, 1)`.

## 3. Universal Lean 4 & Exact Invariants
- **Projective Invariance (`diagScale_perm_term`, `diagScale_FA_term`):** Every entry of $F_{DAD}$ and $\operatorname{per}(DAD)$ scales by $(\prod c_t)^2$, so $\lambda_1(F_A)/\operatorname{per}(A)$ is invariant on $(\mathbb{RP}^{r-1})^n$.
- **Rank-1 Uniformity (`rank1_FA_term_uniform`):** For all $n \ge 1$ and rank-1 $A$, $n (F_A)_{ij} = \operatorname{per}(A)$ identically.
- **Rank-2 Fock Curl Collapse (`fock_weight_collapse`, `euler_tangent_sum`):** Because $x R_x + y R_y = (\sum w_i) P = 0$ on $w \perp \mathbf{1}$, a rank-2 real vector pair satisfies $w^{\mathsf{T}} F_A w = n \|H_w\|_{\mathrm{Fock}}^2$, isolating why real rank-2 fails to mirror complex rank-2 (`Drury 2018`, $n=8$) in extensive searches up to $n = 48$.
- **Direct-Sum Extension (`direct_sum_zero_pad_preserves`, `centering_preserves_bs_margin`):** Yields real positive-definite counterexamples of every order $n \ge 27$ (`A \oplus I_m + eps I`).
