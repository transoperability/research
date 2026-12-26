# Changelog

## 1.0.1 — 2026-12-24
- **Self-contained definitions & companion links**: Added explicit definitions of $\gamma(\sigma)$, $y(\sigma)$, $d(\sigma)$, $Q(\sigma)$, $Q_{3^r}(\sigma)$, the quartic Hensel congruence $F(x;\sigma) = 0$ and its unique coprime quadratic factorization, $T_k$, $q_k$, $u_{3^r}$, $P_0(B)$, $S_1(B)$, $e_2(B)$, $d_{82}$, base-block index $b = 122$, and twin repunit sequences $k_1(m), k_2(m)$, plus companion citations (`25541856`, `25541641`, `25541485`, `25541205`).
- **Repaired sublattice rigidity proof**: Replaced the false identity $Q_9(\sigma)^{27} = (Q_3(\sigma)^3 + 3R(\sigma))^9$ with Proposition 2, proving $Q_9(\sigma)^{27} \equiv A(\sigma)^{27} \equiv C(\sigma)^9 \pmod 9$ via $Q_9 = A + 3B$ ($A = Q_3$, $B = 2\sigma^5$) and $A^3 = C + 3D$ ($C(\sigma) = \sigma^6 + 5\sigma^9 + 8\sigma^{12}$).
- **Bibliography fix**: Corrected Zhao (2008) DOI from `10.1142/S1793042108001201` to `10.1142/S1793042108001146` and scoped Zhao/Rosen as $p$-adic background.
- **Theorem 1 proof & scope**: Added explicit proof of Theorem 1 ($v_3(c_m) \ge 3m - 3 \ge 81 > 80$ for $m \ge 28$), added finite polynomials $Q_3, Q_9, Q_{27}, Q_{729}$ and valuation growth $(v_3(q_k))_{k=2}^{14}$, tempered the $B = 3^{18}$ necessity claim, scoped window counts in the Abstract, and stated the honest scope of `eval_yk_fast` for $62 \le m \le 71$.
- **Open Questions update**: Incorporated next-layer support closures ($Q_{27}(\sigma)^{27} \bmod 27$ has 17 terms; $Q_{81}(\sigma)^{26} \bmod 81$ closes $\{81,85\}$ with value `54` for full `56/56` support on $[52,107]$) and corrected the twin-repunit conjecture range from $m \ge 69$ to $m \ge 70$.
- **Verifier upgrade (`94/94` -> `103/103`, pure stdlib)**: Removed `math` import (now pure `fractions`, `sys`), added exact division checks (`T_div_27_exact`, `y_minus_gamma_div_27_exact`), `v3_q` bounds, repaired sublattice identity checks, next-layer support checks, and CLI flags `--skip-b`, `--negative`, `--mutate {1,2,3}`, and strict unknown-argument exit status `2`.
- **Metadata & formatting**: Updated `CITATION.cff` (`type: article`, topical keywords, Concept DOI `10.5281/zenodo.25541656`), `README.md`, `RUN_RECORD.md`, dual URLs, monospace CLI flags, and 4-part Open Questions.

## 1.0.0 — 2026-12-21
- Initial exact second-level heptacosic expansion modulo $3^{83}$ (`94/94` verifier checks).
