# Conditional Global Upper Bound $311/45^{3/2} \approx 1.0302476163$ (`Discrete Energy Coupling`)

## 1. Discrete Energy Coupling
Let $A$ be an $n \times n$ submatrix of an $H \times H$ Hadamard matrix ($H = 4\lceil n/4\rceil \le 664$), and for any row-switch vector $x \in \{\pm 1\}^n$ let $a_i = |(A^T x)_i|$ for $i = 1, \dots, n$.
1. **Energy Bound with Deleted-Column Parity Floor:**  
   Padding $x$ with $H - n$ zeros gives $\sum_{i=1}^n a_i^2 + \sum_{k=1}^{H-n} c_k^2 = H n$. Since each deleted-column sum $c_k \equiv n \pmod 2$, when $n$ is odd every $c_k \ge 1$, yielding:
   $$\sum_{i=1}^n a_i^2 \le H n - (H - n)(n \bmod 2).$$
2. **Discrete Row-Energy Inequality (`discrete_row_energy`):**  
   Since $a_i \equiv n \pmod 2$ for every $i$, for any consecutive same-parity integers $q, q+2$ ($q \equiv n \pmod 2$), $(a_i - q)(a_i - q - 2) \ge 0$, i.e.,
   $$2(q + 1) a_i \le a_i^2 + q(q + 2).$$
   Summing over $i = 1, \dots, n$ yields
   $$G_n \le \min_{q \equiv n \pmod 2} \left\lfloor \frac{H n - (H - n)(n \bmod 2) + n q(q + 2)}{2(q + 1)} \right\rfloor_{\equiv n^2 \pmod 2}.$$

## 2. Global Bound $311/45^{3/2} \approx 1.0302476163$ (`global_dec_311_45_bound`)
- **$1 \le n \le 21$:** Using `R_1..R_{12}` (PR21 Tables 1 & 3: `R_8=22, R_{11}=43`) and `C1` witnesses `n = 13..21`, $\max G_n/n^{3/2} \le 97/21^{3/2} \approx 1.007959$.
- **$n = 25, 29$:** `paley_25_29.c` (`Paley-28[:25,:25]` $R_{25} \ge 251 \implies G_{25} \le 123$, `0.984`; `Paley-32[:29,:29]` $R_{29} \ge 343 \implies G_{29} \le 155$, `0.9925`).
- **$22 \le n \le 664$ (`n \neq 25, 29`):** Discrete Energy Coupling reduces `n = 33` (`197 -> 195`, `1.0286`), `n = 37` (`233 -> 231`, `1.0264`), `n = 41` (`271 -> 269`, `1.0247`), `n = 49` (`353 -> 351`, `1.0233`), leaving **`n = 45` (`G_{45} <= 311`, `311/45^{3/2} = 1.0302476163`)** as the unique bottleneck (`n = 34` is `204/34^{3/2} = 1.028992`; for $n \ge 53$, $G_n^2 \le (n+3)n^2$ alone suffices).
- **$n \ge 665$:** Tensor-Hadamard ($332 < n/2^t \le 664$, $h = 4\lceil n/(4\cdot 2^t)\rceil \le 664$) gives $83 H < 84 n \implies G_n/n^{3/2} < \sqrt{84/83} \approx 1.006006 < 1.030248$.
- **Prior Art:** Web search across `Pellegrino–Raposo` (*Mathematika* 2024 / `arXiv:2111.00445`) found no `1.048`, `1.0302`, or `311/45^{3/2}` discrete energy coupling bound (provisional pending unopened pre-2004 excess literature).
