# Lean verification of empty-stable residual gates
STATUS: COMPLETE

| Claim / Gate | Lean File | Key Result |
|---|---|---|
| General empty-stable residual gate (`min_missed >= 3`) | `raw/ResidualGate.lean` | `adm_misses_three_of_no_stb` |
| $C_3$-free empty-stable residual gate (`min_missed >= 4`) | `raw/C3FreeResidualGate.lean` | `c3free_adm_misses_four_of_no_stb` |

Both modules compile with `-DwarningAsError=true` in `Init`-only Lean 4.35.0 (`0 sorryAx`).
