# MATHEMATICA_BERLEKAMP_R13 v9 Certificate — Global Non-Asymptotic Bound `314 / 46^(3/2)`

- **Previous v8 Bound:** $1023 / 101^{3/2} \approx 1.00784460$ (`excess over 1.0 = +0.00784460`)
- **New v9 Bound:** $314 / 46^{3/2} \approx 1.00645238$ (`excess over 1.0 = +0.00645238`, **$-17.75\%$ reduction in excess**)
- **Unique Global Peak:** $n = 46$, $G(46) \le 314$ (`thm_f` on $H_{48}$). Next runner-up is $n = 145$, $G(145) \le 1757$ ($1.00628212$). Tail $n \ge 665$ is bounded by $\sqrt{84/83} \approx 1.00600606$.

## Summary of 13 Verified v9 Drops (All 11 Bottlenecks Above `314/46^{3/2}` + 2 Tail Peaks)

| $n$ | v8 UB | v9 UB | v9 Ratio | Construction / Proof Mechanism |
|---:|---:|---:|---:|---|
| 23 | 111 | 109 | 0.988177 | $P_1(23)$ 1-del mod-4 parity + 47/47 integer Farkas duals |
| 50 | 356 | 354 | 1.001263 | $P_2(\mathbb{F}_{25})$ 2-del exact $\{0,2\}\bmod 4$ colsum split + $t^2-14t+48\ge 0$ |
| 85 | 789 | 787 | 1.004260 | $H_2 \otimes P_1(43)$ 3-del Thm I + 4/4 integer Farkas duals |
| 89 | 845 | 843 | 1.004020 | $W(23)$ 3-del defect=1 + 74/74 integer Farkas duals |
| 93 | 903 | 901 | 1.004617 | $H_2 \otimes P_1(47)$ 3-del Thm I + 766/766 integer Farkas duals |
| 101 | 1023 | 1019 | 1.003904 | $\mathbb{F}_{25}$ `A_101` paired-energy DP (`cost 123 > 83`) |
| 105 | 1083 | 1081 | 1.004712 | $W(27)$ 3-del defect=1 + 292/292 integer Farkas duals |
| 129 | 1475 | 1473 | 1.005352 | $W(33)$ 3-del parity lock $(1,1)$ + `coupled_thm_g_gub` |
| 137 | 1615 | 1613 | 1.005897 | $P_1(139)$ 3-del $\mathbb{F}_2$ full rank 137 + budget=8 ($\le 1$ defect) |
| 153 | 1905 | 1901 | 1.004489 | $W(39)$ 3-del parity lock $(1,1)$ + `coupled_thm_g_gub` |
| 169 | 2213 | 2203 | 1.002731 | $W(43)$ 3-del parity lock $(1,1)$ + `coupled_thm_g_gub` |
| 217 | 3215 | 3205 | 1.002626 | $W(55)$ 3-del parity lock $(1,1)$ + `coupled_thm_g_gub` |
| 221 | 3307 | 3293 | 1.002313 | $H_{224}=H_2^{\otimes 3}\otimes P_1(\mathbb{F}_{27})$ 3-del `thm_i_ub` |
