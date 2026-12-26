# Symbol & Theorem Mapping — `BerlekampConstant_v4.lean` ↔ `berlekamp_constant_proof_v4.md`

| Lean Symbol (`verification/BerlekampConstant_v4.lean`) | Mathematical Object (`certificates/berlekamp_constant_proof_v4.md`) |
|---|---|
| `R_known n`, `G_bound n` | Corrected PR21 Tables 1 & 3 ($R_8=22, R_{11}=43$) + `C1` witnesses ($n=13\dots 21$). |
| `G_ub_mid n` | Combined DEC + Thms E/F/G + Paley 25/29 integer upper bounds for $n = 22\dots 82$, verified independently by `verify_theorems_efg.py`. |
| `theorem_e_residual_contradiction` | $2e + d < 13$ for $e \le 2, d \le 3$ (eliminates $G_{45} = 311 \implies G_{45} \le 309$). |
| `theorem_f_mod4_0`, `theorem_f_mod4_2`, `theorem_f_n34_g198` | $12a \le a^2 + 32$ ($a \equiv 0 \pmod 4$) and $12a \le a^2 + 36$ ($a \equiv 2 \pmod 4$) $\implies G_{34} \le 198$. |
| `theorem_g_mod4_ineq` | General congruence-energy inequality $2(q+2)a \le a^2 + q(q+4)$ for $a \equiv q \pmod 4$ (Theorem F & G). |
| `mid_ge83_193_33`, `high_193_33` | $G^2 \le (n+3)n^2$ for $83 \le n \le 664$ and tensor-Hadamard $83H < 84n$ for $n \ge 665$. |
| `unified_193_33_bound` | Conditional global bound $33^3 G^2 \le 193^2 n^3$ (`193/33^{3/2} ~ 1.018091`) for all $n \ge 1$ (`[propext, Quot.sound]`). |

STATUS: COMPLETE
