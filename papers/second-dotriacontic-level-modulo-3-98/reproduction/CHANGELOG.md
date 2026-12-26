# Changelog

## 1.0.1 — 2026-12-24
- Added complete self-contained definitions in Section 1 for the indeterminate $\sigma$, the quartic Hensel factorization ($c_3, c_2, c_1, c_0$, $P(0)=20, R(0)=4, \rho^2=R, S=(P+2\rho)/4$), canonical representatives $0 \le T_k < M_Y$ with $27 \mid T_k$, $q_k$, $Q(\sigma)$, $Q_r(\sigma)$, $\gamma(\sigma)$, $y(\sigma)$, $d(\sigma)$, Catalan numbers $C_{m-1}$, $P_0(B)$, $S_1(B)$, $e_2(B)$, $u_{3^t}$, and terminology (*dotriacontic* $m=32$, *hentriacontic* $m=31$).
- Replaced the truncation self-comparison with an explicit termination statement ($v_3(c_m) \ge 3m - 3 \ge 96$ for $m \ge 33$) and an independent direct square-root verification comparing $d_k^{\mathrm{dir}} = (y_k - \gamma_k)/27$ against the $m \le 32$ partial sum on $0 \le k < 120$ ($0/120$ mismatches, with $27 \mid (y_k - \gamma_k)$ verified directly).
- Added full polynomial support intervals (since $q_k \equiv 0 \pmod{3^{95}}$ for $k \ge 99$) alongside $[\cdot, 119]$ windows in the Abstract, Section 2, and Table 1, and clarified that "19 additional entries" compares $Q(\sigma)^{32} \bmod 9$ against $\bmod 3$ (not against level $3^{97}$).
- Extended verifier CLI with `--negative` (alias for `--mutate 1`, exit `1`) and unknown-argument rejection (exit `2`); added assertions for `T_div_27_all_k_lt_120`, `c_28..c_31` valuations/units `u_243`, `m=28..30` valuation counts, `q_vanishes_k_ge_99`, full support intervals, `y_minus_gamma_div_27_all`, and `d_direct_equals_catalan_m32` (`passed=89 failed=0`, 0-byte dual-mode diff, stdout SHA-256 `68743a1ebc854c2def7adb0e30baf32fa9d74e51a608e2d0d2a1387094d3b573`).
- Connected $S_1(B), e_2(B)$ to elementary symmetric multiple harmonic sums (Zhao 2008, Rosen 2013), cleaned PDF keywords, updated house author line with both domains, and formatted Open Questions in four parts (Settled / Open / Decisive step / Start here).

## 1.0.0 — 2026-12-22
- Certified the second dotriacontic level ($m = 32$) modulo $3^{98}$ ($M_D = 3^{95}$) under the locked $B_{20} = 3^{20}$ harmonic block engine ($v_3 = 99$, leading digit $2$).
- Recorded $Q_9(\sigma)^{32}$ at $39/56$ on $[64,119]$ (balanced split $(13,13,13)$, $17$ gaps), $Q_{243}(\sigma)^{31}$ at $56/58$ (new $(80,81)$ at $v_3 = 4$, gaps $\{85, 103\}$), and frozen triple closure for $m = 30, 29, 28$.
