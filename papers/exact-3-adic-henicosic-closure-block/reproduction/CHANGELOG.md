# Changelog

## 1.0.0 (2026-12-21)
- Initial complete release opening the henicosic window ($m = 21$, mod $3$) modulo $3^{65} = 10301051460877537453973547267843$ ($0/120$ mismatches for $m \le 21$, $54/120$ symmetric `(18, 18, 18)` when $m = 21$ is omitted).
- Established Freshman's Dream support of $Q_3(\sigma)^{21} \bmod 3$ ($15$ consecutive multiples of $3$ on $42 \le k \le 84$, split `(15, 0, 0)`).
- Upgraded block size to $B = 3^{14} = 4782969$ and certified its exact ceiling modulo $3^{72}$ ($B S_1 - B^2 e_2 \equiv 11 \cdot 3^{69}$, $P_B^{\mathrm{direct}} - P_B^{\mathrm{quad}} \equiv 2 \cdot 3^{70}$).
- Lifted base block $m = 122$ ($y_{366}, y_{367}, y_{368}$) and tracked the twin repunit tower for $50 \le m \le 53$.
- Added standalone exact verifier with explicit Catalan valuation checks (`v3_C20 = 1`, `v3_C21 = 1`; $59/59$ checks passing).
