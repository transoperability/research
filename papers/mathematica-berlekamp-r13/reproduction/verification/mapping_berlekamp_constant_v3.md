# Symbol & Theorem Mapping — `BerlekampConstant_v2.lean` ↔ `berlekamp_constant_proof_v2.md`

| Lean Symbol (`verification/BerlekampConstant_v2.lean`) | Mathematical Object (`certificates/berlekamp_constant_proof_v2.md`) |
|---|---|
| `R_known n` | Corrected PR21 Table 1 & 3 values for $n=1\dots 12$ ($R_8=22, R_{11}=43$) and `C1` witness lower bounds for $n=13\dots 21$. |
| `G_bound n` | $n^2 - 2 R_{\text{known}}(n)$, upper bound on $G_n$. |
| `midGub n` | Hadamard + parity upper bound $\lfloor n\sqrt{4\lceil n/4\rceil}\rfloor$ adjusted to $n^2 \pmod 2$. |
| `small_131_125`, `small_197_33` | Bounds for $1 \le n \le 21$ below $131/125$ and $197/33^{3/2}$. |
| `mid_small_131_125`, `mid_small_197_33`, `mid_ge38_*` | Bounds for $22 \le n \le 664$ (`22..37` parity-adjusted; `38..664` algebraic from $G^2 \le (n+3)n^2$). |
| `w25_197_33`, `w29_197_33` | Exact `Paley-28[:25,:25]` ($G_{25} \le 123$) and `Paley-32[:29,:29]` ($G_{29} \le 155$) bounds. |
| `high_84_83`, `high_131_125`, `high_197_33` | Tensor-Hadamard bound $83 H < 84 n$ for $n \ge 665$ ($332 \cdot 2^t < n$, $H < n + 4\cdot 2^t$). |
| `global_131_125_bound` | Conditional global bound $125^2 G^2 \le 131^2 n^3$ (`1.048000`) for all $n \ge 1$ (`[propext, Quot.sound]`). |
| `alpha_global_197_33_bound` | Conditional global bound $33^3 G^2 \le 197^2 n^3$ (`1.039191`) for all $n \ge 1$ (`[propext, Quot.sound]`). |

STATUS: COMPLETE
