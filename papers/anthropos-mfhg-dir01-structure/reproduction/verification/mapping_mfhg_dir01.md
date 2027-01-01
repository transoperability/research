# Formal Verification Mapping — `MFHG_DIR01_STRUCTURE`

STATUS: COMPLETE

| Lean 4 Symbol (`verification/MfhgDir01Structure.lean`) | Mathematical Claim | Axioms |
| :--- | :--- | :--- |
| `MfhgDir01.sym_3block_equilateral_pos` | Every SP symmetric 3-block satisfies $w_{ab} = w_{ac} = w_{bc} > 0$ | `[propext, Classical.choice, Quot.sound]` |
| `MfhgDir01.nonneg_singleton_merge_blocks` | For $w_{ab}, w_{ba} \ge 0$, merging two singletons yields margin $\le 0$ (`|I| <= 1`) | `[propext, Quot.sound]` |
| `MfhgDir01.dir01_3block_exhaustive_dichotomy` | Exhaustive $2^6 = 64$ kernel check: ONLY $K_3$ and $C_3^\to$ survive as `dir01` SP 3-blocks | `propext`, `Classical.choice`, `Quot.sound` |
| `MfhgDir01.dir01_c3_c3_cross_arc_impossible` | Any cross-arc $u \to v$ between two $C_3^\to$ blocks yields blocking margin $\le 0$ (`0` tie or win) | `[propext, Quot.sound]` |
| `MfhgDir01.dir01_block_vote_conservation` | Conservation identity $(z_C - z_0) - (a_C - a_0) = (a_0 - z_0) + (z_C - a_C)$ | `[propext, Quot.sound]` |
| `MfhgDir01.dir01_cycle_in_Z_blocks` | Any directed cycle inside $Z$ cancels its $A$-partners ($+z_C - z_C = 0$) | `[propext, Quot.sound]` |
