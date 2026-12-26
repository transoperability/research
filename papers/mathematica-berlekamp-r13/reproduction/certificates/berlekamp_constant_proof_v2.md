# Conditional Global Upper Bounds $131/125 = 1.048$ and $197/33^{3/2} \approx 1.039191$ (Correction & Counterstrike)

## 1. Correction of Prior-Art Misreads (`PR21` Table 1 & Table 3)
- **Retraction:** The previous claim of a sharp constant $\sqrt{9/8} \approx 1.060660$ attained at $n = 8$ is **retracted**. In Pellegrino–Raposo (2021, `arXiv:2111.00445`, Table 1 & Table 3), $R_8 = 22$ ($G_8 = 20$, $G_8/8^{3/2} \approx 0.883883$) and $R_{11} = 43$ ($G_{11} = 35$), **not** $R_8 = 20, R_{11} = 44$. Thus $n = 8$ is not an extremal peak and $\sqrt{9/8}$ is not sharp.
- **Lean Scope:** `BerlekampConstant_v2.lean` is a **conditional arithmetic verification** given the inputted table `R_known` and Hadamard + parity / tensor-product hypotheses; it does not formalize the Gale–Berlekamp game itself.
- **Asymptotic Distinction:** PR21 (p. 15) already notes $\sqrt{2/\pi} + o(1) \le G_n/n^{3/2} \le 1 + o(1)$ asymptotically. The bounds here concern the **non-asymptotic global constant** $\sup_{n \ge 1} G_n/n^{3/2}$.

## 2. `131/125 = 1.048000` Bound (`global_131_125_bound`)
- **$1 \le n \le 21$:** Using `R_1..R_{12}` from PR21 Table 1 & 3 (`0,1,2,4,7,11,16,22,27,35,43,54`) and `C1` verified witnesses `n = 13..21`, $\max_{1 \le n \le 21} G_n/n^{3/2} \le 97/21^{3/2} \approx 1.007959 < 1.048$.
- **$22 \le n \le 664$:** Hadamard order $4\lceil n/4\rceil \le 664$ gives $G_n \le \lfloor n\sqrt{4\lceil n/4\rceil}\rfloor$ parity-adjusted to $G_n \equiv n^2 \pmod 2$. Over all $22 \le n \le 664$, the unique maximum is $n = 25$ ($G_{25} \le 131$, $131/125 = 1.048000$). For $n \ge 38$, $G_n^2 \le (n+3)n^2$ alone already implies $G_n/n^{3/2} < 1.048$.
- **$n \ge 665$:** Pick $t \ge 1$ with $332 < n/2^t \le 664$ and $h = 4\lceil n/(4\cdot 2^t)\rceil \le 664$. Tensoring $H_h$ with $H_{2^t}$ gives a Hadamard matrix of order $H = 2^t h < n + 4\cdot 2^t$, so $83 H < 84 n$ and $G_n/n^{3/2} < \sqrt{84/83} \approx 1.006006 < 1.048$.

## 3. Pushing Further with `n = 25, 29` Paley Slices (`alpha_global_197_33_bound`)
- Evaluating `Paley-28[:25,:25]` ($R_{25} \ge 251 \implies G_{25} \le 123$, ratio $0.984000$) and `Paley-32[:29,:29]` ($R_{29} \ge 343 \implies G_{29} \le 155$, ratio $0.992510$) exhaustively over all $2^{n-1}$ row switches (`paley_25_29.c`) removes the $n = 25$ ($1.048000$) and $n = 29$ ($1.043736$) bottlenecks, lowering the conditional global upper bound to **`197 / 33^{3/2} ≈ 1.039191`** (new bottleneck $n = 33$; next targets $n = 33, 37, 41$).
