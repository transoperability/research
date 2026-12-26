# Target #36 — Breaking Metric Distortion 3 with Uniform Two-Candidate Lotteries (`arXiv:2611.39974v1`)

- **Paper:** Masoud Seddighin & Saeed Seddighin, *"Beating Metric Distortion 3 by Randomizing over Two Candidates"*, `arXiv:2611.39974v1 [cs.GT]` (29 Nov 2026)
- **World / Stamp:** `ANTHROPOS` (`4 -> 5`, **단계**) · **Rating:** `Lv.55–58`
- **Core ToT / TU Structural Bridge:** Metric distortion measures the worst-case observational loss across unknown cardinal metrics compatible with ordinal rankings. Balancing complementary threshold-cut deficiencies via a convex target mix $\mu_2 = \alpha\,\mathrm{unif}(U) + (1-\alpha)\,\mathrm{unif}(V\setminus U)$ inside Weighted Veto (`Lemma 3.3`) eliminates the $y \gg x$ blind spot of naive `V \ U` veto (`Theorem 3.2`) under strict uniform weights (`p = 1/2`).

## 1. Claim Ledger & Scope Classification
| Claim ID | Type | Grade | Summary |
|---|---|---|---|
| `C1` | `general` | `REPORTED` | Closed-Form Uniform-2 Plurality Theorem ($\forall m \ge 2, r > 1/3$): $O(mn)$ uniform lottery $\mathcal{U}\{b, a_\alpha\}$ achieves $\le 1/r$ on $(\frac{1}{3}, \frac{3-\sqrt{5}}{2}]$ and $\le 3-r \le 2.618$ on $[\frac{3-\sqrt{5}}{2}, 1]$, resolving `2611.39974v1` §10 Open Problems 1 & 3 for all $r > 1/3$. |
| `C2` | `general` | `REPORTED` | Universal $m = 3$ Uniform-2 Distortion Bound ($\le \frac{11}{4} = 2.75 < 3$): Every $3$-candidate election ($w \in \Delta_5$) admits a uniform lottery over $\le 2$ candidates (`p in {0, 1/2, 1}`) with distortion $\le \frac{11}{4}$ (explicitly sharpening $\exp(-\tau_0^{-16})$), proved by `C1` ($r \ge 4/11$) + finite exact-`Fraction` branch-and-bound over $\Delta_5 \cap \{r_0 \ge r_1 \ge r_2, r_0 \le 4/11\}$. |
| `C3` | `exact` | `WITNESS_VERIFIED` | Pure-stdlib exact `Fraction` verifier (`6.72s`, `/usr/bin/python3 -I -B -O`, `0` asserts, `0` float pass/fail) certifying: `5066`-leaf $\Delta_5$ BaB proof (`11/4`), tight `5/2` extremes on `condorcet_3cycle` & `uniform_symmetric_m3`, explicit $m=21$ `alpha=0` (`59/20`) vs `alpha=1/4` (`1`) separation, `24` $m=4,5$ Weighted Veto simulations, and `1 POSCTRL + 3 NEGCTRL`. |
| `C4` | `general` | `OPEN` | Extending a full uniform-2 constant $< 3$ to arbitrary $m \ge 4$ when ALL candidates have plurality $\le 1/3$ remains cleanly open (`Cai et al. EC'26`). |

## 2. Closed-Form Uniform-2 Plurality Theorem (`C1`, `GENERAL`)
Let candidate $b$ have plurality share $r > \frac{1}{3}$, and let $U = G_{\{b\}}$. Set
$$\alpha = \max(0,\, 3r - 1 - r^2) \in [0, 1),\qquad \mu_1 = \mathrm{unif}(V),\qquad \mu_2 = \alpha\,\mathrm{unif}(U) + (1-\alpha)\,\mathrm{unif}(V\setminus U).$$
Run continuous-time Weighted Veto (`Lemma 3.3` of `2611.39974v1`) on $(\mu_1, \mu_2)$ to output $a_\alpha$ (`O(m n)` time), and return the uniform lottery $\mathcal{U}\{b, a_\alpha\}$ (`p = 1/2` on each, collapsing to deterministic $b$ when $a_\alpha = b$).

**Proof.** Fix any consistent metric $d$ and optimal candidate $o$, setting $x = \mathbb{E}_v[\mathbf{1}_{v\in U} d(v,o)]$ and $y = \mathbb{E}_v[\mathbf{1}_{v\notin U} d(v,o)]$ so $\mathrm{OPT} = x + y$. As in `Theorem 3.2`, every $v \in U$ has $d(b,o) \le 2 d(v,o)$, so averaging over $U$ yields $d(b,o) \le 2x/r$ and
$$\mathrm{SC}(b) \le \mathrm{OPT} + (1-r)d(b,o) \le \left(1 + \frac{2(1-r)}{r}\right) x + y.$$
Meanwhile, `Lemma 3.3` supplies a valid coupling between $\mu_1$ and $\mu_2$ for $a_\alpha$, giving
$$\mathrm{SC}(a_\alpha) \le \mathrm{OPT} + 2\,\mathbb{E}_{u\sim \mu_2} d(u,o) = x + y + 2\left(\frac{\alpha}{r} x + \frac{1-\alpha}{1-r} y\right).$$
Taking the **uniform** average $\frac{1}{2}(\mathrm{SC}(b) + \mathrm{SC}(a_\alpha))$ yields
$$\mathrm{SC}\bigl(\mathcal{U}\{b, a_\alpha\}\bigr) \le \frac{1+\alpha}{r}\,x + \left(1 + \frac{1-\alpha}{1-r}\right)y.$$
- For $\frac{1}{3} < r \le \frac{3-\sqrt{5}}{2}$, $\alpha = 0$ gives $\max\{\frac{1}{r}, 1 + \frac{1}{1-r}\} = \frac{1}{r} < 3$.
- For $\frac{3-\sqrt{5}}{2} \le r < 1$, $\alpha = 3r - 1 - r^2 \in [0, 1)$ satisfies $\frac{1+\alpha}{r} = 3 - r$ AND $1 + \frac{1-\alpha}{1-r} = 1 + \frac{2-3r+r^2}{1-r} = 3 - r \le \frac{3+\sqrt{5}}{2} \approx 2.6180$, reaching $\frac{5}{2}$ at $r = \frac{1}{2}$. (And at $r = 1$, $b$ is optimal with distortion $1$.) $\square$

