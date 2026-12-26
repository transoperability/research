# Symbol & Theorem Mapping — `BerlekampConstant_v3.lean` ↔ `berlekamp_constant_proof_v3.md`

| Lean Symbol (`verification/BerlekampConstant_v3.lean`) | Mathematical Object (`certificates/berlekamp_constant_proof_v3.md`) |
|---|---|
| `R_known n`, `G_bound n` | Corrected PR21 Tables 1 & 3 ($R_8=22, R_{11}=43$) + `C1` witnesses ($n=13\dots 21$). |
| `discrete_row_energy` | $(a - q)(a - q - 2) \ge 0 \iff 2(q+1)a \le a^2 + q(q+2)$ for $a \equiv q \pmod 2$. |
| `decStepUb`, `decGub` | Discrete Energy Coupling upper bound over $E = Hn - (H-n)(n\bmod 2)$, parity-adjusted. |
| `small_311_45`, `mid_small_311_45`, `mid_ge53_311_45` | Bounds for $1 \le n \le 21$, $22 \le n \le 52$ (`decGub`), and $53 \le n \le 664$ ($G^2 \le (n+3)n^2$). |
| `w25_311_45`, `w29_311_45` | Exact `Paley-28[:25,:25]` ($G_{25} \le 123$) and `Paley-32[:29,:29]` ($G_{29} \le 155$) bounds. |
| `high_311_45` | Tensor-Hadamard bound $83 H < 84 n$ for $n \ge 665$. |
| `global_dec_311_45_bound` | Conditional global bound $45^3 G^2 \le 311^2 n^3$ (`311/45^{3/2} ~ 1.0302476163`) for all $n \ge 1$ (`[propext, Quot.sound]`). |

STATUS: COMPLETE
