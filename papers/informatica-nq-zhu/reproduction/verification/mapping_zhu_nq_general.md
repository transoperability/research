# Proof-to-Lean Mapping — `NQ_ZHU` (`ZhuNqGeneralBounds.lean`)

STATUS: COMPLETE

Scope of this mapping:
`ZhuNqGeneralBounds.lean` formally proves (pure Lean 4.35.0 `Init`-only, zero Mathlib, zero `sorryAx`, axioms `[propext, Quot.sound]`) **only** the general-`t` binomial / Hockey-Stick identities and `q = 4, t = 4` inductive/Case-B arithmetic inequalities (`C0_gen`). The combinatorial deletion-ball cardinality equalities $D_q(m, s) = \binom{m}{s}$ ($s < q$) and deletion-ball intersection reductions reside in `certificates/zhu_nq_proof.md` and `verification/verify_nq_zhu_v3.py` (`C1`).

## 1. Definitions in `ZhuNqGeneralBounds.lean` <-> Formulas in `certificates/zhu_nq_proof.md`
- `ch n k`: exact binomial coefficient $\binom{n}{k}$.
- `sumPrefixCh a k`: prefix sum $\sum_{i=0}^{k} \binom{a + i}{i}$.
- `M2_bin m s := ch (m - 2) (s - 1) + ch (m - 1) (s - 1)` <-> closed form of $M^{(2)}_q(m, s)$ for $q \ge s + 1$ (`zhu_nq_proof.md` Item 7).
- `M3_bin n t := ch (n - 1) (t - 1) + ch (n - 3) (t - 2)` <-> closed form of $M^{(3)}_q(n, t)$ for $q \ge t + 1, t \ge 2$ (`zhu_nq_proof.md` Item 7).
- `M3_q4_t4 n := M3_bin n 4 - 1`, `M3_q4_t3_ch n := M3_bin n 3` <-> $M^{(3)}_4(n, 4)$ and $M^{(3)}_4(n, 3)$ (`zhu_nq_proof.md` Item 8).

## 2. Theorems in `ZhuNqGeneralBounds.lean` <-> Obligations in `certificates/zhu_nq_proof.md`
1. `hockey_stick`: $\sum_{i=0}^{k} \binom{a+i}{i} = \binom{a+k+1}{k}$ (Item 7).
2. `M2_bin_eq_M2_sum`: $2\binom{m-2}{s-1} + \sum_{j=2}^{s} \binom{m-j-1}{s-j} = M^{(2)}_{\mathrm{bin}}(m, s)$ for all $s \ge 2, m \ge s+1$ (Item 7).
3. `M3_bin_eq_M3_sum`: $\binom{n-2}{t-1} + 2\binom{n-3}{t-2} + \sum_{j=3}^{t} \binom{n-j-1}{t-j} = M^{(3)}_{\mathrm{bin}}(n, t)$ for all $t \ge 3, n \ge t+2$ (Item 7).
4. `M3_general_case_b`: $\binom{n-2}{t-1} + M^{(2)}_{\mathrm{bin}}(n-1, t-1) = M^{(3)}_{\mathrm{bin}}(n, t)$ for all $t \ge 2, n \ge t+2$ (Item 7 Case B).
5. `M3_general_case_c_step`: $M^{(3)}_{\mathrm{bin}}(n-1, t) + M^{(3)}_{\mathrm{bin}}(n-1, t-1) = M^{(3)}_{\mathrm{bin}}(n, t)$ for all $t \ge 3, n \ge t+3$ (Item 7 Case C inductive step).
6. `M3_general_case_c_base`: $(t+1) + M^{(3)}_{\mathrm{bin}}(t+1, t-1) = M^{(3)}_{\mathrm{bin}}(t+2, t)$ for all $t \ge 3$ (Item 7 Case C base $n = t+2$).
7. `q4_t4_case_c_step`: $M^{(3)}_4(n-1, 4) + M^{(3)}_4(n-1, 3) = M^{(3)}_4(n, 4)$ for all $n \ge 6$ (Item 8 Case C).
8. `q4_t4_case_b_diff`: $\binom{n-2}{3} + M^{(2)}_{\mathrm{bin}}(n-1, 3) = M^{(3)}_4(n, 4) + 1$ for all $n \ge 6$ (Item 8 Case B `+1` decomposition).
9. `q4_t4_case_b_forced_0123`: $(M^{(2)}_{\mathrm{bin}}(n-3, 3) + (2n-9) + 2) + M^{(2)}_{\mathrm{bin}}(n-2, 3) + (2n-7) \le M^{(3)}_4(n, 4)$ for all $n \ge 8$ (Item 8 forced `0123` subcase).
10. `q4_t4_case_b_02`: $\binom{n-3}{2} + (2n-7) + 1 \le M^{(2)}_{\mathrm{bin}}(n-1, 3)$ for all $n \ge 7$ (Item 8 `(02,02,1)`/`(03,03,1)` subcase).