### Why Naive `alpha = 0` (`Theorem 3.2` Weights) Fails Uniformly (`C3`)
Consider the star-tree metric with $m = k+1$ candidates $\{0, 1, \dots, k\}$: edge lengths $d(0, i) = 4$, group $U$ (`mass 1/2`) located at $0$ ranking $0 \succ 1 \succ \cdots \succ k$, and voters $v_1,\dots,v_k$ (`mass 1/(2k)` each) at the edge midpoints $d(v_i, 0) = d(v_i, i) = 2$, $d(v_i, j) = 6$ ($j \ne 0, i$), ranking $i \succ 0 \succ \text{others}$. Here $\mathrm{OPT} = \mathrm{SC}(0) = 1$, $r_0 = \frac{1}{2}$, and $\mathrm{SC}(i) = 5 - \frac{2}{k}$ for every $i \ge 1$. Under $\alpha = 0$, $\mu_2$ places zero initial score on candidate $0$, so $a_0 \in \{1,\dots,k\}$ and $\mathrm{dist}(\mathcal{U}\{0, a_0\}) = 3 - \frac{1}{k} \to 3$ (`59/20 = 2.95` at $k = 20$). Under $\alpha = \frac{1}{4}$, $h_0(0) = \frac{1}{4}$ and $0$ outlasts every $i$, giving $a_{1/4} = 0$ and distortion $1$ (and $\le \frac{5}{2}$ for *all* $r=\frac{1}{2}$ metrics).

## 3. Universal $m = 3$ Uniform-2 Bound ($\le \frac{11}{4} < 3$, `C2`, `GENERAL`)
For $m = 3$ ($C = \{0,1,2\}$, voter weights $w \in \Delta_5$ over the $6$ strict rankings):
1. **Popular regime ($\max_c r_c \ge \frac{4}{11}$):** By `C1`, $\rho_{\mathrm{unif},2}(\max_c r_c) \le \frac{1}{4/11} = \frac{11}{4}$.
2. **Low-plurality regime ($r_0, r_1, r_2 \le \frac{4}{11}$, ordered $r_0 \ge r_1 \ge r_2$ by symmetry):**
   - **Copeland singleton $(c, c)$:** For any $c$ with $p_{c\succ j} > 0$ ($\forall j \ne c$), $\mathrm{SC}(c) \le (\frac{2}{\min_{j\ne c} p_{c\succ j}} - 1)\mathrm{OPT}$, certifying $\le \frac{11}{4}$ whenever $\min_{j\ne c} p_{c\succ j} \ge \frac{8}{15}$.
   - **Refined $3$-partition pair bounds $\{a, b\}$:** For $c^* \in \{a, b\}$, splitting non-$b\succ a$ voters into $\{a\succ b\succ c\}$ (via $d(a,c)$ using $S_{c\succ a}$) and $\{a\succ c\succ b,\, c\succ a\succ b\}$ (via $d(a,b)$) improves naive $\frac{1}{p_{b\succ a}}$ to $\min\{\frac{1}{p_{b\succ a}},\, 1 + \frac{w_{abc}}{p_{c\succ a}} + \frac{w_{acb}+w_{cab}}{p_{b\succ a}}\}$ (`2.0` instead of `3.0` on Condorcet $3$-cycles). For $c^* = c$, accounting for $v \in \{c\succ a\succ b\}$ having $d(v,a) \le d(v,b)$ tightens the asymmetric distance rays to $\max\{1 + \frac{g_{cb}+m_{c,b}}{p_{a\succ c}},\, 1 + \frac{g_{ca}+m_{c,a}}{p_{b\succ c}},\, \frac{1+r_c+m_c}{1-r_c}\}$.
   - **Exact Finite Simplex Certification:** Exact `Fraction` interval branch-and-bound certifies every box covering $\Delta_5 \cap \{r_0 \ge r_1 \ge r_2, r_0 \le \frac{4}{11}\}$ in `5,066` leaves (`5,065` splits, `0` uncertified).

## 4. Verification Summary
Command run: `/usr/bin/python3 -I -B -O verification/verify_distortion_20261202.py` (`6.72s`, pure stdlib, zero asserts, zero float pass/fail):
`DISTORTION_PASS extremes=2 sep=(59/20vs1) plu_veto=24 bab_m3=(leaves=5066,splits=5065,bound=11/4) posctrl=1 negctrl=3 time=6.72s`
