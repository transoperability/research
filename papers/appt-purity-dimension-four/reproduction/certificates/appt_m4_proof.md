# Proof Certificate: Exact $m = 4$ APPT Purity Threshold $n_0(4) = 14$ and Universal $n_0(m) \le (m+1)^2$ Bound

## 1. Exact Crossover and Complete Resolution of $m = 4$ ($\forall n \ge 4$)

For local dimension $m = 4$ and $n \ge 4$ ($d = 4n$), let
$$P^{\mathrm{one}}(4n) = \frac{4n+8}{(4n+2)^2} = \frac{n+2}{(2n+1)^2}, \qquad
P^{\mathrm{cen}}_{4,n} = \begin{cases}
\dfrac{4}{15n}, & n \text{ even},\\[6pt]
\dfrac{4(15n+2)}{(15n+1)^2}, & n \text{ odd}.
\end{cases}$$

Both $\lambda^{\mathrm{one}}(4n) = \frac{1}{4n+2}(3, 1^{[4n-1]})$ and $\lambda^{\mathrm{cen}}_{4,n} = \frac{1}{12n + 2i_\star}(5^{[i_\star]}, 3^{[4n - i_\star]})$ ($i_\star = \lceil 3n/2 \rceil$) satisfy the inner-polytope criterion (Tran Proposition 2.3), hence belong to $\mathcal{P}_{4,n} \subseteq \mathcal{A}_{4,n}$.

1. **Exact Crossover (`ApptM4ExactTheory.lean`)**:
   - `m4_p_one_gt_p_cen_4_to_13_list`: $P^{\mathrm{one}}(4n) > P^{\mathrm{cen}}_{4,n}$ for every integer $4 \le n \le 13$.
   - `m4_p_cen_gt_p_one_even` & `m4_p_cen_gt_p_one_odd`: $P^{\mathrm{cen}}_{4,n} > P^{\mathrm{one}}(4n)$ for **every** integer $n \ge 14$.
2. **Finite Range $4 \le n \le 24$ (Canonical 16-Column Exact Vertex Enumeration)**:
   Every spectrum $\lambda \in \mathcal{A}_{4,n}$ lies in the ordered outer polytope $\mathcal{H}_{4,n} \cap \bigcap_{v \in W_n} \{W_v \ge 0\}$, where $W_v(\lambda) \ge 0$ is the rearrangement linear inequality derived from $v^\top L_\pi(\lambda) v \ge 0$ (`Hildebrand Theorem 1`). In step variables $x_j = \lambda_j - \lambda_{j+1}$ ($\lambda_{d+1} = 0$, trace normalization $\sum_{j=1}^d j x_j = 1$), every inequality in $\mathcal{H}_{4,n} \cup \{W_v\}$ has zero weight on $\lambda_7, \dots, \lambda_{d-10}$, so all middle columns $j \in \{5, \dots, d-11\}$ (0-indexed) are identical across all inequality rows, allowing exact vertex factorization across the 16 canonical slots (`5` head + `1` mid + `10` tail).
   Exact rational enumeration (`verify_appt_m4_exact.py`, `0` float literals) yields `above = 0` and unique vertex maximizer (`maxima = 1`):
   - $4 \le n \le 13$ (`W_{(4,4,1,1)}, W_{(3,2,2,0)}, W_{(5,5,1,0)}, W_{(5,5,2,0)}`): unique maximizer $\lambda^{\mathrm{one}}(4n)$, value $P^{\mathrm{one}}(4n)$.
   - $n = 14$ (`W_{(4,4,1,1)}, W_{(3,2,2,0)}, W_{(4,4,1,0)}, W_{(5,5,2,0)}`): $12{,}443$ vertices checked, `above = 0`, unique maximizer $\lambda^{\mathrm{cen}}_{4,14}$ with purity $2/105$.
   - $n = 15$ (`W_{(4,4,1,1)}, W_{(2,2,1,0)}`): $7{,}580$ vertices checked, `above = 0`, unique maximizer $\lambda^{\mathrm{cen}}_{4,15}$ with purity $227/12{,}769$.
   - $n = 16$ (`W_{(4,4,1,1)}`): $3{,}515$ vertices checked, `above = 0`, unique maximizer $\lambda^{\mathrm{cen}}_{4,16}$ with purity $1/60$.
   - $17 \le n \le 24$ ($\mathcal{H}_{4,n}$): `above = 0`, unique maximizer $\lambda^{\mathrm{cen}}_{4,n}$.
3. **Asymptotic Range $n \ge 25$**: Follows directly from Theorem 2 below with $(m+1)^2 = 25$.
   Hence **AKW Conjecture 6.7 holds for $m = 4$ across every $n \ge 4$**, and **$n_0(4) = 14$ exactly**.

## 2. Universal Threshold Theorem: $n_0(m) \le (m+1)^2$ ($\forall m \ge 4$) and $\limsup_{m\to\infty} n_0(m)/m^2 \le 1$

