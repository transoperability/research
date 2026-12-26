# Mapping: Gale–Berlekamp Global Bound `531 / 65^(3/2)` (`v5`) -> Lean 4 & Python/C Certificates

| Claim / Lemma | Code Artifact & Symbol | Verification |
|---|---|---|
| Exact `n=26` (`<=126`), `n=33` (`<=185`), `n=37` (`<=221`), `n=41` (`<=259`) | `verify_witnesses_26_33_37_41.c` | NEON `2^25, 2^32, 2^36` & `k=2` `2^41` sweep + POSCTRL/NEGATIVE_CONTROL |
| `v4` `n=33` bug (`195` vs `193`) & coupled Theorem G (`65<=531, 45<=305, 73<=629, 81<=733`) | `verify_berlekamp_v5.py` (`coupled_thm_g_gub`, `buggy_v4_thm_g_gub`) | `-I -B -O` POSCTRL + NEGATIVE_CONTROL x3 |
| Theorem H (`n=57 <= 435`, `n=97 <= 963`) | `verify_berlekamp_v5.py` (`thm_h_paley2_ub`) + `BerlekampConstant_v5.lean` (`theorem_h_collision_n57`) | Exact exhaustion + Lean `omega` |
| Theorem I (`53<=387, 61<=475, 69<=573, 77<=677, 85<=789, 101<=1023, 109<=1145`) | `verify_berlekamp_v5.py` (`verify_thm_i_matrix`, `thm_i_ub`) + `BerlekampConstant_v5.lean` (`theorem_i_mod8_no_match`) | Explicit `H_{4m}` normalization + Lean `simp` |
| Unified all-`n` global bound `65^3 * G^2 <= 531^2 * n^3` (`<= 1.013268`) | `BerlekampConstant_v5.lean` (`unified_531_65_bound`) | Lean 4.35.0 Init (`[propext, Quot.sound]`, `sorryAx = 0`) |
