# Sharpened Constant (5/8 = 0.625) and Regularity Analysis for Schelling Bounded Neighbourhood Games

Reference: Martin Gairing, Adrian Vetta, Zhanzhan Zhao, *Cities at Play: Improving Equilibria in Urban Neighbourhood Games*, `arXiv:2601.08642v1` (2026-01-13).

## 1. Theorem 1 Sharpened Upper Bound: `5/8 = 0.625 < (1+phi)/2 ≈ 0.809017`

Given any urban planning instance with $n$ locations, capacities $u_i > 0$, total population $N$ ($\max_i u_i \le N \le \sum_{i=1}^n u_i$), nonnegative concave utility functions $f_i : [0, u_i] \to [0, h_i]$ (`h_i = max f_i`), optimal welfare $\mathtt{opt} > 0$, and target fraction $\epsilon \in (0, 1]$:

Scale $N \mapsto 1$ and $\mathtt{opt} \mapsto 1$ via $\tilde{u}_i = u_i / N$ and $\tilde{f}_i(\tilde{x}) = \frac{N}{\mathtt{opt}} f_i(N\tilde{x})$, which preserves $\sum |f_i \oplus g_i| / (\epsilon^2 \mathtt{opt})$. Sort locations so $h_1 \ge h_2 \ge \dots \ge h_n$ and set $a_i = u_i h_i$ (all normalized to $N=\mathtt{opt}=1$).

### Lemma 1 Extension (All $\tau_i \ge 0$, fixing GVZ Lemma 2 for $\epsilon > \phi$)
For any concave $f_i \ge 0$ attaining $h_i$ at $\sigma_i \in [0, u_i]$, the rudimentary lift $g_i(x) = \max(f_i(x), \tau_i)$ satisfies $|f_i \oplus g_i| \le \frac{u_i \tau_i^2}{2 h_i}$ for **all** $\tau_i \ge 0$:
- If $\tau_i \le h_i$, this is Lemma 1 of `arXiv:2601.08642v1`.
- If $\tau_i > h_i$, concavity implies $\int_0^{u_i} f_i(x)\,dx \ge \frac{1}{2} u_i h_i$ (the triangle $(0,0), (\sigma_i, h_i), (u_i, 0)$ lies below $f_i$), so
  $$|f_i \oplus g_i| = \int_0^{u_i}(\tau_i - f_i(x))\,dx \le u_i\tau_i - \frac{1}{2}u_i h_i = \frac{u_i \tau_i^2}{2 h_i} - \frac{u_i}{2 h_i}(\tau_i - h_i)^2 \le \frac{u_i\tau_i^2}{2 h_i}.$$