Let $\lambda \in \mathcal{A}_{m,n}$ satisfy $G_2(\lambda), G_3(\lambda), G_m(\lambda) \ge 0$, with $n \ge (m+1)^2$ ($d = mn$). Put $c = \lambda_{d-s_m+1}$ ($c > 0$ since otherwise $\lambda_{d-2}=\lambda_{d-1}=\lambda_d=0 \implies \lambda_1 \le 0$ by $G_2 \ge 0$). Set $b = \lambda_{r_m} - c \ge 0$, $\alpha = b/c$, $u_j = (\lambda_j - \lambda_{r_m})/c \ge 0$ ($1 \le j \le r_m$), $x_j = \lambda_j - c \in [0, b]$ ($r_m < j \le d - s_m$), and $w_k = (c - \lambda_{d+1-k})/c \in [0, 1]$ ($1 \le k \le s_m$).

Let $U = \sum_{j=1}^{r_m} u_j$, $\tau = \sum_{k=1}^{s_m} w_k$, $S = U + \tau$, $Q_u = \sum u_j^2$, $Q_w = \sum w_k^2$, and $\sigma = 1/c$. By $G_m \ge 0$, $r_m \alpha + S \le m$, so $\alpha \in [0, \frac{2}{m-1}]$. Parametrize $\beta := 1 - \frac{m-1}{2}\alpha \in [0, 1]$, so $S \le m\beta$.

1. **Exact Quadratic Bound**: Using $X_{\mathrm{mid}} = 1 - dc - r_m b - c(U - \tau)$ and $\sum_{\mathrm{mid}} x_j^2 \le b X_{\mathrm{mid}} - f(1-f)b^2$ (where $f = \{X_{\mathrm{mid}}/b\} \in [0, 1)$),
   $$F(\lambda) \le (2 + \alpha) c - \bigl[d(1+\alpha) - P + f(1-f)\alpha^2\bigr] c^2, \qquad P := \alpha S + Q_u + Q_w.$$
2. **Exact $G_2, G_3$ Convexity Bound (`g2_g3_head_quad_bound`)**:
   Since $0 \le w_k \le 1$, $Q_w \le \tau$. Since $u_1 \ge u_2 \ge \dots \ge 0$ and $u_1 \le 2$, $u_1 + u_2 + u_3 \le 3$ ($G_2, G_3 \ge 0$), we have $u_j \le 1$ for $j \ge 3$ and $(u_1^2 - u_1) + (u_2^2 - u_2) \le 2$. Hence
   $$Q_u + Q_w \le \min(S^2, S + 2) \le \begin{cases} m^2\beta^2, & 0 \le \beta \le 2/m,\\ m\beta + 2, & 2/m < \beta \le 1. \end{cases}$$
3. **$\beta = 0$ Case**: $S = 0$ forces $\lambda_j \in \{\frac{m+1}{m-1}c, c\}$ on head and tail, and discrete middle optimization (`Tran Lemma 3.2` + `odd_central_strict_max`) gives $F(\lambda) \le P^{\mathrm{cen}}_{m,n}$ uniquely at $\lambda^{\mathrm{cen}}_{m,n}$.
4. **$\beta \in (0, 1]$ Case (`central_quadratic_gap_identity`, `concave_beta_bound_ge_2_div_m`, `small_beta_threshold_lt_sq`)**:
   Comparing $A^2/(4B)$ with $A = 2+\alpha$ and $B = d(1+\alpha)-P$ against $\frac{m^2}{d(m^2-1)}$ yields the exact threshold function
   $$n_{\mathrm{even}}(\beta) = \frac{m(m-1)}{2m - (m+1)\beta}\left[\frac{2m(1-\beta)}{m-1} + \frac{Q_{\mathrm{ub}}(\beta)}{\beta}\right].$$
   - On $(0, 2/m]$, both positive factors increase in $\beta$, bounded by $n_{\mathrm{even}}(2/m) = \frac{m^2(m^2-2)}{m^2-m-1} \le m^2 + m + 1 < (m+1)^2$.
   - On $[2/m, 1]$, `concave_beta_bound_ge_2_div_m` proves $n_{\mathrm{even}}(\beta) \le m(m+2) < (m+1)^2$.
   - For odd $(m-1)n$ (`odd_parity_residual_identity`), when $\beta \ge \frac{9}{4mN}$ the gap $\Delta_{\mathrm{even}}$ strictly absorbs $A^2$ via $(N+2)\Delta_{\mathrm{even}} > m A^2$, while for $0 < \beta < \frac{9}{4mN}$ the exact middle residual $f(1-f)\alpha^2 c^2 + \frac{(A\sigma - 2B)^2}{4B\sigma^2}$ has its minimum strictly at $f = 0, \tilde{i} = i_\star$, giving $F(\lambda) < P^{\mathrm{cen}}_{m,n}$ unless $\lambda = \lambda^{\mathrm{cen}}_{m,n}$.

Thus $n_0(m) \le (m+1)^2$ for every $m \ge 4$, halving Tran's $2m^2 - O(m)$ bound and proving $\limsup_{m\to\infty} n_0(m)/m^2 \le 1$.

## 3. Fixed-Permutation Hildebrand Schur Discriminant (`quad_discriminant_int`, `schur_sum_bound`)

For any fixed $\pi^*$ and $v(t) = t u + w$, $\frac{1}{2} v(t)^\top L_{\pi^*}(\lambda) v(t) = a t^2 + b t + c \ge 0$ ($\forall t \in \mathbb{R}$) implies $b^2 \le 4 a c$ (with $a = 0 \implies b = 0$), and $a + b + c = G_m \implies (b + 2a)^2 \le 4 a G_m$, cleanly eliminating the $G_2 = 0$ restriction of Tran §3.4 without case splits.
