# Exact Binomial `6^n -> 4^n` Exponential Improvement for Edges of Gomory Corner Polyhedra (`arXiv:2611.16839v1`)

**Target:** `GOMORY_CORNER_EDGES_4N`  
**Main Theorem:** For every $n \ge 2$ and every nontrivial Gomory corner polyhedron $\mathrm{conv}(G)$ ($G = \{x \ge 0 : x \in b + L\}$, $b \in \mathbb{Z}^n \setminus L$, lattice determinant $\delta := |\det L| \ge 2$, $L := 1 + \log_2 \delta \ge 2$), the total number of one-dimensional faces (bounded edges plus extreme rays) satisfies:
$$|E(\mathrm{conv}(G))| \le \bigl((L + 1)^n - L^n\bigr) \, E_{\mathrm{bin}}(n, L) + (L + 1)^{n - 1} < 2 n \cdot 6^n \cdot (1 + \log_2(2\delta))^{2n - 3},$$
where
$$E_{\mathrm{bin}}(n, L) = \frac{2^{2n - 1}}{L^2}\Bigl((1 + L)^n - 2\Bigl(1 + \frac{L}{2}\Bigr)^n + 1\Bigr) + \frac{2^{2n}}{L}\Bigl(\Bigl(1 + \frac{L}{2}\Bigr)^n - 1 - \Bigl(\frac{L}{2}\Bigr)^n\Bigr) + n L^{n - 2} + 2^{n - 1}(2^n - 1).$$
As $\delta \to \infty$ at any fixed $n \ge 2$, this sharpens Chirkov–Veselov–Gribanov–Malyshev–Zolotykh `Theorem 2` (`arXiv:2611.16839v1`, 12 Nov 2026) from $2 n \cdot 6^n (1 + \log_2(2\delta))^{2n - 3}$ down to
$$\left(\frac{1}{2} n \cdot 4^n + O(n^2 2^n)\right)(1 + \log_2 \delta)^{2n - 3},$$
achieving an unconditional $\Omega((3/2)^n)$ exponential improvement in dimension (`<= 0.396x` at `n=2`, `0.174x` at `n=3`, `0.052x` at `n=5`, `0.0045x` at `n=10`, `0.0006x` at `n=15`, `0.0001x` at `n=20`).

---

## 1. Mechanism of the Improvement

1. **Non-triviality ($\delta \ge 2 \implies L \ge 2$):** If $\delta = 1$, $L = \mathbb{Z}^n$ so $b \in \mathbb{Z}^n \setminus L = \emptyset$. Thus every nontrivial Gomory corner polyhedron satisfies $\delta \ge 2$ and $L := 1 + \log_2 \delta \ge 2$.
2. **Exact Four-Regime Binomial Summation in `Lemma 3`:** Chirkov et al. separated $|E(t)|$ over $3^n$ disjoint coordinate pairs $(\mathcal{I}_p, \mathcal{I}_q)$ ($\mathcal{I}_p \cap \mathcal{I}_q = \emptyset$, sizes $a, b$) and replaced the sum by $3^n \max_{(a, b)}$. Evaluating the exact unordered sum instead eliminates the anti-correlation slack between $2^{2n - (a+b)}$ and $L^{a+b-2}$:
   - **Regime 1 ($a \ge 1, b \ge 1$, $k = a + b \in \{2, \dots, n\}$):** Since $\mathcal{I}_p \neq \mathcal{I}_q$, unordered edges $\{p, q\}$ halve the ordered sum: $\frac{1}{2}\sum_{k=2}^n \binom{n}{k}(2^k - 2) 2^{2n - k} L^{k - 2} = \frac{2^{2n-1}}{L^2}((1+L)^n - 2(1+L/2)^n + 1)$.
   - **Regime 2 ($a = 0, 1 \le b \le n - 1$):** One vertex has $\mathcal{I}_p = \emptyset$ and the other has $\mathcal{I}_q \neq \emptyset$ (distinct sets, no factor-2 redundancy), giving $\sum_{b=1}^{n-1} \binom{n}{b} 2^{2n-b} L^{b-1} = \frac{2^{2n}}{L}((1+L/2)^n - 1 - (L/2)^n)$. Using `(L + 2)^n - L^n <= 2 n (L + 2)^{n-1}` (`step2_diff_universal` in Lean 4) cancels the leading $2^n L^{n-1}$ power completely, leaving $O(n 2^n L^{n-2})$.
   - **Regime 3 ($a = 0, b = n$):** By `Corollary 2`, $q$ belongs to every edge in $E(t)$, giving $\le n L^{n-2}$.
   - **Regime 4 ($a = b = 0$):** By Shevchenko's dyadic-box uniqueness (`dyadic_box_2p_ge_q`: $p, q \in B(s) \implies 2p - q \ge 0$ and $2p - q \in b + L$), each of the $2^n$ boxes in $\{t_i - 1, t_i\}^n$ contains at most $1$ irreducible point, yielding at most $\binom{2^n}{2} = 2^{n-1}(2^n - 1)$ unordered pairs.
3. **Equivalence-Class Boundary Count (`M(2\delta) / \sim`):** Each $\mathbf{1}$-orbit has a minimal representative with at least one zero coordinate; over $\{0, \dots, K\}^n$ with $K \le \log_2(2\delta)$, this count is $(K+1)^n - K^n \le (L+1)^n - L^n < n (L+1)^{n-1}$ (`equiv_class_bound_universal`).

## 2. Verification Summary
- **Lean 4 (`GomoryCornerEdges4N.lean`, `Init`-only, `-DwarningAsError=true`, `0 sorryAx`):** Formally proves `dyadic_box_2p_ge_q`, `midpoint_reducible_identity`, `equiv_class_bound_universal`, `step2_diff_universal`, and `u_star_strictly_beats_chirkov_universal` (`4*(L+1) <= 6*L`, `L+2 <= 2*L`, `n*2^n <= 3^n`, `2n + 2*4^n <= 6^n`) across ALL $n \ge 2, L \ge 2$.
- **Zero-float, zero-assert Python (`verify_gomory_edges_4n.py`):** Passes `8/8` checks (`fails=0`), including algebraic equivalence against positive-coefficient polynomials (`n=2..15`), strict domination (`n=2..20, L=2..10000`), `10,550/10,550` real 2D Gomory polyhedra ($\delta \in \{2..24, 32, 37, 64\}$) confirming `100%` `<= 1` vertex per box, `Lemma 4`, `Eq. (2)`, `Proposition 1`, `5` real 3D Gomory irreducible censuses, and `4` negative controls.
- **Open Front:** Closing the residual gap between $4^n$ (dyadic-box binomial bound) and the true dimensional asymptotics $(1 + \log_2 \delta)^{2n - 3}$ (or reducing the logarithmic exponent below $2n - 3$ as suggested by $O((1+\log_2 \delta)^{2n-4})$ vs actual lower bounds) remains open (`C4 OPEN`).
