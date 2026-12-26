# MATHEMATICA_BERLEKAMP_R13 v10 Certificate — Global Non-Asymptotic Bound `433 / 57^(3/2)`

- **Previous v9 Bound:** $314 / 46^{3/2} \approx 1.00645238$ (`excess over 1.0 = +0.00645238`)
- **New v10 Bound:** $433 / 57^{3/2} \approx 1.00617984$ (`excess over 1.0 = +0.00617984`)
- **Unique Remaining Finite Bottleneck Above Tail Floor $\sqrt{84/83} \approx 1.00600606$:** Only $n = 57$ ($G(57) \le 433$) lies above $\sqrt{84/83}$; every $n \in [1, 664] \setminus \{57\}$ is already below $1.005926$ ($n = 225 \le 3395$).

## Verified v10 Drops (All 3 Bottlenecks Above `433 / 57^(3/2)`)

| $n$ | v9 UB | v10 UB | v10 Ratio | Exact Witness & Proof Mechanism |
|---:|---:|---:|---:|---|
| 46 | 314 | **310** | **0.993631** | $H_2 \otimes P_1(23)$ (`B_48`) del `(0, 24)`: 23 pairs, 0 singletons, exact mod-4 concavity max `310` |
| 109 | 1145 | **1143** | 1.004400 | $H_2 \otimes H_{56}$ (`H_{56} = H_2 \otimes P_1(\mathbb{F}_{27})`) del `(0, 56, 1)` paired-energy DP (`139 > 99`) |
| 145 | 1757 | **1755** | 1.005137 | $P_2(73)$ del `(0, 74, 1)` full-rank `145/145` $\mathbb{F}_2$ MITM (`budget=24`, $\le 3$ defects, `0` survivors) |
