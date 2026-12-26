# Changelog

## 1.0.1 — 2026-12-25
- Added explicit definitions in Section 1 for the monic quartic Hensel system defining $S(\sigma)$, $T_k \equiv 3^{k-1} S_k / 2 \pmod{3^{57}}$, $Q(\sigma) = \sum_{k \ge 2} q_k \sigma^k$, and the pure-octadecic window $3^{56}$--$3^{58}$.
- Removed the erroneous "independent of $k$" claim after eq. (2); clarified that division by $27$ is exact on canonical representatives $0 \le T_k < 3^h$ and $q_k$ depends on $k$ (Table 1).
- Reframed Theorem 1 as a finite certificate (`Proposition`, $0 \le k < 120$) acknowledging the shared Hensel input $T_k$; scoped Table 2 to `eval_yk_fast` with direct cross-check at $k \in \{70, 85, 119\}$ only.
- Added explicit definitions in Section 3 for $P_0, S_1, S_2, e_2, P_B^{\mathrm{direct}}, P_B^{\mathrm{quad}}$, and the fixed test offsets $12395$ and $71444$.
- Qualified Table 1 row $k = 58$ ($T_{58} = q_{58} = 0$) as forced by the $3^{k-1}$ factor.
- Cited both bibliography entries in body text (`Gessel2016` and `Rosen2013`, scoping `Rosen2013` to $p \ge 5$) and cited Legendre's formula for $v_3(C_j)$.
- Added strict `--negative {1,2,3}` / `--mutate {1,2,3}` CLI (exit code `1`, invalid args exit code `2`) to the standalone verifier (`passed=89 failed=0` normal/opt, `passed=88 failed=1` under mutations).
- Fixed stale `87/87` count in the v1.0.0 changelog entry below (actual v1.0.0 verifier count was `89/89`).
- Updated author URLs, `pdfkeywords`, `pdftitle` / `\texorpdfstring` ASCII escapes, and removed `\nolinkurl`.

## 1.0.0 — 2026-12-21
- Initial exact modulo $3^{57}$ octadecic lift of $y(\sigma) = (1 + \sigma/2 + 54 Q(\sigma))^{1/2}$ (second level of the pure-octadecic window $3^{56}$--$3^{58}$).
- Verified $0/120$ octadecic mismatches and $66/120$ heptadecic-only mismatches (first at $k=36$, symmetric modulo-$3$ split $(22, 22, 22)$).
- Established the exact $11$-term support of $Q_9(\sigma)^{18} \bmod 9$ on $k \equiv 0 \pmod{3}$, proving that $(Q_3 + 6\sigma^5)^{18} \equiv Q_3^{18} \pmod{9}$.
- Certified block size $B = 3^{12}$ quadratic shift modulo $3^{59}$, base block $k \in \{366, 367, 368\}$, and twin repunit tower $31 \le m \le 45$ (exact coincidence $2 \cdot 3^{56}$ at $m = 44$, vanishing at $m = 45$).
- Added independent read-only dual-mode verifier ($89/89$ exact checks, $3/3$ mutation tests).
