# Changelog

## 1.0.2 — 2026-12-24
- Added explicit definitions in Section 1 for $\sigma$, the quartic Hensel lift ($c_3, c_2, c_1, c_0$, $P(0)=20, R(0)=4, S(0)=6$, $\rho^2=R$, $S=(P+2\rho)/4$), $T_k$, $q_k$, $Q(\sigma)$, $Q_r(\sigma)$, $y_k, \gamma_k$, and $u_r$.
- Added an explicit proof of Theorem 1 explaining self-consistency verification against direct extraction $d_k$ from the same $q$-series and vanishing of $m \ge 25$ terms via $v_3(c_{25})=74$, $v_3(c_{26})=77$, and $v_3(c_{27})=78$.
- Retained the corrected Abstract defect decomposition $(23, 23, 24)$ modulo $3$ and $(48, 17, 5)$ across $v_3 = 71, 72, 73$.
- Scoped the alternating tower coincidence claim strictly to $u = 2$ at $h = 77$ ($m = 64$), noting $h = 70\text{--}76$ as companion-series context; added $Q_3(\sigma)^{24}$ ($13$ terms, $36$ gaps) and $Q_9(\sigma)^{24}$ ($47$ terms, gaps $[50, 94]$) cascade checks to the verifier.
- Extended verifier CLI with `--mutate {1,2,3}`, `--negative` (alias for `--mutate 1`, exit `1`), unknown-argument rejection (exit `2`), and explicit exact-divisibility gates (`T_div_27_all`, `eval_exact_div_all`) before floor divisions (`passed=87 failed=0`, 0-byte dual-mode diff, stdout SHA-256 `70ab1451522c07d75a27899e897a6de529a824cbc6ad0e6550be4fd746ce386b`).
- Defined $P_0(B)$, $S_1(B)$, $e_2(B)$, $k_1(m)$, and $k_2(m)$; removed the unproven "exactness ceiling $v_3 = 79$" phrasing; replaced citations with Kummer (1852) and Morita (1975).
- Formatted Table 2 (`\footnotesize`) and verification identifiers (`\scriptsize`) for zero Overfull `\hbox` warnings across 5 A4 pages.

## 1.0.1 — 2026-12-23
- Corrected a decomposition mismatch identified during post-release review in the Abstract: the $70/120$ tricosic truncation defects on $48 \le k \le 119$ are split $(23, 23, 24)$ modulo $3$ and $(48, 17, 5)$ across $v_3 = 71, 72, 73$ (matching the body text, Figure 1(b), and verifier).
- No theorem, table, figure, or verifier value changed (`81/81 PASS` under strict dual-mode `-I -S -B -W error` vs `-O`).

## 1.0.0 — 2026-12-21
- Certified the third level of the tetracosic window ($m = 24$) at $M_Y = 3^{77}$ ($M_D = 3^{74}$, mod $27$).
- Showed $Q_{27}(\sigma)^{24} \bmod 27$ breaks the symmetric pair $\{50, 94\}$ ($18\sigma^{50}$ and $18\sigma^{97}$ lift at $v_3 = 2$), leaving only the single interior gap $k = 94$ ($49/50$ support).
- Classified the $70/120$ tricosic truncation defects across $v_3 = 71$ ($48$), $v_3 = 72$ ($17$), and $v_3 = 73$ ($5$).
- Recorded base block $m = 122$ lift digits $(0, 2, 0)$ and twin repunit tower $m = 64$ coincidence at $2 \cdot 3^{76}$, extending $u = 1, 2, 1, 2, 1, 2, 1, 2$ across eight levels ($h = 70\text{--}77$).
