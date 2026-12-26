# PRESEAL — INFORMATICA_FRAME_STEWART_P5 (Pre-Execution Hypothesis Commitment)

- **Timestamp:** 2026-12-02 01:31 KST
- **Target:** Exact bidirectional $S_{p-2}$-quotient shortest-path optimality certificates (`D(n, p)` vs Frame–Stewart recurrence `F(n, p)`) for `p = 5` (`n = 1..13`, probe `14`) and `p = 6` (`n = 1..11`, probe `12`), plus Lean 4.35.0 formalization of Frame–Stewart constructive upper bounds, intermediate-peg $S_{p-2}$ symmetry invariance, and bidirectional lower-bound certification.
- **Rule:** Committed prior to compiling or executing the sparse $S_{p-2}$-quotient bidirectional BFS engine.

## Falsifiable Hypotheses

1. **P1 (`POSCTRL` Calibration & Quotient Soundness):**
   For `p = 5, n = 1..10` and `p = 6, n = 1..8`, the $S_{p-2}$-canonicalized quotient bidirectional BFS reproduces the exact unquotiented shortest distances `D(n, 5) = (1,3,5,7,11,15,19,23,27,31)` and `D(n, 6) = (1,3,5,7,9,13,17,21)` with zero discrepancy.

2. **P2 (`p = 5` Exact Optimality `n = 11..13`, probe `n = 14`):**
   Within strict `<= 20s` per instance and `< 800 MB` RAM, exact sparse $S_3$-quotient bidirectional BFS certifies `D(11, 5) = 39`, `D(12, 5) = 47`, and `D(13, 5) = 55` (`0` ball intersections at total length `<= F(n,5) - 1`), and emits explicit verified witness move sequences of exact length `39`, `47`, and `55`. (`n = 14` `F(14,5) = 63` is bounded at `15s` / `16M` hash cap and recorded honestly whether completed or hash-capped.)

3. **P3 (`p = 6` Exact Optimality `n = 1..11`, probe `n = 12`):**
   Within strict `<= 20s` and `< 800 MB` RAM, exact sparse $S_4$-quotient bidirectional BFS (`<= 24x` orbit compression) certifies `D(n, 6) = F(n, 6)` for `n = 1..11` (`1,3,5,7,9,13,17,21,25,29,33`), and emits verified witness paths (`n = 12` `F(12,6) = 41` bounded at `15s` / `16M` hash cap).

4. **P4 (Falsification Threshold):**
   If ANY verified path reaches the goal in `< F(n, p)` moves, Frame–Stewart optimality for `(n, p)` is immediately falsified by that witness; if quotient distances diverge from full-graph BFS on `POSCTRL`, the symmetry reduction is aborted and corrected.

5. **P5 (Lean 4.35.0 Formalization & `-I -B -O` Independent Verification):**
   Formalize constructive Frame–Stewart upper-bound validity, $S_{p-2}$ automorphism distance preservation, and bidirectional ball-disjointness lower bounds in Lean 4 (`0 sorryAx`, `[propext, Quot.sound]`) plus independent `/usr/bin/python3 -I -B -O` witness and `NEGCTRL` checks (`$HOME/.elan/bin/lean` compatible with clean `env -i HOME=...`).
