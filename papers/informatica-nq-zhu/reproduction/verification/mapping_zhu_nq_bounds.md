# Proof-to-Lean Mapping — `NQ_ZHU` (`ZhuNqBounds.lean`)

STATUS: COMPLETE

Scope of this mapping:
`ZhuNqBounds.lean` formally proves (in pure Lean 4.35.0 `Init`, zero Mathlib, `sorryAx` absent, axioms `[propext, Quot.sound]`) **only** the closed-form arithmetic formulas and inductive recurrence/case-split inequalities (`C0`) underlying the `t = 3` induction proofs in `certificates/zhu_nq_proof.md`. The combinatorial deletion-ball set-counting arguments that reduce intersections $|\mathcal{X}|$ to those arithmetic expressions reside in `certificates/zhu_nq_proof.md` and `verification/verify_nq_zhu_v2.py` (`C1`, graded `REPORTED`), not inside `ZhuNqBounds.lean`.

## 1. Definitions in `ZhuNqBounds.lean` <-> Formulas in `certificates/zhu_nq_proof.md`
- `tri2 n := ((n - 2) * (n - 3)) / 2` <-> $\binom{n-2}{2} = D_q(n - 2, 2)$ for $q \ge 3, n \ge 4$ (`zhu_nq_proof.md` Item 5).
- `M3_q3_t3 n := tri2 n + 2 * (n - 3)` <-> $M^{(3)}_3(n, 3) = D_3(n - 2, 2) + 2 D_3(n - 3, 1)$ (`zhu_nq_proof.md` Items 1, 6).
- `M3_q4_t3 n := tri2 n + 2 * (n - 3) + 1` <-> $M^{(3)}_q(n, 3)$ for all $q \ge 4$ (`zhu_nq_proof.md` Items 1, 4).

## 2. Theorems in `ZhuNqBounds.lean` <-> Arithmetic Obligations in `certificates/zhu_nq_proof.md`
1. `q4_t3_case_c_step` ($n \ge 5 \implies M^{(3)}_{\ge 4}(n, 3) + n = M^{(3)}_{\ge 4}(n + 1, 3)$): matches Item 4 Case C inductive step $N_q(n-1,1,3,3) + N_q(n-1,1,3,2) \le M^{(3)}_q(n-1,3) + (n-1) = M^{(3)}_q(n,3)$ (instantiated at $n - 1 \ge 5$).
2. `q3_t3_closed_form` ($n \ge 3 \implies 2 M^{(3)}_3(n, 3) = n^2 - n - 6$): matches Item 6 closed form $N_3(n, 1, 3, 3) = (n^2 - n - 6)/2$.
3. `q4_t3_closed_form` ($n \ge 3 \implies 2 M^{(3)}_{\ge 4}(n, 3) = n^2 - n - 4$): matches Item 4 closed form $N_q(n, 1, 3, 3) = (n^2 - n - 4)/2$ for $q \ge 4$.
4. `q3_t3_case_c_step` ($n \ge 5 \implies M^{(3)}_3(n, 3) + n = M^{(3)}_3(n + 1, 3)$): matches Item 6 Case C inductive step $M^{(3)}_3(n-1, 3) + (n - 1) = M^{(3)}_3(n, 3)$.
5. `q3_t3_case_b_y3_ne0` ($n \ge 6 \implies 3n - 8 \le M^{(3)}_3(n, 3)$): matches Item 6 Case B subcase $y_{3,0} \ne 0$: $(n - 3) + (2n - 5) = 3n - 8 \le M^{(3)}_3(n, 3)$.
6. `q3_t3_case_b_w3_1`, `q3_t3_case_b_w3_0`, `q3_t3_case_b_split_012` ($n \ge 6 \implies (2n - 7) + 1 \le 2(n - 3)$): matches Item 6 Case B $y_{3,0} = 0$ subcases where $|\mathcal{X}^1| + |\mathcal{X}^2| \le 2(n - 3)$ (combining $|\mathcal{X}^1| \le 2n - 7$ and $|\mathcal{X}^2| \le 1$, plus auxiliary linear bounds `tri2 n + n <= M3_q3_t3 n` and `4n - 11 <= M3_q3_t3 n`).
7. `q3_t3_case_b_w3_2` ($n \ge 8 \implies 5n - 16 \le M^{(3)}_3(n, 3)$): matches Item 6 Case B remaining subcase ($y_{1,0} = y_{2,0} = 1$, $|\mathcal{X}^2| = 2$, $w_{3,0} = 2$): $2 + (n - 4) + (2n - 9) + (2n - 5) = 5n - 16 \le M^{(3)}_3(n, 3)$.
