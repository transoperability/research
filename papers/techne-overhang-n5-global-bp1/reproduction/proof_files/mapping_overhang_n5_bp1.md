# Proof Mapping — `TECHNE_OVERHANG_N5_GLOBAL_BP1`

STATUS: COMPLETE

- **Audit Coverage (`15 / 15` declarations `#print axioms` checked in `verification/TechneOverhangN5Bp1_v2.lean`, Lean `4.35.0`, `Init` only, `0 sorryAx`):**
  1. `TechneOverhangN5Bp1.layer_split_domination` (`[propext]`)
  2. `TechneOverhangN5Bp1.nonspinal_1211_farkas` (`[propext, Quot.sound]`)
  3. `TechneOverhangN5Bp1.nonspinal_121_farkas` (`[propext, Quot.sound]`)
  4. `TechneOverhangN5Bp1.thirteen_tenths_lt_s5_gap` (empty axioms)
  5. `TechneOverhangN5Bp1.spinal_k2_gap` (empty axioms)
  6. `TechneOverhangN5Bp1.spinal_k3_w3_gap` (empty axioms)
  7. `TechneOverhangN5Bp1.spinal_k3_w2_sos_identity` (`[propext, Quot.sound]`)
  8. `TechneOverhangN5Bp1.spinal_k3_w2_strict_pos` (`[propext, Quot.sound]`)
  9. `TechneOverhangN5Bp1.spinal_k4_k5_lt_13_10` (empty axioms)
  10. `TechneOverhangN5Bp1.bp1_pure_farkas_step` (`[propext, Quot.sound]`)
  11. `TechneOverhangN5Bp1.spine_log_deriv_inductive_step` (`[propext, Quot.sound]`)
  12. `TechneOverhangN5Bp1.loaded_spine_deletion_ineq` (`[propext, Quot.sound]`)
  13. `TechneOverhangN5Bp1.loaded_spine_amgm_pair_step` (`[propext, Quot.sound]`)
  14. `TechneOverhangN5Bp1.loaded_spine_4k_le_n` (`[propext, Quot.sound]`)
  15. `TechneOverhangN5Bp1.parabolic_2481_count` (empty axioms)

- **C1 (`THEOREM`):** Solver-free exact global optimality $z^*(5) = (12-\sqrt{30})/5$ (items 1–9 above + exhaustive `P(5)` profile audit + $S(5) > 13/10$ rational enclosure in `verification/verify_techne_n5_bp1_v3.py`, Python `3.9.6`).
- **C2 (`WITNESS_VERIFIED`):** Exact $8(y_1 - p_1)$ Farkas dual infeasibility of $B'_1$ single-tower (`[8,0,0,0,0,0]`) at $N=22$ (`-0.240206 < 0`, independent root-sign checks `t_7(L)-22 < 0 < t_7(U)-22`), real equilibrium implication $R_{\mathrm{pure}} \ge 0$ (`u_2 > 8.908`, $23 \le N \le 130$, `worst = -0.019283` at $N=24, k=8$, `POSCTRL N=20` `+1.030318`), **unconditional Lean 4 proof of `4*k*(N) <= N` for `N >= 128`** (items 12–14 above), conditional tail bound (`N >= 128, k >= 7`), and exact `N = 2481` parabolic 16-stack gap (`8 > ln(2481) + 1/2 - ln(3/2)`).
- **C3 (`OPEN`):** Solver-independent optimality at $N \in \{6..16\}$ (ZZC Theorem 30 covers $6$ and $8..16$ via floating-point branch-and-bound; $N=7$ unclosed) and $17 \le N < 2481$, plus uniform recurrence bounds/global admissibility for the $N \ge 128$ infinite tail, remain `OPEN`.

The full geometric and real-inequality arguments are in the paper. The script checks the finite arithmetic in the four-load bound for the range N >= 2031.