### Constructive 3-Regime Rudimentary Policy ($\le \frac{5}{8}\epsilon^2\mathtt{opt}$)
1. **Regime 1 ($\max_i a_i \ge \frac{4}{5}$):** Improve only $i^* \in \arg\max a_i$ with $\tau_{i^*} = \frac{\epsilon}{u_{i^*}}$. Since $u_{i^*} \le 1$, any Nash equilibrium guarantees welfare $\ge u_{i^*} \tau_{i^*} = \epsilon$, at cost $\le \frac{u_{i^*}\tau_{i^*}^2}{2 h_{i^*}} = \frac{\epsilon^2}{2 a_{i^*}} \le \frac{5}{8}\epsilon^2$.
2. **Regime 2 (all $a_i < \frac{4}{5}$):** Let $k^* = \min\{k : \sum_{i=1}^k a_i \ge 1\} \ge 2$, $S = \sum_{i=1}^{k^*-1} a_i < 1$, $a_{k^*} < \frac{4}{5}$, and $U = \sum_{i=1}^{k^*-1} u_i$.
   - **2A ($U > 1$):** Improve $1\dots k^*-1$ with $\tau_i = \epsilon h_i$. Because $U > 1$, not all of $1\dots k^*-1$ can be full, so the first non-full $j \le k^*-1$ ensures welfare $\ge \epsilon(\sum_{i<j} u_i h_i + (1-\sum_{i<j} u_i)h_j) \ge \epsilon$, at cost $\le \frac{1}{2}S\epsilon^2 < \frac{1}{2}\epsilon^2$.
   - **2B ($S + a_{k^*} \le \frac{5}{4}$):** GVZ uniform prefix $\tau_i = \epsilon h_i$ ($1\le i\le k^*$) costs $\le \frac{S+a_{k^*}}{2}\epsilon^2 \le \frac{5}{8}\epsilon^2$.
   - **2C ($S \ge \frac{4}{5}$):** Improve $1\dots k^*-1$ with $\tau_i = \frac{\epsilon}{S} h_i$. Both full ($1\dots k^*-1$) and non-full ($j \le k^*-1$) give welfare $\ge \epsilon$, at cost $\le \frac{1}{2S}\epsilon^2 \le \frac{5}{8}\epsilon^2$.
   - **2D ($U \le 1$, $S < \frac{4}{5}$, $a_{k^*} < \frac{4}{5}$, $S + a_{k^*} > \frac{5}{4}$):** Since $\mathtt{opt} = 1 \le \max_{\sum x_i = 1, x_i \le u_i} \sum x_i h_i \le S + (1 - U)h_{k^*}$, setting $b = (1 - U)h_{k^*}$ and $r = \min(a_{k^*}, b)$ gives $r \ge 1 - S > 0$. Choose $\tau_i = c_1 \epsilon h_i$ ($i < k^*$) and $\tau_{k^*} = c_2 \epsilon h_{k^*}$ with $c_1 \ge c_2 \ge 0$, $c_1 \ge 1$:
     - If $S + \frac{r^2}{a_{k^*}} \le 1$, set $c_1 = \frac{1}{S + r^2/a_{k^*}} \ge 1$ and $c_2 = \frac{r/a_{k^*}}{S + r^2/a_{k^*}} \le c_1$. Then $\tau_1 \ge \dots \ge \tau_{k^*}$, $c_1 S + c_2 r = 1$, every equilibrium yields welfare $\ge \epsilon$, and cost is $\le \frac{\epsilon^2}{2(S + r^2/a_{k^*})} \le \frac{\epsilon^2}{2(S + \frac{5}{4}(1-S)^2)} = \frac{\epsilon^2}{2(\frac{4}{5} + \frac{1}{20}(5S-3)^2)} \le \frac{5}{8}\epsilon^2$.
     - If $S + \frac{r^2}{a_{k^*}} > 1$, clamp $c_1 = 1$, $c_2 = \frac{1 - S}{r} \le 1 = c_1$. Cost is $\le \frac{1}{2}(S + a_{k^*} \frac{(1-S)^2}{r^2})\epsilon^2 < \frac{1}{2}(S + 1 - S)\epsilon^2 = \frac{1}{2}\epsilon^2$.

### Tightness Among Rudimentary Strategies
For $n=2$, $u = (\frac{1}{2}, 1)$, $h = (\frac{6}{5}, \frac{4}{5})$, $N=1$, $\mathtt{opt}=1$, both target orderings $\tau_1 \ge \tau_2$ and $\tau_2 \ge \tau_1$ yield exact minimum rudimentary cost ratio $\frac{5}{8}$.

## 2. Regularity Gap in §6 Theorem 2 (Figure 6)
In GVZ §6 (`u_1 = u_2 = 1`, `N = 1`, `f_1(x) = 1 - x`, `f_2(x) = 0`, `opt = 1/4`), if $g_1$ is only required to be continuous and nonnegative (note GVZ's own Theorem 1 $g_i$ is non-concave, and §2.4 imposes no slope/concavity bound), then for any $0 < \delta < \min(\frac{\epsilon}{4}, \frac{1}{2})$ the continuous piecewise-linear upgrade
$$g_1^{(\delta)}(x) = \begin{cases} 1 - x, & 0 \le x \le 1 - \delta, \\ \delta + (\frac{\epsilon}{4} - \delta)\frac{x - (1-\delta)}{\delta}, & 1-\delta < x \le 1, \end{cases} \qquad g_2(x) = 0$$
makes $(1,0)$ the unique Nash equilibrium with welfare $\frac{\epsilon}{4} = \epsilon\cdot\mathtt{opt}$ and $L^1$ cost $\frac{1}{8}\delta\epsilon \xrightarrow{\delta\to 0^+} 0$. Conversely, restricting $g_1$ to concave functions forces cost $\Omega(\epsilon\cdot\mathtt{opt})$. Thus Figure 6's $\frac{1}{8}\epsilon^2\cdot\mathtt{opt}$ lower bound requires an explicit regularity assumption (e.g., plateau/rudimentary shape or bounded upward slope).
