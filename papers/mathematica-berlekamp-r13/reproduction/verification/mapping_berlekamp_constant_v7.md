# Symbol & Theorem Mapping — `BerlekampConstant_v5.lean` ↔ `berlekamp_constant_proof_v5.md`

| Claim / Lemma (`verification/BerlekampConstant_v5.lean`) | Mathematical Object & Checker (`certificates/berlekamp_constant_proof_v5.md`) | Verification |
|---|---|---|
| Exact `n=26` (`<=126`), `n=33` (`<=185`), `n=37` (`<=221`), `n=41` (`<=259`) | `verification/verify_witnesses_26_33_37_41.c` | NEON `2^25, 2^32, 2^36` & `k=2` `2^41` sweep + POSCTRL/NEGATIVE_CONTROL |
| `v4` `n=33` bug (`195` vs `193`) & coupled Theorem G (`65<=531, 45<=305, 73<=629, 81<=733`) | `verification/verify_berlekamp_v5.py` (`coupled_thm_g_gub`, `buggy_v4_thm_g_gub`) | `-I -B -O` POSCTRL + NEGATIVE_CONTROL x3 |
| `theorem_h_collision_n57` (`n=57 <= 435`, `n=97 <= 963`) | `verification/verify_berlekamp_v5.py` (`thm_h_paley2_ub`) | Exact exhaustion + Lean `simp` |
| `theorem_i_mod8_no_match` (`53<=387, 61<=475, 69<=573, 77<=677, 85<=789, 101<=1023, 109<=1145`) | `verification/verify_berlekamp_v5.py` (`verify_thm_i_matrix`, `thm_i_ub`) | Explicit `H_{4m}` normalization + Lean `simp` |
| `small_531_65`, `mid_22_112_531_65`, `mid_ge113_531_65`, `high_531_65`, `unified_531_65_bound` | Global bound `65^3 * G^2 <= 531^2 * n^3` (`<= 1.013268`) for all `n >= 1` | Lean 4.35.0 Init (`[propext, Quot.sound]`, `sorryAx = 0`) |

STATUS: COMPLETE
