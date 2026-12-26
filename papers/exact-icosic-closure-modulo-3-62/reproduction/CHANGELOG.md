# Changelog

## 1.0.1 — 2026-12-24
- **Self-contained definitions & companion links**: Added explicit definitions of $F(x;\sigma)$, the Hensel factorization and uniqueness statement, $S$, $T_k$, $q_k$, $Q_3$, $P_0$, $S_1$, $e_2$, $P_B^{\mathrm{direct}}$, $P_B^{\mathrm{quad}}$, $k_1(m)$, and $k_2(m)$, together with companion references (`10.5281/zenodo.25541856`, `10.5281/zenodo.25541205`).
- **Tail bound & `Q_3` termination**: Tightened the Theorem 1 tail bound to $v_3(c_m) \ge 3m - 3 \ge 63$ for $m \ge 22$ and added the explicit `Q_3` termination condition ($3 \mid q_k$ for $k \ge 5$).
- **Verifier upgrade (`66/66` -> `73/73`, pure stdlib)**:
  - Removed `math` import (now strictly `fractions`, `sys` with integer Catalan computation).
  - Replaced `eval_yk_fast` scope claim with an honest scope statement for tower entries $45 \le m \le 50$ while independently certifying base-block entries $y_{366}, y_{367}, y_{368}$ via direct Hensel series (`y_366_direct`, `y_367_direct`, `y_368_direct`).
  - Added exact checks `T_div_27_exact` and `y_minus_gamma_div_27_exact`, partial-token outputs, and fast degree-9 sub-block $B = 3^{13}$ evaluation (~0.055s).
  - Added CLI modes `--skip-b`, `--negative`, `--mutate {1,2,3}`, and strict unknown-argument exit status `2`.
- **Metadata & formatting**: Updated `CITATION.cff` (`type: article`, topical keywords, Concept DOI `10.5281/zenodo.25541640`), `README.md`, `RUN_RECORD.md`, and manuscript typography (monospace CLI flags, dual URLs, 4-part Open Questions).

## 1.0.0 (Revision 2, 2026-12-21)
- Corrected `v_3(c_21)` from `60` to `61` in Section 1 (p. 1) and Proof of Theorem 1 (p. 2), using `v_3(C_20) = v_3(40!) - 2 v_3(20!) - v_3(21) = 18 - 16 - 1 = 1`.
- Added explicit verifier checks `v3_C19 = 1` and `v3_C20 = 1`.

## 1.0.0 — 2026-12-20
- Opened the exact icosic ($m = 20$) truncation window at modulus $3^{62} = 381{,}520{,}424{,}476{,}945{,}831{,}628{,}649{,}898{,}809$ (shifted precision $h - 3 = 59$).
- Certified $c_{20} \equiv 2 \cdot 3^{58} = 9420257394492489669843207378 \pmod{3^{59}}$ ($v_3 = 58$, $u_3 = u_9 = u_{27} = 2$), $0/120$ icosic mismatches, and $42/120$ nonadecic-only mismatches starting at $k = 40$ with split $(12, 18, 12)$.
- Certified the Frobenius block factorization $Q_3(\sigma)^{20} \equiv Q_3(\sigma^9)^2 Q_3(\sigma)^2 \pmod{3}$ ($5 \times 5 = 25$ disjoint terms on $[40, 80]$, split $(5, 10, 10)$, residue counts $\{1: 13,\ 2: 12\}$).
- Detected the exact quadratic balance break at $B = 3^{13}$: $B S_1 - B^2 e_2 \equiv 2 \cdot 3^{64} \pmod{3^{65}}$, while $P_B^{\mathrm{direct}} = P_B^{\mathrm{quad}} \pmod{3^{65}}$ holds identically.
- Certified base block $m = 122$ ($k \in \{366, 367, 368\}$) and twin repunit tower transition $45 \le m \le 50$ (coincidence at $m = 49$ with $3^{61}$, vanishing at $m = 50$).
