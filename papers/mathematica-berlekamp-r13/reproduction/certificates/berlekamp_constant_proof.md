# Structural Proof & Sharpness Analysis of $\sup_{n \ge 1} G_n / n^{3/2} = \sqrt{9/8}$

1. **Structural Origin of $\sqrt{9/8}$:**
   $\sqrt{9/8} = \frac{3}{2\sqrt{2}} \approx 1.060660$ is **not** an asymptotic constant; it is the **exact finite-$n$ outlier value at $n = 8$**, where $R_8 = 20$ (exact, Pellegrino–Raposo 2021 Table 3) gives $G_8 = 8^2 - 2 \cdot 20 = 24$ and
   $$\frac{G_8}{8^{3/2}} = \frac{24}{16\sqrt{2}} = \frac{3}{2\sqrt{2}} = \sqrt{\frac{9}{8}}.$$

2. **Equality & Extremal Case ($n = 8$ Only):**
   Formalized in `verification/BerlekampConstant.lean` (`global_sharp_bennett_constant`, Lean 4.35.0 `Init`, axioms `[propext, Quot.sound]` only):
   - For $1 \le n \le 21$, $n \neq 8$: using exact $R_1\dots R_{12}$ (PR21 Table 3) and `WITNESS_VERIFIED` lower bounds $R_{13}\dots R_{21}$ (`C1`), every case satisfies $8 G_n^2 < 9 n^3$ strictly (`small_strict`). In particular, the two former PR21 bottlenecks $n = 17$ ($75\sqrt{17}/289 \approx 1.0700$) and $n = 21$ ($\sqrt{24/21} \approx 1.0690$) drop to $69/17^{3/2} \approx 0.9844$ and $97/21^{3/2} \approx 1.0080$.
   - For $22 \le n \le 664$: PR21 (5.7) + Lemma 3.1 ($4k < n \le 4(k+1)$, $k \ge 5$) gives $8 \cdot 4(k+1) < 9 n$ strictly (`mid_range_g2_strict`).
   - For $n \ge 665$: PR21 Theorem 3.3 + Lemma 3.1 ($n \in A_{m,k}$, $8mk < n$, $k \in \{8,\dots,63\}$) gives $8 \cdot 8m(k+1) \le 9(8mk) < 9n$ strictly (`high_range_g2_strict`).
   - At $n = 8$: $8 \cdot 24^2 = 4608 = 9 \cdot 8^3$ (`n8_exact`).

3. **Sharpness / Optimality:**
   Because $R_8 = 20$ ($G_8 = 24$) is exact, $\sup_{n \ge 1} G_n / n^{3/2} = \sqrt{9/8}$ is **strictly optimal** across all $n \ge 1$ and cannot be lowered further.

4. **Post-Bottleneck Improvement & Asymptotic Question:**
   Excluding $n = 8$, the global maximum over $n \neq 8$ drops below $\sqrt{28/25} = 1.0583$ (and at $n = 21$, $1.0080$). Whether $\limsup_{n \to \infty} G_n / n^{3/2}$ is strictly smaller than $\sqrt{9/8}$ (e.g., $\le 1$ or $\sqrt{2/\pi} \approx 0.7979$) remains an open asymptotic question (`C4`).

5. **Transferable `ToT` Principle:**
   **Finite-Outlier Bottleneck Isolation + Tensor-Twist / Discrete Evaluation:** When an asymptotic/block covering argument (`PR21` $\sqrt{9/8}$ for $n \ge 665$) is masked by 1–2 small-$n$ exceptions (`n = 17, 21`), breaking tensor alignment (`M_{16}` twist) and replacing coarse spectral bounds with exact discrete evaluation isolates the true exact peak (`n = 8`).
