# TARGET_NOTE — `parity-separated-bias` (`arXiv:2611.38934v1`)

1. **Axis 1 (Exact Target & Source):**
   - Primary source: `arXiv:2611.38934v1` (*Inequalities and Parity Biases involving Partitions with Parts Separated by Parity*, Alanazi, Kalita, Mahanta, Saikia, 28 Nov 2026).
   - Open conjectures targeted:
     - **Conjecture 10.1 (even case):** $q_{od}^{eu,(\mathrm{BW})}(n) > q_{ed}^{ou,(\mathrm{BW})}(n)$ for all even $n > 6$ (sharp at $n=6$ where $B_{\mathrm{BW}}(6)=0$).
     - **Remark 10.2 (stronger even upper bound):** $q_{ed}^{ou,(\mathrm{BW})}(n) \le p(n/2)$ for all even $n \ge 2$ (strict for $n=4$ and all even $n \ge 8$).
     - **Conjecture 10.3(i):** $q_{eu}^{od,(\mathrm{A})}(n) > 5\,q_{od}^{eu,(\mathrm{A})}(n)$ for all even $n \ge 2$, via Remark 10.4's sufficient inequality $p(n/2) > 4\,q_{od}^{eu,(\mathrm{A})}(n)$.
   - Supporting Rademacher–Lehmer bound: `arXiv:1310.7982v2` (DeSalvo–Pak 2015, eqs. (4)–(6), Lehmer 1939 remainder $R_2(m, 2)$).
2. **Axis 2 (Novelty & Zero Overlap):** Checked `ATLAS/ATTACK_LOCKS/` — zero partition / parity-bias locks exist.
3. **Axis 3 (Structural / Analytic Breakthrough):**
   - Exact $O(N^2)$ integer DP verifies all $n \le 4000$ ($10\times$ beyond the paper's $n \le 400$).
   - Exact positive harmonic series decomposition of $\ln P_o(r) - \ln|P_o(re^{i\theta})|$ and $\ln P_e(r) - \ln|P_e(re^{i\theta})|$ combined with $\sinh x > x$, Jensen's convexity inequality on $\ln P(e^{-2u})$, and a $K=12$ multiplicative telescope kills the entire $m \ge 2000$ tail monotonically in $u = \pi/\sqrt{24m}$, giving `< 0.5 * p(m)` and `< 0.3 * p(m)` explicitly via rational `Fraction` arithmetic.
   - Structural $x$-generating-function split $P_r(x) - G_r(x) \ge_{\mathrm{coeff}} 0$ (`G(x) = q_ed^{ou,(BW)}(2m)`) and Cauchy $q$-binomial identity pinpoint the combinatorics behind the bias.
4. **Axis 4 (Verification Discipline):** `/usr/bin/python3 -I -B -O`, pure stdlib `Fraction` only, zero `assert`, zero `float` pass/fail checks, positive + negative controls.
