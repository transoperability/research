# Conditional Global Upper Bound $193/33^{3/2} \approx 1.0180905333$ (`Theorems E, F, G`)

## 1. Prior-Art Comparison (`Best 1977`, `Farmakis–Kounias 1987`, `Kounias–Farmakis 1988`)
- **Best (1977)** (*Indag. Math.* 39, 357–361): Proved full-matrix excess bound $\sigma(H) \le H\sqrt{H}$, with equality iff $H = 4m^2$ regular.
- **Farmakis–Kounias (1987)** (*Discrete Math.* 67(2), 165–176) & **Kounias–Farmakis (1988)** (*Discrete Math.* 68(1), 59–69): Sharpened $\sigma(H)$ for **full** $H \times H$ Hadamard matrices when $H \neq 4m^2$ via integer congruence constraints (using the fact that for full Hadamard matrices, all column sums share one residue mod 4). Since the full texts of these 1977–1988 papers are not locally opened, priority is NOT claimed for congruence-energy inequalities in isolation.
- **Submatrix Coupling Specificity:** Unlike fixed-sign full-matrix excess $\sigma(H)$, Theorems E, F, and G couple `2^n` free row switches $x \in \{\pm 1\}^n$ with deleted rows/columns and $x \leftrightarrow y$ duality on an $n \times n$ submatrix ($n = H - 2$ or $H - 3$).

## 2. Three Coupled Theorems Lowering the Global Bound to $193/33^{3/2} \approx 1.018091$
1. **Theorem E:** For a $45 \times 45$ submatrix of $H_{48}$, $G_{45} = 311$ forces $43$ entries $|b_j| = 7$, $2$ entries $|b_j| = 5$ ($E, F$), $3$ deleted entries $|z_k| = 1$ ($D$) on both $x$ and $y$, yielding $Hx = 7y - 2y_E + z$. Applying $H^T H = 48 I$ at $j \in F$ gives $13 = |-2(H^T y_E)_j + (H^T z)_j| \le 2|E| + |D| = 7$, contradiction (`theorem_e_residual_contradiction`).
2. **Theorem F:** Deleting 2 rows and 2 columns from $H_{n+2}$ splits kept entries $a_i$ into $c \in [H/2-2, H/2]$ entries $\equiv 0 \pmod 4$ ($12a \le a^2+32$, `theorem_f_mod4_0`) and $n - c$ entries $\equiv 2 \pmod 4$ ($12a \le a^2+36$, `theorem_f_mod4_2`), giving $G_{34} \le 198$ (`0.9987 < 1`, `theorem_f_n34_g198`) and $G_{30} \le 164, G_{38} \le 234, G_{42} \le 272, G_{62} \le 488$.
3. **Theorem G (Parity-Lock Dual Coupling, $n \equiv 1 \pmod 4$):** When $H$ ($H = n + 3 = 4m$) has 3 deleted rows $\{r_1, r_2, r_3\}$ and a kept row $i_0$ such that $h_{r_1} \odot h_{r_2} \odot h_{r_3} = \pm h_{i_0}$ on all kept columns except at most $t$ defect columns:
 - Choosing $s \in \{\pm 1\}^3$ with $(H^T v(s))_j \equiv 0 \pmod 4$ locks $b_j \pmod 4$ to $-\sigma h_{i_0,j}$, forcing $y_j = \text{sgn}(b_j)$ to give $|(Ay)_{i_0}| \ge |N_3 - N_1| - 2t$.
 - **$t = 0$ ($H = H_2 \otimes H_{4m}$):** $n = 37 \le 229$ (`1.0175`), $n = 45 \le 307$ (`1.0170`), $n = 53 \le 391$ (`1.0134`), $n = 69 \le 579$ (`1.0102`), $n = 77 \le 681$ (`1.0079`).
 - **$t = 1$ (`Paley-II 36[3:,3:]`, `Williamson-44 \ {0,11,22}`, `Paley-II 52[3:,3:]`):** $n = 33 \le 193$ (`1.018091`), $n = 41 \le 267$ (`1.017034`), $n = 49 \le 347$ (`1.011662`).

Combined with `C1` ($n=1..21 \le 1.0080$), `paley_25_29.c` ($n=25 \le 123, n=29 \le 155$), `DEC` ($22..664$), and $n \ge 665$ tensor-Hadamard ($<\sqrt{84/83} \approx 1.006006$), `unified_193_33_bound` proves $\sup_{n \ge 1} G_n/n^{3/2} \le \frac{193}{33^{3/2}} \approx 1.0180905333$ (still open whether true global sup is $1$, $n=33, 37, 41, 45, 81$ next bottlenecks).
