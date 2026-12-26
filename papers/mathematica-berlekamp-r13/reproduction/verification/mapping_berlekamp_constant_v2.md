# Symbol & Theorem Mapping — `BerlekampConstant.lean` ↔ `berlekamp_constant_proof.md`

| Lean Symbol (`verification/BerlekampConstant.lean`) | Mathematical Object (`certificates/berlekamp_constant_proof.md`) |
|---|---|
| `R_known n` | Exact known lower bounds $R_n$ for $n = 1\dots 12$ (PR21 Table 3) and `WITNESS_VERIFIED` bounds for $n = 13\dots 21$ (`C1`). |
| `G_bound n` | $n^2 - 2 R_{\text{known}}(n)$, upper bound on $G_n = \min_A \max_x \sum_j |\sum_i A_{ij} x_i|$. |
| `n8_exact` | Exact equality at $n = 8$: $8 G_8^2 = 8 \cdot 24^2 = 4608 = 9 \cdot 8^3$ ($G_8/8^{3/2} = \sqrt{9/8}$). |
| `small_strict` | Strict inequality $8 G_n^2 < 9 n^3$ for all $1 \le n \le 21$, $n \neq 8$ (closing $n = 17, 21$ bottlenecks). |
| `mid_range_g2_strict` | Strict inequality $8 G^2 < 9 n^3$ for $22 \le n \le 664$ under PR21 (5.7) + Lemma 3.1 ($4k < n \le 4(k+1)$). |
| `high_range_g2_strict` | Strict inequality $8 G^2 < 9 n^3$ for $n \ge 665$ under PR21 Thm 3.3 + Lemma 3.1 ($n \in A_{m,k}$, $8mk < n$, $k \ge 8$). |
| `PR21UpperHold n G` | Hypothesis packaging all three regimes (`1<=n<=21`, `22<=n<=664`, `n>=665`). |
| `global_sharp_bennett_constant` | Global sharp theorem: $\forall n \ge 1,\; 8 G^2 \le 9 n^3$ and $n \neq 8 \implies 8 G^2 < 9 n^3$ (axioms: `[propext, Quot.sound]`). |

STATUS: COMPLETE

