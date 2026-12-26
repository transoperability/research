# Mapping v1: `Peters (arXiv:2501.18304v2 §8)` & `Peters-Skowron (arXiv:1911.11747v3 Prop. 4)` <-> `ABC_PAV_MES`

STATUS: COMPLETE

- **Sources:**
  - Dominik Peters, *"The Core of Approval-Based Committee Elections with Few Seats"*, `arXiv:2501.18304v2` (`Section 8 Conclusions` / v1 `Section 7`).
  - Dominik Peters and Piotr Skowron, *"Proportionality and the Limits of Welfarism"*, `arXiv:1911.11747v3` (`Section 4` priceability & `Appendix Proposition 4` / `x-not-core-priceable`).
- **Model Correspondence:**
  - Approval profile `(n, k, m, (A_i)_{i=1}^n)` maps 1-to-1 to the integer-multiplicity ballot lists in `verification/verify_oikos_abc_v1.py` and `witnesses/oikos_abc_pav_mes_witnesses.json`.
  - Disjoint component parameters `(u, t3, p)` (`P_A*`) and `(p, a1, a2, g3, n1p, v32)` (`P_B*`) reproduce both candidate sets (`0..mA-1` and shifted `mA..mA+mB-1`) and voter sets (`nA + nB` voters, total price `p = n/k`).
  - `mes_run_with_tie_check` checks exact rational `rho`-minimization at every round (`tie_idx = 0` and `-1`, asserting `rem_money == 0` and zero cross-equivalence-class overlap ties on glued instances).
  - `verify_n3_k12_and_mes_k9` checks all `C(14,12) = 91` committees by exact `Fraction` `PAV`, checks explicit `p = 1/5` voter payments for `W_pmp = {0..10, 13}`, and verifies `n = 3, k = 9` tie-dependent `MES` outcomes.
  - `verify_n3_strict_1swap_k_le_11` performs exhaustive `Fraction` case verification over all `k in 2..11`, `(u_0, u_1, u_2)`, and 7 ballot types, establishing impossibility of strict 1-swap `PAV` core failure below `k = 12`.
  - Remaining questions (`priceable max-PAV` core stability for general `n, k` and universal `n = 3` core existence) are isolated cleanly in claim `C3` (`OPEN`).
