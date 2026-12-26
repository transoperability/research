# Mapping: arXiv:2501.03833v2 (Remark 7, d_H >= 3 & d_L >= 2) <-> INTAKE Verification

STATUS: COMPLETE

- **Primary Source:** Song, Cai, and Quek (`arXiv:2501.03833v2`, 2025-01-19), *Sequence Reconstruction for Single-Deletion Single-Substitution Channel* (`inputs/2501.03833v2.txt`, Remark 7 & Section V).
- **Lean 4 <-> Proof Correspondence (`proof_files/DnaStorageDS11.lean`):**
  - `l1_r1_collapse`, `l2_r2_collapse`, `l1_r2_left_forced` formalize the exact contradiction/forced-shift steps proving $|\Omega_1| \le 3q - 1$ for all $n \ge 4, q \ge 2$ alongside `Claims 1.1–1.3` in `proof_files/dna_storage_ds11_proof.md`.
  - `omega1_and_improved_remark7_bound` formalizes $3q + 31 < 4q + 32$ and $3q + 9 < 4q + 32$ for all $q \ge 2$; `universal_3q_plus_9_lower_formula` proves $18 + 3(q-3) = 3q+9$ for $q \ge 3$.
  - `q3_n8_extremal_witness_exact` (`21010220` vs `20101210` $\implies 18$ at $q=3$) and `q2_n10_extremal_witness_exact` (`15` at $q=2$) verify exact ball intersections in `Init` Lean 4 by `decide`.
- **Python & Z3 Correspondence (`verification/verify_dna_storage_v1.py`):**
  - Exhaustively verifies small-$n$ optima across $q=2$ ($n=4..10$), $q=3$ ($n=4..7$), $q=4$ ($n=4..6$); verifies the padded $3q+9$ families across $q \in \{2..8\}$, $n \in \{8..16\}$; and runs Z3 UNSAT checks for 4 distinct / 3 disjoint wildcard lines at $n=6..8, q=10$.
- **Scoped Boundaries:** Unconditional proven upper bound is $3q + 31$; closing the remaining additive gap $3q + 9 \le M(q) \le 3q + 31$ (`|\Omega_2 \setminus \Omega_1| \le 10` for all $n$) is isolated in `C3 OPEN`.
